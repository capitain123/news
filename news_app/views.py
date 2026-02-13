from django.shortcuts import render, get_object_or_404, redirect
from . import models
# Create your views here.

def info(request):
    news = models.News.objects.order_by("-created_time").filter(status="PB")[:10]
    images = models.News.objects.order_by("-created_time").filter(status="PB")[:6]
    last_news = models.News.objects.order_by("-created_time").filter(status="PB")[:5]
    # last_talim_news = models.News.objects.order_by("-created_time").filter(status="PB")[:1]
    categories = models.Category.objects.all()
    talim_right_news = models.News.objects.order_by("-created_time").filter(category__name="Ta'lim", status="PB")[:4]
    talim_left_news = models.News.objects.order_by("-created_time").filter(category__name="Ta'lim", status="PB")[:1]
    last_soglik_news = models.News.objects.order_by("-created_time").filter(category__name="Sog'lom hayot", status="PB")[:5]
    avto_up_news = models.News.objects.order_by("-created_time").filter(category__name="Avto", status="PB")[:1]
    avto_down_news = models.News.objects.order_by("-created_time").filter(category__name="Avto", status="PB")[:4]
    texno_up_news = models.News.objects.order_by("-created_time").filter(category__name="Texnologiya", status="PB")[:1]
    texno_down_news = models.News.objects.order_by("-created_time").filter(category__name="Texnologiya", status="PB")[:4]
    turizm_right_news = models.News.objects.order_by("-created_time").filter(category__name="Turizm", status="PB")[:4]
    turizm_left_news = models.News.objects.order_by("-created_time").filter(category__name="Turizm", status="PB")[:1]

    context = {
        "news":news,
        "images":images,
        "categories":categories,
        "last_news":last_news,
        # "last_talim_news":last_talim_news,
        "talim_right_news":talim_right_news,
        "talim_left_news":talim_left_news,
        "last_soglik_news":last_soglik_news,
        "avto_up_news":avto_up_news,
        "avto_down_news":avto_down_news,
        "texno_up_news":texno_up_news,
        "texno_down_news":texno_down_news,
        "turizm_right_news":turizm_right_news,
        "turizm_left_news":turizm_left_news,
    }
    return render(request, 'index.html', context=context)


def news_detail (request, news):
    new = get_object_or_404(models.News, slug=news)
    s_news = models.News.objects.order_by("-created_time").filter(status="PB")[:10]
    s_last_news = models.News.objects.order_by("-created_time").filter(status="PB")[:5]
    down_last_news = models.News.objects.order_by("-created_time").filter(status="PB")[:3]
    categories = models.Category.objects.all()
    context = {
        "new":new,
        "s_news":s_news,
        "categories":categories,
        "s_last_news":s_last_news,
        "down_last_news":down_last_news,
    }
    return render(request, "single_page.html", context=context)

def contact(request):
    news = models.News.objects.order_by("-created_time").filter(status="PB")[:10]
    c_last_news = models.News.objects.order_by("-created_time").filter(status="PB")[:5]
    categories = models.Category.objects.all()
    context = {
        "news":news,
        "categories":categories,
        "c_last_news":c_last_news,
    }

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        models.ContactAdmin.objects.create(
            name = name,
            email = email,
            message = message
        )
        return redirect ("contact")

    return render(request, "contact.html", context=context)
    
def raqam(request):
    return render(request, "404.html")

def about(request):
    return render(request, 'about.html')