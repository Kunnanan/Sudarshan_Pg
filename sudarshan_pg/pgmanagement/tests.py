import os
import django

# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sudarshan_pg.settings")
django.setup()

from django.conf import settings
from django.core.mail import EmailMessage


print("Testing Sudarshan PG email...")


email = EmailMessage(
    subject="Sudarshan PG - Test Receipt Email",

    body="""Hello,

This is a test email from Sudarshan PG.

If you received this email, your Django email configuration is working correctly.

Regards,
Sudarshan PG Management
""",

    from_email=settings.DEFAULT_FROM_EMAIL,

    to=[
        "padmakarp507@gmail.com",
    ],
)


try:

    result = email.send(
        fail_silently=False
    )

    if result == 1:
        print("SUCCESS: Test email sent successfully!")
    else:
        print("WARNING: Email was not sent.")

except Exception as e:

    print("ERROR: Email could not be sent.")
    print(f"Reason: {e}")