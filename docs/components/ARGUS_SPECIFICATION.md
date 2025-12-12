# Argus - Situational Awareness Dashboard Specification

## Overview

**Argus** is AEGIS's real-time situational awareness dashboard. Named after the Greek god with a hundred eyes, Argus provides comprehensive visibility into all aspects of the engagement—active sessions, threat intelligence, system health, and critical alerts—all in one glanceable interface.

---

## Core Functionality

### Primary Purpose

Argus provides:
1. **Real-Time Status:** Live view of all engagement activities
2. **Active Sessions Management:** Quick access to all shells and C2 implants
3. **Threat Feed:** Continuous stream of discovered vulnerabilities
4. **Alert System:** Prioritized notifications for critical events
5. **System Monitoring:** Resource usage and performance metrics
6. **C2 Health:** Live status of all command-and-control connections

---

## Layout & Position

Argus occupies the right sidebar of the Nexus interface:

```
┌─────────────────────────┐
│ ╔═══════════════════╗   │
│ ║  ARGUS DASHBOARD  ║   │
│ ╚═══════════════════╝   │
│                         │
│ ┌─ Threat Feed ──────┐ │
│ │ [Live Vulnerabil...│ │
│ └────────────────────┘ │
│                         │
│ ┌─ Active Sessions ──┐ │
│ │ [Shell List]       │ │
│ └────────────────────┘ │
│                         │
│ ┌─ C2 Comms ─────────┐ │
│ │ [Oscilloscope]     │ │
│ └────────────────────┘ │
│                         │
│ ┌─ Alerts ───────────┐ │
│ │ [Alert Log]        │ │
│ └────────────────────┘ │
│                         │
│ ┌─ System Monitor ───┐ │
│ │ [CPU/Memory/Net]   │ │
│ └────────────────────┘ │
└─────────────────────────┘
```

### Dimensions
- **Width:** 320px (default), resizable 280-500px
- **Height:** Full viewport minus top bar
- **Collapsible:** Yes, collapses to 48px icon bar
- **Detachable:** Can be popped out to separate window

---

## Widget Specifications

### 1. Threat Feed Widget

#### Purpose
Real-time stream of discovered vulnerabilities from all scanners (Nuclei, Nmap, Nessus).

#### Layout
```
┌────────────────────────────────────┐
│  🔍 Threat Feed            [⚙] [−] │
├────────────────────────────────────┤
│  ┌──────────────────────────────┐ │
│  │ 🔴 CRITICAL                   │ │
│  │ CVE-2021-44228 (Log4Shell)   │ │
│  │ 10.10.10.5:8080              │ │
│  │ Apache Log4j 2.14.1          │ │
│  │ 2 minutes ago                │ │
│  └──────────────────────────────┘ │
│                                    │
│  ┌──────────────────────────────┐ │
│  │ 🟠 HIGH                       │ │
│  │ SMB Signing Disabled         │ │
│  │ 10.10.10.8:445               │ │
│  │ Windows Server 2016          │ │
│  │ 5 minutes ago                │ │
│  └──────────────────────────────┘ │
│                                    │
│  ┌──────────────────────────────┐ │
│  │ 🟡 MEDIUM                     │ │
│  │ Directory Listing Enabled    │ │
│  │ 10.10.10.12:80               │ │
│  │ Apache 2.4.41                │ │
│  │ 8 minutes ago                │ │
│  └──────────────────────────────┘ │
└────────────────────────────────────┘
```

#### Styling
```css
.threat-feed {
  max-height: 400px;
  overflow-y: auto;
  padding: var(--space-sm);
}

.threat-item {
  background: rgba(20, 20, 31, 0.6);
  border-radius: var(--radius-md);
  padding: var(--space-md);
  margin-bottom: var(--space-sm);
  cursor: pointer;
  transition: all 0.2s ease;
  animation: slideInRight 0.3s ease;
}

.threat-item:hover {
  background: rgba(20, 20, 31, 0.9);
  transform: translateX(-4px);
  box-shadow: -4px 0 0 var(--primary-base);
}

.threat-item.critical {
  border-left: 4px solid var(--tertiary-base);
}

.threat-item.critical:hover {
  box-shadow: -4px 0 0 var(--tertiary-base),
              0 0 20px rgba(255, 0, 85, 0.3);
}

.threat-item.high {
  border-left: 4px solid var(--secondary-base);
}

.threat-item.medium {
  border-left: 4px solid #ffdd57;
}

.threat-item.low {
  border-left: 4px solid var(--primary-dim);
}
```

#### Interactions
- **Click:** Jump to affected host in Orpheus map
- **Right-click:** Context menu (Exploit, Investigate, Mark as False Positive, Add Note)
- **Hover:** Show full vulnerability details in tooltip

#### Filters
```javascript
filters: {
  severity: ['critical', 'high', 'medium', 'low', 'info'],
  source: ['nuclei', 'nmap', 'nessus', 'manual'],
  timeRange: 'last-hour', // or 'last-day', 'last-week', 'all'
  status: ['new', 'investigating', 'exploited', 'false-positive']
}
```

### 2. Active Sessions Widget

#### Purpose
Manage all active shells (Meterpreter, SSH, PoshC2, etc.) from one interface.

#### Layout
```
┌────────────────────────────────────┐
│  ⚡ Active Sessions      [+] [⚙] [−]│
├────────────────────────────────────┤
│  ┌──────────────────────────────┐ │
│  │ ⚡ Meterpreter #1    [●] [×] │ │
│  │ CORP\Administrator           │ │
│  │ 10.10.10.5                   │ │
│  │ ↑ 2.3 KB/s  ↓ 0.8 KB/s      │ │
│  │ Opened 15m ago               │ │
│  └──────────────────────────────┘ │
│                                    │
│  ┌──────────────────────────────┐ │
│  │ 🔐 SSH #2           [●] [×] │ │
│  │ root@target                  │ │
│  │ 10.10.10.8                   │ │
│  │ ↑ 0.5 KB/s  ↓ 0.2 KB/s      │ │
│  │ Opened 3m ago                │ │
│  └──────────────────────────────┘ │
│                                    │
│  ┌──────────────────────────────┐ │
│  │ 💠 PoshC2 Implant   [●] [×] │ │
│  │ DESKTOP-USER01\user          │ │
│  │ 10.10.10.15                  │ │
│  │ ↑ 0.1 KB/s  ↓ 0.1 KB/s      │ │
│  │ Last seen 30s ago            │ │
│  └──────────────────────────────┘ │
└────────────────────────────────────┘
```

#### Styling
```css
.session-item {
  background: rgba(0, 255, 136, 0.05);
  border: 1px solid rgba(0, 255, 136, 0.3);
  border-radius: var(--radius-md);
  padding: var(--space-md);
  margin-bottom: var(--space-sm);
  transition: all 0.2s ease;
}

.session-item:hover {
  background: rgba(0, 255, 136, 0.1);
  border-color: var(--success-base);
  box-shadow: 0 0 15px rgba(0, 255, 136, 0.3);
}

.session-type-icon {
  font-size: 20px;
  filter: drop-shadow(0 0 4px var(--success-glow));
}

.session-status-indicator {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--success-base);
  box-shadow: 0 0 8px var(--success-glow);
  animation: pulse 2s infinite;
}

.session-status-indicator.stale {
  background: var(--secondary-base);
  box-shadow: 0 0 8px var(--secondary-glow);
}

.session-status-indicator.dead {
  background: var(--tertiary-base);
  box-shadow: none;
  animation: none;
}
```

#### Interactions
- **Click [●]:** Interact with session (switches Ghost terminal to this session)
- **Click [×]:** Kill session (with confirmation)
- **Click item:** Expand to show session details and actions
- **Drag item:** Drag onto Orpheus map to show connection path

#### Session Actions (Expanded View)
```javascript
actions: [
  { label: 'Interact', icon: '💬', action: 'interact' },
  { label: 'Upload File', icon: '⬆', action: 'upload' },
  { label: 'Download File', icon: '⬇', action: 'download' },
  { label: 'Port Forward', icon: '🔀', action: 'portforward' },
  { label: 'Persistence', icon: '📌', action: 'persist' },
  { label: 'Migrate Process', icon: '🔄', action: 'migrate' },
  { label: 'Screenshot', icon: '📸', action: 'screenshot' },
  { label: 'Keylogger', icon: '⌨', action: 'keylog' },
  { label: 'Hashdump', icon: '🔑', action: 'hashdump' }
]
```

### 3. C2 Communications Widget

#### Purpose
Visual representation of C2 traffic to confirm implant connectivity.

#### Layout
```
┌────────────────────────────────────┐
│  📡 C2 Communications       [⚙] [−]│
├────────────────────────────────────┤
│  ┌──────────────────────────────┐ │
│  │     Oscilloscope View        │ │
│  │                              │ │
│  │      ╱╲    ╱╲    ╱╲         │ │
│  │     ╱  ╲  ╱  ╲  ╱  ╲        │ │
│  │ ───╱────╲╱────╲╱────╲───    │ │
│  │                              │ │
│  └──────────────────────────────┘ │
│                                    │
│  Status: ● Active                 │
│  Listeners: 3 / 3                 │
│  Implants: 2 / 2                  │
│  Bandwidth: ↑ 3.1 KB/s ↓ 1.2 KB/s│
│  Last Callback: 5s ago            │
│                                    │
│  ┌─ Active Listeners ──────────┐ │
│  │ • PoshC2: 0.0.0.0:443 ●     │ │
│  │ • Sliver: 0.0.0.0:8443 ●    │ │
│  │ • HTTP: 0.0.0.0:80 ●        │ │
│  └──────────────────────────────┘ │
└────────────────────────────────────┘
```

#### Oscilloscope Visualization

Using Canvas API or WebGL to draw real-time waveform:

```javascript
class C2Oscilloscope {
  constructor(canvas) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.dataPoints = new Array(100).fill(0);
    this.animate();
  }
  
  addDataPoint(value) {
    this.dataPoints.shift();
    this.dataPoints.push(value);
  }
  
  draw() {
    this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
    
    // Grid
    this.ctx.strokeStyle = 'rgba(0, 217, 255, 0.1)';
    this.ctx.lineWidth = 1;
    for (let i = 0; i < 10; i++) {
      const y = (i / 10) * this.canvas.height;
      this.ctx.beginPath();
      this.ctx.moveTo(0, y);
      this.ctx.lineTo(this.canvas.width, y);
      this.ctx.stroke();
    }
    
    // Waveform
    this.ctx.strokeStyle = '#00d9ff';
    this.ctx.lineWidth = 2;
    this.ctx.shadowBlur = 10;
    this.ctx.shadowColor = '#00d9ff';
    this.ctx.beginPath();
    
    for (let i = 0; i < this.dataPoints.length; i++) {
      const x = (i / this.dataPoints.length) * this.canvas.width;
      const y = this.canvas.height / 2 + this.dataPoints[i] * 50;
      
      if (i === 0) {
        this.ctx.moveTo(x, y);
      } else {
        this.ctx.lineTo(x, y);
      }
    }
    
    this.ctx.stroke();
  }
  
  animate() {
    this.draw();
    requestAnimationFrame(() => this.animate());
  }
}
```

#### Data Source
Listen to WebSocket events for C2 traffic:

```javascript
ws.on('c2:beacon', (data) => {
  oscilloscope.addDataPoint(Math.sin(Date.now() / 200));
});

ws.on('c2:command', (data) => {
  oscilloscope.addDataPoint(0.8); // Strong spike
});

ws.on('c2:response', (data) => {
  oscilloscope.addDataPoint(-0.6); // Negative spike
});
```

### 4. Alert Log Widget

#### Purpose
Chronological log of all significant events during the engagement.

#### Layout
```
┌────────────────────────────────────┐
│  🚨 Alerts                  [⚙] [−]│
├────────────────────────────────────┤
│  ┌──────────────────────────────┐ │
│  │ 🔴 10:45:32                  │ │
│  │ Host 10.10.10.5 compromised  │ │
│  │ via ms17_010_eternalblue     │ │
│  └──────────────────────────────┘ │
│                                    │
│  ┌──────────────────────────────┐ │
│  │ 🟠 10:42:18                  │ │
│  │ Critical vulnerability found │ │
│  │ CVE-2021-44228 on 10.10.10.5 │ │
│  └──────────────────────────────┘ │
│                                    │
│  ┌──────────────────────────────┐ │
│  │ 🟢 10:38:05                  │ │
│  │ Scan completed: 24 hosts up  │ │
│  │ 156 open ports found         │ │
│  └──────────────────────────────┘ │
│                                    │
│  ┌──────────────────────────────┐ │
│  │ 🔵 10:35:00                  │ │
│  │ Workspace 'ClientX' created  │ │
│  │ Target: 10.10.10.0/24        │ │
│  └──────────────────────────────┘ │
└────────────────────────────────────┘
```

#### Alert Types
```javascript
alertTypes: {
  critical: {
    icon: '🔴',
    color: '#ff0055',
    sound: 'alert-critical.wav',
    priority: 1,
    examples: [
      'Host compromised',
      'Data exfiltration detected',
      'C2 connection lost',
      'EDR/AV detection'
    ]
  },
  warning: {
    icon: '🟠',
    color: '#ff9500',
    sound: 'alert-warning.wav',
    priority: 2,
    examples: [
      'High/Critical vulnerability found',
      'Scan detected by IDS',
      'Session timeout imminent'
    ]
  },
  success: {
    icon: '🟢',
    color: '#00ff88',
    sound: 'alert-success.wav',
    priority: 3,
    examples: [
      'Scan completed',
      'Exploit successful',
      'Privilege escalation achieved',
      'Data downloaded'
    ]
  },
  info: {
    icon: '🔵',
    color: '#00d9ff',
    sound: null,
    priority: 4,
    examples: [
      'Workspace created',
      'Tool started',
      'Report generated'
    ]
  }
}
```

#### Interactions
- **Click alert:** Jump to related context (host, command, report)
- **Right-click:** Dismiss, Snooze, Add to report, Copy details
- **Hover:** Show full alert details

#### Sound Effects
Each alert type can trigger a sound (configurable):

```javascript
soundSettings: {
  enabled: true,
  volume: 0.5,
  criticalOnly: false,
  throttle: 5000 // Max one sound per 5 seconds
}
```

### 5. System Monitor Widget

#### Purpose
Monitor AEGIS performance and resource usage.

#### Layout
```
┌────────────────────────────────────┐
│  📊 System Monitor          [⚙] [−]│
├────────────────────────────────────┤
│  CPU: 34%                          │
│  ▓▓▓▓▓░░░░░░░░░░░░░░░░░░░░░░░░░░  │
│                                    │
│  Memory: 2.3 GB / 8 GB (29%)       │
│  ▓▓▓▓▓▓░░░░░░░░░░░░░░░░░░░░░░░░░  │
│                                    │
│  Network: ↑ 125 KB/s  ↓ 83 KB/s    │
│  ▓▓▓░░░░░░░░░░░░░░░░░░░░░░░░░░░░  │
│                                    │
│  Active Tools: 3                   │
│  • Nmap (PID 1234)                 │
│  • Nuclei (PID 1235)               │
│  • Metasploit (PID 1236)           │
│                                    │
│  Workspace: 148 MB                 │
│  • Scan Data: 45 MB                │
│  • Screenshots: 78 MB              │
│  • Logs: 25 MB                     │
└────────────────────────────────────┘
```

#### Progress Bars
```css
.progress-bar-label {
  display: flex;
  justify-content: space-between;
  margin-bottom: 4px;
  font-size: var(--text-sm);
  color: var(--text-secondary);
}

.progress-bar-track {
  height: 8px;
  background: var(--bg-tertiary);
  border-radius: var(--radius-full);
  overflow: hidden;
}

.progress-bar-fill {
  height: 100%;
  border-radius: var(--radius-full);
  transition: width 0.5s ease, background 0.3s ease;
}

.progress-bar-fill.low {
  background: linear-gradient(90deg, var(--primary-base), var(--primary-dim));
}

.progress-bar-fill.medium {
  background: linear-gradient(90deg, var(--secondary-base), var(--secondary-dim));
}

.progress-bar-fill.high {
  background: linear-gradient(90deg, var(--tertiary-base), var(--tertiary-dim));
  box-shadow: 0 0 10px var(--tertiary-glow);
}
```

---

## Global Features

### Search

Global search bar at the top of Argus:

```
┌────────────────────────────────────┐
│  🔍 [Search hosts, vulns, alerts...│
└────────────────────────────────────┘
```

Search across:
- Discovered hosts
- Vulnerabilities
- Alerts
- Sessions
- Commands (from Ghost history)

### Notifications

Desktop notifications for critical events (when AEGIS is backgrounded):

```javascript
if (Notification.permission === 'granted') {
  new Notification('AEGIS Alert', {
    body: 'Host 10.10.10.5 compromised',
    icon: '/assets/icon-alert.png',
    badge: '/assets/badge.png',
    tag: 'aegis-alert-critical',
    requireInteraction: true
  });
}
```

### Pinning

Users can pin important widgets to the top:

```javascript
pinnedWidgets: [
  'active-sessions',
  'c2-comms'
]
```

Pinned widgets appear first and have a pin icon.

---

## Responsive Behavior

### Collapsed State

When space is limited, Argus can collapse to an icon bar:

```
┌──┐
│🔍│  Threat Feed (3)
├──┤
│⚡│  Sessions (2)
├──┤
│📡│  C2 Active
├──┤
│🚨│  Alerts (5)
├──┤
│📊│  System OK
└──┘
```

Click any icon to expand just that widget as a floating panel.

### Detached Mode

Argus can be popped out to a separate window (useful for multi-monitor setups):

```javascript
detachArgus() {
  const argusWindow = window.open(
    '/argus-standalone',
    'AEGIS Argus',
    'width=400,height=800,left=1920,top=0'
  );
  // Sync state via WebSocket
}
```

---

## Real-Time Data Flow

### WebSocket Events

Argus listens to real-time events:

```javascript
// Threat Feed
ws.on('vuln:discovered', (data) => {
  argus.threatFeed.addItem(data);
  argus.showNotification('warning', `${data.severity} vulnerability found`);
});

// Sessions
ws.on('session:opened', (data) => {
  argus.sessions.addSession(data);
  argus.showNotification('success', `New ${data.type} session established`);
});

ws.on('session:closed', (data) => {
  argus.sessions.removeSession(data.id);
  argus.showNotification('info', `Session ${data.id} closed`);
});

// C2
ws.on('c2:beacon', (data) => {
  argus.c2Comms.updateOscilloscope(data);
  argus.c2Comms.updateStatus('active');
});

// Alerts
ws.on('alert:new', (data) => {
  argus.alerts.addAlert(data);
  if (data.severity === 'critical') {
    argus.playSound('alert-critical');
    argus.showDesktopNotification(data);
  }
});

// System
ws.on('system:stats', (data) => {
  argus.systemMonitor.updateStats(data);
});
```

---

## Customization

### Widget Configuration

Users can customize each widget:

```javascript
widgetConfig: {
  threatFeed: {
    visible: true,
    order: 1,
    autoScroll: true,
    maxItems: 50,
    filters: {
      minSeverity: 'medium'
    }
  },
  activeSessions: {
    visible: true,
    order: 2,
    groupBy: 'type', // or 'host', 'user'
    sortBy: 'recent' // or 'alphabetical', 'bandwidth'
  },
  c2Comms: {
    visible: true,
    order: 3,
    visualization: 'oscilloscope', // or 'bars', 'dots'
    color: '#00d9ff'
  },
  alerts: {
    visible: true,
    order: 4,
    autoScroll: true,
    maxItems: 100,
    soundEnabled: true
  },
  systemMonitor: {
    visible: true,
    order: 5,
    updateInterval: 2000,
    showProcesses: true
  }
}
```

### Themes

Argus inherits the global AEGIS theme but can be customized:

```javascript
themes: {
  default: {
    accent: '#00d9ff',
    success: '#00ff88',
    warning: '#ff9500',
    critical: '#ff0055'
  },
  green: {
    accent: '#00ff88',
    success: '#00ff88',
    warning: '#ffdd57',
    critical: '#ff0055'
  },
  amber: {
    accent: '#ff9500',
    success: '#00ff88',
    warning: '#ff9500',
    critical: '#ff0055'
  }
}
```

---

## Performance

### Optimization Strategies

1. **Virtual Scrolling:** Threat feed and alert log use virtual scrolling for thousands of items
2. **Event Throttling:** WebSocket events throttled to prevent UI overload
3. **Lazy Loading:** Widget content loaded on-demand
4. **Memoization:** Expensive calculations cached
5. **Web Workers:** Heavy processing offloaded to background threads

### Memory Management

```javascript
memoryManagement: {
  threatFeed: {
    maxItems: 1000,
    pruneStrategy: 'oldest-first'
  },
  alerts: {
    maxItems: 5000,
    pruneStrategy: 'lowest-priority-first'
  }
}
```

---

## Technical Implementation

### Component Architecture

```javascript
class ArgusWidget extends EventEmitter {
  constructor(config) {
    super();
    this.config = config;
    this.element = this.render();
    this.bindEvents();
  }
  
  render() {
    // Return DOM element
  }
  
  update(data) {
    // Update widget content
  }
  
  bindEvents() {
    // Attach event listeners
  }
}

class ArgusDashboard {
  constructor(container) {
    this.container = container;
    this.widgets = new Map();
    this.initializeWidgets();
    this.connectWebSocket();
  }
  
  addWidget(widget) {
    this.widgets.set(widget.config.id, widget);
    this.container.appendChild(widget.element);
  }
  
  removeWidget(widgetId) {
    const widget = this.widgets.get(widgetId);
    if (widget) {
      widget.element.remove();
      this.widgets.delete(widgetId);
    }
  }
  
  connectWebSocket() {
    this.ws = new WebSocket('ws://localhost:8080/argus');
    this.ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      this.handleEvent(data);
    };
  }
  
  handleEvent(data) {
    const widget = this.widgets.get(data.target);
    if (widget) {
      widget.update(data.payload);
    }
  }
}
```

---

## Conclusion

Argus is the nerve center of AEGIS—constantly monitoring, alerting, and providing situational awareness. Its real-time updates, comprehensive visibility, and intelligent notifications ensure that red teamers never miss a critical event. Combined with the visual power of Orpheus and the command efficiency of Ghost, Argus completes the trinity of AEGIS's core interface.
