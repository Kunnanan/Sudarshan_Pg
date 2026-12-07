
import io
import random
from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.core.mail import EmailMessage
from django.conf import settings
from django.utils import timezone

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from .models import Tenant, Payment, Facility, RoomPlan


# ============================================================
# PAYMENT NOTIFICATION DETAILS
# ============================================================

PAYMENT_NAME = "P.Padmakar"
PAYMENT_EMAIL = "padmakarp507@gmail.com"
PAYMENT_PHONE = "9390405905"


# ============================================================
# PDF RECEIPT
# ============================================================

def generate_pdf_receipt(payment):

    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)

    tenant = payment.tenant

    tenant_name = tenant.name if tenant else PAYMENT_NAME
    tenant_email = tenant.email if tenant and tenant.email else "Not provided"
    tenant_phone = tenant.phone if tenant and tenant.phone else "Not provided"

    room_number = (
        tenant.room_number
        if tenant and tenant.room_number
        else "Not Assigned"
    )

    transaction_id = payment.transaction_id or "Not provided"

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawCentredString(306, 750, "SUDARSHAN PG")

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(306, 720, "PAYMENT RECEIPT")

    pdf.line(80, 700, 530, 700)

    details = [
        f"Receipt Number : {payment.receipt_number}",
        f"Tenant Name    : {tenant_name}",
        f"Email          : {tenant_email}",
        f"Phone          : {tenant_phone}",
        f"Room Number    : {room_number}",
        f"Amount Paid    : Rs. {payment.amount}",
        f"Payment Method : {payment.payment_method}",
        f"Transaction ID : {transaction_id}",
        f"Payment Date   : {payment.payment_date.strftime('%d %B %Y, %I:%M %p')}",
        f"Status         : {payment.status}",
    ]

    pdf.setFont("Helvetica", 11)

    y = 660

    for line in details:
        pdf.drawString(90, y, line)
        y -= 30

    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(100, y - 20, "Payment Successfully Confirmed")

    pdf.setFont("Helvetica", 11)
    pdf.drawString(
        100,
        y - 50,
        "Thank you for staying with Sudarshan PG."
    )

    pdf.drawString(
        100,
        y - 70,
        "This is an automatically generated receipt."
    )

    pdf.showPage()
    pdf.save()

    buffer.seek(0)
    return buffer.getvalue()


# ============================================================
# HOME
# ============================================================

def home(request):

    facilities = Facility.objects.filter(
        is_active=True
    ).order_by("display_order", "name")

    room_plans = RoomPlan.objects.filter(
        is_active=True
    ).order_by("display_order", "rent")

    return render(
        request,
        "pgmanagement/home.html",
        {
            "facilities": facilities,
            "room_plans": room_plans,
        }
    )


# ============================================================
# CONTACT
# ============================================================

def contact(request):

    if request.method == "POST":

        messages.success(
            request,
            "Your message has been sent successfully!"
        )

        return redirect("contact")

    return render(
        request,
        "pgmanagement/contact.html"
    )


# ============================================================
# SIGNUP
# ============================================================

def signup(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not all([name, email, phone, username, password]):
            messages.error(request, "Please fill in all required fields.")
            return redirect("signup")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("signup")

        if User.objects.filter(username__iexact=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("signup")

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, "An account with this email already exists.")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Tenant.objects.create(
            user=user,
            name=name,
            email=email,
            phone=phone,
            room_number="Not Assigned",
            rent_amount=Decimal("0.00")
        )

        login(request, user)

        messages.success(
            request,
            "Your account has been created successfully!"
        )

        return redirect("user_dashboard")

    return render(
        request,
        "pgmanagement/signup.html"
    )


# ============================================================
# USER LOGIN
# IMPORTANT: TEMPLATE NAME MATCHES YOUR FILE user_login.html
# ============================================================

def user_login(request):

    if request.user.is_authenticated:
        return redirect("user_dashboard")

    if request.method == "POST":

        username_or_email = request.POST.get(
            "username", ""
        ).strip()

        password = request.POST.get("password", "")

        authenticated_user = authenticate(
            request,
            username=username_or_email,
            password=password
        )

        # Allow login using email address too.
        if authenticated_user is None:

            try:
                user = User.objects.get(
                    email__iexact=username_or_email
                )

                authenticated_user = authenticate(
                    request,
                    username=user.username,
                    password=password
                )

            except User.DoesNotExist:
                authenticated_user = None

        if authenticated_user is not None:

            login(request, authenticated_user)

            messages.success(
                request,
                "Login successful. Welcome!"
            )

            return redirect("user_dashboard")

        messages.error(
            request,
            "Invalid username/email or password."
        )

    # Your actual filename is user_login.html
    return render(
        request,
        "pgmanagement/user_login.html"
    )


# ============================================================
# LOGOUT
# ============================================================

@login_required
def user_logout(request):

    logout(request)

    messages.info(
        request,
        "You have been logged out successfully."
    )

    return redirect("home")


# ============================================================
# USER DASHBOARD
# ============================================================

@login_required
def user_dashboard(request):

    tenant = Tenant.objects.filter(
        user=request.user
    ).first()

    if tenant:
        payments = Payment.objects.filter(
            tenant=tenant
        ).order_by("-payment_date")
    else:
        payments = Payment.objects.none()

    return render(
        request,
        "pgmanagement/user_dashboard.html",
        {
            "tenant": tenant,
            "payments": payments,
        }
    )


# ============================================================
# PAY RENT
# ============================================================

@login_required
def pay_rent(request):

    tenant = Tenant.objects.filter(
        user=request.user
    ).first()

    if not tenant:
        messages.error(
            request,
            "Your tenant profile was not found."
        )
        return redirect("user_dashboard")

    return render(
        request,
        "pgmanagement/pay_rent.html",
        {
            "tenant": tenant
        }
    )


# ============================================================
# INITIATE PAYMENT
# ============================================================

@login_required
def initiate_payment(request):

    if request.method != "POST":
        return redirect("pay_rent")

    tenant = Tenant.objects.filter(
        user=request.user
    ).first()

    if not tenant:
        messages.error(
            request,
            "Your tenant profile was not found."
        )
        return redirect("user_dashboard")

    amount_text = request.POST.get("amount", "").strip()
    payment_method = request.POST.get("payment_method", "").strip()

    if not amount_text or not payment_method:
        messages.error(
            request,
            "Please enter the amount and select a payment method."
        )
        return redirect("pay_rent")

    try:
        amount = Decimal(amount_text)

        if not amount.is_finite() or amount <= 0:
            raise InvalidOperation

    except (InvalidOperation, ValueError):
        messages.error(
            request,
            "Please enter a valid payment amount."
        )
        return redirect("pay_rent")

    request.session["pending_payment"] = {
        "amount": str(amount),
        "payment_method": payment_method,
    }

    otp = str(random.randint(100000, 999999))

    request.session["payment_otp"] = otp

    # Demo OTP: printed in the terminal.
    print("\n================================")
    print("SUDARSHAN PG PAYMENT OTP:", otp)
    print("================================\n")

    messages.info(
        request,
        "OTP generated. Check your server terminal."
    )

    return redirect("verify_otp")


# ============================================================
# VERIFY OTP
# CREATE PAYMENT AND SEND RECEIPT EMAIL
# ============================================================

@login_required
def verify_otp(request):

    if not request.session.get("pending_payment"):
        messages.error(
            request,
            "No pending payment found. Please start again."
        )
        return redirect("pay_rent")

    if request.method != "POST":
        return render(
            request,
            "pgmanagement/verify_otp.html"
        )

    entered_otp = request.POST.get("otp", "").strip()

    session_otp = request.session.get("payment_otp")
    payment_data = request.session.get("pending_payment")

    if not session_otp or entered_otp != session_otp or not payment_data:
        messages.error(
            request,
            "Invalid OTP. Please try again."
        )
        return render(
            request,
            "pgmanagement/verify_otp.html"
        )

    tenant = Tenant.objects.filter(
        user=request.user
    ).first()

    if not tenant:
        messages.error(
            request,
            "Your tenant profile was not found."
        )
        return redirect("user_dashboard")

    try:
        amount = Decimal(payment_data["amount"])

        payment = Payment.objects.create(
            tenant=tenant,
            amount=amount,
            payment_method=payment_data["payment_method"],
            status="Paid",
            paid_at=timezone.now()
        )

    except (InvalidOperation, ValueError, KeyError):
        messages.error(
            request,
            "Payment details are invalid. Please try again."
        )
        return redirect("pay_rent")

    email_sent = False

    try:
        pdf_data = generate_pdf_receipt(payment)

        tenant_name = tenant.name
        tenant_email = tenant.email or "Not provided"
        tenant_phone = tenant.phone or "Not provided"

        subject = (
            f"Sudarshan PG - Payment Receipt "
            f"{payment.receipt_number}"
        )

        body = f"""
Dear {tenant_name},

Your payment has been recorded by Sudarshan PG.

PAYMENT DETAILS
========================================

Receipt Number : {payment.receipt_number}
Tenant Name    : {tenant_name}
Email          : {tenant_email}
Phone          : {tenant_phone}
Room Number    : {tenant.room_number or "Not Assigned"}
Amount Paid    : Rs. {payment.amount}
Payment Method : {payment.payment_method}
Transaction ID : {payment.transaction_id or "Not provided"}
Payment Date   : {payment.payment_date.strftime("%d %B %Y, %I:%M %p")}
Status         : {payment.status}

========================================

Your receipt is attached to this email.

Thank you for staying with Sudarshan PG.

Regards,
Sudarshan PG Management
"""

        email = EmailMessage(
            subject=subject,
            body=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[PAYMENT_EMAIL],
        )

        email.attach(
            f"Receipt_{payment.receipt_number}.pdf",
            pdf_data,
            "application/pdf"
        )

        email.send(fail_silently=False)

        email_sent = True

        payment.confirmation_email_sent = True
        payment.save(
            update_fields=[
                "confirmation_email_sent",
                "updated_at"
            ]
        )

    except Exception as error:
        print("PAYMENT EMAIL ERROR:", repr(error))

    print("Payment notification contact:", PAYMENT_PHONE)

    # Clear OTP and pending payment information.
    request.session.pop("payment_otp", None)
    request.session.pop("pending_payment", None)

    if email_sent:
        messages.success(
            request,
            "Payment recorded successfully. Receipt email sent."
        )
    else:
        messages.success(
            request,
            "Payment recorded successfully. Email could not be sent."
        )

    return redirect("payment_receipt")


# ============================================================
# PAYMENT RECEIPT
# ============================================================

@login_required
def payment_receipt(request):

    tenant = Tenant.objects.filter(
        user=request.user
    ).first()

    if not tenant:
        messages.error(
            request,
            "Tenant profile not found."
        )
        return redirect("user_dashboard")

    latest_payment = Payment.objects.filter(
        tenant=tenant
    ).order_by("-payment_date").first()

    if not latest_payment:
        messages.error(
            request,
            "No payment receipt found."
        )
        return redirect("user_dashboard")

    return render(
        request,
        "pgmanagement/payment_receipt.html",
        {
            "payment": latest_payment
        }
    )


# ============================================================
# COMPLAINTS
# ============================================================

@login_required
def complaints(request):

    if request.method == "POST":

        messages.success(
            request,
            "Complaint submitted successfully!"
        )

        return redirect("complaints")

    return render(
        request,
        "pgmanagement/complaints.html"
    )