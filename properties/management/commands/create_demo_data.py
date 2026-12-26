# Management command that creates sample agent and property records.
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.text import slugify
from properties.models import Agent, Property

class Command(BaseCommand):
    help = "Create demo agent and property records."

    def handle(self, *args, **options):
        user, _ = User.objects.get_or_create(username="demoagent", defaults={
            "first_name": "Aarav", "last_name": "Sharma", "email": "agent@example.com"
        })
        agent, _ = Agent.objects.get_or_create(user=user, defaults={
            "license_number": "DEMO-AGENT-001", "phone": "9876543210",
            "bio": "Experienced property consultant helping buyers find the right home.",
            "years_experience": 5, "specialties": "Residential, Apartments"
        })
        samples = [
            ("Modern Family Villa", "villa", "for_sale", "Hyderabad", Decimal("12500000"), 4, 4, 2400),
            ("City View Apartment", "apartment", "for_rent", "Hyderabad", Decimal("35000"), 3, 2, 1450),
            ("Green Acres House", "house", "for_sale", "Secunderabad", Decimal("8900000"), 3, 3, 1800),
        ]
        for title, ptype, status, city, price, beds, baths, area in samples:
            slug = slugify(title)
            Property.objects.get_or_create(slug=slug, defaults={
                "title": title, "description": f"Beautiful {ptype} located in {city}. Contact us to arrange a visit.",
                "property_type": ptype, "status": status, "price": price,
                "address": f"Main Road, {city}", "city": city, "state": "Telangana",
                "zip_code": "500001", "country": "India", "bedrooms": beds,
                "bathrooms": baths, "square_feet": area, "features": "Parking, Security, Water",
                "is_featured": True, "agent": agent,
            })
        self.stdout.write(self.style.SUCCESS("Demo data created."))
