from django.http import HttpResponse, JsonResponse
import json

def member_info(request):
    name = "Eric"  # 改成你的英文名
    age = 25                  # 改成你的年紀（數字）
    return HttpResponse(f"Name: {name}, Age: {age}")

def receive_data(request):
    if request.method == 'POST':
        # 1. 取得原始 body 並解碼 (對照圖片中的 decode)
        reg = request.body.decode('utf-8')
        print(f"原始資料型態: {type(reg)}")
        
        # 2. 將字串轉為 JSON/Dict (對照圖片中的 json.loads)
        reg_dict = json.loads(reg)
        print(f"解析後的型態: {type(reg_dict)} , 內容: {reg_dict}")
        
        # 3. 取得 Name 參數 (作業要求)
        name = reg_dict.get('name', 'Unknown')
        
        # 回傳 Hello + 參數 (作業要求回傳 Hello John)
        return HttpResponse(f"Hello {name}")
    
    # 如果不是 POST，對照圖片回傳 JsonResponse
    method_name = request.method
    return JsonResponse({'status': 'Fail', 'method_used': method_name})
