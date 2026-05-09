from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView, DetailView, TemplateView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Prediction, PredictionLike, Comment
from teams.models import Match


class FreePredictionsView(ListView):
    """View for free predictions"""

    model = Prediction
    template_name = 'predictions/free_predictions.html'
    context_object_name = 'predictions'
    paginate_by = 12

    def get_queryset(self):
        queryset = Prediction.objects.filter(is_premium=False).select_related('match', 'created_by').order_by('-created_at')

        # Search functionality
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(match__home_team__name__icontains=search) |
                Q(match__away_team__name__icontains=search) |
                Q(analysis__icontains=search)
            )

        # Filter by prediction type
        pred_type = self.request.GET.get('type')
        if pred_type:
            queryset = queryset.filter(prediction_type=pred_type)

        # Filter by confidence
        confidence = self.request.GET.get('confidence')
        if confidence:
            queryset = queryset.filter(confidence=confidence)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['prediction_types'] = Prediction.PREDICTION_TYPES
        context['confidence_levels'] = Prediction.CONFIDENCE_LEVELS
        context['page_title'] = 'Free Predictions'
        return context


class PremiumPredictionsView(ListView):
    """View for premium predictions"""

    model = Prediction
    template_name = 'predictions/premium_predictions.html'
    context_object_name = 'predictions'
    paginate_by = 12

    def get_queryset(self):
        queryset = Prediction.objects.filter(is_premium=True).select_related('match', 'created_by').order_by('-created_at')

        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(match__home_team__name__icontains=search) |
                Q(match__away_team__name__icontains=search)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_premium_content'] = True
        context['page_title'] = 'Premium Predictions'
        return context


class PredictionDetailView(DetailView):
    """Detailed view for a single prediction"""

    model = Prediction
    template_name = 'predictions/prediction_detail.html'
    context_object_name = 'prediction'
    slug_field = 'id'
    slug_url_kwarg = 'pk'

    def get_queryset(self):
        return Prediction.objects.select_related('match', 'created_by')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        prediction = self.object
        prediction.views_count += 1
        prediction.save(update_fields=['views_count'])

        context['comments'] = prediction.comments.select_related('user').order_by('-created_at')
        context['liked'] = False

        if self.request.user.is_authenticated:
            context['liked'] = PredictionLike.objects.filter(
                user=self.request.user,
                prediction=prediction
            ).exists()

        return context


@method_decorator(login_required, name='dispatch')
class LikePredictionView(View):
    """Like/Unlike a prediction"""

    def post(self, request, pk):
        prediction = get_object_or_404(Prediction, id=pk)
        like_obj, created = PredictionLike.objects.get_or_create(
            user=request.user,
            prediction=prediction
        )

        if not created:
            like_obj.delete()
            prediction.likes_count -= 1
            message = 'Removed from favorites'
        else:
            prediction.likes_count += 1
            message = 'Added to favorites'

        prediction.save()
        messages.success(request, message)

        return redirect('predictions:detail', pk=pk)


@method_decorator(login_required, name='dispatch')
class MyPredictionsView(ListView):
    """View user's own predictions"""

    model = Prediction
    template_name = 'predictions/my_predictions.html'
    context_object_name = 'predictions'
    paginate_by = 12

    def get_queryset(self):
        return Prediction.objects.filter(created_by=self.request.user).order_by('-created_at')


