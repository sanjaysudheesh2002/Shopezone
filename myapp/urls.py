"""
URL configuration for shopezone project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('login/',views.login_get),
    path('login_post/',views.login_post),
    path('register/',views.register_get),
    path('register_post/',views.register_post),
    path('user_home/',views.userhome_get),
    path('user_changepassword/',views.userchangepassword_get),
    path('user_forgotpassword/',views.userforgotpassword_get),
    path('user_viewproduct/',views.userviewproduct_get),
    path('ordertable/<id>/', views.ordertable_get),
    path('ordertable_post/', views.ordertable_post),
    path('user_vieworder/', views.uservieworder_get),
    path('delete_ord/<id>/', views.delete_ord),
    path('admin_home/',views.adminhome_get),
    path('manage_staff/',views.managestaff_get),
    path('addstaff/',views.addstaff_get),
    path('addstaff_post/',views.addstaff_post),
    path('staff_home/',views.staffhome_get),
    path('editstaff/<id>/',views.editsatff_get),
    path('editstaff_post/',views.editstaff_post),
    path('viewstaff/',views.viewstaff_get),
    path('manageproduct/',views.manageproduct_get), 
    path('manageproduct_post/',views.manageproduct_post),
    path('addproduct/',views.addproduct_get),
    path('maproedit/<id>/',views.maproedit_get),
    path('maproedit_post/',views.maproedit_post),
    path('delete_pro/<id>/',views.delete_pro),
    path('logout/', views.logout),
    path('delete/<id>/', views.delete),
    path('profileupdate/', views.profileupdate_get),
    path('profileupdate_post/', views.profileupdate_post),
    path('admin_order/', views.adminorder_get),
    path('accept_order/<id>/', views.accept_order),
    path('reject_order/<id>/', views.reject_order),
    path('user_sendcomplaint/', views.sendcomplaint_get),
    path('user_sendcomplaint_post/', views.sendcomplaint_post),
    path('admin_viewcomplaint/', views.viewcomplaint_get),
    path('admin_reply/<id>/', views.adminreply_get),
    path('admin_reply_post/', views.adminreply_post),
    path('user_replay/', views.userreply_get),
    path('user_review/<id>/', views.userreview_get),
    path('user_review_post/', views.userreview_post),
    path('user_review_view/', views.usreviewview_get),
    path('admin_review_view/', views.viewreview_get),
    path('admin_assign/<id>/', views.adminassign_get),
    path('admin_assign_post/', views.adminassign_post),
    path('staff_assign/', views.staffassign_get),
    
]
