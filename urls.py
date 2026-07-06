from django.contrib import admin
from django.urls import path, include
from home import views 

urlpatterns = [
    # 1. The Admin Portal
    path('admin/', admin.site.urls),

    # 2. The Main Home Page
    path('', views.homepage, name='home'),

    # 3. Step 1: Create Account
    path('signup/', views.signup_view, name='signup'),

    # 4. Step 2: Personal Details (The Form)
    path('complete-profile/', views.complete_profile, name='complete_profile'),

    # 5. The Blood Request Page
    path('request-blood/', views.request_blood, name='request_blood'),

    # 6. The Notifications List Page
    path('notifications/', views.notifications_view, name='notifications'),

    # 7. Individual Blood Request Detail Page
    path('request-detail/<int:request_id>/', views.request_detail_view, name='request_detail'),

    # 8. The Action to Accept a Request
    path('accept-request/<int:request_id>/', views.accept_request, name='accept_request'),

    # 9. Medical Toolkit paths
    path('inventory/', views.inventory_view, name='inventory'),
    path('compatibility/', views.compatibility_view, name='compatibility'),
    path('camps/', views.camps_view, name='camps'),

    # 10. Built-in Login/Logout logic
    path('accounts/', include('django.contrib.auth.urls')),

    # 11. NEW: The Actual Donor Hub Dashboard (The Fix)
    path('donor-hub/', views.donor_hub_view, name='donor_hub'),
]