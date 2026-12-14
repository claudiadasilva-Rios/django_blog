from django.urls import path
from django.views.generic import TemplateView


urlpatterns = [
    path('', TemplateView.as_view(
        template_name='home.html'), name='home'),

    path('sobre/', TemplateView.as_view(
        template_name='about_site.html'), name='sobre'),

    path('servicos/', TemplateView.as_view(
        template_name='servicos.html'), name='servicos'),

    path('galeria/', TemplateView.as_view(
        template_name='galeria.html'), name='galeria'),

    path('contato/', TemplateView.as_view(
        template_name='contacts.html'), name='contato'),
    path('galeria/',
         TemplateView.as_view(template_name='galeria.html'),
         name='galeria'
         ),
]
