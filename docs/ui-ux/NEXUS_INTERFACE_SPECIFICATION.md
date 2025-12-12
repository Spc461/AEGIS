# AEGIS Nexus Interface - UI/UX Specification

## Table of Contents
1. [Overview](#overview)
2. [Visual Design System](#visual-design-system)
3. [Layout Architecture](#layout-architecture)
4. [Component Specifications](#component-specifications)
5. [Interaction Patterns](#interaction-patterns)
6. [Animation & Motion Design](#animation--motion-design)
7. [Accessibility](#accessibility)

---

## Overview

The **Nexus Interface** is the primary user interface for AEGIS. It is a single, borderless workspace that replaces traditional windowing systems with a fluid, panel-based layout. Every element is designed to maximize information density while maintaining intuitive usability.

### Design Principles

1. **Information at a Glance:** Use color, motion, and position to convey status instantly
2. **Zero Friction:** Every action should be discoverable and executable in 1-2 clicks
3. **Immersive Flow:** Users should feel "in the zone," not fighting the interface
4. **Cinematic Quality:** Every element should feel polished and high-end

---

## Visual Design System

### Color Palette

#### Base Colors
```css
/* Dark Theme - Primary */
--bg-primary: #0a0a0f;        /* Near-black background */
--bg-secondary: #14141f;      /* Slightly lighter for panels */
--bg-tertiary: #1e1e2e;       /* Hover states */
--bg-overlay: rgba(10, 10, 15, 0.95);  /* Modal backgrounds */

/* Grid Pattern */
--grid-color: rgba(0, 217, 255, 0.05);  /* Subtle hexagonal grid */
```

#### Semantic Colors
```css
/* Primary - Data Flow & Neutral */
--primary-base: #00d9ff;
--primary-glow: rgba(0, 217, 255, 0.6);
--primary-dim: #0088aa;

/* Secondary - Warnings & In-Progress */
--secondary-base: #ff9500;
--secondary-glow: rgba(255, 149, 0, 0.6);
--secondary-dim: #cc7700;

/* Tertiary - Compromises & Critical */
--tertiary-base: #ff0055;
--tertiary-glow: rgba(255, 0, 85, 0.6);
--tertiary-dim: #cc0044;

/* Success - Exploits & Established Connections */
--success-base: #00ff88;
--success-glow: rgba(0, 255, 136, 0.6);
--success-dim: #00cc6a;

/* Neutral - UI Elements */
--text-primary: #e0e0e0;
--text-secondary: #a0a0a0;
--text-tertiary: #606060;
```

### Typography

#### Font Stack
```css
/* Primary Monospace - Code & Terminal */
--font-mono: 'AEGIS Mono', 'Fira Code', 'JetBrains Mono', 'Cascadia Code', monospace;

/* Secondary Sans - Labels & UI */
--font-ui: 'AEGIS Sans', 'Inter', 'Segoe UI', 'Roboto', sans-serif;
```

#### Type Scale
```css
--text-xs: 0.75rem;   /* 12px - Metadata */
--text-sm: 0.875rem;  /* 14px - Secondary text */
--text-md: 1rem;      /* 16px - Body text */
--text-lg: 1.125rem;  /* 18px - Headings */
--text-xl: 1.25rem;   /* 20px - Panel titles */
--text-2xl: 1.5rem;   /* 24px - Major sections */
--text-3xl: 2rem;     /* 32px - Hero text */
```

#### Text Effects
- **Glow Effect:** Text-shadow with semantic colors for active elements
- **Pulse Animation:** Subtle opacity changes for real-time data
- **Fade-in:** 200ms fade for new content

### Spacing System

```css
--space-xs: 0.25rem;   /* 4px */
--space-sm: 0.5rem;    /* 8px */
--space-md: 1rem;      /* 16px */
--space-lg: 1.5rem;    /* 24px */
--space-xl: 2rem;      /* 32px */
--space-2xl: 3rem;     /* 48px */
```

### Border Radius

```css
--radius-sm: 2px;
--radius-md: 4px;
--radius-lg: 8px;
--radius-xl: 12px;
--radius-full: 9999px;
```

### Shadows & Elevation

```css
/* Subtle depth */
--shadow-sm: 0 2px 4px rgba(0, 0, 0, 0.3);

/* Panel elevation */
--shadow-md: 0 4px 8px rgba(0, 0, 0, 0.4);

/* Modal/overlay */
--shadow-lg: 0 8px 16px rgba(0, 0, 0, 0.5);

/* Glow effects */
--glow-primary: 0 0 10px var(--primary-glow);
--glow-success: 0 0 10px var(--success-glow);
--glow-warning: 0 0 10px var(--secondary-glow);
--glow-critical: 0 0 10px var(--tertiary-glow);
```

---

## Layout Architecture

### Screen Divisions

The Nexus interface is divided into five primary regions:

```
┌────────────────────────────────────────────────────────────┐
│  Top Bar (48px)                                            │
│  [AEGIS Logo] [Workspace] [Status Indicators] [User Menu] │
├──────────┬──────────────────────────────────┬──────────────┤
│          │                                  │              │
│  Forge   │        Orpheus Map               │    Argus     │
│  (Left)  │        (Center - 3D)             │   (Right)    │
│  280px   │        (Flexible)                │    320px     │
│          │                                  │              │
│  Sidebar │                                  │   Sidebar    │
│          │                                  │              │
├──────────┴──────────────────────────────────┴──────────────┤
│  Ghost Terminal (Bottom Panel - 200px)                     │
│  [Prompt] [Autocomplete] [Session Tabs]                    │
└────────────────────────────────────────────────────────────┘
```

### Responsive Behavior

- **Minimum Resolution:** 1920x1080
- **Recommended:** 2560x1440 or higher
- **Panels:** Collapsible via hotkeys or click-drag
- **Multi-Monitor:** Orpheus map can span multiple displays

### Panel System

All panels are built on a unified system:

```typescript
interface Panel {
  id: string;
  title: string;
  icon: string;
  position: 'left' | 'right' | 'bottom' | 'floating';
  defaultWidth?: number;
  defaultHeight?: number;
  minWidth?: number;
  minHeight?: number;
  collapsible: boolean;
  resizable: boolean;
  closable: boolean;
  persistent: boolean;  // Saves state on close
}
```

---

## Component Specifications

### 1. Top Bar

The top bar provides global context and controls.

#### Left Section
- **AEGIS Logo:** Animated glow effect, click to return to home view
- **Workspace Selector:** Dropdown showing current workspace with switch capability

#### Center Section
- **Global Status:** Connection quality indicator
- **Time & Date:** Current engagement time elapsed

#### Right Section
- **Active Alerts Count:** Badge with number of unread alerts
- **C2 Status Indicator:** Pulsing dot (green = connected, red = disconnected)
- **Resource Monitor:** CPU/Memory graph (mini)
- **User Menu:** Avatar with dropdown (settings, logout, help)

#### Styling
```css
.top-bar {
  height: 48px;
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--primary-base);
  box-shadow: var(--shadow-md);
  backdrop-filter: blur(10px);
}
```

### 2. Panel Headers

All panels share a consistent header design:

```html
<div class="panel-header">
  <div class="panel-icon">[Icon]</div>
  <div class="panel-title">Panel Name</div>
  <div class="panel-actions">
    <button class="btn-icon" title="Settings">⚙</button>
    <button class="btn-icon" title="Collapse">−</button>
    <button class="btn-icon" title="Close">×</button>
  </div>
</div>
```

#### Styling
```css
.panel-header {
  height: 40px;
  padding: 0 var(--space-md);
  background: var(--bg-tertiary);
  border-bottom: 1px solid var(--primary-dim);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.panel-title {
  font-family: var(--font-ui);
  font-size: var(--text-lg);
  font-weight: 600;
  color: var(--primary-base);
  text-shadow: var(--glow-primary);
}
```

### 3. Buttons & Controls

#### Primary Button
```css
.btn-primary {
  background: linear-gradient(135deg, var(--primary-base), var(--primary-dim));
  color: var(--bg-primary);
  border: none;
  padding: var(--space-sm) var(--space-lg);
  border-radius: var(--radius-md);
  font-family: var(--font-ui);
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: var(--glow-primary);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: var(--glow-primary), var(--shadow-md);
}

.btn-primary:active {
  transform: translateY(0);
}
```

#### Icon Button
```css
.btn-icon {
  width: 32px;
  height: 32px;
  background: transparent;
  border: 1px solid var(--primary-dim);
  border-radius: var(--radius-sm);
  color: var(--primary-base);
  cursor: pointer;
  transition: all 0.15s ease;
}

.btn-icon:hover {
  background: var(--bg-tertiary);
  border-color: var(--primary-base);
  box-shadow: var(--glow-primary);
}
```

#### Toggle Switch
For enable/disable states (e.g., auto-scan, alert notifications):

```css
.toggle-switch {
  width: 48px;
  height: 24px;
  background: var(--bg-tertiary);
  border: 1px solid var(--primary-dim);
  border-radius: var(--radius-full);
  position: relative;
  cursor: pointer;
  transition: all 0.3s ease;
}

.toggle-switch.active {
  background: var(--primary-base);
  box-shadow: var(--glow-primary);
}

.toggle-switch::after {
  content: '';
  width: 18px;
  height: 18px;
  background: var(--text-primary);
  border-radius: 50%;
  position: absolute;
  top: 2px;
  left: 2px;
  transition: all 0.3s ease;
}

.toggle-switch.active::after {
  left: 26px;
}
```

### 4. Input Fields

#### Text Input
```css
.input-text {
  width: 100%;
  padding: var(--space-sm) var(--space-md);
  background: var(--bg-primary);
  border: 1px solid var(--primary-dim);
  border-radius: var(--radius-md);
  color: var(--text-primary);
  font-family: var(--font-mono);
  font-size: var(--text-md);
  transition: all 0.2s ease;
}

.input-text:focus {
  outline: none;
  border-color: var(--primary-base);
  box-shadow: var(--glow-primary);
}

.input-text::placeholder {
  color: var(--text-tertiary);
}
```

#### Search Bar
Special styling for search inputs with icon:

```html
<div class="search-bar">
  <svg class="search-icon">🔍</svg>
  <input type="text" placeholder="Search tools, exploits, hosts..." />
  <button class="clear-btn">×</button>
</div>
```

### 5. Context Menus

Right-click menus with glass-morphism effect:

```css
.context-menu {
  min-width: 200px;
  background: var(--bg-overlay);
  backdrop-filter: blur(20px);
  border: 1px solid var(--primary-dim);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  padding: var(--space-sm);
  animation: fadeIn 0.15s ease;
}

.context-menu-item {
  padding: var(--space-sm) var(--space-md);
  color: var(--text-primary);
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition: all 0.15s ease;
  display: flex;
  align-items: center;
  gap: var(--space-sm);
}

.context-menu-item:hover {
  background: var(--bg-tertiary);
  color: var(--primary-base);
  text-shadow: var(--glow-primary);
}

.context-menu-divider {
  height: 1px;
  background: var(--primary-dim);
  margin: var(--space-xs) 0;
}
```

### 6. Tooltips

Hover tooltips with delayed appearance:

```css
.tooltip {
  position: absolute;
  background: var(--bg-overlay);
  backdrop-filter: blur(10px);
  border: 1px solid var(--primary-base);
  border-radius: var(--radius-md);
  padding: var(--space-sm) var(--space-md);
  color: var(--text-primary);
  font-size: var(--text-sm);
  max-width: 300px;
  box-shadow: var(--shadow-md), var(--glow-primary);
  z-index: 9999;
  animation: fadeIn 0.2s ease;
  animation-delay: 0.5s;
}

.tooltip-title {
  font-weight: 600;
  color: var(--primary-base);
  margin-bottom: var(--space-xs);
}

.tooltip-content {
  color: var(--text-secondary);
  line-height: 1.4;
}
```

### 7. Loading States

#### Spinner
```css
.spinner {
  width: 40px;
  height: 40px;
  border: 3px solid var(--primary-dim);
  border-top-color: var(--primary-base);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
```

#### Progress Bar
```css
.progress-bar {
  width: 100%;
  height: 4px;
  background: var(--bg-tertiary);
  border-radius: var(--radius-full);
  overflow: hidden;
}

.progress-bar-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--primary-base), var(--success-base));
  border-radius: var(--radius-full);
  transition: width 0.3s ease;
  animation: shimmer 2s infinite;
}

@keyframes shimmer {
  0% { box-shadow: var(--glow-primary); }
  50% { box-shadow: var(--glow-success); }
  100% { box-shadow: var(--glow-primary); }
}
```

### 8. Badges & Status Indicators

#### Notification Badge
```css
.badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 20px;
  height: 20px;
  padding: 0 var(--space-xs);
  background: var(--tertiary-base);
  color: var(--text-primary);
  font-size: var(--text-xs);
  font-weight: 700;
  border-radius: var(--radius-full);
  box-shadow: var(--glow-critical);
}
```

#### Status Dot
```css
.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  animation: pulse 2s infinite;
}

.status-dot.connected {
  background: var(--success-base);
  box-shadow: var(--glow-success);
}

.status-dot.disconnected {
  background: var(--tertiary-base);
  box-shadow: var(--glow-critical);
}

.status-dot.pending {
  background: var(--secondary-base);
  box-shadow: var(--glow-warning);
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}
```

---

## Interaction Patterns

### Drag & Drop

The Forge panel allows dragging tools onto the Orpheus map:

1. **Initiate:** Click and hold on a tool in the Forge
2. **Visual Feedback:** Tool icon follows cursor with transparency and glow
3. **Drop Zones:** Valid drop targets highlight with pulsing border
4. **Execute:** Release mouse over valid target to execute action
5. **Cancel:** Release outside valid targets or press ESC

### Hotkeys

Global keyboard shortcuts:

```
Ctrl + Space    - Focus Ghost Terminal
Ctrl + 1        - Focus Orpheus Map
Ctrl + 2        - Focus Forge Panel
Ctrl + 3        - Focus Argus Panel
Ctrl + F        - Global search
Ctrl + N        - New workspace
Ctrl + S        - Save workspace snapshot
Ctrl + Shift + R - Generate report
F1              - Help overlay
F11             - Fullscreen toggle
ESC             - Cancel current action / Close modals
```

### Multi-Selection

In lists (e.g., host lists, session lists):

- **Click:** Select single item
- **Ctrl + Click:** Add to selection
- **Shift + Click:** Range select
- **Ctrl + A:** Select all
- **Right-click on selection:** Batch operations menu

### Zoom & Pan

In the Orpheus 3D map:

- **Mouse Wheel:** Zoom in/out
- **Middle-click Drag:** Pan view
- **Right-click Drag:** Rotate view
- **Double-click Node:** Focus and zoom to node
- **Ctrl + 0:** Reset view to default

---

## Animation & Motion Design

### Guiding Principles

1. **Purpose:** Every animation serves a function (feedback, guidance, or state change)
2. **Speed:** Fast enough to feel responsive (200-300ms), slow enough to be perceived
3. **Easing:** Use cubic-bezier for natural motion
4. **Interruption:** Animations can be interrupted and reversed mid-play

### Easing Functions

```css
--ease-in: cubic-bezier(0.4, 0, 1, 1);
--ease-out: cubic-bezier(0, 0, 0.2, 1);
--ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
--ease-bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);
```

### Key Animations

#### Fade In
```css
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
```

#### Slide In (from right)
```css
@keyframes slideInRight {
  from {
    transform: translateX(100%);
    opacity: 0;
  }
  to {
    transform: translateX(0);
    opacity: 1;
  }
}
```

#### Scale Bounce (for notifications)
```css
@keyframes scaleBounce {
  0% {
    transform: scale(0);
    opacity: 0;
  }
  60% {
    transform: scale(1.1);
    opacity: 1;
  }
  100% {
    transform: scale(1);
  }
}
```

#### Glow Pulse (for critical alerts)
```css
@keyframes glowPulse {
  0%, 100% {
    box-shadow: 0 0 5px var(--tertiary-glow);
  }
  50% {
    box-shadow: 0 0 20px var(--tertiary-base);
  }
}
```

#### Data Flow (for network connections)
```css
@keyframes dataFlow {
  0% {
    stroke-dashoffset: 1000;
  }
  100% {
    stroke-dashoffset: 0;
  }
}
```

### Micro-Interactions

#### Button Press
```css
.btn:active {
  transform: scale(0.95);
  transition: transform 0.1s ease;
}
```

#### Checkbox Check
```css
.checkbox:checked::after {
  animation: checkmark 0.3s var(--ease-bounce);
}

@keyframes checkmark {
  0% {
    transform: scale(0) rotate(45deg);
  }
  100% {
    transform: scale(1) rotate(45deg);
  }
}
```

---

## Accessibility

While AEGIS prioritizes a cinematic experience, accessibility remains important:

### Keyboard Navigation

- **Tab Order:** Logical focus order through all interactive elements
- **Focus Indicators:** Clear, high-contrast focus rings on all controls
- **Skip Links:** Hidden "Skip to main content" links for screen readers

### Screen Reader Support

- **ARIA Labels:** All icons and visual-only elements have descriptive labels
- **Live Regions:** Dynamic content updates announced to screen readers
- **Semantic HTML:** Proper heading hierarchy and landmark regions

### High Contrast Mode

Optional high contrast mode for users with visual impairments:

```css
/* When --high-contrast is enabled */
:root[data-contrast="high"] {
  --bg-primary: #000000;
  --text-primary: #ffffff;
  --primary-base: #00ffff;
  /* Remove glows and shadows */
  --glow-primary: none;
  --shadow-md: none;
}
```

### Motion Reduction

Respect user preferences for reduced motion:

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## Implementation Notes

### Technology Stack Recommendations

1. **UI Framework:**
   - **Option A:** Electron + React + Three.js (for Orpheus 3D map)
   - **Option B:** Godot Engine (for full cinematic control and performance)
   - **Option C:** Qt/QML with QtQuick3D

2. **Graphics:**
   - WebGL / OpenGL for hardware-accelerated rendering
   - Shader effects for glows and particles

3. **State Management:**
   - Redux or Zustand for global state
   - Real-time updates via WebSocket

4. **Styling:**
   - CSS Modules or Styled Components
   - CSS Custom Properties for theming

### Performance Targets

- **60 FPS:** Maintain 60fps in all interactions
- **Load Time:** Initial load < 3 seconds
- **Memory:** < 500MB for base UI (excluding tool processes)
- **Network:** Support offline mode for local engagements

---

## Conclusion

The Nexus Interface is designed to be the most advanced, immersive offensive security interface ever created. It balances cinematic appeal with professional functionality, ensuring that AEGIS is both stunning to look at and powerful to use.

For component-specific details, see:
- [Orpheus 3D Map Specification](../components/ORPHEUS_SPECIFICATION.md)
- [Ghost Terminal Specification](../components/GHOST_SPECIFICATION.md)
- [Argus Dashboard Specification](../components/ARGUS_SPECIFICATION.md)
- [Forge Arsenal Specification](../components/FORGE_SPECIFICATION.md)
