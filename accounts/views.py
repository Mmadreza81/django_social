from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .forms import UserRegisterationForm, UserLoginForm, EditUserForm
from .models import User, Profile, Relation
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.mixins import LoginRequiredMixin
from types import SimpleNamespace
from django.conf import settings
from django.contrib.auth import views as auth_view
from django.urls import reverse_lazy
from django.http import JsonResponse


class UserRegisterView(View):
    form_class = UserRegisterationForm
    template_name = 'accounts/register.html'

    def __init__(self):
        super().__init__()
        self.next = None

    def setup(self, request, *args, **kwargs):
        self.next = request.GET.get('next')
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home:home')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        form = self.form_class
        return render(request, self.template_name, context={'form': form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(username=cd['username'], email=cd['email'],
                                            phone_number=cd['phone_number'], password=cd['password1'])
            login(request, user)
            messages.success(request, 'ثبت نام با موفقیت انجام شد', extra_tags='success')
            if self.next:
                return redirect(self.next)
            return redirect('home:home')
        return render(request, self.template_name, context={'form': form})


class UserLoginView(View):
    form_class = UserLoginForm
    template_name = 'accounts/login.html'

    def __init__(self):
        super().__init__()
        self.next = None

    def setup(self, request, *args, **kwargs):
        #         (http method) (python get)
        self.next = request.GET.get('next')
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home:home')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, phone_number=cd['phone_number'], password=cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, 'خوش آمدید', extra_tags='success')
                if self.next:
                    return redirect(self.next)
                return redirect('home:home')
            else:
                messages.error(request, 'شماره تماس یا رمزورود اشتباه است!', extra_tags='danger')
        return render(request, self.template_name, {'form': form})


class UserLogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.info(request, 'شما با موفقیت خارج شدید', extra_tags='info')
        return redirect('home:home')


class UserProfileView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user = get_object_or_404(User, pk=user_id)
        is_following = False
        post = user.posts.all()
        relation = Relation.objects.filter(from_user=request.user, to_user=user)
        if relation.exists():
            is_following = True
        try:
            profile = user.profile
        except:
            profile = SimpleNamespace(image=None, full_name='', age=None, bio='')
        image_url = profile.image.url if profile.image else settings.MEDIA_URL + 'profile_pic/default.jpg'

        return render(request, 'accounts/profile.html', context={'user': user, 'profile': profile,
                                                                 'image_url': image_url, 'is_following': is_following,
                                                                 'posts': post})


class EditUserView(LoginRequiredMixin, View):
    form_class = EditUserForm
    template_name = 'accounts/edit_profile.html'

    def get(self, request):
        form = self.form_class(instance=request.user.profile, user=request.user)
        return render(request, self.template_name, context={'form': form})

    def post(self, request):
        form = self.form_class(request.POST, request.FILES, instance=request.user.profile, user=request.user)
        if form.is_valid():
            profile = form.save(commit=False)
            if form.cleaned_data.get('remove_image'):
                profile.image.delete(save=False)
                profile.image = 'profile_pic/default.jpg'
                profile.save()
            else:
                profile.save()

            messages.info(request, 'تغییرات با موفقیت ثبت شد', extra_tags='info')
            return redirect('accounts:user_profile', request.user.id)
        return render(request, self.template_name, context={'form': form})


class UserFollowView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user = User.objects.get(pk=user_id)
        relation = Relation.objects.filter(from_user=request.user, to_user=user)
        if relation.exists():
            return JsonResponse({
                'status': 'already_following',
                'message': 'شما از قبل این کاربر را دنبال میکنید'
            })
            # messages.error(request, 'شما از قبل این کاربر را دنبال میکنید', extra_tags='danger')
        else:
            Relation.objects.create(from_user=request.user, to_user=user)
            return JsonResponse({
                'status': 'followed',
                'message': 'شما این کابر را دنبال میکنید',
                'unfollow_url': reverse_lazy('accounts:user_unfollow', args=[user.id])
            })
            # messages.success(request, 'شما این کابر را دنبال میکنید', extra_tags='success')
        # return redirect('accounts:user_profile', user.id)


class UserUnfollowView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user = User.objects.get(pk=user_id)
        relation = Relation.objects.filter(from_user=request.user, to_user=user)
        if relation.exists():
            relation.delete()
            return JsonResponse({
                'status': 'unfollowed',
                'message': 'شما این کاربر را دیگر دنبال نمیکنید',
                'follow_url': reverse_lazy('accounts:user_follow', args=[user.id])
            })
            # messages.success(request, 'شما این کاربر را دیگر دنبال نمیکنید', extra_tags='success')
        else:
            return JsonResponse({
                'status': 'not_following',
                'message': 'شما از قبل این کاربر را دنبال نمیکنید'
            })
            # messages.error(request, 'شما از قبل این کاربر را دنبال نمیکنید', extra_tags='danger')
        # return redirect('accounts:user_profile', user.id)

class UserPasswordResetView(auth_view.PasswordResetView):
    template_name = 'accounts/password_reset_form.html'
    success_url = reverse_lazy('accounts:password_reset_done')
    email_template_name = 'accounts/password_reset_email.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print('context: ', context)
        return context

class UserPasswordResetDoneView(auth_view.PasswordResetDoneView):
    template_name = 'accounts/password_reset_done.html'

class PasswordResetConfirmView(auth_view.PasswordResetConfirmView):
    template_name = 'accounts/password_reset_confirm.html'
    success_url = reverse_lazy('accounts:password_reset_complete')

class PasswordResetCompleteView(auth_view.PasswordResetCompleteView):
    template_name = 'accounts/password_reset_complete.html'
