import requests
import json

# 設定 Server 的網址
# 如果是在本地測試，使用 localhost 或 127.0.0.1
# 如果是要跨電腦測試，請將 localhost 改成伺服器電腦的區域網路 IP (例如 192.168.x.x)
url = 'http://192.168.0.43:8000/receive_data/'

# 準備要傳送的資料 (JSON 格式，對照圖片中的 myobj)
data = {
    "name": "John",            # 作業需求的 Name
    "who": "Eric",            # 對照圖片中的 group/who
    "said": "Hello Django",    # 對照圖片中的 said
    "time": "2026-02-25",      # 對照圖片中的 time
    "ontology": "test"         # 對照圖片中的 ontology
}

print(f"正在傳送資料到: {url}")

try:
    # 發送 POST 請求
    response = requests.post(url, data=json.dumps(data), headers={'Content-Type': 'application/json'})

    # 印出伺服器回傳的結果
    print(f"伺服器回應狀態碼: {response.status_code}")
    print(f"伺服器回應內容: {response.text}")

except Exception as e:
    print(f"發生錯誤: {e}")
