from .forms import PostSearchForm

def search_form(request):
    return {"search_form": PostSearchForm()}
