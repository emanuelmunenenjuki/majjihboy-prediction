from django.urls import path
from . import views

app_name = 'predictions'

urlpatterns = [
    # Free predictions
    path('free/', views.FreePredictionsView.as_view(), name='free'),
    path('premium/', views.PremiumPredictionsView.as_view(), name='premium'),

    # Prediction details
    path('<int:pk>/', views.PredictionDetailView.as_view(), name='detail'),
    path('<int:pk>/like/', views.LikePredictionView.as_view(), name='like'),

    # User predictions
    path('my-predictions/', views.MyPredictionsView.as_view(), name='my_predictions'),
]

