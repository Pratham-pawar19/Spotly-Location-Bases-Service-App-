from django.shortcuts import render, redirect
from .models import Place
from django.db.models import Count
from .forms import PlaceForm
from django.contrib.gis.geos import GEOSGeometry
from django.core.serializers import serialize
from django.contrib.gis.measure import D
from django.contrib.gis.geos import Point
from .models import Place
from django.http import JsonResponse
from django.db.models import Q
from django.contrib.auth.decorators import login_required


# Create your views here.


def dashboard(request):

    total_palces = Place.objects.count()
    total_categories = Place.objects.values("category").distinct().count()

    last_place_obj = Place.objects.order_by("-created_at").first()
    last_place = last_place_obj.name if last_place_obj else "No data"

    return render(request, "dashboard.html")


@login_required
def add_place(request):
    if request.method == "POST":
        form = PlaceForm(request.POST)
        if form.is_valid():
            place = form.save(commit=False)
            place.created_by = request.user  # 🔥 Save user
            place.save()
            return redirect("dashboard")
    else:
        form = PlaceForm()

    return render(request, "add_place.html", {"form": form})


def map_view(request):
    places = Place.objects.all()

    # Convert queryset → GeoJSON (Leaflet understands GeoJSON)
    geojson = serialize(
        "geojson",
        places,
        geometry_field="location",
        fields=("name", "category", "description"),
    )

    return render(request, "map.html", {"geojson": geojson})


def nearby_places(request):
    if request.method == "POST":
        lat = float(request.POST.get("latitude"))
        lng = float(request.POST.get("longitude"))
        radius = float(request.POST.get("radius"))

        user_location = Point(lng, lat, srid=4326)

        places = Place.objects.filter(
            location__distance_lte=(user_location, D(km=radius))
        )

        data = []
        for p in places:
            data.append(
                {
                    "name": p.name,
                    "category": p.category,
                    "description": p.description,
                    "lat": p.location.y,
                    "lan": p.location.x,
                }
            )

        return JsonResponse({"places": data})

    return render(request, "nearby.html")


def search_view(request):
    category = request.GET.get("category", None)

    if category:
        places = Place.objects.filter(category=category)
    else:
        places = Place.objects.all()

    geojson = serialize(
        "geojson",
        places,
        geometry_field="location",
        fields=("name", "category", "description"),
    )

    return render(request, "map.html", {"geojson": geojson})


@login_required
def my_places(request):
    user_places = Place.objects.filter(created_by=request.user)
    return render(request, "my_places.html", {"places": user_places})


def about(request):
    return render (request,'about.html')