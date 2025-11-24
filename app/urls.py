from django.urls import path
from . import views

urlpatterns=[
    path('',views.home,name='home'),
    path('jobs/',views.job,name='job'),
    path('post/',views.post,name='post'),
    path('course/',views.course,name='course'),
    path('login/',views.login,name='login'),
    path('recruit/',views.rec,name='recruit'),
    path('account/',views.job_acc,name='job_acc'),
    path('recruit_account/',views.rec_acc,name="rec_acc"),
    path('postjob/',views.job_post,name="job_post")
]