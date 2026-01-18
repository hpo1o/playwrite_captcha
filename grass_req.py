import asyncio
from anycaptcha.solver import Solver,Service
from fake_useragent import FakeUserAgent
import config
import requests


site_key = '6LeeT-0pAAAAAFJ5JnCpNcbYCBcAerNHlkK4nm6y'
page_url = 'https://app.getgrass.io/register?referralCode=GRASS'

headers = {
    'accept': '*/*',
    'accept-language': 'de-DE,de;q=0.9',
    'content-type': 'application/x-www-form-urlencoded;charset=UTF-8',
    'origin': 'https://app.getgrass.io',
    'priority': 'u=1, i',
    'referer': 'https://app.getgrass.io',
    'sec-ch-ua': '"Not/A)Brand";v="8", "Chromium";v="126", "Google Chrome";v="126"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': FakeUserAgent().random,
    'x-client-data': 'CPjoygE=',
}


async def main():
        solver = Solver(Service.TWOCAPTCHA, api_key=config.TCAPCHA_API_KEY)
        solved = await solver.solve_recaptcha_v2(
            site_key=site_key,
            page_url=page_url,
        )

        solved_res = solved.solution.as_dict()
        token = solved_res['token']
        print(token)

        json_data = {
            'email': '@gmail.com',
            'password': '!',
            'role': 'USER',
            'referralCode': 'GRASS',
            'username': '',
            'marketingEmailConsent': True,
            'recaptchaToken': '-has5eDsv-HVzYfseATjrOnEP3AAD-TidF43BWTn1xikUilV4wGW6fWzeUgw3Cx8dCXm1r5gvLE72mdTtRnrWyPTUo7tZiKwcaxKMDOB_ekK7i-kGCyltXKCrk0zhvGZRHxA6sJhqN-JCgSG_zpNEJmZY-AonBXR8oGt6M8r6hqgsFoTwQ3JvLDZRpojmTV-Hi-fu5gpLtEIMBLWc-ez5d97l7xByIj3zgp3gsm2WsIyLIOvgbHDW319khNvw95swepamkWj42VHAR3xZoZXJzkVikePHXBBp2J1ogLgAuMif_6svn-tHzAyTRD7GMjTHjeEImzh4rL1MKCXBGV6zl4F74ggJOGpyobod-Mg7WVmyosb4E2_H6ZYSgewRI53auVs2A3H4ktLR1IueKDL_ntvnk9eYAz3mr66NtS1B6mP3c4nzVa6DOMKLIFaaACGhq7myWFk1pu4WdTpTC2-EiVn34hlwE2RHJuakKpeBZgjZ5X3KdeHOBnwvTZEMgLirrmswgu00pyNWxDsCZAEm7Ygtd9KSYYl2M3cqPtWmKBuI71Zfb_lc6ZHHMapgi2qQzho4-KHpWLw75rrcu0O3AIxOS47N_wPbwaHfzW4cUoDZL0l_CdjIZzhOAMSL7NqUrngkCL5UGbRZC6MqMJMWHCFWq8CLpx0OFMesEP2k7xdv1tOI697xa2dNA41coBlltp1YiRKEcPOoiXKz0BlyJthidZKXTZPnUnYeL076TTrRPV-2ASdP6IiUMQwtGTlNXV6FRdok4NVmCbVpVcwlMGX5MRXMlo6UcEAxV4RlOZYB-4ctIrwqt3SBqyXzAJsC4Hsrxhj36MwCDLQxIx4Bx3_a7f1DM2NjaKInHDXNx5Xrc43TGgwy5J3UqIFSRAY3L0Y_hnDJb14JDf4QGHUG4RX7yl_-Ezjd_8uvaI46jQTyuk_aMmy210j-czABQjNojQeMNeGdhMjtIGpVcyYUNo6LYSBUuH7hf01E2AW8gfJAPmVdGvsuRk3QNMdgq2L191hEfAHWCw-ytjnax7eY2tuLEo0w6VFv9Mtwcaku-CAF21e334BxIf5QMvHcvMlFJzRddMUPa_WBHzyRuPLxA3r7kimZ90-VkL8dxgTwf4IZ9TOtLoL2-ZFd0CldDpXbp-rG4nwC8ivJ6ISBh5meFhwFoWlqmq1BW0ZPJwdvLm1GB9M66kG_SRpLdnjNbHNTtVzSwEGRyWR6NTEhPqUInhnvgQAcnQ1C-QBeILsNNaq6IfBIgTjC6ifhO4minz9oO_jWhCAK6OA2p0c7n4WhCV4YXEll5ARmMRdX5G6fEWkvLKnF2UdGYZKP5IgonzWZa5k_N4rCSup5ppEtRSlGpT1A8Khtu5lOJQKFpFG2qr7Jgucdgl9kAlNSaiiTP79HwzaQE439Nhg_ZkcISgRZv6fTLxRiZzxEcloHGV9-JYmOh_tUEWrCc2xIY5vObmd1ywbffOrkNB48TaJH_4_5_Pdp-cDYRB39fgkvhl0Y3szUL8Yj-esvY-K7CfPD3LCuyP_2H8pcIqYgsEa1zwewor1WTle1AGXVaJU64KGTJCJN3OiAh-xlGw1j676BwAqCOYOEsFDeJnczmxv-5YojQMb1qW_z2EZk1XCh79vauWJd-K05WmHq-_U6Ht6oM-xG5d5ukU86hK-Z7QPKXf6_Gj9PkubB7w2oCyx7p0nv1gFS2_9YpX95iD77pIa74pOimUqz15D6GCS1BJQOtj9YuB7LAmxZ6ckFLK61uTHBmwkBBfzW3_VJNYj8T3LsUzM59HE6vJ3nQzUcF1yu-4wCm5i64Z5N8Dz0jELvbBNE1lyGVap69Ixty6fVoG6MkvZ7Z6adKdLDDUFdmjQH3u2WVEn415_6uWJlAP-EROakz-sv1_2SvJuXOwP9shAcoCooQA80QFdK7dVxWOSHlHNbbtUycQFWoQe_m1t8NcnnuGL7sJujOtby_wz3qJ6F8aliPu7vawPvRaKuLMKfhmR3pN5QxcDhtw7ws_gPGZaIcjxQh7Xra4uMFbUaIYWxsVCA5a7JnFs6oR8ZQ-9GtjYLbQ',
            'listIds': [
                15,
            ],
        }

        response = requests.post(url=page_url, headers=headers, json=json_data)
        print(response.text)

asyncio.run(main())