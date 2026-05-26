from django.contrib import messages
from django.shortcuts import render,redirect
from datetime import datetime
from django.utils import timezone
from django.contrib.auth.models import User,Group
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate,login,logout
from django .http import HttpResponse
from django.contrib.auth.decorators import login_required

from myapp.models import Staf_table, assign_table, complaint_table, order_table, ordetails_table, product_table, review_table, user_table

# Create your views here.


def login_get(request):
    return render(request,'user/user_login.html')


def login_post(request):
    print(request.POST)
    username=request.POST['username']
    password=request.POST['password']

    lg=authenticate(request,username=username,password=password)
    print(lg)
    if lg is not None:

        if lg.groups.filter(name="Admin").exists():
            login(request,lg)
            request.session['uid'] = request.user.id
            print(request.user.id,"auth_user id")
            return redirect("/myapp/admin_home/")
        
        elif lg.groups.filter(name="User").exists():
            login(request,lg)
            request.session['uid'] = request.user.id
            print(request.user.id,"auth_user id")
            return redirect("/myapp/user_home/")
        
        elif lg.groups.filter(name="Staff").exists():
            login(request,lg)
            request.session['uid'] = request.user.id
            print(request.user.id,"auth_user id")
            return redirect("/myapp/staff_home/")
    else:
        return redirect("/myapp/login/")
    


def register_get(request):
    return render(request,'user/user_register.html')

def register_post(request):
    print(request.POST)
    name=request.POST['name']
    place=request.POST['place']
    post=request.POST['post']
    photo=request.FILES['photo']
    email=request.POST['email']
    phone=request.POST['phone']
    gender=request.POST['gender']
    username=request.POST['username']
    password=request.POST['password']
    print(name,place,post,email,gender,username,password)

    lg=User.objects.create(username=username,password=make_password(password))
    lg.groups.add(Group.objects.get(name="user"))
    lg.save()

    ob=user_table()
    ob.name=name
    ob.place=place
    ob.post=post
    ob.photo=photo
    ob.email=email
    ob.phone=phone
    ob.gender=gender
    ob.LOGIN=lg
    ob.save()
    messages.success(request,"Registered")
    return redirect('/myapp/login/') 

def userhome_get(request):
    lid=request.session['uid']
    user=user_table.objects.get(LOGIN_id=lid)
    return render(request,'user/user_home.html',{'username':user.name})


def userchangepassword_get(request):
    return render(request,'user/user_changepassword.html')


def userforgotpassword_get(request):
    return render(request,'user/user_forgotpassword.html')



def userviewproduct_get(request):
    pro=product_table.objects.all()
    return render(request,'user/user_viewproduct.html',{"pro":pro})


    


def ordertable_get(request,id):
    product=product_table.objects.get(id=id)
    return render(request,'User/ordertable.html',{'product':product})


def ordertable_post(request):
    print(request.POST)

        
    lid = request.session['uid']
    print(lid)

       
    uslo = user_table.objects.get(LOGIN_id=lid)

        
    product_id = request.POST['product_id']
    quantity = int(request.POST['order_qty'])

      
    product = product_table.objects.get(id=product_id)

       
    price = product.price.replace('/-', '').replace('₹', '').strip()
    total_amount = int(price) * quantity

        
    order_obj = order_table.objects.create(
            uid=uslo,
            date=timezone.now().date(),
            status="pending",
            amount=total_amount
            )

        
    ordetails_table.objects.create(
            order=order_obj,
            product=product,
            quantity=quantity
        )
    return redirect('/myapp/user_viewproduct/')


def vieworder_get(request):
    return render(request,'User/vieworder.html')

def uservieworder_get(request):
    lid=request.session['uid']
    user=user_table.objects.get(LOGIN_id=lid)
    ord=ordetails_table.objects.filter(order__uid=user).select_related('order','product')
    return render(request,'User/user_vieworder.html',{"ord":ord})

def delete_ord(request,id):
    pr=ordetails_table.objects.get(id=id)
    pr.delete()
    messages.success(request,"Deleted")
    return redirect('/myapp/user_vieworder/')

def sendcomplaint_get(request):
    return render(request,'User/send_complaint.html')

def sendcomplaint_post(request):
    lid=request.session['uid']
    user=user_table.objects.get(LOGIN_id=lid)

    product_id=request.POST['product_id']
    complaint=request.POST['complaint']

    try:
        product=product_table.objects.get(product_id=product_id)

        complaint_table.objects.create(complaint=complaint,uid=user,product=product)

        messages.success(request,'Complaint submitted successfully')
        return redirect('/myapp/user_sendcomplaint')
    except product_table.DoesNotExist:
        messages.error(request,'Invalid Product ID')
        return redirect('/myapp/user_sendcomplaint')
    
def userreply_get(request):
    lid=request.session['uid']
    user=user_table.objects.get(LOGIN_id=lid)
    vi=complaint_table.objects.filter(uid=user)
    return render(request,'User/user_replay.html',{'vi':vi})


def userreview_get(request,id):
    lid=request.session['uid']
    user=user_table.objects.get(LOGIN_id=lid)
    p=product_table.objects.get(id=id)
    return render(request,'User/user_review.html',{'product':p,})

def userreview_post(request):
    pid = request.POST['product_id']
    review = request.POST['review']
    rating = int(request.POST['rating'])

    if rating < 1 or rating > 5:
        return HttpResponse("Invalid rating")

    lid = request.session['uid']
    user = user_table.objects.get(LOGIN_id=lid)

    ob, created = review_table.objects.update_or_create(
        uid=user,
        Product_id_id=pid,
        defaults={
            'review': review,
            'rating': rating
        }
    )

    messages.success(request, "Review submitted successfully")
    return redirect('/myapp/user_review_view/')

def usreviewview_get(request):
    lid=request.session['uid']
    user=user_table.objects.get(LOGIN_id=lid)
    re=review_table.objects.filter(uid=user).select_related('Product_id')
    return render(request,'User/usreviewview.html',{'re':re})
    
def logout(request):
    request.session.flush()
    return redirect('/myapp/login/')
    


# Admin

def adminhome_get(request):
    return render(request,'Admin/admin_home.html')

def managestaff_get(request):
    s=Staf_table.objects.all()
    return render(request,'Admin/managestaff.html',{"stu":s})

def addstaff_get(request):
    return render(request,'Admin/addstaff.html')


def addstaff_post(request):
    print (request.POST)
    name=request.POST['name']
    place=request.POST['place']
    post=request.POST['post']
    photo=request.FILES['photo']
    email=request.POST['email']
    phone=request.POST['phone']
    gender=request.POST['gender']
    username=request.POST['username']
    password=request.POST['password']
    print(name,place)

    if User.objects.filter(username=username).exists():
        messages.error(request,'Username already exists! Try another 😅')
        return redirect('/myapp/addstaff/')

    lg=User.objects.create_user(username=username,password=password)
    lg.groups.add(Group.objects.get(name="Staff"))
    lg.save()

    ob=Staf_table()
    ob.name=name
    ob.place=place
    ob.post=post
    ob.photo=photo
    ob.email=email
    ob.phone=phone
    ob.gender=gender
    ob.LOGIN=lg
    ob.save()
    messages.success(request,"Added")
    return redirect('/myapp/manage_staff/')


def delete(request,id):
    st=Staf_table.objects.get(id=id)
    st.delete()
    messages.success(request,"Deleted")
    return redirect('/myapp/manage_staff/')

def editsatff_get(request,id):
    s=Staf_table.objects.get(id=id)
    request.session['stafid']=id
    return render(request,'Admin/editstaff.html',{"staff":s})

def editstaff_post(request):
    print(request.POST)
    name=request.POST['name']
    place=request.POST['place']
    post=request.POST['post']
    email=request.POST['email']
    phone=request.POST['phone']
    gender=request.POST['gender']
    ob=Staf_table.objects.get(id=request.session['stafid'])
    ob.name=name
    ob.place=place
    ob.post=post
    ob.email=email
    ob.phone=phone
    ob.gender=gender

    if 'photo'in request.FILES:
        ob.photo=request.FILES['photo']

    ob.save()
    
    messages.success(request,"updated")
    return redirect('/myapp/manage_staff/')


def viewstaff_get(request):
    s=Staf_table.objects.all()
    return render(request,'Admin/viewstaff.html',{"staff":s})

def manageproduct_get(request):
    s=product_table.objects.all()
    return render(request,'Admin/manageproduct.html',{"product":s})

def manageproduct_post(request):
    print(request.POST)

    image = request.FILES['photo']
    p_name = request.POST['p_name']
    price = request.POST['price']
    quantity =request.POST['quantity']
    p_details = request.POST['p_details']
    product_id = request.POST['product_id']

      
    ob = product_table()
    ob.image = image
    ob.p_name = p_name
    ob.price = price
    ob.quantity = quantity
    ob.p_details = p_details
    ob.product_id = product_id
    ob.save()

    messages.success(request, "Product added successfully")
    return redirect('/myapp/manageproduct/')


def addproduct_get(request):
    return render(request,'Admin/addproduct.html')

def maproedit_get(request,id):
    s=product_table.objects.get(id=id)
    request.session['proid']=id
    return render(request,'Admin/maproedit.html',{"pro":s})

def maproedit_post(request):
    print(request.POST)
    p_name = request.POST['p_name']
    price = request.POST['price']
    quantity =request.POST['quantity']
    p_details = request.POST['p_details']
    product_id = request.POST['product_id']
    ob=product_table.objects.get(id=request.session["proid"])
    ob.p_name = p_name
    ob.price = price
    ob.quantity = quantity
    ob.p_details = p_details
    ob.product_id = product_id
    if 'photo' in request.FILES:
        ob.image=request.FILES['image']
    ob.save()
    messages.success(request,"Updated")
    return redirect('/myapp/manageproduct/')

def delete_pro(request,id):
    pr=product_table.objects.get(id=id)
    pr.delete()
    messages.success(request,"Deleted")
    return redirect('/myapp/manageproduct/')


def adminorder_get(request):
    orders = ordetails_table.objects.select_related('order', 'product').all()

    for o in orders:
        assign = assign_table.objects.filter(order_detail=o).select_related('sid').first()
        o.assigned_staff = assign.sid.name if assign else None

    return render(request, 'Admin/admin_order.html', {'order': orders})

def accept_order(request,id):
    acc=ordetails_table.objects.get(id=id)
    acc.order.status="accepted"
    acc.order.save()
    messages.success(request,"Order Accepted")
    return redirect('/myapp/admin_order/')

def reject_order(request,id):
    acc=ordetails_table.objects.get(id=id)
    acc.order.status="rejected"
    acc.order.save()
    messages.success(request,'Order Rejected')
    return redirect('/myapp/admin_order/')

def viewcomplaint_get(request):
    v=complaint_table.objects.select_related('uid','product').all()
    return render(request,'Admin/viewcomplaint.html',{'v':v})

def adminreply_get(request,id):
    c=complaint_table.objects.get(id=id)
    return render(request,'Admin/admin_replay.html',{'c':c})

def adminreply_post(request):
    cid=request.POST['cid']
    reply=request.POST['reply']

    c=complaint_table.objects.get(id=cid)
    c.reply=reply
    c.save()

    messages.success(request,'Reply sent successfully')
    return redirect('/myapp/admin_viewcomplaint')


def viewreview_get(request):
    r=review_table.objects.select_related('Product_id','uid').all()
    return render(request,'Admin/viewreview.html',{'r':r})


def adminassign_get(request, id):
    order = ordetails_table.objects.select_related('order', 'product').get(id=id)
    staff = Staf_table.objects.all()

    assign = assign_table.objects.select_related('sid').filter(order_detail=order).first()

    return render(request, 'Admin/assign.html', {
        'order': order,
        'staff': staff,
        'assigned_staff': assign.sid.name if assign else None
    })

def adminassign_post(request):
    print (request.POST)
    order_id=request.POST['order_id']
    staff_id=request.POST['staff']

    order_detail=ordetails_table.objects.get(id=order_id)
    staff=Staf_table.objects.get(id=staff_id)

    assign_table.objects.create(sid=staff,order_detail=order_detail,status="assigned")

    messages.success(request,"Order assigned successfully")
    return redirect('/myapp/admin_order')





# Staff

def staffhome_get(request):
    s=Staf_table.objects.get(LOGIN=request.user)
    return render(request,'Staff/staff_home.html',{'username':s.name})


def profileupdate_get(request):
    s=Staf_table.objects.get(LOGIN=request.user)
    return render(request,'Staff/profileupdate.html',{"upstaff":s})

def profileupdate_post(request):
    print(request.POST)
    name=request.POST['name']
    place=request.POST['place']
    post=request.POST['post']
    email=request.POST['email']
    gender=request.POST['gender']

    ob=Staf_table.objects.get(LOGIN=request.user)
    ob.name=name
    ob.place=place
    ob.post=post
    ob.email=email
    ob.gender=gender

    if 'photo'in request.FILES:
        ob.photo=request.FILES['photo']

    ob.save()
    messages.success(request,"updated")
    return redirect('/myapp/profileupdate/')


def staffassign_get(request,):
    s=Staf_table.objects.get(LOGIN=request.user)
    assign=assign_table.objects.select_related( 'sid',
        'order_detail',
        'order_detail__product',
        'order_detail__order',
        'order_detail__order__uid'
    ).filter(sid=s)
    return render(request,'Staff/assigned.html',{"staff":s,"assign":assign})

