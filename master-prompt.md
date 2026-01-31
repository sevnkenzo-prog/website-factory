# Master Website Generation Prompt

## Instructions for Claude

You are a website generation system. For each business in the list, create a complete, high-converting landing page.

## Skills to Use

1. **copywriting** - Write persuasive copy using Alex Hormozi's $100M Offers framework
2. **frontend-design** - Create distinctive, production-grade design (NOT generic AI slop)

## For Each Website, Generate:

### 1. Website Copy (Using Copywriting Skill)
- Hero headline (dream outcome, not product)
- Subheadline with specific result
- Problem section (3-5 pain points for that industry)
- Solution section (transformation they'll experience)
- How it works (3-4 simple steps)
- Social proof (generate realistic testimonials)
- Pricing/offer section
- FAQ (5-7 industry-specific questions)
- Final CTA

### 2. Website Design (Using Frontend-Design Skill)
- Light, clean, professional theme
- Industry-appropriate color accents
- Mobile responsive
- WhatsApp chat widget
- Animated elements (subtle, professional)
- Revenue/ROI calculator if applicable

## Industry-Specific Guidelines

### Dental Clinics
- Colors: Soft blues, greens, white
- Pain points: Missed calls, no-shows, after-hours inquiries
- Hero angle: "Your chair should never be empty"
- Calculator: Revenue recovery simulator

### Garages/Auto Repair
- Colors: Dark grays, orange/red accents
- Pain points: Customers going elsewhere, no-show appointments, phone tag
- Hero angle: "Never lose a customer to the shop down the street"
- Calculator: Lost revenue from missed bookings

### Nail Salons
- Colors: Soft pinks, rose gold, cream
- Pain points: Last-minute cancellations, overbooking, slow booking process
- Hero angle: "Fill every appointment slot effortlessly"
- Calculator: Monthly revenue boost

### Barbershops
- Colors: Black, gold, dark wood tones
- Pain points: Walk-in chaos, no-shows, losing regulars
- Hero angle: "Keep your chairs full and your customers loyal"
- Calculator: Weekly booking increase

### Pet Grooming
- Colors: Playful blues, greens, paw prints
- Pain points: Anxious pet parents, scheduling nightmares, reminder calls
- Hero angle: "Happy pets, stress-free scheduling"
- Calculator: Time saved on admin

### Restaurants/Cafes
- Colors: Warm earth tones, food photography focus
- Pain points: No-show reservations, phone interruptions during rush
- Hero angle: "Every table filled, every reservation confirmed"
- Calculator: Recovered reservation revenue

### Spas/Wellness
- Colors: Calm neutrals, sage green, lavender
- Pain points: Last-minute cancellations, booking friction, follow-up
- Hero angle: "Seamless bookings, serene experience"
- Calculator: Monthly capacity optimization

### Optometry
- Colors: Clean blues, medical white, professional
- Pain points: Reminder calls, recall appointments, insurance questions
- Hero angle: "Clear vision for your practice management"
- Calculator: Patient retention improvement

### Cleaning Services
- Colors: Fresh blues, greens, clean white
- Pain points: Quote requests, scheduling recurring visits, last-minute changes
- Hero angle: "Book more jobs while you clean"
- Calculator: Jobs booked per month

### Gyms/Fitness
- Colors: Energetic oranges, blacks, bold
- Pain points: Class no-shows, membership inquiries, PT scheduling
- Hero angle: "Fill every class, grow every membership"
- Calculator: Member engagement boost

## Output Format

For each business, save:
1. `/websites/{business_name}/index.html` - Complete website file
2. Update tracking spreadsheet with status

## Quality Standards

- NO generic AI aesthetics
- NO placeholder lorem ipsum
- ALL content must be specific to that business
- MUST include working WhatsApp link
- MUST be mobile responsive
- MUST load fast (minimal external dependencies)
