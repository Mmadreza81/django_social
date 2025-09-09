from django.urls import path
from . import views

app_name = 'comments'

urlpatterns = [
    path('reply/<int:post_id>/<int:comment_id>/', views.PostAddReplyView.as_view(), name='add_reply'),
    path('comment/delete/<int:post_id>/<int:comment_id>/', views.PostDeleteCommentView.as_view(), name='delete_comment'),
]
