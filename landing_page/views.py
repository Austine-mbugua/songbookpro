from django.views.generic import TemplateView

class HomePageView(TemplateView):
    landing_page = "index.html"