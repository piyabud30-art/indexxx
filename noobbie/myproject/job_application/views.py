from django.shortcuts import render, redirect
from .forms import ApplicationForm

def home(request):
    # หน้าแรก แสดงข้อความต้อนรับ หรือรายการข้อมูล
    return render(request, 'job_application/home.html')

def add_application(request):
    # ถ้ามีการกดส่งฟอร์ม (POST)
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home') # เซฟเสร็จกลับหน้าแรก
    else:
        # ถ้าเปิดหน้าเว็บปกติ (GET) ให้สร้างฟอร์มเปล่า
        form = ApplicationForm()
    
    return render(request, 'job_application/add_application.html', {'form': form})