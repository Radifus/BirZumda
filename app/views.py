from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView, ListView

from app.form import ContactForm
from app.models import MessageView, ProductView, BlogsView


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self):
        context = super().get_context_data()
        context['messages'] = MessageView.objects.all()
        return context

    class ContactView(FormView):
        form_class = ContactForm
        success_url = reverse_lazy('index')

        def form_valid(self, form):
            form.save()
            return super().form


class MahsulotlarView(ListView):

    template_name = 'mahsulotlar.html'
    context_object_name = 'products'
    paginate_by = 3
    queryset = ProductView.objects.all()


class AloqaView(TemplateView):
    template_name = 'aloqa.html'


class Biz_haqimizdaView(TemplateView):
    template_name = 'biz-haqimizda.html'


class BlogView(ListView):

    template_name = 'blog.html'
    context_object_name = 'blogs'
    paginate_by = 3
    queryset = BlogsView.objects.all()


class Blog_detailView(TemplateView):
    template_name = 'blog-detail.html'


class CheckoutView(TemplateView):
    template_name = 'checkout.html'


class ConfirmView(TemplateView):
    template_name = 'confirm-password.html'


class ConfrimView(TemplateView):
    template_name = 'confrim-password.html'


class ForgotView(TemplateView):
    template_name = 'forgot-password.html'


class LoginView(TemplateView):
    template_name = 'login.html'


class Mahsulotlar_detailView(TemplateView):
    template_name = 'mahsulot-detail.html'


class RegisterView(TemplateView):
    template_name = 'register.html'


class ResetView(TemplateView):
    template_name = 'reset-password.html'


class SavatView(TemplateView):
    template_name = 'savatcha.html'


class Mahsulotlar_detailView(TemplateView):
    template_name = 'mahsulotlar.html'


class ConfrimView(TemplateView):
    template_name = 'confrim-password.html'


class ForgotView(TemplateView):
    template_name = 'mahsulotlar.html'


class LoginView(TemplateView):
    template_name = 'index.html'


class Mahsulotlar_detailView(TemplateView):
    template_name = 'mahsulotlar.html'
