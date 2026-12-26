# Automated tests for important property application pages and behavior.
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Property

class PropertyPagesTests(TestCase):
    def setUp(self):
        self.property = Property.objects.create(
            title="Test Home", slug="test-home", description="A test property",
            property_type="house", status="for_sale", price="1000000",
            address="Test Road", city="Hyderabad", state="Telangana",
            zip_code="500001", country="India"
        )

    def test_home_page_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_property_detail_loads(self):
        response = self.client.get(reverse("property_detail", args=[self.property.slug]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Home")

    def test_property_list_loads(self):
        response = self.client.get(reverse("property_list"))
        self.assertEqual(response.status_code, 200)
