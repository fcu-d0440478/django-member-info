from django.http import HttpResponse

def member_info(request):
    name = "Eric"  # 改成你的英文名
    age = 25                  # 改成你的年紀（數字）
    return HttpResponse(f"Name: {name}, Age: {age}")
