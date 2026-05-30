from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import Group
from django.db.models import Count, F
from django.contrib.auth.views import LoginView
from .models import Requisition, Product, Profile
from .forms import RequisitionMainForm, ManagerRegistrationForm
from .forms import RequisitionMainForm, ManagerRegistrationForm, AssistantRegistrationForm
from .forms import RequisitionMainForm, ManagerRegistrationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.forms import inlineformset_factory
from .models import Requisition, RequisitionItem
from .forms import RequisitionMainForm
from .forms import RequisitionMainForm
from django.shortcuts import render, redirect
from .models import Requisition
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import RequisitionMainForm, ManagerRegistrationForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import RequisitionMainForm, ManagerRegistrationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render
from django.db.models import Count
from django.db.models.functions import TruncDay, TruncMonth
from .models import Requisition





class AssistantLoginView(LoginView):
    template_name = 'requisitions/assistant_login.html'


class ManagerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.groups.filter(name='Outlet Manager').exists()


def index(request):
    """
    The landing page for Talukder Foods.
    """
    return render(request, 'bakery/index.html')



# Owner Registration 
def register_owner(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            messages.error(request, "Passwords do not match!")
            return render(request, 'bakery/register_owner.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return render(request, 'bakery/register_owner.html')

        user = User.objects.create_user(
            username=username, 
            email=email, 
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        user.save()
        login(request, user)
        messages.success(request, "Registration successful!")
        return redirect('index')

    return render(request, 'bakery/register_owner.html')




# Owner Login
def login_owner(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if user.groups.filter(name='Owner').exists() or user.is_superuser:
                return redirect('owner_dashboard')
            else:
                return redirect('index')
        else:
            messages.error(request, "Invalid username or password")
            return render(request, 'bakery/login_owner.html') 

    return render(request, 'bakery/login_owner.html')



# Owner Monitoring, Role of Owner 

def is_owner(user):
    return user.groups.filter(name='Owner').exists() or user.is_superuser

@login_required
@user_passes_test(is_owner)
def owner_dashboard(request):
    """Global monitoring dashboard for Sadman (Owner) to view live, daily, and monthly updates."""
    
    # 1. Fetch live operational lists
    all_pending = Requisition.objects.filter(status='PENDING').select_related('manager', 'product').order_by('-created_at')
    
    # 2. Complete Global History: Shows everything (Approved/Accepted, Rejected, Delivered, etc.)
    global_history = Requisition.objects.all().select_related('manager', 'product').order_by('-created_at')
    
    # 3. Dynamic Status Breakdown Summary (Calculates counts for PENDING, APPROVED, REJECTED, DELIVERED)
    status_summary = Requisition.objects.values('status').annotate(total=Count('id'))
    
    # 4. Daily Requisition Analytics (Groups total orders by each day)
    daily_summary = (
        Requisition.objects
        .annotate(day=TruncDay('created_at'))
        .values('day')
        .annotate(total=Count('id'))
        .order_by('-day')[:7]  # Shows the last 7 days of activity
    )
    
    # 5. Monthly Requisition Analytics (Groups total orders by each month)
    monthly_summary = (
        Requisition.objects
        .annotate(month=TruncMonth('created_at'))
        .values('month')
        .annotate(total=Count('id'))
        .order_by('-month')[:12]  # Shows the last 12 months of activity
    )

    return render(request, 'bakery/assistant_panel.html', {
        'pending': all_pending,
        'global_history': global_history,
        'status_summary': status_summary,
        'daily_summary': daily_summary,
        'monthly_summary': monthly_summary,
        'is_owner': True,
    })



# Outlet Manager Registration 
def register_manager(request):
    """Public registration for Outlet Managers with 6-digit code verification."""
    if request.method == 'POST':
        form = ManagerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            
            Profile.objects.create(
                user=user, 
                outlet_location=form.cleaned_data['outlet_location']
            )
            
            group, _ = Group.objects.get_or_create(name='Outlet Manager')
            user.groups.add(group)
            
            return redirect('login')
    else:
        form = ManagerRegistrationForm()
    return render(request, 'bakery/register.html', {'form': form})




# Outlet Manager LogIN 
@login_required(login_url='login')
def login_success_redirect(request):
    """Checks the user group and sends them to the right dashboard."""
    # Matches "Bakery Assistant" group in Admin
    if request.user.groups.filter(name='Bakery Assistant').exists():
        return redirect('assistant_panel')
    
    elif request.user.groups.filter(name='Owner').exists() or request.user.is_superuser:
        return redirect('owner_dashboard')
    
    else:
        return redirect('submit_requisition')
    



# Submit Requisition By Outlet Manager 
@login_required(login_url='login')
def submit_requisition(request):
    if request.method == 'POST':
        main_form = RequisitionMainForm(request.POST)
        
        if main_form.is_valid():
            parent_req = main_form.save(commit=False)
            parent_req.manager = request.user
            parent_req.save()  # This saves product and quantity successfully
            return redirect('requisition_history')
    else:
        main_form = RequisitionMainForm()
    
    return render(request, 'bakery/requisition_form.html', {
        'main_form': main_form
    })



# Own Requisition History Seen By Outlet Manager 
@login_required(login_url='login_success_redirect')
def requisition_history(request):
    """
    Shows ONLY the requisitions created by the logged-in Outlet Manager.
    """

    my_requests = Requisition.objects.filter(
        manager=request.user
    ).select_related('product').order_by('-created_at')
    
    
    total_logs = my_requests.count()

    return render(request, 'bakery/requisition_history.html', {
        'history': my_requests, 
        'total_logs': total_logs
    })


# Bakery Assistant Registration 
def register_assistant(request):
    """Public registration for Bakery Assistants."""
    if request.method == 'POST':
        form = AssistantRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            
            group, _ = Group.objects.get_or_create(name='Bakery Assistant')
            user.groups.add(group)
            
            return redirect('assistant_login')
    else:
        form = AssistantRegistrationForm()
    return render(request, 'bakery/register_assistant.html', {'form': form})


# What is the role of Bakery Assistant ?

def is_bakery_assistant(user):
    return user.groups.filter(name='Bakery Assistant').exists()

@login_required(login_url='assistant_login')
@user_passes_test(is_bakery_assistant)
def assistant_dashboard(request):
    """Dashboard for Bakery Assistant to manage pending orders."""

    pending_requisitions = Requisition.objects.filter(status='PENDING')\
        .select_related('manager', 'product')\
        .order_by('delivery_date')
    
    active_requisitions = Requisition.objects.filter(status='APPROVED')\
        .select_related('manager', 'product')\
        .order_by('delivery_date')
    
    return render(request, 'bakery/assistant_panel.html', {
        'pending': pending_requisitions,
        'active': active_requisitions,
        'is_owner': False # Keeps the buttons functional for assistants!
    })


@login_required
def update_status(request, pk, new_status):
    """Action to change the status of a requisition."""
    requisition = get_object_or_404(Requisition, pk=pk)
    requisition.status = new_status
    requisition.save()
    
    # Check who modified it, then redirect to the corresponding URL name
    if is_bakery_assistant(request.user):
        return redirect('assistant_dashboard') 
    return redirect('bakery:owner_dashboard')
    


