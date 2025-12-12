from django.urls import path
from . import views

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('articles/<int:pk>/', views.article_detail, name='article_detail'),
    path('published/', views.published_articles, name='published_articles'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('api/run-pipeline/', views.run_pipeline_ajax, name='run_pipeline_ajax'),
    path('blogger/auth/<int:config_id>/', views.blogger_auth_start, name='blogger_auth_start'),
    path('blogger/callback/<int:config_id>/', views.blogger_auth_callback, name='blogger_auth_callback'),
]
