from django.shortcuts import render,HttpResponse
from django.contrib import messages
from users.models import UserRegistrationModel,EmployeeEmotionsModel

# Create your views here.

def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        print("User ID is = ", usrid)
        if usrid == 'admin' and pswd == 'admin':
            return render(request, 'admins/AdminHome.html')
        elif usrid == 'Admin' and pswd == 'Admin':
            return render(request, 'admins/AdminHome.html')
        else:
            messages.success(request, 'Please Check Your Login Details')
    return render(request, 'AdminLogin.html', {})


def AdminHome(request):
    return render(request, 'admins/AdminHome.html')


def ViewRegisteredUsers(request):
    data = UserRegistrationModel.objects.all()
    return render(request, 'admins/RegisteredUsers.html', {'data': data})


def AdminActivaUsers(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        status = 'activated'
        print("PID = ", id, status)
        UserRegistrationModel.objects.filter(id=id).update(status=status)
        data = UserRegistrationModel.objects.all()
        return render(request, 'admins/RegisteredUsers.html', {'data': data})


def AdminDeleteUsers(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        UserRegistrationModel.objects.filter(id=id).delete()
        data = UserRegistrationModel.objects.all()
        return render(request, 'admins/RegisteredUsers.html', {'data': data})

def AdminViews(request):
    data = EmployeeEmotionsModel.objects.all()
    return render(request, 'admins/ViewEmployeeEmotions.html', {'data': data})

def sendmail(request):
    id = request.GET.get('uid')
    data = EmployeeEmotionsModel.objects.get(id=id)
    return render(request, 'admins/sendmailform.html',{'data':data})

def AdminSendEmailtoEmployee(request):
    name = request.POST.get('name')
    email = request.POST.get('email')
    emotions = request.POST.get('emotions')
    count = request.POST.get('count')
    subject = request.POST.get('subject')
    message = request.POST.get('message')
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    mail_content = message
    # The mail addresses and password
    sender_address = 'datapointprojects13@gmail.com'
    sender_pass = 'lx160cm@143'
    receiver_address = email
    # Setup the MIME
    message = MIMEMultipart()
    message['From'] = sender_address
    message['To'] = receiver_address
    message['Subject'] = subject
    # The body and the attachments for the mail
    message.attach(MIMEText(mail_content, 'plain'))
    # Create SMTP session for sending the mail
    session = smtplib.SMTP('smtp.gmail.com', 587)  # use gmail with port
    session.starttls()  # enable security
    session.login(sender_address, sender_pass)  # login with mail_id and password
    text = message.as_string()
    session.sendmail(sender_address, receiver_address, text)
    session.quit()
    print('Mail Sent')

    data = EmployeeEmotionsModel.objects.all()
    return render(request, 'admins/ViewEmployeeEmotions.html', {'data': data})
