from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.db.models import Q
from .models import Accumulator, AccumulatorLike


class FreeAccumulatorsView(ListView):
    """View for free accumulators"""

    model = Accumulator
    template_name = 'accumulators/free_accumulators.html'
    context_object_name = 'accumulators'
    paginate_by = 12

    def get_queryset(self):
        queryset = Accumulator.objects.filter(is_premium=False).prefetch_related('predictions').order_by('-created_at')

        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search)
            )

        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_choices'] = Accumulator._meta.get_field('status').choices
        context['page_title'] = 'Free Accumulators'
        return context


class PremiumAccumulatorsView(ListView):
    """View for premium accumulators"""

    model = Accumulator
    template_name = 'accumulators/premium_accumulators.html'
    context_object_name = 'accumulators'
    paginate_by = 12

    def get_queryset(self):
        return Accumulator.objects.filter(is_premium=True).prefetch_related('predictions').order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_premium_content'] = True
        context['page_title'] = 'Premium Accumulators'
        return context


class AccumulatorDetailView(DetailView):
    """Detailed view for a single accumulator"""

    model = Accumulator
    template_name = 'accumulators/accumulator_detail.html'
    context_object_name = 'accumulator'
    slug_field = 'id'
    slug_url_kwarg = 'pk'

    def get_queryset(self):
        return Accumulator.objects.prefetch_related('predictions', 'predictions__match')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        accumulator = self.object
        accumulator.views_count += 1
        accumulator.save(update_fields=['views_count'])

        context['liked'] = False
        if self.request.user.is_authenticated:
            context['liked'] = AccumulatorLike.objects.filter(
                user=self.request.user,
                accumulator=accumulator
            ).exists()

        return context


@method_decorator(login_required, name='dispatch')
class LikeAccumulatorView(View):
    """Like/Unlike an accumulator"""

    def post(self, request, pk):
        accumulator = get_object_or_404(Accumulator, id=pk)
        like_obj, created = AccumulatorLike.objects.get_or_create(
            user=request.user,
            accumulator=accumulator
        )

        if not created:
            like_obj.delete()
            accumulator.likes_count -= 1
            message = 'Removed from favorites'
        else:
            accumulator.likes_count += 1
            message = 'Added to favorites'

        accumulator.save()
        messages.success(request, message)

        return redirect('accumulators:detail', pk=pk)


@method_decorator(login_required, name='dispatch')
class MyAccumulatorsView(ListView):
    """View user's own accumulators"""

    model = Accumulator
    template_name = 'accumulators/my_accumulators.html'
    context_object_name = 'accumulators'
    paginate_by = 12

    def get_queryset(self):
        return Accumulator.objects.filter(created_by=self.request.user).prefetch_related('predictions').order_by('-created_at')


