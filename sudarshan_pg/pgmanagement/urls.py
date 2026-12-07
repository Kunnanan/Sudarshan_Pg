from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("contact/", views.contact, name="contact"),

    path("signup/", views.signup, name="signup"),
    path("user-login/", views.user_login, name="user_login"),
    path("user-logout/", views.user_logout, name="user_logout"),

    path("user-dashboard/", views.user_dashboard, name="user_dashboard"),

    path("pay-rent/", views.pay_rent, name="pay_rent"),
    path("initiate-payment/", views.initiate_payment, name="initiate_payment"),
    path("verify-otp/", views.verify_otp, name="verify_otp"),
    path("payment-receipt/", views.payment_receipt, name="payment_receipt"),

    path("complaints/", views.complaints, name="complaints"),
]
