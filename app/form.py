from django.forms import ModelForm

from app.models import MessageView


class ContactForm(ModelForm):
    class Meta:
        model = MessageView
        fields = '__all__'