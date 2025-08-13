from django.urls import path
from . import views

urlpatterns = [
    # Appointment endpoints
    path('appointments/', views.AppointmentListCreateView.as_view(), name='appointment_list_create'),
    path('appointments/<int:pk>/', views.AppointmentDetailView.as_view(), name='appointment_detail'),

    # Auth for patients (TokenAuth)
    path('api-token-auth/', views.CustomAuthToken.as_view(), name='api_token_auth'),
]
