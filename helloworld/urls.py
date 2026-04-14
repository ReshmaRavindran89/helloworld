"""
URL configuration for helloworld project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp.views import HelloWorldView
from myapp.views import GoodMorningView
from myapp.views import GoodAfterNoonView
from myapp.views import GoodEveningView
from myapp.views import GoodNightView
from myapp.views import AsifAliView
from myapp.views import MohanLalView
from myapp.views import Mamoottyview
from myapp.views import JayaramView
from myapp.views import RajanikanthView
from myapp.views import SuriyaView
from myapp.views import SivaKarthikeyanView
from myapp.views import RamCharanView
from myapp.views import MaheshBabuView
from myapp.views import YashView
from myapp.views import RishabShettyView

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/helloworld/",HelloWorldView.as_view()),
    path("api/goodmorning/",GoodMorningView.as_view()),
    path("api/goodafternoon/",GoodAfterNoonView.as_view()),
    path("api/goodevening/",GoodEveningView.as_view()),
    path("api/goodnight/",GoodNightView.as_view()),
    path("api/asifali/",AsifAliView.as_view()),
    path("api/mohanlal/",MohanLalView.as_view()),
    path("api/mamootty/",Mamoottyview.as_view()),
    path("api/jayaram/",JayaramView.as_view()),
    path("api/rajanikanth/",RajanikanthView.as_view()),
    path("api/suriya/",SuriyaView.as_view()),
    path("api/sivakarthikeyan/",SivaKarthikeyanView.as_view()),
    path("api/ramcharan/",RamCharanView.as_view()),
    path("api/maheshbabu/",MaheshBabuView.as_view()),
    path("api/yash/",YashView.as_view()),
    path("api/rishabshetty/",RishabShettyView.as_view()),


]
