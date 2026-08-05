from django.views.generic import TemplateView

class HomePageView(TemplateView):
    template_name = "landing_page/index.html"

class SecondSongView(TemplateView):
    template_name = "landing_page/index2.html"
