from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse
# Create your views here.

# method : GET

# url : localhost:8000/helloworld/

# response : {"message":"good morning from django......"}


class HelloWorldView(View):

    def get(self,request,*args,**kwargs):

        data = {"message":"helloworld from django......"}

        return JsonResponse(data)
    

# method : GET

# url : localhost:8000/goodmorning/

# response : {"message":"good morning developer"}

class GoodMorningView(View):

    def get(self,request,*args,**kwargs):

        data = {"message":"good morning developer"}

        return JsonResponse(data)
    
   
# method : GET

# url : localhost:8000/goodafternoon/

# response : {"message":"good afternoon developer"}

class GoodAfterNoonView(View):

    def get(self,request,*args,**kwargs):

        data = {"message":"good afternoon developer"}

        return JsonResponse(data)
    

# method : GET

# url : localhost:8000/goodevening/

# response : {"message":"good evening developer"}

class GoodEveningView(View):

    def get(self,request,*args,**kwargs):

        data = {"message":"good evening developer"}

        return JsonResponse(data)
    
    
# method : GET

# url : localhost:8000/goodnight/

# response : {"message":"good night developer"}

class GoodNightView(View):

    def get(self,request,*args,**kwargs):

        data = {"message":"good night developer"}

        return JsonResponse(data)
   

# method : GET

# url : localhost:8000/asifali/

# response : {"Name":"Asif Ali","Language":"Malayalam","Movies":124}


class AsifAliView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Asif Ali","Language":"Malayalam","Movies":124}

        return JsonResponse(data)
    

    # 10 actors view :- #


# 1st Actor: Mohanlal

# method : GET

# url : localhost:8000/mohanlal/

# response : {"Name":"Mohanlal","Language":"Malayalam","Movies":400}


class MohanLalView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Mohanlal","Language":"Malayalam","Movies":400}

        return JsonResponse(data)
    
# 2nd Actor : Mamootty

# method : GET

# url : localhost:8000/mamooty/

# response : {"Name":"Mamootty","Language":"Malayalam","Movies":450}


class Mamoottyview(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Mamootty","Language":"Malayalam","Movies":450}

        return JsonResponse(data)
    
# 3rd Actor : Jayaram

# method : GET

# url : localhost:8000/jayaram/

# response : {"Name":"Jayaram","Language":"Malayalam","Movies":250}


class JayaramView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Jayaram","Language":"Malayalam","Movies":250}

        return JsonResponse(data)
    
# 4th Actor : Rajanikanth

# method : GET

# url : localhost:8000/rajanikanth/

# response : {"Name":"Rajanikanth","Language":"Tamil","Movies":300}


class RajanikanthView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Rajanikanth","Language":"Tamil","Movies":300}

        return JsonResponse(data)

# 5th Actor : Suriya

# method : GET

# url : localhost:8000/suriya/

# response : {"Name":"Suriya","Language":"Tamil","Movies":350}


class SuriyaView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Suriya","Language":"Tamil","Movies":300}

        return JsonResponse(data)

# 6th Actor : Sivakarthikeyan

# method : GET

# url : localhost:8000/sivakarthikeyan/

# response : {"Name":"Sivakarthikeyan","Language":"Tamil","Movies":24}


class SivaKarthikeyanView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Sivakarthikeyan","Language":"Tamil","Movies":24}

        return JsonResponse(data)
    
# 7th Actor : RamCharan

# method : GET

# url : localhost:8000/ramcharan/

# response : {"Name":"Ramcharan","Language":"Telugu","Movies":30}


class RamCharanView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Ramcharan","Language":"Telugu","Movies":30}

        return JsonResponse(data)
    
# 8th Actor : MaheshBabu

# method : GET

# url : localhost:8000/maheshbabu/

# response : {"Name":"MaheshBabu","Language":"Telugu","Movies":50}


class MaheshBabuView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"MaheshBabu","Language":"Telugu","Movies":50}

        return JsonResponse(data)
    

# 9th Actor : Yash

# method : GET

# url : localhost:8000/yash/

# response : {"Name":"Yash","Language":"Kanada","Movies":25}


class YashView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"Yash","Language":"Kanada","Movies":25}

        return JsonResponse(data)


# 10th Actor : Rishab Shetty

# method : GET

# url : localhost:8000/rishabshetty/

# response : {"Name":"Rishabshetty","Language":"Kanada","Movies":20}


class RishabShettyView(View):

    def get(self,request,*args,**kwargs):

        data = {"Name":"RishabShetty","Language":"Kanada","Movies":20}

        return JsonResponse(data)
