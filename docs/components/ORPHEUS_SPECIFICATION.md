# Orpheus - 3D Network Topology Map Specification

## Overview

**Orpheus** is the centerpiece of the AEGIS interface—a real-time, interactive 3D visualization of the target network. It transforms abstract network data into an intuitive, visual battlespace where the user can see, understand, and interact with every discovered host, connection, and compromise.

---

## Core Functionality

### Primary Purpose

Orpheus provides:
1. **Visual Network Topology:** Real-time 3D representation of discovered networks
2. **Status at a Glance:** Color-coded nodes show compromise status instantly
3. **Interactive Control:** Direct manipulation of hosts via mouse interaction
4. **Attack Path Visualization:** BloodHound integration shows paths to critical assets
5. **Data Flow Animation:** Live visualization of C2 traffic and data exfiltration

---

## Visual Design

### 3D Environment

#### Background
- **Color:** Deep space black (#000000) with subtle star field effect
- **Grid:** Hexagonal grid pattern on the floor plane in dim cyan (#00d9ff at 10% opacity)
- **Ambient Light:** Soft blue-tinted ambient lighting to prevent complete darkness
- **Fog:** Distance fog to create depth and focus attention on foreground nodes

#### Camera System
- **Default View:** Isometric perspective at 45° angle
- **FOV:** 60° field of view
- **Movement:** Smooth interpolation (300ms ease-out) for all camera transitions
- **Limits:** Restrict camera from going below the grid plane

### Node Types & Representations

Each host type has a distinct 3D model:

#### 1. Workstation (Sphere)
```javascript
{
  geometry: 'sphere',
  radius: 1.0,
  segments: 32,
  color: {
    default: '#0088aa',      // Dim cyan
    compromised: '#ff0055',  // Vivid red
    selected: '#00d9ff'      // Electric blue
  },
  wireframe: false,
  emissive: true,            // Glows from within
  emissiveIntensity: 0.3
}
```

#### 2. Server (Cube)
```javascript
{
  geometry: 'box',
  width: 1.5,
  height: 2.0,
  depth: 1.5,
  color: {
    default: '#0088aa',
    compromised: '#ff0055',
    selected: '#00d9ff'
  },
  wireframe: false,
  emissive: true,
  emissiveIntensity: 0.4
}
```

#### 3. Database (Cylinder)
```javascript
{
  geometry: 'cylinder',
  radiusTop: 1.2,
  radiusBottom: 1.2,
  height: 1.8,
  radialSegments: 32,
  color: {
    default: '#0088aa',
    compromised: '#ff0055',
    selected: '#00d9ff'
  },
  wireframe: false,
  emissive: true,
  emissiveIntensity: 0.4
}
```

#### 4. Network Device (Torus)
```javascript
{
  geometry: 'torus',
  radius: 1.0,
  tube: 0.4,
  radialSegments: 16,
  tubularSegments: 32,
  color: {
    default: '#0088aa',
    compromised: '#ff0055',
    selected: '#00d9ff'
  },
  wireframe: false,
  emissive: true,
  emissiveIntensity: 0.3
}
```

#### 5. Domain Controller (Dodecahedron)
```javascript
{
  geometry: 'dodecahedron',
  radius: 1.3,
  detail: 0,
  color: {
    default: '#ff9500',      // Orange (high value)
    compromised: '#ff0055',
    selected: '#00d9ff'
  },
  wireframe: false,
  emissive: true,
  emissiveIntensity: 0.5,
  specialEffect: 'rotate'    // Slow constant rotation
}
```

#### 6. Cloud Resource (Octahedron)
```javascript
{
  geometry: 'octahedron',
  radius: 1.2,
  detail: 0,
  color: {
    default: '#00d9ff',      // Cyan
    compromised: '#ff0055',
    selected: '#00ffff'
  },
  wireframe: true,           // Wireframe for "cloud" effect
  emissive: true,
  emissiveIntensity: 0.6
}
```

#### 7. Attacker Position (Icosahedron)
```javascript
{
  geometry: 'icosahedron',
  radius: 1.5,
  detail: 1,
  color: '#00ff88',          // Success green
  wireframe: false,
  emissive: true,
  emissiveIntensity: 0.8,
  specialEffect: 'pulse',    // Pulsing glow
  shield: true               // Outer transparent sphere
}
```

### Node Labels

Each node has a floating label:

```javascript
{
  position: [0, nodeHeight + 1.5, 0],  // Above the node
  text: {
    hostname: 'DC-01.corp.local',
    ip: '10.10.10.5',
    os: 'Windows Server 2019'
  },
  style: {
    fontFamily: 'AEGIS Sans',
    fontSize: 14,
    color: '#e0e0e0',
    backgroundColor: 'rgba(10, 10, 15, 0.8)',
    padding: '4px 8px',
    borderRadius: '4px',
    border: '1px solid #0088aa'
  },
  billboarding: true,  // Always faces camera
  fadeDistance: {
    min: 10,  // Fully visible
    max: 50   // Fully transparent
  }
}
```

### Connection Lines

Network connections between nodes:

#### Standard Connection
```javascript
{
  geometry: 'line',
  points: [startNode.position, endNode.position],
  color: '#00d9ff',
  opacity: 0.4,
  width: 2,
  dashed: false,
  animation: 'none'
}
```

#### Active Session Connection
```javascript
{
  color: '#00ff88',  // Success green
  opacity: 0.8,
  width: 4,
  dashed: false,
  animation: 'dataFlow',  // Particles flow along line
  glowIntensity: 0.6
}
```

#### Attack Path Connection (BloodHound)
```javascript
{
  color: '#ff9500',  // Orange
  opacity: 0.9,
  width: 5,
  dashed: true,
  dashSize: 0.3,
  gapSize: 0.1,
  animation: 'pulse',  // Pulsing opacity
  glowIntensity: 0.8
}
```

#### Data Exfiltration
```javascript
{
  color: '#ff0055',  // Red
  opacity: 1.0,
  width: 3,
  animation: 'particles',  // Large particles flowing out
  particleColor: '#ff0055',
  particleSize: 0.2,
  particleSpeed: 2.0,
  glowIntensity: 1.0
}
```

### Effects & Animations

#### Node State Transitions
```javascript
// When a node is compromised
transition: {
  property: 'color',
  from: '#0088aa',
  to: '#ff0055',
  duration: 500,
  easing: 'ease-out',
  additionalEffects: [
    {
      type: 'shockwave',
      color: '#ff0055',
      duration: 1000,
      radius: 5
    },
    {
      type: 'flash',
      color: '#ffffff',
      duration: 200
    }
  ]
}
```

#### Hover Effect
```javascript
// On mouse over node
onHover: {
  scale: 1.15,
  emissiveIntensity: 0.8,
  duration: 150,
  easing: 'ease-out',
  highlightConnections: true  // Connected lines glow
}
```

#### Selection Effect
```javascript
// On node selection
onSelect: {
  color: '#00d9ff',
  emissiveIntensity: 1.0,
  additionalEffects: [
    {
      type: 'ring',
      color: '#00d9ff',
      radius: 2.5,
      rotation: 'horizontal',
      speed: 1.0
    }
  ]
}
```

#### Scan Animation
```javascript
// While actively scanning a host
scanEffect: {
  type: 'sphere-wave',
  color: '#ff9500',
  startRadius: 0,
  endRadius: 3,
  duration: 2000,
  repeat: 'infinite',
  opacity: [0.6, 0]  // Fade out as it expands
}
```

---

## Layout Algorithms

### Network Positioning

Orpheus uses intelligent layout algorithms to position nodes:

#### 1. Force-Directed Layout (Default)
- **Physics Simulation:** Nodes repel each other, connections act as springs
- **Convergence:** 100 iterations or until stable
- **Parameters:**
  - Repulsion strength: 1000
  - Spring tension: 0.05
  - Damping: 0.9

#### 2. Hierarchical Layout
- **Use Case:** Active Directory environments
- **Levels:** Domain Controllers at top, workstations at bottom
- **Vertical Spacing:** 5 units per level
- **Horizontal Spacing:** Auto-calculated to prevent overlap

#### 3. Geographical Layout
- **Use Case:** Multi-site networks
- **Positioning:** Based on physical location metadata
- **Grouping:** Clusters per site with labels

#### 4. Subnet Segmentation
- **Use Case:** Large networks with multiple subnets
- **Groups:** Each subnet is a distinct cluster
- **Visual Separation:** 10 unit gaps between clusters
- **Labels:** Subnet CIDR displayed as floating text

### Collision Detection

Prevent node overlap:
- **Bounding Sphere:** Each node has collision sphere (radius = nodeSize * 1.5)
- **Check Frequency:** Every layout update
- **Resolution:** Shift overlapping nodes by minimum distance

---

## Interaction System

### Mouse Controls

#### Left Click
- **Single Node:** Select node, open Host Profile panel
- **Background:** Deselect all, close panels
- **With Shift:** Add to multi-selection
- **With Ctrl:** Toggle selection

#### Right Click
- **Single Node:** Open context menu
- **Multi-Selection:** Open batch operations menu
- **Background:** No action (or global context menu)

#### Middle Click (Mouse Wheel Button)
- **Drag:** Pan the camera view
- **Smooth Movement:** 0.5 second smoothing

#### Mouse Wheel
- **Scroll Up:** Zoom in
- **Scroll Down:** Zoom out
- **Limits:** Min zoom = 5 units from origin, Max zoom = 100 units

#### Drag & Drop
- **From Forge Panel:** Drag tool icon onto a node
- **Visual Feedback:**
  - Tool icon follows cursor
  - Valid drop zones highlight with pulsing glow
  - Invalid targets show red X cursor
- **On Drop:** Execute tool against target host

### Touch Controls (for touch-enabled displays)

- **Single Tap:** Select node
- **Double Tap:** Focus and zoom to node
- **Two-Finger Pan:** Move camera
- **Pinch:** Zoom in/out
- **Two-Finger Rotate:** Rotate view

### Context Menu

Right-click menu options (context-dependent):

```javascript
contextMenu: {
  // Discovery/Reconnaissance
  scan: {
    label: 'Scan Host',
    icon: 'scan',
    submenu: [
      { label: 'Quick Scan (Nmap -F)', action: 'scan:quick' },
      { label: 'Full Scan (Nmap -A)', action: 'scan:full' },
      { label: 'Vulnerability Scan (Nuclei)', action: 'scan:vuln' }
    ]
  },
  
  // Exploitation
  exploit: {
    label: 'Exploit',
    icon: 'exploit',
    submenu: [], // Populated dynamically based on vulnerabilities
    disabled: true, // Enabled only if vulnerabilities present
    badge: 3 // Number of available exploits
  },
  
  // Post-Exploitation
  sessions: {
    label: 'Sessions',
    icon: 'terminal',
    submenu: [
      { label: 'New SSH Session', action: 'session:ssh' },
      { label: 'New Meterpreter Session', action: 'session:meterpreter' }
    ],
    separator: true
  },
  
  // Active Directory
  ad: {
    label: 'Active Directory',
    icon: 'network',
    submenu: [
      { label: 'Enumerate Users', action: 'ad:enum-users' },
      { label: 'Enumerate Groups', action: 'ad:enum-groups' },
      { label: 'Run BloodHound', action: 'ad:bloodhound' }
    ],
    visible: false // Only visible for AD environments
  },
  
  // Utility
  utility: {
    separator: true,
    items: [
      { label: 'Copy IP Address', action: 'copy:ip' },
      { label: 'Copy Hostname', action: 'copy:hostname' },
      { label: 'Add Note', action: 'note:add' },
      { label: 'Set as High Value Target', action: 'flag:hvt' }
    ]
  },
  
  // View
  view: {
    separator: true,
    items: [
      { label: 'Focus on Node', action: 'view:focus' },
      { label: 'Hide Node', action: 'view:hide' },
      { label: 'Show Connections Only', action: 'view:connections' }
    ]
  }
}
```

### Keyboard Shortcuts (when Orpheus is focused)

```
Arrow Keys      - Pan camera
+/-             - Zoom in/out
Home            - Reset view to default
F               - Focus on selected node
H               - Hide/show selected nodes
A               - Select all visible nodes
Ctrl+A          - Select all nodes (including hidden)
Delete          - Remove selected nodes from view
Space           - Play/pause animations
1-7             - Filter by node type
Shift+1-7       - Isolate node type (hide others)
```

---

## Data Integration

### Input Data Format

Orpheus ingests data from multiple sources:

#### From Nmap
```json
{
  "host": {
    "address": "10.10.10.5",
    "hostname": "DC-01.corp.local",
    "status": "up",
    "osMatch": "Windows Server 2019",
    "ports": [
      {
        "portId": 445,
        "protocol": "tcp",
        "state": "open",
        "service": "microsoft-ds"
      }
    ]
  }
}
```

Maps to:
```javascript
{
  id: 'host-10.10.10.5',
  type: 'server', // Inferred from open ports
  position: [x, y, z], // Calculated by layout algorithm
  data: {
    ip: '10.10.10.5',
    hostname: 'DC-01.corp.local',
    os: 'Windows Server 2019',
    ports: [...],
    status: 'discovered'
  }
}
```

#### From Metasploit
```json
{
  "session": {
    "id": 1,
    "type": "meterpreter",
    "tunnel_local": "192.168.1.100:4444",
    "tunnel_peer": "10.10.10.5:49152",
    "via_exploit": "exploit/windows/smb/ms17_010_eternalblue",
    "username": "CORP\\Administrator"
  }
}
```

Updates existing node:
```javascript
{
  id: 'host-10.10.10.5',
  data: {
    status: 'compromised',
    sessions: [
      {
        id: 1,
        type: 'meterpreter',
        user: 'CORP\\Administrator',
        established: '2024-01-15T10:30:00Z'
      }
    ]
  },
  visual: {
    color: '#ff0055',
    animation: 'compromised'
  }
}
```

#### From BloodHound
```json
{
  "paths": [
    {
      "startNode": "USER01@CORP.LOCAL",
      "endNode": "DC-01@CORP.LOCAL",
      "path": [
        "USER01@CORP.LOCAL",
        "HELPDESK@CORP.LOCAL",
        "DOMAIN ADMINS@CORP.LOCAL",
        "DC-01@CORP.LOCAL"
      ],
      "pathType": "AdminTo"
    }
  ]
}
```

Creates connections:
```javascript
{
  connections: [
    {
      from: 'host-user01',
      to: 'host-dc-01',
      type: 'attack-path',
      path: ['user01', 'helpdesk', 'domain-admins', 'dc-01'],
      color: '#ff9500',
      animation: 'pulse'
    }
  ]
}
```

### Real-Time Updates

Orpheus listens to WebSocket events for real-time updates:

```javascript
// WebSocket event handlers
ws.on('host:discovered', (data) => {
  orpheus.addNode(data);
  orpheus.animate('fadeIn');
});

ws.on('host:compromised', (data) => {
  orpheus.updateNode(data.id, {
    status: 'compromised',
    color: '#ff0055'
  });
  orpheus.playEffect('shockwave', data.id);
});

ws.on('session:established', (data) => {
  orpheus.addConnection({
    from: 'attacker',
    to: data.hostId,
    type: 'active-session',
    animation: 'dataFlow'
  });
});

ws.on('data:exfiltration', (data) => {
  orpheus.animateConnection(data.connectionId, {
    particleEffect: 'exfiltration',
    color: '#ff0055'
  });
});
```

---

## Performance Optimization

### Level of Detail (LOD)

Reduce complexity for distant objects:

```javascript
lodLevels: [
  {
    distance: 20,
    nodeDetail: 'high',    // Full geometry
    labelVisible: true,
    effectsEnabled: true
  },
  {
    distance: 50,
    nodeDetail: 'medium',  // Reduced polygon count
    labelVisible: true,
    effectsEnabled: false
  },
  {
    distance: 100,
    nodeDetail: 'low',     // Simple shapes
    labelVisible: false,
    effectsEnabled: false
  }
]
```

### Frustum Culling

Don't render objects outside camera view:
- Automatically handled by graphics engine
- Additional manual culling for connections

### Instanced Rendering

For large networks (>100 nodes):
- Use instanced rendering for identical node types
- Single draw call for all nodes of same type

### Occlusion Culling

For very dense networks:
- Don't render nodes hidden behind others
- Significant performance gain in dense clusters

### Performance Targets

- **60 FPS** with up to 500 nodes and 2000 connections
- **30 FPS** acceptable with up to 2000 nodes and 10000 connections
- **Degrade Gracefully:** Reduce effects and detail if FPS drops below 30

---

## Advanced Features

### Network Segmentation View

Toggle view mode to show network segments:

```javascript
segmentationMode: {
  enabled: true,
  visualization: 'boundaries', // or 'layers'
  segments: [
    {
      id: 'dmz',
      name: 'DMZ',
      cidr: '10.10.1.0/24',
      color: '#ff9500',
      position: [-20, 0, 0],
      nodes: ['host-1', 'host-2']
    },
    {
      id: 'internal',
      name: 'Internal Network',
      cidr: '10.10.10.0/24',
      color: '#00d9ff',
      position: [0, 0, 0],
      nodes: ['host-3', 'host-4', 'host-5']
    }
  ]
}
```

Visual representation:
- Each segment has a translucent bounding box
- Segment label floats above the box
- Color-coded based on security zone

### Time Travel

Replay the engagement from the beginning:

```javascript
timeTravelMode: {
  enabled: true,
  startTime: '2024-01-15T09:00:00Z',
  endTime: '2024-01-15T17:00:00Z',
  currentTime: '2024-01-15T09:00:00Z',
  playbackSpeed: 10, // 10x real-time
  controls: {
    play: true,
    pause: false,
    step: 60000, // 1 minute
    markers: [
      { time: '2024-01-15T10:30:00Z', label: 'First Compromise' },
      { time: '2024-01-15T14:00:00Z', label: 'Domain Admin' }
    ]
  }
}
```

### Heatmap Overlay

Show various metrics as a heatmap:

```javascript
heatmapMode: {
  enabled: true,
  metric: 'vulnerability-score', // or 'activity', 'risk', 'connections'
  gradient: [
    { value: 0, color: '#0088aa' },    // Low
    { value: 50, color: '#ff9500' },   // Medium
    { value: 100, color: '#ff0055' }   // High
  ],
  overlay: 'nodes' // or 'floor', 'both'
}
```

### Minimap

Small 2D overview map in corner:

```javascript
minimap: {
  enabled: true,
  position: 'bottom-left',
  size: { width: 200, height: 150 },
  projection: '2d-top-down',
  showCamera: true,
  clickToMove: true
}
```

---

## Technical Implementation

### Recommended Stack

#### For Web-Based Implementation
```javascript
{
  "3d-engine": "Three.js",
  "physics": "cannon.js",
  "ui-overlay": "React",
  "layout": "d3-force-3d",
  "performance": "OffscreenCanvas + Web Workers"
}
```

#### For Native Implementation
```javascript
{
  "engine": "Godot 4.x",
  "language": "GDScript + C#",
  "shaders": "Godot Shader Language",
  "ui": "Godot UI system"
}
```

### Code Architecture

```javascript
class OrpheusMap {
  constructor(container, config) {
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera();
    this.renderer = new THREE.WebGLRenderer();
    this.controls = new CameraControls();
    this.nodes = new Map();
    this.connections = new Map();
    this.layout = new ForceLayout();
    this.raycaster = new THREE.Raycaster();
  }
  
  addNode(nodeData) { }
  removeNode(nodeId) { }
  updateNode(nodeId, updates) { }
  
  addConnection(connectionData) { }
  removeConnection(connectionId) { }
  
  focusNode(nodeId) { }
  selectNodes(nodeIds) { }
  
  playEffect(effectType, nodeId, params) { }
  
  render() { }
  update(deltaTime) { }
}
```

---

## Conclusion

Orpheus is the visual and interactive heart of AEGIS. Its combination of cinematic 3D graphics, real-time data visualization, and intuitive interaction creates an unprecedented offensive security experience. Every design decision serves the dual purpose of aesthetic excellence and operational efficiency.
