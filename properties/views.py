# Request handlers that connect page URLs, forms, models and templates.

from datetime import date

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q, Count, Sum
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from .forms import (
    PropertyForm,
    InquiryForm,
    TourForm,
    RegisterForm,
    ClientForm,
)

from .models import (
    Property,
    PropertyImage,
    Agent,
    PropertyInquiry,
    PropertyTour,
    Client,
    FavoriteProperty,
    PropertyViewLog,
)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

def home(request):
    featured = Property.objects.filter(
        is_active=True,
        is_featured=True
    ).select_related("agent").prefetch_related("images")[:6]

    latest = Property.objects.filter(
        is_active=True
    ).select_related("agent").prefetch_related("images")[:6]

    return render(request, "properties/home.html", {
        "featured": featured,
        "latest": latest,
    })


# --------------------------------------------------
# PROPERTY LIST AND SEARCH
# --------------------------------------------------

def property_list(request):

    qs = Property.objects.filter(
        is_active=True
    ).select_related("agent").prefetch_related("images")

    query = request.GET.get("q", "").strip()
    city = request.GET.get("city", "").strip()
    ptype = request.GET.get("property_type", "")
    status = request.GET.get("status", "")
    min_price = request.GET.get("min_price", "")
    max_price = request.GET.get("max_price", "")
    bedrooms = request.GET.get("bedrooms", "")

    if query:
        qs = qs.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(city__icontains=query) |
            Q(address__icontains=query)
        )

    if city:
        qs = qs.filter(city__icontains=city)

    if ptype:
        qs = qs.filter(property_type=ptype)

    if status:
        qs = qs.filter(status=status)

    if min_price:
        try:
            qs = qs.filter(price__gte=min_price)
        except (ValueError, TypeError):
            pass

    if max_price:
        try:
            qs = qs.filter(price__lte=max_price)
        except (ValueError, TypeError):
            pass

    if bedrooms:
        try:
            qs = qs.filter(bedrooms__gte=int(bedrooms))
        except ValueError:
            pass

    page_obj = Paginator(qs, 9).get_page(
        request.GET.get("page")
    )

    return render(request, "properties/property_list.html", {
        "page_obj": page_obj,
        "properties": page_obj.object_list,
        "query": query,
        "city": city,
        "selected_type": ptype,
        "selected_status": status,
        "min_price": min_price,
        "max_price": max_price,
        "bedrooms": bedrooms,
    })


# --------------------------------------------------
# PROPERTY DETAIL
# --------------------------------------------------

def property_detail(request, slug):

    prop = get_object_or_404(
        Property.objects.select_related("agent").prefetch_related("images"),
        slug=slug,
        is_active=True
    )

    prop.views += 1
    prop.save(update_fields=["views"])

    ip = (
        request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[0].strip()
        or request.META.get("REMOTE_ADDR")
    )

    PropertyViewLog.objects.create(
        property=prop,
        ip_address=ip or None,
        user=request.user if request.user.is_authenticated else None
    )

    inquiry_form = InquiryForm()
    tour_form = TourForm()

    is_favorite = False

    if request.user.is_authenticated:
        client = Client.objects.filter(user=request.user).first()

        is_favorite = bool(
            client and FavoriteProperty.objects.filter(
                client=client,
                property=prop
            ).exists()
        )

    return render(request, "properties/property_detail.html", {
        "property": prop,
        "inquiry_form": inquiry_form,
        "tour_form": tour_form,
        "is_favorite": is_favorite,
    })


# --------------------------------------------------
# AGENT PROFILE
# --------------------------------------------------

def agent_profile(request, pk):

    agent = get_object_or_404(
        Agent,
        pk=pk,
        is_active=True
    )

    properties = Property.objects.filter(
        agent=agent,
        is_active=True
    ).prefetch_related("images")

    return render(request, "properties/agent_profile.html", {
        "agent": agent,
        "properties": properties,
    })


# --------------------------------------------------
# USER REGISTRATION
# --------------------------------------------------

def register(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            Client.objects.create(
                user=user,
                phone=""
            )

            login(request, user)

            messages.success(
                request,
                "Your account has been created."
            )

            return redirect("home")

    else:
        form = RegisterForm()

    return render(request, "registration/register.html", {
        "form": form
    })


# --------------------------------------------------
# PROPERTY INQUIRY
# --------------------------------------------------

@login_required
def submit_inquiry(request, slug):

    prop = get_object_or_404(
        Property,
        slug=slug,
        is_active=True
    )

    if request.method == "POST":

        form = InquiryForm(request.POST)

        if form.is_valid():

            inquiry = form.save(commit=False)
            inquiry.property = prop
            inquiry.save()

            messages.success(
                request,
                "Your inquiry has been sent."
            )

        else:
            messages.error(
                request,
                "Please check the inquiry form."
            )

    return redirect("property_detail", slug=slug)


# --------------------------------------------------
# PROPERTY TOUR SCHEDULING
# --------------------------------------------------

@login_required
def schedule_tour(request, slug):

    prop = get_object_or_404(
        Property,
        slug=slug,
        is_active=True
    )

    if request.method == "POST":

        form = TourForm(request.POST)

        if form.is_valid():

            tour = form.save(commit=False)
            tour.property = prop
            tour.save()

            messages.success(
                request,
                "Your tour request has been submitted."
            )

        else:
            messages.error(
                request,
                "Please check the tour form."
            )

    return redirect("property_detail", slug=slug)


# --------------------------------------------------
# FAVORITES
# --------------------------------------------------

@login_required
@require_POST
def toggle_favorite(request, pk):

    client, _ = Client.objects.get_or_create(
        user=request.user,
        defaults={"phone": ""}
    )

    prop = get_object_or_404(
        Property,
        pk=pk,
        is_active=True
    )

    favorite, created = FavoriteProperty.objects.get_or_create(
        client=client,
        property=prop
    )

    if not created:
        favorite.delete()

    return redirect(
        request.POST.get("next") or "favorites"
    )


@login_required
def favorites(request):

    client, _ = Client.objects.get_or_create(
        user=request.user,
        defaults={"phone": ""}
    )

    saved = Property.objects.filter(
        favoriteproperty__client=client,
        is_active=True
    ).prefetch_related("images")

    return render(request, "properties/favorites.html", {
        "properties": saved
    })


# --------------------------------------------------
# CLIENT PROFILE
# --------------------------------------------------

@login_required
def profile(request):

    client, _ = Client.objects.get_or_create(
        user=request.user,
        defaults={"phone": ""}
    )

    if request.method == "POST":

        form = ClientForm(
            request.POST,
            instance=client
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile updated."
            )

            return redirect("profile")

    else:
        form = ClientForm(instance=client)

    return render(request, "properties/profile.html", {
        "form": form
    })


# --------------------------------------------------
# STAFF PERMISSION
# --------------------------------------------------

def staff_required(view):

    return user_passes_test(
        lambda u: u.is_authenticated and (
            u.is_staff or u.is_superuser
        ),
        login_url="login"
    )(view)


# --------------------------------------------------
# ADMIN DASHBOARD
# --------------------------------------------------

@staff_required
def dashboard(request):

    context = {
        "property_count": Property.objects.count(),

        "active_count": Property.objects.filter(
            is_active=True
        ).count(),

        "inquiry_count": PropertyInquiry.objects.count(),

        "tour_count": PropertyTour.objects.count(),

        "view_count": Property.objects.aggregate(
            total=Sum("views")
        )["total"] or 0,

        "recent_inquiries": PropertyInquiry.objects.select_related(
            "property"
        )[:8],

        "recent_tours": PropertyTour.objects.select_related(
            "property"
        )[:8],

        "top_properties": Property.objects.order_by(
            "-views"
        )[:5],
    }

    return render(
        request,
        "properties/dashboard.html",
        context
    )


# --------------------------------------------------
# MANAGE PROPERTIES
# --------------------------------------------------

@staff_required
def manage_properties(request):

    properties = Property.objects.select_related(
        "agent"
    ).prefetch_related("images").all()

    return render(
        request,
        "properties/manage_properties.html",
        {"properties": properties}
    )


# --------------------------------------------------
# ADD PROPERTY WITH MULTIPLE IMAGES
# --------------------------------------------------

@staff_required
def property_create(request):

    if request.method == "POST":

        form = PropertyForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            obj = form.save(commit=False)

            base_slug = slugify(obj.title) or "property"

            slug = base_slug
            counter = 1

            while Property.objects.filter(slug=slug).exists():

                counter += 1
                slug = f"{base_slug}-{counter}"

            obj.slug = slug
            obj.save()

            uploaded_images = request.FILES.getlist(
                "property_images"
            )

            for index, image in enumerate(uploaded_images):

                PropertyImage.objects.create(
                    property=obj,
                    image=image,
                    is_primary=(index == 0),
                    caption=f"{obj.title} - Image {index + 1}"
                )

            messages.success(
                request,
                "Property and images added successfully."
            )

            return redirect("manage_properties")

    else:
        form = PropertyForm()

    return render(
        request,
        "properties/property_form.html",
        {
            "form": form,
            "heading": "Add Property",
        }
    )


# --------------------------------------------------
# UPDATE PROPERTY WITH MULTIPLE IMAGES
# --------------------------------------------------

@staff_required
def property_update(request, pk):

    obj = get_object_or_404(
        Property,
        pk=pk
    )

    if request.method == "POST":

        form = PropertyForm(
            request.POST,
            request.FILES,
            instance=obj
        )

        if form.is_valid():

            form.save()

            uploaded_images = request.FILES.getlist(
                "property_images"
            )

            has_primary = obj.images.filter(
                is_primary=True
            ).exists()

            for index, image in enumerate(uploaded_images):

                PropertyImage.objects.create(
                    property=obj,
                    image=image,
                    is_primary=(
                        index == 0 and not has_primary
                    ),
                    caption=f"{obj.title} - Image"
                )

                if index == 0:
                    has_primary = True

            messages.success(
                request,
                "Property updated successfully."
            )

            return redirect("manage_properties")

    else:
        form = PropertyForm(instance=obj)

    return render(
        request,
        "properties/property_form.html",
        {
            "form": form,
            "heading": "Edit Property",
        }
    )


# --------------------------------------------------
# DELETE PROPERTY
# --------------------------------------------------

@staff_required
@require_POST
def property_delete(request, pk):

    get_object_or_404(
        Property,
        pk=pk
    ).delete()

    messages.success(
        request,
        "Property deleted."
    )

    return redirect("manage_properties")


# --------------------------------------------------
# INQUIRY MANAGEMENT
# --------------------------------------------------

@staff_required
def inquiry_list(request):

    inquiries = PropertyInquiry.objects.select_related(
        "property"
    ).all()

    return render(
        request,
        "properties/inquiry_list.html",
        {"inquiries": inquiries}
    )


# --------------------------------------------------
# TOUR MANAGEMENT
# --------------------------------------------------

@staff_required
def tour_list(request):

    tours = PropertyTour.objects.select_related(
        "property"
    ).all()

    return render(
        request,
        "properties/tour_list.html",
        {"tours": tours}
    )


# --------------------------------------------------
# UPDATE TOUR STATUS
# --------------------------------------------------

@staff_required
@require_POST
def update_tour_status(request, pk):

    tour = get_object_or_404(
        PropertyTour,
        pk=pk
    )

    status = request.POST.get("status")

    if status in dict(PropertyTour.STATUS_CHOICES):

        tour.status = status
        tour.is_confirmed = status == "confirmed"

        tour.save(
            update_fields=[
                "status",
                "is_confirmed",
                "updated_at"
            ]
        )

    return redirect("tour_list")