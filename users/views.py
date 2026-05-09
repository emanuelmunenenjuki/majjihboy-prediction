from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .forms import CustomUserCreationForm, CustomAuthenticationForm, UserProfileForm, PremiumCodeForm
from .models import CustomUser, PremiumCode
from predictions.models import Prediction
from accumulators.models import Accumulator


def superuser_required(view_func):
    """Decorator to ensure only superusers can access a view"""
    def check_superuser(user):
        return user.is_superuser
    return user_passes_test(check_superuser)(view_func)


class RegisterView(View):
    """User registration view"""

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')

        form = CustomUserCreationForm()
        return render(request, 'users/register.html', {'form': form})

    def post(self, request):
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")

        return render(request, 'users/register.html', {'form': form})


class LoginView(View):
    """User login view"""

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')

        form = CustomAuthenticationForm()
        return render(request, 'users/login.html', {'form': form})

    def post(self, request):
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username/email or password.')

        return render(request, 'users/login.html', {'form': form})


class LogoutView(View):
    """User logout view"""

    def get(self, request):
        logout(request)
        messages.success(request, 'You have been logged out successfully.')
        return redirect('home')


@method_decorator(login_required, name='dispatch')
class ProfileView(TemplateView):
    """User profile view"""

    template_name = 'users/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['form'] = UserProfileForm(instance=user)
        context['premium_form'] = PremiumCodeForm()
        context['user_stats'] = {
            'predictions_count': Prediction.objects.filter(created_by=user).count(),
            'accumulators_count': Accumulator.objects.filter(created_by=user).count(),
            'member_since': user.created_at.strftime('%B %Y'),
        }
        return context

    def post(self, request, *args, **kwargs):
        if 'profile_update' in request.POST:
            form = UserProfileForm(request.POST, request.FILES, instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request, 'Profile updated successfully!')
                return redirect('profile')
            else:
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{error}")

        elif 'premium_code' in request.POST:
            form = PremiumCodeForm(request.POST)
            if form.is_valid():
                code = form.cleaned_data['code'].upper()
                try:
                    premium_code = PremiumCode.objects.get(code=code)

                    if premium_code.status == 'used':
                        messages.error(request, 'This code has already been used.')
                    elif premium_code.status == 'expired':
                        messages.error(request, 'This code has expired.')
                    else:
                        # Apply premium
                        user = request.user
                        duration = timedelta(days=premium_code.duration_days)
                        user.account_type = 'premium'
                        user.premium_expires_at = timezone.now() + duration
                        user.save()

                        # Mark code as used
                        premium_code.status = 'used'
                        premium_code.used_by = user
                        premium_code.used_at = timezone.now()
                        premium_code.save()

                        messages.success(
                            request,
                            f'Premium activated! Expires on {user.premium_expires_at.strftime("%B %d, %Y")}'
                        )
                except PremiumCode.DoesNotExist:
                    messages.error(request, 'Invalid premium code.')
            else:
                messages.error(request, 'Please enter a valid code.')

        return redirect('profile')


class HomeView(TemplateView):
    """Home page view"""

    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_predictions'] = Prediction.objects.filter(is_premium=False).count()
        context['total_accumulators'] = Accumulator.objects.filter(is_premium=False).count()
        context['recent_predictions'] = Prediction.objects.filter(is_premium=False).order_by('-created_at')[:6]
        context['recent_accumulators'] = Accumulator.objects.filter(is_premium=False).order_by('-created_at')[:6]
        return context


class RegisterView(View):
    """User registration view"""

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')

        form = CustomUserCreationForm()
        return render(request, 'users/register.html', {'form': form})

    def post(self, request):
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")

        return render(request, 'users/register.html', {'form': form})


class LoginView(View):
    """User login view"""

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')

        form = CustomAuthenticationForm()
        return render(request, 'users/login.html', {'form': form})

    def post(self, request):
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username/email or password.')

        return render(request, 'users/login.html', {'form': form})


class LogoutView(View):
    """User logout view"""

    def get(self, request):
        logout(request)
        messages.success(request, 'You have been logged out successfully.')
        return redirect('home')


@method_decorator(login_required, name='dispatch')
class ProfileView(TemplateView):
    """User profile view"""

    template_name = 'users/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['form'] = UserProfileForm(instance=user)
        context['premium_form'] = PremiumCodeForm()
        context['user_stats'] = {
            'predictions_count': Prediction.objects.filter(created_by=user).count(),
            'accumulators_count': Accumulator.objects.filter(created_by=user).count(),
            'member_since': user.created_at.strftime('%B %Y'),
        }
        return context

    def post(self, request, *args, **kwargs):
        if 'profile_update' in request.POST:
            form = UserProfileForm(request.POST, request.FILES, instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request, 'Profile updated successfully!')
                return redirect('profile')
            else:
                for field, errors in form.errors.items():
                    for error in errors:
                        messages.error(request, f"{error}")

        elif 'premium_code' in request.POST:
            form = PremiumCodeForm(request.POST)
            if form.is_valid():
                code = form.cleaned_data['code'].upper()
                try:
                    premium_code = PremiumCode.objects.get(code=code)

                    if premium_code.status == 'used':
                        messages.error(request, 'This code has already been used.')
                    elif premium_code.status == 'expired':
                        messages.error(request, 'This code has expired.')
                    else:
                        # Apply premium
                        user = request.user
                        duration = timedelta(days=premium_code.duration_days)
                        user.account_type = 'premium'
                        user.premium_expires_at = timezone.now() + duration
                        user.save()

                        # Mark code as used
                        premium_code.status = 'used'
                        premium_code.used_by = user
                        premium_code.used_at = timezone.now()
                        premium_code.save()

                        messages.success(
                            request,
                            f'Premium activated! Expires on {user.premium_expires_at.strftime("%B %d, %Y")}'
                        )
                except PremiumCode.DoesNotExist:
                    messages.error(request, 'Invalid premium code.')
            else:
                messages.error(request, 'Please enter a valid code.')

        return redirect('profile')


class HomeView(TemplateView):
    """Home page view"""

    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_predictions'] = Prediction.objects.filter(is_premium=False).count()
        context['total_accumulators'] = Accumulator.objects.filter(is_premium=False).count()
        context['recent_predictions'] = Prediction.objects.filter(is_premium=False).order_by('-created_at')[:6]
        context['recent_accumulators'] = Accumulator.objects.filter(is_premium=False).order_by('-created_at')[:6]
        return context

