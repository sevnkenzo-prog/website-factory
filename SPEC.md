# Website Factory - Complete Specification

## Overview
AI-powered website generation system for small businesses. Generates production-ready landing pages using copywriting and frontend-design skills, then deploys to Vercel.

---

## Feature Backlog

### 🔴 Priority 1: Core Generation (Must Have)

- [ ] **F1.1** Real Claude API Integration
  - Connect to Claude API for actual website generation
  - Use master prompt + industry prompt + business data
  - Stream response to show progress
  - Save generated HTML to business record

- [ ] **F1.2** Skill-Based Generation
  - Invoke /copywriting skill for Hormozi-style copy
  - Invoke /frontend-design skill for distinctive UI
  - Combine outputs into final HTML

- [ ] **F1.3** Batch Generation Queue
  - Process multiple businesses sequentially
  - Show real-time progress for each
  - Handle failures gracefully (retry logic)
  - Log all generation attempts

### 🟡 Priority 2: Enhanced Prompts

- [ ] **F2.1** Advanced Prompt Builder
  - Visual prompt builder UI
  - Drag-and-drop sections
  - Preview variable substitution
  - Save/load prompt templates

- [ ] **F2.2** Industry Templates
  - Pre-built prompts for each industry
  - Color schemes per industry
  - Industry-specific pain points library
  - Testimonial templates per industry

- [ ] **F2.3** A/B Testing Prompts
  - Generate multiple versions
  - Compare outputs side-by-side
  - Track which prompts perform best

### 🟢 Priority 3: Preview & Editing

- [ ] **F3.1** Live Preview Enhancements
  - Mobile/tablet/desktop viewport toggle
  - Responsive preview frame
  - Screenshot capture
  - Share preview link

- [ ] **F3.2** Visual Editor
  - Click-to-edit text on preview
  - Color picker for quick color changes
  - Image upload/replace
  - Section reordering

- [ ] **F3.3** Code Editor Improvements
  - Syntax highlighting (CodeMirror/Monaco)
  - Auto-format HTML
  - Find & replace
  - Undo/redo history

### 🔵 Priority 4: Deployment

- [ ] **F4.1** Real Vercel Integration
  - Actual Vercel API calls
  - Create new projects
  - Deploy HTML files
  - Custom domain support

- [ ] **F4.2** Deployment History
  - Track all deployments
  - Rollback to previous versions
  - Deployment logs
  - SSL status

- [ ] **F4.3** Multi-Platform Deploy
  - Netlify support
  - GitHub Pages support
  - Custom FTP upload
  - ZIP download

### ⚪ Priority 5: Analytics & Reporting

- [ ] **F5.1** Generation Analytics
  - Success/failure rates
  - Average generation time
  - Token usage tracking
  - Cost estimation

- [ ] **F5.2** Client Reporting
  - PDF report generation
  - Website performance metrics
  - Before/after comparisons
  - Export for client presentations

- [ ] **F5.3** Dashboard Widgets
  - Generation activity chart
  - Industry distribution pie chart
  - Status breakdown
  - Recent activity timeline

### 🟣 Priority 6: Business Management

- [ ] **F6.1** Advanced Import
  - Google Sheets integration
  - Airtable sync
  - API endpoint for external tools
  - Bulk edit capabilities

- [ ] **F6.2** Client Portal
  - Shareable review links
  - Client feedback collection
  - Approval workflow
  - Comments on specific sections

- [ ] **F6.3** CRM Features
  - Contact management
  - Email templates
  - Follow-up reminders
  - Deal tracking (lead → sold → deployed)

---

## Technical Architecture

### Data Model
```javascript
Business {
  id: number
  name: string
  industry: enum
  location: string
  phone: string
  email: string
  services: string
  audience: string
  usp: string
  status: 'pending' | 'generating' | 'ready' | 'deployed' | 'failed'
  html: string
  url: string
  versions: Version[]
  created: Date
  updated: Date
}

Version {
  id: number
  html: string
  prompt: string
  created: Date
}

Prompt {
  id: number
  name: string
  type: 'master' | 'industry'
  industry?: string
  content: string
}
```

### File Structure
```
/website-factory
├── /app
│   └── index.html        # Main SPA
├── /websites
│   └── /{business}/
│       └── index.html    # Generated sites
├── /prompts
│   ├── master.md
│   └── /{industry}.md
├── /exports
│   └── /{date}/          # PDF reports, ZIPs
├── businesses.csv
├── tracking.csv
└── SPEC.md               # This file
```

### API Endpoints Needed
- `POST /generate` - Generate website for business
- `POST /deploy` - Deploy to Vercel
- `GET /preview/:id` - Get preview URL
- `POST /import` - Import from CSV/Sheets
- `GET /export/:id` - Export business data

---

## UI Components Needed

### New Pages
- [ ] Analytics Dashboard
- [ ] Prompt Builder
- [ ] Version History
- [ ] Client Portal (separate route)

### New Components
- [ ] ViewportToggle (mobile/tablet/desktop)
- [ ] ProgressBar (generation progress)
- [ ] CodeEditor (with syntax highlighting)
- [ ] ChartWidget (for analytics)
- [ ] PDFExport button
- [ ] ImageUploader
- [ ] ColorPicker
- [ ] DragDropList (for sections)

---

## Implementation Order (Loop Tasks)

When implementing, follow this order:

1. **Session 1**: F1.1 - Claude API Integration
2. **Session 2**: F3.3 - Code Editor with syntax highlighting
3. **Session 3**: F3.1 - Viewport toggle for preview
4. **Session 4**: F5.3 - Dashboard charts
5. **Session 5**: F2.2 - Industry templates
6. **Session 6**: F4.1 - Real Vercel deployment
7. **Session 7**: F6.1 - Google Sheets import
8. **Session 8**: F5.2 - PDF reports

---

## Current Status

✅ Completed:
- Basic app structure with light/dark theme
- Business CRUD operations
- CSV import/export
- Placeholder generation flow
- Preview with iframe
- Basic code editor
- Simulated Vercel deployment

🔄 In Progress:
- None

❌ Blocked:
- None

---

## Notes

- Use localStorage for MVP, consider IndexedDB for larger data
- Keep everything in single HTML file for portability
- Prioritize mobile responsiveness
- Follow Hormozi $100M Offers framework for all copy
- Use frontend-design skill guidelines for all UI work
