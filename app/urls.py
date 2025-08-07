# app/urls.py
from django.urls import path
from . import views
from rest_framework_simplejwt import views as jwt_views

urlpatterns = [
    # JWT Authentication Endpoints
    path('login/', jwt_views.TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', jwt_views.TokenRefreshView.as_view(), name='token_refresh'),

    # App-Specific Endpoints
    path('contests/', views.ContestListCreateView.as_view(), name='contest-list-create'),
    path('video/upload/', views.VideoUploadView.as_view(), name='video-upload'),
    path('vote/<int:video_id>/', views.VoteView.as_view(), name='vote'),
    path('report/<int:video_id>/', views.ReportView.as_view(), name='report'),
]
