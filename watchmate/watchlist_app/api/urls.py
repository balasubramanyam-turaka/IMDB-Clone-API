from django.urls import path,include
from . import views 
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('stream', views.StreamPlatformVS,basename='streamplatform')


urlpatterns = [
    path('list/', views.WatchListAV.as_view(), name='watchlist-list'),
    path('<int:pk>/', views.WatchListDetailAV.as_view(), name='watchlist-detail'),
    
    path('list2/', views.WatchListGV.as_view(), name='watch-list'), #For Filtering purpose we are creating this URL temporary 
    
    path('', include(router.urls)),
    
    path('<int:pk>/review-create/', views.ReviewCreate.as_view(), name = 'review-create'),
    path('<int:pk>/reviews/', views.ReviewList.as_view(), name = 'review-list'),
    path('review/<int:pk>/', views.ReviewDetail.as_view(), name = 'review-detail'),
    
    path('review/', views.UserReview.as_view(), name = 'user-review-detail'),
]




