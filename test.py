
import requests
import config

url = 'http://local.adspower.net:50325/status'
req = requests.get(url)
print(req.text)
