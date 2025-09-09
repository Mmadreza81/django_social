from django.shortcuts import redirect, get_object_or_404
from django.views import View
from .models import Comments
from home.models import Post
from .forms import CommentReplyForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages

class PostAddReplyView(LoginRequiredMixin, View):
    form_class = CommentReplyForm

    def post(self, request, post_id, comment_id):
        post = get_object_or_404(Post, pk=post_id)
        comment = get_object_or_404(Comments, pk=comment_id)
        form = self.form_class(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.user = request.user
            reply.post = post
            reply.reply = comment
            reply.is_reply = True
            reply.save()
            messages.success(request, 'نظر شما ثبت شد', extra_tags='success')
        return redirect('home:post_detail', post.id, post.slug)

class PostDeleteCommentView(LoginRequiredMixin, View):
    def get(self, request, post_id, comment_id):
        post = get_object_or_404(Post, pk=post_id)
        comment = get_object_or_404(Comments, pk=comment_id)
        if comment.user.id == request.user.id:
            comment.delete()
            messages.warning(request, 'نظر شما با موفقیت پاک شد', extra_tags='warning')
        else:
            messages.error(request, 'شما نمیتوانید این نظر را پاک کنید', extra_tags='danger')
        return redirect('home:post_detail', post.id, post.slug)
