from django.urls import path
from django.views.generic import RedirectView
from django.urls import path
from . views import CustomLogoutView, Task_list,Task_detail,TaskCreate, TaskDelete,TaskUpdate,TaskDelete,CustomLoginView,RegisterPage
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register('api/tasks', TaskViewSet, basename='task-api')

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='task_list'), name='home'),
    path('login/',CustomLoginView.as_view(),name='login'),
    path('logout/',CustomLogoutView.as_view(next_page='login'),name='logout'),
    path('register/',RegisterPage.as_view(),name='register'),
    path('task/',Task_list.as_view(),name='task_list'),
    path('task/<int:pk>/',Task_detail.as_view(),name='task_detail'),
    path('task-create/',TaskCreate.as_view(),name='task_create'),
    path('task-update/<int:pk>/',TaskUpdate.as_view(),name='task_update'),
    path('task-delete/<int:pk>/',TaskDelete.as_view(),name='task_delete'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
   
]
urlpatterns += router.urls

