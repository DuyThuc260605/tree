# 🎨 UI/UX Visual Guide

## Color Scheme

### Primary Colors
- **Deep Purple:** `#667eea` - Main brand color
- **Violet:** `#764ba2` - Secondary color
- **White:** Background cards

### Decision Colors
- 🟢 **Allow Badge:** `#d4edda` (light green)
  - Text: `#155724` (dark green)
  - Border: `#c3e6cb`

- 🔴 **Deny Badge:** `#f8d7da` (light red)
  - Text: `#721c24` (dark red)
  - Border: `#f5c6cb`

- ⚪ **Neutral:** `#e2e3e5` (light gray)
  - Text: `#383d41` (dark gray)

### Gradient Background
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

---

## Typography

| Element | Font | Size | Weight |
|---------|------|------|--------|
| Main Title | Segoe UI | 2.5em | Bold |
| Card Titles | Segoe UI | 1.5em | 600 |
| Labels | Segoe UI | 0.95em | 600 |
| Body Text | Segoe UI | 0.95em | 400 |
| Buttons | Segoe UI | 0.95em | 600 |

---

## Layout Components

### 1. Header Section
```
┌──────────────────────────────────────┐
│  🔐 AI ACCESS CONTROL SYSTEM         │
│  Research Platform: Rule-based vs AI │
└──────────────────────────────────────┘
```

### 2. Two-Column Grid
```
┌─────────────────────┬─────────────────────┐
│  Left Card (50%)    │  Right Card (50%)   │
│  • Form inputs      │  • Results display  │
│  • Clean spacing    │  • Badges           │
│  • Dropdowns        │  • Feature list     │
└─────────────────────┴─────────────────────┘
```

### 3. Full-Width Card
```
┌─────────────────────────────────────────┐
│  Model Management (Full Width)          │
│  [Tab 1] [Tab 2] [Tab 3] [Tab 4]       │
│  Content area                           │
└─────────────────────────────────────────┘
```

---

## Form Component Details

### Input Field Structure
```
Label (clear, bold)
↓
[Input/Select field with focus state]
  • Border: #e0e0e0 (default)
  • Border: #667eea (focus)
  • Shadow: rgba(102, 126, 234, 0.1)
  • Padding: 10px 12px
  • Border-radius: 6px
```

### Button Styles

**Primary Button** (Main action)
```
Background: linear-gradient(135deg, #667eea, #764ba2)
Color: white
Padding: 12px 20px
Border-radius: 6px
Hover: Lift up 2px + shadow
Cursor: pointer
```

**Secondary Button** (Alternative action)
```
Background: #f0f0f0
Color: #333
Border: 2px solid #ddd
Padding: 12px 20px
Hover: Darken + change border color
```

**Success Button** (Positive action)
```
Background: linear-gradient(135deg, #11998e, #38ef7d)
Color: white
Padding: 12px 20px
Hover: Lift up + green shadow
```

---

## Decision Badge Component

### Visual Structure
```
┌─────────────────────┐
│  STATUS (uppercase) │  ← Background color
│  (confidence: 0.95) │
└─────────────────────┘
```

### Variants

**Allow Badge**
```
┌──────────────────────────────┐
│  ALLOW (confidence: 0.95)    │ ← Green background
│  [Feature importance data]   │
└──────────────────────────────┘
```

**Deny Badge**
```
┌──────────────────────────────┐
│  DENY (confidence: 0.87)     │ ← Red background
│  [Feature importance data]   │
└──────────────────────────────┘
```

---

## Tab Navigation

### Tab Appearance
```
[Active Tab]   [Inactive Tab]   [Inactive Tab]
    ↓                               ↓
    ═════════════════════════════════════════
    │                               │
    ↓                               ↓
 Border color:        Border color:
 #667eea              transparent
 Text color:          Text color:
 #667eea              #999
```

### Tab Switching Animation
- Fade in/out content: 0.3s
- No page reload needed
- Active indicator below tab

---

## Result Display Section

### Structure
```
┌─ Result Box ─────────────────────┐
│ Border-left: 4px #667eea         │
│ Background: #f8f9fa              │
│ Padding: 15px                    │
│                                  │
│ 🔍 Rule-based Decision           │
│ [ALLOW badge]                    │
│                                  │
│ 🤖 AI Decision                   │
│ [ALLOW badge] (confidence: 0.95) │
│                                  │
│ 🎯 Top Influencing Features      │
│ • role_user (45%)                │
│ • session_state_valid (30%)      │
│ • endpoint_api_data (15%)        │
│                                  │
└──────────────────────────────────┘
```

---

## Feature List Component

### Structure
```
◆ feature_name ─────────────────► [importance percentage]
  └ Light gray background
  └ Left border: 3px #667eea
  └ Padding: 8px 12px
  └ Margin: 5px 0
  └ Border-radius: 4px
```

### Example
```
◆ role_user ────────────────────► [45%]
◆ session_state_valid ──────────► [30%]
◆ endpoint_api_data ────────────► [15%]
◆ method_GET ───────────────────► [10%]
```

---

## Data Table Component

### Structure
```
┌─────┬──────────┬─────────┬────────────┬─────────┬──────┐
│Role │Endpoint  │ Method  │  Session   │  Label  │Rule/AI
├─────┼──────────┼─────────┼────────────┼─────────┼──────┤
│user │/api/data │  GET    │   valid    │ ALLOW   │ A I  │
│admin│/admin    │  POST   │  expired   │  DENY   │ D    │
└─────┴──────────┴─────────┴────────────┴─────────┴──────┘
```

### Row Styling
- Border-bottom: 1px #eee
- Hover: Light background change
- Responsive: Stack columns on mobile

---

## Loading States

### Loading Spinner
```css
/* Animated rotation */
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

Border: 2px solid #f3f3f3
Border-top: 2px solid #667eea
```

### Button Loading
```
[Normal State]
🚀 Train New Model

↓ (on click)

[Loading State]
⟳ Training...

↓ (complete)

[Normal State]
🚀 Train New Model
```

---

## Responsive Breakpoints

### Mobile (< 768px)
```
Single column layout
┌───────────────────┐
│  Form              │
├───────────────────┤
│  Results           │
├───────────────────┤
│  Model Management  │
└───────────────────┘
```

### Tablet (768px - 1024px)
```
Two column layout (as designed)
┌──────────┬──────────┐
│  Form    │ Results  │
├──────────┴──────────┤
│  Model Management   │
└─────────────────────┘
```

### Desktop (> 1024px)
```
Full layout with optimized spacing
┌──────────┬──────────┐
│  Form    │ Results  │
├──────────┴──────────┤
│  Model Management   │
└─────────────────────┘
```

---

## Animation Details

### Card Hover
```css
Transform: translateY(-5px);
Box-shadow: 0 12px 48px rgba(0,0,0,0.15);
Transition: 0.3s ease;
```

### Button Hover
```css
Transform: translateY(-2px);
Box-shadow: 0 6px 20px rgba(color, 0.4);
Transition: 0.3s ease;
```

### Focus States
```css
Outline: none;
Border-color: #667eea;
Box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
```

---

## Notification System

### Alert Box Structure
```
┌─ Alert ──────────────────────────┐
│ Background: #d4edda (success)    │
│            or #f8d7da (error)    │
│ Border: 1px solid #c3e6cb        │
│ Padding: 12px 15px               │
│ Border-radius: 6px               │
│                                  │
│ ✓ Message text                   │
│                                  │
│ Auto-dismiss: 5 seconds          │
└──────────────────────────────────┘
```

### Types
- **Success:** Green background, checkmark
- **Error:** Red background, exclamation
- **Info:** Gray background, info icon

---

## Accessibility Features

✅ **Keyboard Navigation**
- Tab through all interactive elements
- Enter/Space to activate buttons
- Arrow keys in dropdowns

✅ **Color Contrast**
- All text meets WCAG AA standards
- Not relying on color alone
- Badge icons + text

✅ **Focus Indicators**
- Clear focus states on inputs
- Visible button focus
- Tab order logical

✅ **Responsive**
- Touch targets ≥ 44px (mobile)
- Readable on all screen sizes
- Orientations supported

---

## Mobile-Specific Adjustments

```css
/* Input fields expand to full width */
input[type="text"], select {
  width: 100%;
}

/* Buttons stack vertically */
.controls {
  grid-template-columns: 1fr;
}

/* Cards reduce padding on mobile */
.card {
  padding: 20px;  /* vs 25px desktop */
}

/* Font sizes increase slightly */
label {
  font-size: 1em;  /* vs 0.95em desktop */
}
```

---

## Dark Mode Ready (Future)

Current design works as light theme. Future dark mode would:
- Invert background colors
- Adjust text colors
- Maintain contrast ratios
- Use same component structure

---

## Print Styles (Optional)

```css
@media print {
  background: white;
  box-shadow: none;
  border: 1px solid #ddd;
  color: #000;
}
```

---

## Performance Optimization

✅ **CSS**
- No external stylesheets
- Minimal selectors
- Hardware-accelerated transforms
- Efficient grid/flexbox

✅ **JavaScript**
- Vanilla JS (no framework)
- Event delegation
- Minimal DOM manipulation
- Async fetch requests

✅ **Images**
- SVG icons (scalable)
- No image files
- Pure CSS animations
- Emoji for visual interest

---

## Browser Rendering

- **Paint:** Minimal repaints on interaction
- **Layout:** Grid/flexbox calculated once
- **Composite:** Transforms use compositing
- **FPS:** 60fps animations (transform + opacity)

---

## Summary

The UI is:
- 🎨 **Beautiful:** Modern gradient design
- ♿ **Accessible:** WCAG AA compliant
- 📱 **Responsive:** Mobile to desktop
- ⚡ **Fast:** Minimal dependencies
- 🎯 **Intuitive:** Clear information hierarchy
- 🎭 **Polished:** Animations & transitions

**Result:** Professional, modern research platform UI! 🌟

---

**Design System Version:** 1.0  
**Last Updated:** February 25, 2026
