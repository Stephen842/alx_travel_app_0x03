from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_payment_confirmation(email):
    send_mail(
        'Payment Successful',
        'Your booking payment was successful.',
        'noreply@travelapp.com',
        [email],
        fail_silently=True,
    )


@shared_task
def send_booking_confirmation_email(email, listing_title):
    subject = 'Booking Confirmation'
    message = f'Your booking for "{listing_title}" was successful.'
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [email],
        fail_silently=False,
    )