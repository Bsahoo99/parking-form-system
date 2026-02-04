from django.shortcuts import render, redirect
from django.views import View
from .models import Ticket, Region


from django import forms


class TicketForm(forms.ModelForm):
  class Meta:
      model = Ticket
      fields = ['time', 'street_address', 'region']
      widgets = {
          'time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
      }

      


class HistoryForm(forms.Form):
    region = forms.ModelChoiceField(queryset=Region.objects.all())
    day_of_week = forms.TypedChoiceField(
        choices=[(day, day) for day in [
            'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday',
            'Sunday'
        ]],
        coerce=str,
        empty_value='',
        widget=forms.Select(attrs={'class': 'form-control'}))


class HomeView(View):
    def get(self, request):
        form = TicketForm()
        return render(request, 'home.html', {'form': form})

    def post(self, request):
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.day_of_week = ticket.time.strftime('%A')
            ticket.save()
            return redirect('history')
        return render(request, 'home.html', {'form': form})


class HistoryView(View):
    def get(self, request):
        form = HistoryForm()
        return render(request, 'history.html', {'form': form})

    def post(self, request):
        form = HistoryForm(request.POST)
        if form.is_valid():
            region = form.cleaned_data['region']
            day_of_week = form.cleaned_data['day_of_week']
            tickets = Ticket.objects.filter(day_of_week=day_of_week,
                                            region=region)
            return render(request, 'history.html', {
                'form': form,
                'tickets': tickets
            })
        return render(request, 'history.html', {'form': form})
