from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from .models import ReasonOptions, Messages


class ContactsView(View):
    def get(self, request, *args, **kwargs):

        reasons = ReasonOptions.objects.all()

        context = {
            "reasons": reasons
        }

        return render(
            request,
            "contacts/contacts.html",
            context
        )
    
    def post(self, request):
        # Get the form data from the POST request
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        reason_id = request.POST.get('reason')
        message = request.POST.get('message')

        if not email or not phone:
            messages.error(request, "Please, email and phone cannot both be empty")
            return redirect("contacts:contacts")

        try:
            reason = ReasonOptions.objects.get(pk=reason_id)
        except Exception:
            messages.error(request, "Reason option not found")
            return redirect("contacts:contacts")

        try:
            # Save the message to the database
            Messages.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                reason=reason,
                message=message
            )
        
        except Exception as e:
            messages.error(request, str(e))
            return redirect("contacts:contacts")

        return render(request, 'contacts/contacts.html')
