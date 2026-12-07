from django.shortcuts import render,get_object_or_404, redirect
from .models import Employee
from .forms import EmployeeForm
from django.contrib.auth.decorators import login_required,permission_required
# Create your views here.
def employee_detail(request, id):
    employee = get_object_or_404(Employee, id=id)
    context ={
        'employee': employee
    }
    return render(request, 'employee_detail.html',context)

@login_required
@permission_required('employees.add_employee',raise_exception=True)
def add_employee(request):
    forms = EmployeeForm()
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')

        else:
            print(form.errors)
    context = {
        'forms':forms
    }
    return render(request, 'add_employee.html',context)


def update_employee(request, id):
    employee = get_object_or_404(Employee, id = id)
    forms = EmployeeForm(instance=employee)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('home')

       

    context = {
        'forms' : forms,
        'employee': employee
    }        
    return render(request, 'update_employee.html', context)

@permission_required('employees.delete_employee',raise_exception=True)
def delete_employee(request, id):
    employee = get_object_or_404(Employee, id = id)
    if request.method == 'POST':
        employee.delete()
        
 
    return redirect('home')