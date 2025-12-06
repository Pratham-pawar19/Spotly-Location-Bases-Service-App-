# from django import forms
# from django.contrib.gis.geos import Point
# from .models import Place


# class PlaceForm(forms.ModelForm):
#     latitude = forms.FloatField(widget=forms.HiddenInput())
#     longitude = forms.FloatField(widget=forms.HiddenInput())

#     class Meta:
#         model = Place
#         fields = ["name", "category", "description"]

#     def save(self, commit=True):
#         instance = super().save(commit=False)
#         lat = self.cleaned_data["latitude"]
#         lng = self.cleaned_data["longitude"]
#         instance.location = Point(lng, lat)  # longitude first
#         if commit:
#             instance.save()
#         return instance


from django import forms
from django.contrib.gis.geos import Point
from .models import Place


class PlaceForm(forms.ModelForm):
    latitude = forms.FloatField(widget=forms.HiddenInput())
    longitude = forms.FloatField(widget=forms.HiddenInput())

    class Meta:
        model = Place
        fields = ["name", "category", "description"]

    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get("latitude") or not cleaned_data.get("longitude"):
            raise forms.ValidationError("Please select a location on the map.")
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        lat = self.cleaned_data["latitude"]
        lng = self.cleaned_data["longitude"]
        instance.location = Point(lng, lat)  # longitude first
        if commit:
            instance.save()
        return instance
