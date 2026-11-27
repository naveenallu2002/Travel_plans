from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView, ListView

from .forms import SignUpForm, TripForm
from .models import Destination, Trip


def home(request):
    query = request.GET.get("q", "").strip()
    destinations = Destination.objects.all()
    if query:
        destinations = destinations.filter(
            Q(name__icontains=query) | Q(country__icontains=query)
        )
    return render(request, "planner/home.html", {"destinations": destinations, "query": query})


def destination_detail(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    return render(request, "planner/destination_detail.html", {"destination": destination})


def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome! Your account is ready.")
            return redirect("trip_list")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})


class TripListView(LoginRequiredMixin, ListView):
    model = Trip
    template_name = "planner/trip_list.html"
    context_object_name = "trips"

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user).select_related("destination")


class TripCreateView(LoginRequiredMixin, CreateView):
    model = Trip
    form_class = TripForm
    template_name = "planner/trip_form.html"
    success_url = reverse_lazy("trip_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, "Trip added.")
        return super().form_valid(form)


class TripOwnerMixin(LoginRequiredMixin):
    """Users can only edit or delete their own trips."""

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)


class TripUpdateView(TripOwnerMixin, UpdateView):
    model = Trip
    form_class = TripForm
    template_name = "planner/trip_form.html"
    success_url = reverse_lazy("trip_list")

    def form_valid(self, form):
        messages.success(self.request, "Trip updated.")
        return super().form_valid(form)


class TripDeleteView(TripOwnerMixin, DeleteView):
    model = Trip
    template_name = "planner/trip_confirm_delete.html"
    success_url = reverse_lazy("trip_list")

    def delete(self, request, *args, **kwargs):
        messages.info(request, "Trip deleted.")
        return super().delete(request, *args, **kwargs)
