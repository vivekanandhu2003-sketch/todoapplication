from django.urls import path
from.views import tasklistview,Homeview,Aboutview,contactview,TaskCreateView,TaskUpdateView,TaskDeleteView,UserLoginView,UserLogoutView,SignUpView
urlpatterns=[
    path('task/',tasklistview.as_view(),name='task_list'),
    path('',Homeview.as_view(),name='home'),
    path('about/',Aboutview.as_view(),name='about'),
    path('contact/',contactview.as_view(),name='contact'),
    path('create/',TaskCreateView.as_view(),name='task-create'),
    path("tasks/<int:pk>/update/", TaskUpdateView.as_view(), name="task-update"),
    path("tasks/<int:pk>/delete/", TaskDeleteView.as_view(), name="task-delete"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("signup/", SignUpView.as_view(), name="signup"),

    

    ]
