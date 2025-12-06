🌍 Spotly — Location-Based Services Web App

A modern, interactive, Gen-Z style geolocation platform built with Django + Leaflet.

🚀 Overview

Spotly is a full-stack Location-Based Services (LBS) web application that allows users to explore places on an interactive map, add new locations, view their own contributions, see real-time GPS position, apply categories, use search, and visualize hotspot areas using heatmaps.

This app is perfect for:
✅ Travel explorers
✅ Local discovery platforms
✅ Campus mapping
✅ Smart city visualization
✅ GIS learning / GeoDjango learners

✨ Key Features
        🗺️ Interactive Map (Leaflet.js)

        Beautiful map with markers

        Click to view place info

        Category-based filtering

        Search bar for quick navigation

===============================================================================

📍 User Location Tracking

        Show your real-time GPS position

        Map auto-centers to your live location

        Floating “Locate Me” button


==============================================================================


🏘️ Add Places (Authenticated Users Only)

        Login users can add any place

Place includes:

Name

        Category

        Latitude / Longitude

        Description

        Auto-fill location from GPS

==============================================================================
⭐ User Dashboard

        Total places

        Total categories

        Last added place

        Beautiful UI cards

==============================================================================

📌 My Places Page

        Shows places added by logged-in user

        Listed with markers on the map

==============================================================================

🔥 Heatmap Layer

        Visualizes high-density locations

        Helpful for hotspot analysis

        Toggle button to switch ON/OFF

==============================================================================

🔐 Authentication System

        Register (name, username, email, password)

        Login / Logout

        Restrict actions:

        Guests → Only view map

        Users → Can add places + see own places

==============================================================================

🧠 Tech Stack

    Backend

        Django

        Django Auth

        SQLite / PostgreSQL

        GeoDjango (optional future upgrade)

    Frontend

        Leaflet.js

        Bootstrap Icons

        HTML, CSS, JS

        AJAX (optional upgrade)

==============================================================================




⚙️ Installation Guide


1. Clone the project
        https://github.com/Pratham-pawar19/Spotly-Location-Bases-Service-App-.git
        cd 

2. Create & activate virtual environment
        python -m venv venv
        venv\Scripts\activate     # Windows

3. Install dependencies
         pip install -r requirements.txt

4. Run migrations
        python manage.py migrate

5. Start development server
        python manage.py runserver

6. Visit app
        http://127.0.0.1:8000/