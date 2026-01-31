#!/usr/bin/env python3
"""
Website Factory - Automated Website Generator
Reads businesses from CSV, generates websites, tracks in spreadsheet
"""

import csv
import os
import json
from datetime import datetime
from pathlib import Path

# Configuration
BASE_DIR = Path("/Users/clawd/Desktop/website-factory")
BUSINESSES_CSV = BASE_DIR / "businesses.csv"
WEBSITES_DIR = BASE_DIR / "websites"
TRACKING_CSV = BASE_DIR / "tracking.csv"
PROMPTS_DIR = BASE_DIR / "prompts"

# Industry color schemes
INDUSTRY_COLORS = {
    "dental": {
        "primary": "#25D366",
        "secondary": "#059669",
        "accent": "#dcfce7",
        "text": "#0f172a",
        "bg": "#ffffff"
    },
    "garage": {
        "primary": "#f97316",
        "secondary": "#ea580c",
        "accent": "#ffedd5",
        "text": "#1c1917",
        "bg": "#ffffff"
    },
    "nail_salon": {
        "primary": "#ec4899",
        "secondary": "#db2777",
        "accent": "#fce7f3",
        "text": "#1f2937",
        "bg": "#fffbfc"
    },
    "barbershop": {
        "primary": "#d4a574",
        "secondary": "#92653c",
        "accent": "#1a1a1a",
        "text": "#ffffff",
        "bg": "#0a0a0a"
    },
    "pet_grooming": {
        "primary": "#06b6d4",
        "secondary": "#0891b2",
        "accent": "#cffafe",
        "text": "#164e63",
        "bg": "#ffffff"
    },
    "restaurant": {
        "primary": "#dc2626",
        "secondary": "#b91c1c",
        "accent": "#fef2f2",
        "text": "#1c1917",
        "bg": "#fffaf5"
    },
    "spa": {
        "primary": "#8b5cf6",
        "secondary": "#7c3aed",
        "accent": "#ede9fe",
        "text": "#1e1b4b",
        "bg": "#fdfcff"
    },
    "optometry": {
        "primary": "#3b82f6",
        "secondary": "#2563eb",
        "accent": "#dbeafe",
        "text": "#1e3a5f",
        "bg": "#ffffff"
    },
    "cleaning": {
        "primary": "#10b981",
        "secondary": "#059669",
        "accent": "#d1fae5",
        "text": "#064e3b",
        "bg": "#ffffff"
    },
    "gym": {
        "primary": "#ef4444",
        "secondary": "#dc2626",
        "accent": "#fef2f2",
        "text": "#1f2937",
        "bg": "#ffffff"
    }
}

# Industry-specific content
INDUSTRY_CONTENT = {
    "dental": {
        "emoji": "🦷",
        "hero": "Your Chair Should Never Be Empty Again",
        "pain_points": [
            ("📞", "Missed Calls", "Patients call during procedures. By the time you're free, they've booked elsewhere."),
            ("👻", "No-Shows", "Empty chairs don't pay rent. Each no-show costs €150-€400."),
            ("🌙", "After-Hours", "40% of bookings happen when you're closed."),
            ("😩", "Overwhelmed Staff", "Receptionists drowning in repetitive calls."),
            ("📉", "Lost Recalls", "6-month checkups forgotten. Patients drift away.")
        ],
        "stats": [("€50K+", "Lost yearly to no-shows"), ("67%", "Choose first responder"), ("40%", "Book after hours")]
    },
    "garage": {
        "emoji": "🔧",
        "hero": "Never Lose a Customer to the Shop Down the Street",
        "pain_points": [
            ("📞", "Missed Calls", "Hands covered in grease. Phone keeps ringing. Customers give up."),
            ("📅", "Scheduling Chaos", "Double bookings, no-shows, last-minute changes."),
            ("💬", "Quote Requests", "Endless back-and-forth on pricing and availability."),
            ("🌙", "After-Hours", "Breakdowns don't wait for business hours."),
            ("🔄", "Service Reminders", "Oil changes and inspections forgotten.")
        ],
        "stats": [("35%", "Calls go unanswered"), ("€30K+", "Lost to missed bookings"), ("60%", "Want instant quotes")]
    },
    "nail_salon": {
        "emoji": "💅",
        "hero": "Fill Every Appointment Slot Effortlessly",
        "pain_points": [
            ("❌", "Last-Minute Cancels", "Empty slots that could have been filled."),
            ("📱", "Booking Friction", "Clients hate calling. They want to text."),
            ("⏰", "No-Shows", "Prepared stations, wasted time, lost revenue."),
            ("🔄", "Rebooking", "Clients forget to schedule their next appointment."),
            ("💬", "Service Questions", "Endless DMs about prices and availability.")
        ],
        "stats": [("25%", "Appointments cancel"), ("€20K+", "Lost to no-shows"), ("80%", "Prefer text booking")]
    },
    "barbershop": {
        "emoji": "💈",
        "hero": "Keep Your Chairs Full and Your Customers Loyal",
        "pain_points": [
            ("🚶", "Walk-in Chaos", "Unpredictable flow. Some hours packed, others empty."),
            ("👻", "No-Shows", "Regulars forget. New clients don't show."),
            ("📞", "Phone Interrupts", "Mid-haircut calls break your flow."),
            ("📅", "Booking Hassle", "Clients want easy scheduling, not phone tag."),
            ("🔄", "Lost Regulars", "Without reminders, they try other shops.")
        ],
        "stats": [("30%", "Walk-ins leave if busy"), ("€25K+", "Lost to no-shows"), ("4 weeks", "Average between visits")]
    },
    "pet_grooming": {
        "emoji": "🐕",
        "hero": "Happy Pets, Stress-Free Scheduling",
        "pain_points": [
            ("😰", "Anxious Owners", "Pet parents worry. They need reassurance."),
            ("📅", "Complex Booking", "Different services, sizes, breeds = confusion."),
            ("🔔", "Reminder Calls", "Hours spent calling about appointments."),
            ("📸", "Updates", "Owners want photos and progress updates."),
            ("🔄", "Rebooking", "Regular grooming schedules forgotten.")
        ],
        "stats": [("6-8 weeks", "Ideal grooming cycle"), ("40%", "Forget to rebook"), ("90%", "Want text updates")]
    },
    "restaurant": {
        "emoji": "🍽️",
        "hero": "Every Table Filled, Every Reservation Confirmed",
        "pain_points": [
            ("👻", "No-Show Tables", "Reserved tables sitting empty on busy nights."),
            ("📞", "Rush Hour Calls", "Phone ringing during service chaos."),
            ("❓", "Menu Questions", "Dietary restrictions, specials, hours—endless asks."),
            ("📅", "Large Parties", "Group bookings need coordination."),
            ("⭐", "Review Follow-up", "Missing chances to get 5-star reviews.")
        ],
        "stats": [("20%", "Reservations no-show"), ("€40K+", "Lost annually"), ("70%", "Prefer online booking")]
    },
    "spa": {
        "emoji": "🧘",
        "hero": "Seamless Bookings, Serene Experience",
        "pain_points": [
            ("❌", "Last-Minute Cancels", "Therapists left idle, revenue lost."),
            ("💆", "Service Matching", "Clients unsure which treatment they need."),
            ("📅", "Complex Scheduling", "Multiple services, packages, add-ons."),
            ("🎁", "Gift Vouchers", "Manual tracking and redemption hassles."),
            ("🔄", "Rebooking", "Wellness routines need regular visits.")
        ],
        "stats": [("30%", "Cancel within 24hrs"), ("€35K+", "Lost to cancellations"), ("85%", "Want easy rebooking")]
    },
    "optometry": {
        "emoji": "👁️",
        "hero": "Clear Vision for Your Practice Management",
        "pain_points": [
            ("📞", "Recall Calls", "Annual exams need reminders. Staff spends hours."),
            ("❓", "Insurance Questions", "Coverage questions before every visit."),
            ("📅", "Appointment Prep", "Patients need instructions beforehand."),
            ("🔄", "Contact Reorders", "Prescription refills and reorders."),
            ("👨‍👩‍👧", "Family Scheduling", "Coordinating multiple family members.")
        ],
        "stats": [("40%", "Skip annual exams"), ("€45K+", "Lost to missed recalls"), ("3hrs/day", "On reminder calls")]
    },
    "cleaning": {
        "emoji": "🧹",
        "hero": "Book More Jobs While You Clean",
        "pain_points": [
            ("📞", "Quote Requests", "Can't answer calls while cleaning."),
            ("📅", "Recurring Schedules", "Weekly/monthly clients need management."),
            ("🔄", "Last-Minute Changes", "Cancellations and rescheduling chaos."),
            ("💬", "Service Questions", "What's included? How long? Price?"),
            ("⭐", "Reviews", "Happy clients forget to leave feedback.")
        ],
        "stats": [("50%", "Leads lost to slow response"), ("€30K+", "In missed bookings"), ("80%", "Want instant quotes")]
    },
    "gym": {
        "emoji": "💪",
        "hero": "Fill Every Class, Grow Every Membership",
        "pain_points": [
            ("🏃", "Class No-Shows", "Reserved spots that go unused."),
            ("❓", "Membership Questions", "Pricing, facilities, hours—constant inquiries."),
            ("📅", "PT Scheduling", "Personal training bookings are complex."),
            ("🔄", "Member Retention", "Inactive members drift away silently."),
            ("💬", "Motivation", "Members need engagement to stay committed.")
        ],
        "stats": [("25%", "Class no-show rate"), ("50%", "Quit within 6 months"), ("€500+", "Cost to acquire member")]
    }
}


def load_businesses():
    """Load businesses from CSV file"""
    businesses = []
    with open(BUSINESSES_CSV, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            businesses.append(row)
    return businesses


def generate_prompt_for_business(business):
    """Generate a Claude prompt for a specific business"""
    industry = business['industry']
    content = INDUSTRY_CONTENT.get(industry, INDUSTRY_CONTENT['dental'])
    colors = INDUSTRY_COLORS.get(industry, INDUSTRY_COLORS['dental'])

    prompt = f"""
Generate a complete, production-ready landing page for this business:

## Business Details
- **Name:** {business['business_name']}
- **Industry:** {business['industry']}
- **Location:** {business['location']}
- **Phone:** {business['phone']}
- **Email:** {business['email']}
- **Services:** {business['services']}
- **Target Audience:** {business['target_audience']}
- **Unique Selling Point:** {business['unique_selling_point']}

## Design Requirements
- **Primary Color:** {colors['primary']}
- **Secondary Color:** {colors['secondary']}
- **Accent Color:** {colors['accent']}
- **Text Color:** {colors['text']}
- **Background:** {colors['bg']}
- **Emoji/Icon:** {content['emoji']}

## Content Requirements
- **Hero Headline:** Adapt "{content['hero']}" for {business['business_name']}
- **Pain Points to Address:** {json.dumps(content['pain_points'])}
- **Stats to Include:** {json.dumps(content['stats'])}

## Technical Requirements
1. Single HTML file with embedded CSS and JS
2. Mobile responsive
3. WhatsApp chat widget linking to {business['phone']}
4. Smooth scroll animations
5. Interactive FAQ accordion
6. Light, professional theme
7. Fast loading (minimal dependencies, only Google Fonts)

## Sections Required
1. Hero with headline, subheadline, CTA
2. Stats bar
3. Problem section (pain points)
4. Solution section (benefits)
5. How it works (3-4 steps)
6. Pricing (if applicable) or CTA section
7. Testimonials (generate 3 realistic ones)
8. Guarantee section
9. FAQ (5-7 questions)
10. Final CTA
11. Footer with contact info

Output ONLY the complete HTML code, no explanations.
"""
    return prompt


def init_tracking_csv():
    """Initialize tracking spreadsheet"""
    if not TRACKING_CSV.exists():
        with open(TRACKING_CSV, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                'business_name',
                'industry',
                'location',
                'status',
                'website_path',
                'created_at',
                'file_size_kb',
                'notes'
            ])


def update_tracking(business, status, website_path=None, notes=""):
    """Update tracking spreadsheet"""
    rows = []
    updated = False

    # Read existing rows
    if TRACKING_CSV.exists():
        with open(TRACKING_CSV, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row['business_name'] == business['business_name']:
                    row['status'] = status
                    row['website_path'] = website_path or ""
                    row['created_at'] = datetime.now().strftime("%Y-%m-%d %H:%M")
                    if website_path and Path(website_path).exists():
                        row['file_size_kb'] = round(Path(website_path).stat().st_size / 1024, 1)
                    row['notes'] = notes
                    updated = True
                rows.append(row)

    # Add new row if not updated
    if not updated:
        rows.append({
            'business_name': business['business_name'],
            'industry': business['industry'],
            'location': business['location'],
            'status': status,
            'website_path': website_path or "",
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'file_size_kb': "",
            'notes': notes
        })

    # Write back
    with open(TRACKING_CSV, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'business_name', 'industry', 'location', 'status',
            'website_path', 'created_at', 'file_size_kb', 'notes'
        ])
        writer.writeheader()
        writer.writerows(rows)


def save_prompt(business, prompt):
    """Save generated prompt for reference"""
    PROMPTS_DIR.mkdir(exist_ok=True)
    safe_name = business['business_name'].lower().replace(' ', '_')
    prompt_path = PROMPTS_DIR / f"{safe_name}_prompt.md"
    with open(prompt_path, 'w') as f:
        f.write(prompt)
    return prompt_path


def main():
    """Main execution"""
    print("=" * 60)
    print("🏭 WEBSITE FACTORY - Automated Website Generator")
    print("=" * 60)

    # Setup directories
    WEBSITES_DIR.mkdir(exist_ok=True)
    PROMPTS_DIR.mkdir(exist_ok=True)
    init_tracking_csv()

    # Load businesses
    businesses = load_businesses()
    print(f"\n📋 Loaded {len(businesses)} businesses from CSV\n")

    # Process each business
    for i, business in enumerate(businesses, 1):
        print(f"[{i}/{len(businesses)}] Processing: {business['business_name']}")
        print(f"    Industry: {business['industry']}")
        print(f"    Location: {business['location']}")

        # Generate prompt
        prompt = generate_prompt_for_business(business)
        prompt_path = save_prompt(business, prompt)
        print(f"    ✅ Prompt saved: {prompt_path.name}")

        # Create website directory
        safe_name = business['business_name'].lower().replace(' ', '_')
        website_dir = WEBSITES_DIR / safe_name
        website_dir.mkdir(exist_ok=True)
        website_path = website_dir / "index.html"

        # Update tracking as "pending"
        update_tracking(business, "prompt_ready", str(website_path))
        print(f"    📁 Website folder: {website_dir}")
        print()

    print("=" * 60)
    print("✅ PROMPTS GENERATED FOR ALL BUSINESSES")
    print("=" * 60)
    print(f"\n📂 Prompts saved to: {PROMPTS_DIR}")
    print(f"📊 Tracking file: {TRACKING_CSV}")
    print(f"\n🚀 Next step: Run Claude on each prompt to generate websites")
    print("   Use: claude < prompts/business_name_prompt.md > websites/business_name/index.html")


if __name__ == "__main__":
    main()
