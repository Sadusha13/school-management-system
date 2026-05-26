import os, django, time, sys, pathlib
# Ensure project root is on sys.path so `Home.settings` can be imported
BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.append(str(BASE))
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Home.settings')
django.setup()
from django.contrib.auth import authenticate
from home_auth.models import CustomUser

email=f"testuser_{int(time.time())}@example.com"
password='TestPass123!'
user=CustomUser.objects.create_user(username=email,email=email,password=password,first_name='T',last_name='User')
print('CREATED', user.email)
auth=authenticate(username=email,password=password)
print('AUTH_OK', auth is not None)
print('IS_STUDENT', user.is_student, 'IS_TEACHER', user.is_teacher, 'IS_ADMIN', user.is_admin)
