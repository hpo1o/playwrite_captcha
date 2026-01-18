import asyncio

from config import TCAPCHA_API_KEY
from playwright.async_api import async_playwright, expect
import requests
from loguru import logger
import config


site_key = '6LeeT-0pAAAAAFJ5JnCpNcbYCBcAerNHlkK4nm6y'
page_url = 'https://app.getgrass.io/register?referralCode=GRASS'

payload_captcha = {
    "clientKey": TCAPCHA_API_KEY,
    "task": {
        "type": "RecaptchaV2TaskProxyless",
        "websiteURL": page_url,
        "websiteKey": site_key,
    },
    "softId": "3898",
    "callbackUrl": "https://1.2.3.4/webhooks/captcha"
}

async def solve_recaptcha_v2(api_key: str, data: dict):
    response = requests.post('http://2captcha.com/in.php', data={
        'key': api_key,
        'method': 'userrecaptcha',
        'googlekey': data['task']['websiteKey'],
        'pageurl': data['task']['websiteURL'],
        'json': 1
    })

    logger.info(f"Ответ сервера при создании задачи: {response.text}")

    # Проверка формата ответа
    if 'application/json' not in response.headers.get('Content-Type', ''):
        raise Exception(f"Ошибка ответа сервера (не JSON): {response.text}")

    # Разбираем JSON
    try:
        task_response = response.json()
    except requests.exceptions.JSONDecodeError:
        raise Exception(f"Ошибка при разборе JSON ответа: {response.text}")

    # Проверяем статус ответа
    if task_response['status'] != 1:
        logger.error(f"Ошибка создания задачи: {task_response['request']}")
        return None

    task_id = task_response['request']
    logger.info(f"Создана задача с ID: {task_id}")

    # Проверяем решение задачи в цикле
    while True:
        await asyncio.sleep(5)  # Увеличиваем задержку для избежания лимитов

        # Отправляем GET-запрос на проверку результата
        result_response = requests.get(
            f"http://2captcha.com/res.php?key={api_key}&action=get&id={task_id}&json=1"
        )
        logger.info(f"Ответ сервера при получении результата: {result_response.text}")

        # Проверка формата ответа
        if 'application/json' not in result_response.headers.get('Content-Type', ''):
            raise Exception(f"Ошибка ответа сервера (не JSON): {result_response.text}")

        # Разбираем JSON
        try:
            result = result_response.json()
        except requests.exceptions.JSONDecodeError:
            raise Exception(f"Ошибка при разборе JSON ответа: {result_response.text}")

        # Проверяем статус решения капчи
        if result['status'] == 1:  # Капча решена
            logger.info("Капча успешно решена!")
            return result['request']  # Возвращаем токен решения

        if result['request'] == 'CAPCHA_NOT_READY':
            logger.info("Капча еще не решена, ждем...")
            continue
        else:
            logger.error(f"Ошибка при решении капчи: {result['request']}")
            return None

async def get_profile_data(private_key: str) -> dict:
    # Выполняем запрос
    response = requests.get(config.ADS_URI, params={
        "user_id": private_key,
        "apikey": config.ADS_API_KEY
    })

    # Логируем статус и тело ответа
    logger.info(f"HTTP {response.status_code}: {response.text}")

    # Проверка HTTP-статуса
    if response.status_code != 200:
        raise Exception(f"Ошибка HTTP {response.status_code}: {response.text}")

    # Проверка Content-Type
    content_type = response.headers.get('Content-Type', '')
    if 'application/json' not in content_type:
        raise Exception(f"Неверный Content-Type: {content_type}. Ответ: {response.text}")

    # Попытка разобрать JSON
    try:
        data = response.json()
    except requests.exceptions.JSONDecodeError as e:
        raise Exception(f"Ошибка декодирования JSON: {e}. Ответ: {response.text}")

    # Возвращаем результат
    return data


async def main():
    async with async_playwright() as p:
        profile_data = await get_profile_data(private_key=config.ADS_PROF_ID)
        browser = await p.chromium.connect_over_cdp(profile_data['data']['ws']['puppeteer'])
        context = browser.contexts[0]
        page = await context.new_page()
        await page.goto('https://app.getgrass.io/register?referralCode=GRASS')

        token = await solve_recaptcha_v2(api_key=config.TCAPCHA_API_KEY,data=payload_captcha)
        print(token)

        try:
            cookie_accept_btn = page.locator('button:has-text("ACCEPT ALL")')

            if await cookie_accept_btn.count() > 0:
                # Прокручиваем кнопку в область видимости
                await cookie_accept_btn.scroll_into_view_if_needed()

                # Кликаем по кнопке
                await cookie_accept_btn.click()
                print("Кнопка 'ACCEPT ALL' успешно нажата!")
            else:
                print("Кнопка 'ACCEPT ALL' не найдена на странице.")
        except Exception as e:
            print(f"Ошибка при нажатии на кнопку: {e}")

        # email
        await page.locator(
            '//*[@id="field-:r5:"]'
        ).fill('.@.com')

        # username
        await page.locator(
            '//html/body/div[1]/div/div[1]/div/div[2]/div/div[1]/div/form/div[2]/div[2]/p'
        ).click()

        # password
        await page.locator(
            '//*[@id="field-:r7:"]'
        ).fill('!')

        # conf. password
        await page.locator(
            '//*[@id="field-:r8:"]'
        ).fill('!')

        # conf. button
        await page.locator(
            '//html/body/div[1]/div/div[1]/div/div[2]/div/div[1]/div/form/div[2]/div[6]/label/span[1]'
        ).click()

        await page.wait_for_function("window.___grecaptcha_cfg !== undefined")
        result = await page.evaluate("""
            (token) => {
                const clients = window.___grecaptcha_cfg?.clients;
                if (clients && clients[0] && clients[0].P && clients[0].P.P && clients[0].P.P.callback) {
                    clients[0].P.P.callback(token);
                } else {
                    console.error('Не удалось найти callback');
                }
            }
        """, token)
        print("Result: ",result)

        regist_btn = page.locator(
            '//html/body/div[1]/div/div[1]/div/div[2]/div/div[1]/div/form/button'
        )
        await expect(regist_btn).to_be_enabled()
        await regist_btn.click()


if __name__ == '__main__':
    asyncio.run(main())