import requests

session = requests.Session()

#login 
url = "http://192.168.1.1/goform/goform_set_cmd_process"

headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "http://192.168.8.1",
    "Referer": "http://192.168.8.1/index.html",
    "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Mobile Safari/537.36 Edg/142.0.0.0",
    "X-Requested-With": "XMLHttpRequest"
}

cookies = {
    "pageForward": "home"
}

data = {
    "isTest": "false",
    "goformId": "LOGIN",
    "username": "YWRtaW4=",        # base64 encoded "admin"
    "password": "MjEyMzJmMjk3YTU3YTVhNzQzODk0YTBlNGE4MDFmYzM="  # base64 encoded password
}

response = session.post(url, headers=headers, cookies=cookies, data=data, verify=False)

print("Status:", response.status_code)
print("Response:", response.text)







url = "http://192.168.1.1/goform/goform_set_cmd_process"

headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "http://192.168.8.1",
    "Referer": "http://192.168.8.1/index.html?t=",
    "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Mobile Safari/537.36 Edg/142.0.0.0",
    "X-Requested-With": "XMLHttpRequest"
}

cookies = {
    "pageForward": "home"
}

data = {
    "isTest": "false",
    "band_state": "yes",
    "band_list": "21,0,0,0,32,1,0,0",
    "wcdma_list": "0,0,0",
    "tds_list": "0,0",
    "zeact": "2",
    "goformId": "TZ_SET_LOCK_BAND"
}

# --insecure → verify=False
response = session.post(url, headers=headers, cookies=cookies, data=data, verify=False)

print("Status:", response.status_code)
print("Response:", response.text)