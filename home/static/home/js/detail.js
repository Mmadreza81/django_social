function toggleReplyForm(commentId) {
        const form = document.getElementById('reply-form-' + commentId);
        if (form.style.display === 'none' || form.style.display === ''){
            form.style.display = 'block';
        } else {
            form.style.display = 'none';
        }
    }

function toggleCommentForm() {
    const form = document.getElementById('comment-form');
    if (form.style.display === 'none' || form.style.display === ''){
            form.style.display = 'block';
    } else {
            form.style.display = 'none';
    }
}