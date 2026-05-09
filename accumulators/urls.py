from django.urls import path
from . import views

app_name = 'accumulators'

urlpatterns = [
    # Free accumulators
    path('free/', views.FreeAccumulatorsView.as_view(), name='free'),
    path('premium/', views.PremiumAccumulatorsView.as_view(), name='premium'),

    # Accumulator details
    path('<int:pk>/', views.AccumulatorDetailView.as_view(), name='detail'),
    path('<int:pk>/like/', views.LikeAccumulatorView.as_view(), name='like'),

    # User accumulators
    path('my-accumulators/', views.MyAccumulatorsView.as_view(), name='my_accumulators'),
]

