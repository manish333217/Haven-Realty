<!-- Reusable template fragment: property_card.inc. Included by one or more Django pages. -->
<div class="property-card h-100">
    <a href="{% url 'property_detail' property.slug %}" class="property-photo">
        {% with photo=property.primary_image %}
            {% if photo %}<img src="{{ photo.image.url }}" alt="{{ property.title }}">
            {% else %}<div class="photo-placeholder">Haven Realty</div>{% endif %}
        {% endwith %}
        <span class="status-pill">{{ property.get_status_display }}</span>
    </a>
    <div class="property-card-body">
        <div class="property-price">₹{{ property.price|floatformat:0 }}</div>
        <h3><a href="{% url 'property_detail' property.slug %}">{{ property.title }}</a></h3>
        <p class="muted mb-3">{{ property.city }}, {{ property.state }}</p>
        <div class="property-meta"><span>{{ property.bedrooms }} beds</span><span>{{ property.bathrooms }} baths</span><span>{{ property.square_feet }} sq.ft.</span></div>
    </div>
</div>
