
from xml.dom.minidom import Document
from django.conf import settings
from django.urls import path
from . import views
# from django.conf import settings
from django.conf.urls.static import static


# do here
urlpatterns = [
    path('',veiws.homepage,name"home"),
    # path('logout/', views.log_out, name='logout'),
    # path("login/",views.login_page,name="login"),
    # path("",views.signup_page,name="signup_pag"),
     path('pdf/', views.generate_pdf, name='generate_pdf'),

]
if settings.DEBUG:urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
if settings.DEBUG:urlpatterns+=static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)