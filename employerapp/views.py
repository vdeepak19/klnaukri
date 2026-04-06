from django.shortcuts import render, redirect
from .models import *

# Create your views here.
def employerapphomepage(request):
    return render(request,'employerapp/employerhomepage.html')
def crudfunction(request):
    employees = Employerdeatils.objects.all()
    return render(request, 'employerapp/crud.html', {'employees': employees})


def crud_insert(request):
    if request.method == "POST":
        empid = request.POST['empid']
        empname = request.POST['empname']
        emploc = request.POST['emploc']
        empphone = request.POST['empphone']
        empemail = request.POST['empemail']
        print(empid)
        print(empname)
        print(emploc)
        print(empphone)
        print(empemail)
        redirect(crudfunction)

        add = Employerdeatils(
            empid=empid,
            empname=empname,
            emploc=emploc,
            empphone=empphone,
            empemail=empemail
        )
        add.save()
    return render(request,'employerapp/crud.html')

def read_employee(request):
    employees = Employerdeatils.objects.all()   # for dropdown
    selected_emp = None
    if request.method == "POST":
        read_empid = request.POST.get('read_empid')
        selected_emp = Employerdeatils.objects.filter(empid=read_empid).first()
    context = {
        'employees': employees,
        'selected_emp': selected_emp
    }
    return render(request,'employerapp/crud.html', context)

def update_employee(request):
    employees = Employerdeatils.objects.all()
    selected_emp = None
    message = None
    if request.method == "POST":
        empid = request.POST.get("empid")
        selected_emp = Employerdeatils.objects.filter(empid=empid).first()
        if "fetch" in request.POST:
            pass
        elif "update" in request.POST and selected_emp:
            selected_emp.empname = request.POST.get("empname")
            selected_emp.emploc = request.POST.get("emploc")
            selected_emp.empphone = request.POST.get("empphone")
            selected_emp.empemail = request.POST.get("empemail")
            selected_emp.save()
            message = "Employee updated successfully"
    return render(request, "employerapp/crud.html", {
        "employees": employees,
        "update_emp": selected_emp,
        "update_msg": message
    })

def delete_employee(request):
    employees = Employerdeatils.objects.all()
    message = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        emp = Employerdeatils.objects.filter(empid=empid).first()

        if emp:
            emp.delete()
            message = f"Employee {empid} deleted successfully"
        else:
            message = "Employee not found"

    return render(request, "employerapp/crud.html", {
        "employees": employees,
        "delete_msg": message
    })