from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from app.views import IndexView, MahsulotlarView, AloqaView, Biz_haqimizdaView, BlogView, Blog_detailView, CheckoutView, \
    ConfirmView, ConfrimView, ForgotView, LoginView, Mahsulotlar_detailView, RegisterView, SavatView
from root import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('mahsulotlar/', MahsulotlarView.as_view(), name='mahsulotlar'),
    path('aloqa/', AloqaView.as_view(), name='aloqa'),
    path('biz-haqimizda/', Biz_haqimizdaView.as_view(), name='biz_haqimizda'),
    path('blog/', BlogView.as_view(), name='blog'),
    path('blog/<int:pk>/', Blog_detailView.as_view(), name='blog_detail'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('confirm/', ConfirmView.as_view(), name='confirm'),
    path('confirm2/', ConfrimView.as_view(), name='confirm2'),
    path('forgot-password/', ForgotView.as_view(), name='forgot'),
    path('login/', LoginView.as_view(), name='login'),
    path('mahsulot/<int:pk>/', Mahsulotlar_detailView.as_view(), name='mahsulot_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('savat/', SavatView.as_view(), name='savat'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)