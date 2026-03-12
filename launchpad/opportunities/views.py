from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import OpportunityForm
from .models import Opportunity


def dashboard(request):
    opportunities = Opportunity.objects.all()

    company = request.GET.get("company", "").strip()
    role = request.GET.get("role", "").strip()
    deadline = request.GET.get("deadline", "").strip()

    if company:
        opportunities = opportunities.filter(company__icontains=company)
    if role:
        opportunities = opportunities.filter(role__icontains=role)
    if deadline:
        opportunities = opportunities.filter(deadline=deadline)

    opportunities = opportunities.order_by("deadline", "-created_at")

    context = {
        "opportunities": opportunities,
        "filters": {"company": company, "role": role, "deadline": deadline},
        "today": timezone.now().date(),
    }
    return render(request, "dashboard.html", context)


def add_opportunity(request):
    if request.method == "POST":
        form = OpportunityForm(request.POST)
        if form.is_valid():
            opportunity = Opportunity.objects.create(
                company=form.cleaned_data["company"],
                role=form.cleaned_data["role"],
                eligibility=form.cleaned_data.get("eligibility") or "Not specified",
                deadline=form.cleaned_data["deadline"],
                link=form.cleaned_data.get("link") or "",
            )
            return redirect("opportunity_detail", pk=opportunity.pk)
    else:
        form = OpportunityForm()

    return render(request, "add_opportunity.html", {"form": form})


def opportunity_detail(request, pk: int):
    opportunity = get_object_or_404(Opportunity, pk=pk)
    return render(request, "opportunity_detail.html", {"opportunity": opportunity})
