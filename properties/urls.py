# URL routing for this Django project or application.
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("properties/", views.property_list, name="property_list"),
    path("properties/<slug:slug>/", views.property_detail, name="property_detail"),
    path("agents/<int:pk>/", views.agent_profile, name="agent_profile"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("properties/<slug:slug>/inquiry/", views.submit_inquiry, name="submit_inquiry"),
    path("properties/<slug:slug>/tour/", views.schedule_tour, name="schedule_tour"),
    path("favorites/", views.favorites, name="favorites"),
    path("favorites/<int:pk>/toggle/", views.toggle_favorite, name="toggle_favorite"),
    path("profile/", views.profile, name="profile"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/properties/", views.manage_properties, name="manage_properties"),
    path("dashboard/properties/add/", views.property_create, name="property_create"),
    path("dashboard/properties/<int:pk>/edit/", views.property_update, name="property_update"),
    path("dashboard/properties/<int:pk>/delete/", views.property_delete, name="property_delete"),
    path("dashboard/inquiries/", views.inquiry_list, name="inquiry_list"),
    path("dashboard/tours/", views.tour_list, name="tour_list"),
    path("dashboard/tours/<int:pk>/status/", views.update_tour_status, name="update_tour_status"),
]
