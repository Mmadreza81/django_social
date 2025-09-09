document.addEventListener("DOMContentLoaded", function (){
    const btn = document.querySelector(".follow-btn");
    if (!btn) return;
    btn.addEventListener("click", function (e){
        e.preventDefault();
        fetch(this.href, {
            method: "GET",
            headers: {
                "X-CSRFToken": csrftoken,
                "X-Requested-With": "XMLHttpRequest"
            }
        })
        .then(res => res.json())
        .then(data => {
            alert(data.message);
            if (data.status === "followed"){
                btn.innerText = "Unfollow";
                btn.classList.remove("btn-dark");
                btn.classList.add("btn-outline-dark");
                btn.href = data.unfollow_url;
            } else if (data.status === "unfollowed"){
                btn.innerText = "Follow";
                btn.classList.remove("btn-outline-dark");
                btn.classList.add("btn-dark");
                btn.href = data.follow_url;
            }
        });
    });
});