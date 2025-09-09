from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Post, Votes
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from .forms import PostCreateUpdateForm, PostSearchForm
from comments.forms import CommentReplyForm, CommentCreateForm
from django.utils.text import slugify
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse

class HomeView(View):
    form_class = PostSearchForm

    def get(self, request, *args, **kwargs):
        form = self.form_class(request.GET or None)
        posts = Post.objects.all().order_by('-created')
        if form.is_valid():
            query = form.cleaned_data.get('search')
            if query:
                posts = posts.filter(
                    Q(body__icontains=request.GET['search']) | Q(user__username__icontains=request.GET['search']) |
                    Q(title__icontains=request.GET['search']))
        paginator = Paginator(posts, 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        return render(request, 'home/index.html', {'page_obj': page_obj, 'form': form})

class PostDetailView(View):
    form_class = CommentCreateForm
    from_class_reply = CommentReplyForm

    def __init__(self):
        super().__init__()
        self.post_instance = None

    def setup(self, request, *args, **kwargs):
        self.post_instance = get_object_or_404(Post, pk=kwargs['post_id'], slug=kwargs['post_slug'])
        return super().setup(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        comments = self.post_instance.pcomments.filter(is_reply=False)
        can_like = False
        if request.user.is_authenticated and self.post_instance.user_can_like(request.user):
            can_like = True
        return render(request, 'home/detail.html', {'post': self.post_instance,
                                                    'comments': comments, 'form': self.form_class,
                                                    'reply_form': self.from_class_reply, 'can_like': can_like})

    @method_decorator(login_required)
    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            new_comment = form.save(commit=False)
            new_comment.user = request.user
            new_comment.post = self.post_instance
            new_comment.save()
            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                messages.success(request, 'نظر شما ثبت شد', extra_tags='success')
                return JsonResponse({
                    "status": "ok",
                    "username": request.user.username,
                    "content": new_comment.content,
                    "message": 'نظر شما ثبت شد'
                })
            messages.success(request, 'نظر شما ثبت شد', extra_tags='success')
            return redirect('home:post_detail', self.post_instance.id, self.post_instance.slug)
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            messages.error(request, 'فرم معتبر نیست', extra_tags='danger')
            return JsonResponse({
                "status": "error",
                "message": "فرم معتبر نیست"
            })
        return self.get(request, *args, **kwargs)

class PostDeleteView(LoginRequiredMixin, View):
    def get(self, request, post_id):
        post = get_object_or_404(Post, pk=post_id)
        if post.user.id == request.user.id:
            post.delete()
            messages.info(request, 'پست با موفقیت حذف شد', extra_tags='info')
        else:
            messages.error(request, 'شما نمیتوانید این پست را پاک کنید', extra_tags='danger')
        return redirect('home:home')

class PostUpdateView(LoginRequiredMixin, View):
    form_class = PostCreateUpdateForm

    def __init__(self):
        super().__init__()
        self.post_instance = None

    def setup(self, request, *args, **kwargs):
        self.post_instance = get_object_or_404(Post, pk=kwargs['post_id'])
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        post = self.post_instance
        if not post.user.id == request.user.id:
            messages.error(request, 'شما نمیتوانید این پست را تغییر دهید', extra_tags='danger')
            return redirect('home:home')
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        post = self.post_instance
        form = self.form_class(instance=post)

        return render(request, 'home/update.html', {'form': form})

    def post(self, request, *args, **kwargs):
        post = self.post_instance
        form = self.form_class(request.POST, instance=post)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.slug = slugify(form.cleaned_data['body'][:30])
            new_post.save()
            messages.success(request, 'تغییرات با موفقیت ثبت شد', extra_tags='success')
            return redirect('home:post_detail', post.id, post.slug)
        return None

class PostCreateView(LoginRequiredMixin, View):
    form_class = PostCreateUpdateForm

    def get(self, request, *args, **kwargs):
        form = self.form_class
        return render(request, 'home/create.html', {'form': form})

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.slug = slugify(form.cleaned_data['body'][:30])
            new_post.user = request.user
            new_post.save()
            messages.success(request, 'پست با موفقیت ساخته شد', extra_tags='success')
            return redirect('home:post_detail', new_post.id, new_post.slug)
        return None

class PostLikeView(LoginRequiredMixin, View):
    def get(self, request, post_id):
        post = get_object_or_404(Post, pk=post_id)
        like = Votes.objects.filter(post=post, user=request.user)
        if like.exists():
            like.delete()
        else:
            Votes.objects.create(post=post, user=request.user)
        return redirect('home:post_detail', post.id, post.slug)
