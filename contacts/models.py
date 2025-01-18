from django.db import models

# ReasonOptions model: stores different reason options
class ReasonOptions(models.Model):
    name = models.CharField(
        max_length=200,
        verbose_name='Reason Name',
        help_text='Enter the name of the reason (e.g., inquiry, feedback).'
    )
    description = models.TextField(
        blank=True, 
        null=True, 
        help_text='Provide a detailed description for the reason (optional).'
    )

    def __str__(self):
        return self.name

# Messages model: stores the contact message with details
class Messages(models.Model):
    first_name = models.CharField(
        max_length=50,
        verbose_name='First Name',
        help_text='Enter the sender\'s first name.'
    )
    last_name = models.CharField(
        max_length=50,
        verbose_name='Last Name',
        help_text='Enter the sender\'s last name.'
    )
    email = models.EmailField(
        max_length=100,
        verbose_name='Email Address',
        help_text='Enter the sender\'s email address.'
    )
    phone = models.CharField(
        max_length=20,
        blank=True, 
        null=True, 
        verbose_name='Phone Number',
        help_text='Enter the sender\'s phone number (optional).'
    )
    reason = models.ForeignKey(
        ReasonOptions,
        on_delete=models.CASCADE,
        verbose_name='Reason for Contact',
        help_text='Select the reason for the contact.'
    )
    message = models.TextField(
        verbose_name='Message',
        help_text='Enter the message or inquiry.'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Created At',
        help_text='The date and time when the message was created.'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Updated At',
        help_text='The date and time when the message was last updated.'
    )

    def __str__(self):
        return f"Message from {self.first_name} {self.last_name} ({self.email})"

    class Meta:
        verbose_name = 'Message'
        verbose_name_plural = 'Messages'
        ordering = ['-created_at']  # Order messages by the most recent first
