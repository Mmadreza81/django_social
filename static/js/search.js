document.addEventListener("DOMContentLoaded", function (){
    const searchForm = document.getElementById('search-form');
    if (!searchForm) return;
    const input = searchForm.querySelector('input[name="search"]');
    if (!input) return;

    searchForm.addEventListener('submit', function (e){
        if (input.value.trim() === ''){
            e.preventDefault();
            window.location.href = searchForm.getAttribute('action');
        }
    });
    input.addEventListener('input', function () {
        if (this.value.trim() === '') {
            const url = window.location.origin + window.location.pathname;
            window.history.replaceState({}, '', url);
        }
    });
});