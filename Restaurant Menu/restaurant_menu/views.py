from django.views import generic
from .models import Items, MEAL_TYPE


class MenuList(generic.ListView):
    queryset = Items.objects.order_by('date_created')
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['meal_type'] = MEAL_TYPE
        return context


class MenuItemDetail(generic.DetailView):
    model = Items
    template_name = 'menu_item_detail.html'


