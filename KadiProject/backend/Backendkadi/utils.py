from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.conf import settings
from django.core import signing
import random
from django.core.mail import EmailMultiAlternatives
from rest_framework import serializers

def send_verification_email(user_or_couturiere):
    user = getattr(user_or_couturiere, 'user', user_or_couturiere)
    if not hasattr(user, 'email_verification_token'):
        raise AttributeError("L'utilisateur n'a pas de champ 'email_verification_token'")

    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = user.email_verification_token
    verification_link = f"https://api.kadi-inv.store/api/verify-email/{uid}/{token}"
    login_link = "https://www.kadi-inv.store/login"

    subject = 'تأكيد بريدك الإلكتروني - Kadi'
    from_email = settings.DEFAULT_FROM_EMAIL
    to_email = [user.email]

    # Texte brut (fallback)
    text_content = f"""مرحباً {user.full_name},
يرجى تأكيد بريدك الإلكتروني بالنقر على الرابط التالي:
{verification_link}
شكراً لك!
"""

    # HTML content - Même design exact, juste corrigé le formatage
    html_content = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>تأكيد بريدك الإلكتروني</title>
    <style>
        @media (max-width: 768px) {{
            .logo {{ width: 100px; }}
        }}
        @media (min-width: 769px) {{
            .logo {{ width: 150px; }}
        }}
    </style>
</head>
<body style="font-family: 'Arial', sans-serif; background-color: #f9f9f9; padding: 20px;">
    <div style="max-width: 600px; margin: auto; background-color: #ffffff; padding: 20px; border-radius: 10px; text-align: center;">
        <img src="https://api.kadi-inv.store/static/logo.png" alt="Kadi Logo"
             class="logo" style="margin-bottom: 20px; max-width: 100%; height: auto;" />
        <h1 style="color: #333;">مرحباً {user.full_name}</h1>
        <p style="color: #666; font-size: 16px; line-height: 1.6;">
            شكراً لتسجيلك في منصة كادي. يرجى تأكيد بريدك الإلكتروني بالنقر على الزر أدناه:
        </p>
        <a href="{verification_link}" style="display: inline-block; background-color: #E5B62B; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px; margin: 20px 0;">
            تأكيد البريد الإلكتروني
        </a>
        <p style="color: #999; font-size: 14px;">
            إذا لم تكن قد سجلت في منصتنا، يرجى تجاهل هذه الرسالة.
        </p>
        <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
        <p style="color: #888; font-size: 12px;">
            بعد التأكيد، يمكنك <a href="{login_link}" style="color: #007bff;">تسجيل الدخول هنا</a>
        </p>
    </div>
</body>
</html>"""

    msg = EmailMultiAlternatives(subject, text_content, from_email, to_email)
    msg.attach_alternative(html_content, "text/html")
    msg.send()

def generate_otp():
    return f"{random.randint(100000, 999999)}"

def generate_signed_otp_token(email, otp):
    payload = {
        "email": email,
        "otp": otp
    }
    return signing.dumps(payload, salt="password-reset-code")

def verify_signed_otp_token(token, otp, max_age=600):
    try:
        data = signing.loads(token, salt="password-reset-code", max_age=max_age)
        if data["otp"] != otp:
            raise serializers.ValidationError("رمز التحقق غير صحيح.")
        return data["email"]
    except signing.SignatureExpired:
        raise serializers.ValidationError("انتهت صلاحية رمز التحقق.")
    except signing.BadSignature:
        raise serializers.ValidationError("رمز التحقق غير صالح.")
