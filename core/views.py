from django.shortcuts import render, redirect
from .models import AirportNode
from .forms import AirportForm, SearchLastNodeForm

def airport_dashboard(request):
    form = AirportForm()
    search_form = SearchLastNodeForm()
    last_node = None
    
    longest_duration_node = AirportNode.objects.order_by('-duration').first()
    shortest_duration_node = AirportNode.objects.order_by('duration').first()

    if request.method == 'POST':
        if 'search_btn' in request.POST:
            search_form = SearchLastNodeForm(request.POST)
            if search_form.is_valid():
                current_node = search_form.cleaned_data['start_node']
                direction = search_form.cleaned_data['direction']
                
                # Continuous traversal logic
                while True:
                    next_node = getattr(current_node, direction)
                    if next_node:
                        current_node = next_node
                    else:
                        break
                last_node = current_node

        elif 'add_btn' in request.POST:
            form = AirportForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('core:airport_dashboard')

    context = {
        'form': form,
        'search_form': search_form,
        'longest': longest_duration_node,
        'shortest': shortest_duration_node,
        'last_node': last_node
    }
    return render(request, 'dashboard.html', context)