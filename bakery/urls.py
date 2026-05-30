from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    # Redirection Logic
    path('redirect-after-login/', views.login_success_redirect, name='login_success_redirect'),
    path('go-to-dashboard/', views.login_success_redirect, name='login_success'),
    #path('redirect-after-login/', views.login_success_redirect, name='login_success'),
    path('submit/', views.submit_requisition, name='create_requisition'),
    path('update-status/<int:pk>/<str:new_status>/', views.update_status, name='update_status'),

    path('assistant/login/', auth_views.LoginView.as_view(template_name='bakery/assistant_login.html'), name='assistant_login'),    # ----> Bakery Assistant Login
    path('assistant/panel/', views.assistant_dashboard, name='assistant_dashboard'),                                                # ----> Role Of Bakery Assistant 
    path('login/', auth_views.LoginView.as_view(template_name='bakery/login.html'), name='login'),                                  # ----> Outlet Manager LogIN 
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),                                                                # ----> Each of the Person LogOUT
    path('register/', views.register_manager, name='register_manager'),                                                             # ----> Outlet Manager Registration 
    path('register/assistant/', views.register_assistant, name='register_assistant'),                                               # ----> Bakery Assistant Registration
    path('register/owner/', views.register_owner, name='register_owner'),                                                           # ----> Owner Registration 
    path('login/owner/', views.login_owner, name='login_owner'),                                                                    # ----> Owner Login 
    path('new-requisition/', views.submit_requisition, name='create_requisition'),                                                  # ----> New requisition submission by Outlet Manager 
    path('history/', views.requisition_history, name='requisition_history'),                                                        # ----> Requisition History Seen By Outlet Manager 
    path('owner/dashboard/', views.owner_dashboard, name='owner_dashboard'),                                                        # ----> Role Of Owner 
]































































































# from django.urls import path
# from . import views
# from django.contrib.auth import views as auth_views
# from django.contrib.auth import views as auth_views

# urlpatterns = [
#     path('', views.index, name='index'), # The landing page
#     #path('redirect-after-login/', views.login_success_redirect, name='login_success'),
#     #path('login-success/', views.login_success_redirect, name='login_success'), # Smart logic
#     path('owner/', views.owner_dashboard, name='owner_dashboard'),
#     path('submit/', views.submit_requisition, name='submit_requisition'),
#     path('history/', views.requisition_history, name='requisition_history'),
#     path('assistant/', views.assistant_dashboard, name='assistant_dashboard'),
#     path('update-status/<int:pk>/<str:new_status>/', views.update_status, name='update_status'),
#     #path('update-status/<int:pk>/<str:new_status>/', views.update_status, name='update_status'),
#     path('global-history/', views.global_history, name='global_history'),
#     #path('redirect-after-login/', views.login_success_redirect, name='login_success'),
#     path('login/', auth_views.LoginView.as_view(template_name='requisitions/login.html'), name='login'),
#     path('redirect-after-login/', views.login_success_redirect, name='login_success'),
#     #path('login-success/', views.login_success_redirect, name='login_success'),
#     path('register/', views.register_manager, name='register_manager'),
#     #path('register/', views.register_manager, name='register_manager'),
#     path('global-history/', views.global_history, name='global_history'),
#     path('logout/', auth_views.LogoutView.as_view(), name='logout'),
#     path('assistant/login/', auth_views.LoginView.as_view(template_name='requisitions/assistant_login.html'), name='assistant_login'),
#     path('assistant/panel/', views.assistant_panel, name='assistant_panel'),
#     path('assistant/dashboard/', views.assistant_panel, name='assistant_panel'),
#     path('requisition/new/', views.submit_requisition, name='submit_requisition'),
#     path('redirect-after-login/', views.login_success_redirect, name='login_success'),
#     path('assistant/login/', auth_views.LoginView.as_view(
#     template_name='requisitions/assistant_login.html',
#     extra_context={'next': '/assistant/dashboard/'} # Force the destination
# ), name='assistant_login'),

# ]









