from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import ListView
from django.contrib.auth import authenticate, login, logout
from job.forms import SignForm, LoginForm,JobForm
from job.models import Job

class UserHome(View):
    def get(self, request):
        return render(request,'userhome.html')

class Home(View):
    def get(self, request):
        return render(request,'home.html')

class AdminHome(View):
    def get(self, request):
        return render(request,'adminhome.html')




class Register(View):
    def get(self, request):
        form_instance = SignForm()
        context = {'form': form_instance}
        return render(request, "register.html", context)

    def post(self, request):
        form_instance = SignForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('job:home')

class LoginView(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, "login.html", context)


    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            print(data)
            u = data['username']
            p = data['password']
            user = authenticate(username=u, password=p)
            if user:
                login(request, user)
            if user.is_superuser:
                return redirect('job:ahome')
            else:
                return redirect('job:uhome')
        else:
            return redirect('job:login')


class Addjob(View):
    def get(self, request):
        form = JobForm()
        context = {'form': form}
        return render(request, "addjob.html", context)
    def post(self, request):
        form = JobForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('job:viewjob')


class Updatejob(View):

    def get(self, request, id):
        job = Job.objects.get(id=id)
        form = JobForm(instance=job)
        return render(request, "updatejob.html", {'form': form})

    def post(self, request, id):   #
        job = Job.objects.get(id=id)
        form = JobForm(request.POST,request.FILSES, instance=job)

        if form.is_valid():
            form.save()
            return redirect('job:viewjob')

        return render(request, "updatejob.html", {'form': form})



class Deletejob(View):
    def get(self, request,id):
        job = Job.objects.get(id=id)
        job.delete()
        return redirect('job:viewjob')

class Viewjob(View):
    def get(self, request):
        job = Job.objects.all()
        context = {'job': job}
        return render(request, "viewjob.html", context)






class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('job:login')

