# AEGIS System Architecture

## Table of Contents
1. [Overview](#overview)
2. [High-Level Architecture](#high-level-architecture)
3. [Core Components](#core-components)
4. [Data Flow](#data-flow)
5. [Technology Stack](#technology-stack)
6. [Scalability & Performance](#scalability--performance)
7. [Security Architecture](#security-architecture)
8. [Deployment Models](#deployment-models)

---

## Overview

AEGIS is architected as a modular, event-driven system built on modern web technologies with a focus on real-time performance, extensibility, and cinematic user experience.

### Design Principles

1. **Modularity:** Each component is independently developed and loosely coupled
2. **Real-Time:** WebSocket-based architecture for instant updates
3. **Extensibility:** Plugin system for custom tools and integrations
4. **Performance:** Optimized for handling large networks and high data volumes
5. **Security:** Defense-in-depth approach for protecting sensitive engagement data

---

## High-Level Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                         AEGIS Platform                            │
├──────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │                 Presentation Layer                       │    │
│  │  ┌────────────┬────────────┬──────────┬──────────────┐  │    │
│  │  │  Orpheus   │   Ghost    │  Argus   │    Forge     │  │    │
│  │  │  (3D Map)  │ (Terminal) │ (Dashboard) │ (Arsenal) │  │    │
│  │  └────────────┴────────────┴──────────┴──────────────┘  │    │
│  │                     Nexus UI Framework                    │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              ▲                                    │
│                              │ WebSocket / REST API              │
│                              ▼                                    │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │                  Application Layer                       │    │
│  │  ┌──────────────────────────────────────────────────┐   │    │
│  │  │         Core Services                             │   │    │
│  │  │  • Workspace Manager  • Session Manager          │   │    │
│  │  │  • Event Bus          • State Manager            │   │    │
│  │  │  • Context Engine     • Workflow Engine          │   │    │
│  │  └──────────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              ▲                                    │
│                              │                                    │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │               Integration Layer                          │    │
│  │  ┌──────────────────────────────────────────────────┐   │    │
│  │  │         Tool Adapters                             │   │    │
│  │  │  • Nmap        • Metasploit    • BloodHound     │   │    │
│  │  │  • Nuclei      • PoshC2        • Burp Suite     │   │    │
│  │  │  • SQLmap      • Sliver         • Custom Tools  │   │    │
│  │  └──────────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────────┘    │
│                              ▲                                    │
│                              │                                    │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │                  Data Layer                              │    │
│  │  ┌──────────────────────────────────────────────────┐   │    │
│  │  │  • PostgreSQL (Workspace Data)                   │   │    │
│  │  │  • Redis (Real-Time State & Caching)             │   │    │
│  │  │  • MongoDB (Unstructured Tool Output)            │   │    │
│  │  │  • Filesystem (Artifacts, Screenshots, Loot)     │   │    │
│  │  └──────────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                   │
└──────────────────────────────────────────────────────────────────┘
```

---

## Core Components

### 1. Nexus UI Framework

The foundational UI framework built on:

**Technology:**
- **Base:** Electron (for desktop) or Web (for cloud)
- **Rendering:** React 18+ with Concurrent Features
- **3D Graphics:** Three.js for Orpheus
- **State Management:** Redux Toolkit + RTK Query
- **Styling:** Styled Components + CSS Modules

**Responsibilities:**
- Window/panel management
- Theme system
- Global hotkey handling
- Drag & drop coordination
- Animation orchestration

**API:**
```typescript
interface NexusFramework {
  // Panel management
  registerPanel(panel: Panel): void;
  openPanel(panelId: string, config?: PanelConfig): void;
  closePanel(panelId: string): void;
  
  // Event system
  on(event: string, handler: EventHandler): void;
  emit(event: string, data: any): void;
  
  // State management
  getState(): AppState;
  dispatch(action: Action): void;
  
  // Theme
  setTheme(theme: Theme): void;
  getTheme(): Theme;
}
```

### 2. Event Bus

Central nervous system for all AEGIS components.

**Technology:**
- Custom EventEmitter with TypeScript typing
- WebSocket for network events
- Redis Pub/Sub for distributed events (Enterprise)

**Event Types:**
```typescript
enum EventType {
  // Host events
  HOST_DISCOVERED = 'host:discovered',
  HOST_UPDATED = 'host:updated',
  HOST_COMPROMISED = 'host:compromised',
  
  // Vulnerability events
  VULN_DISCOVERED = 'vuln:discovered',
  VULN_EXPLOITED = 'vuln:exploited',
  
  // Session events
  SESSION_OPENED = 'session:opened',
  SESSION_CLOSED = 'session:closed',
  SESSION_COMMAND = 'session:command',
  
  // C2 events
  C2_BEACON = 'c2:beacon',
  C2_COMMAND = 'c2:command',
  C2_RESPONSE = 'c2:response',
  
  // Scan events
  SCAN_STARTED = 'scan:started',
  SCAN_PROGRESS = 'scan:progress',
  SCAN_COMPLETED = 'scan:completed',
  
  // Alert events
  ALERT_CRITICAL = 'alert:critical',
  ALERT_WARNING = 'alert:warning',
  ALERT_INFO = 'alert:info'
}

interface Event {
  type: EventType;
  timestamp: Date;
  source: string;
  data: any;
  metadata?: {
    workspaceId: string;
    userId: string;
  };
}
```

**Implementation:**
```typescript
class AegisEventBus {
  private handlers: Map<EventType, Set<EventHandler>>;
  private history: CircularBuffer<Event>;
  private ws: WebSocket;
  
  on(type: EventType, handler: EventHandler): void {
    if (!this.handlers.has(type)) {
      this.handlers.set(type, new Set());
    }
    this.handlers.get(type).add(handler);
  }
  
  emit(event: Event): void {
    // Log event
    this.history.push(event);
    
    // Local handlers
    const handlers = this.handlers.get(event.type);
    if (handlers) {
      handlers.forEach(h => h(event));
    }
    
    // Broadcast to other components/clients
    this.ws.send(JSON.stringify(event));
  }
  
  replay(filter?: EventFilter): Event[] {
    return this.history.filter(filter);
  }
}
```

### 3. Workspace Manager

Manages engagement workspaces—isolated environments for each red team operation.

**Schema:**
```typescript
interface Workspace {
  id: string;
  name: string;
  client: string;
  createdAt: Date;
  updatedAt: Date;
  
  // Scope
  targets: Target[];
  scope: {
    included: string[]; // CIDRs, domains, IPs
    excluded: string[];
  };
  
  // Data
  hosts: Host[];
  vulnerabilities: Vulnerability[];
  sessions: Session[];
  credentials: Credential[];
  artifacts: Artifact[];
  
  // Configuration
  config: {
    autoScan: boolean;
    notifications: boolean;
    c2Listeners: C2Listener[];
  };
  
  // Team (Enterprise)
  team?: {
    owner: User;
    members: User[];
    permissions: Permission[];
  };
}
```

**Operations:**
```typescript
class WorkspaceManager {
  async create(workspace: CreateWorkspaceRequest): Promise<Workspace>;
  async get(id: string): Promise<Workspace>;
  async update(id: string, updates: Partial<Workspace>): Promise<Workspace>;
  async delete(id: string): Promise<void>;
  async list(userId?: string): Promise<Workspace[]>;
  
  // Data operations
  async addHost(workspaceId: string, host: Host): Promise<void>;
  async updateHost(workspaceId: string, hostId: string, updates: Partial<Host>): Promise<void>;
  async addVulnerability(workspaceId: string, vuln: Vulnerability): Promise<void>;
  
  // Export/Import
  async export(workspaceId: string, format: 'json' | 'archive'): Promise<Buffer>;
  async import(data: Buffer): Promise<Workspace>;
  
  // Snapshot
  async createSnapshot(workspaceId: string, name: string): Promise<Snapshot>;
  async restoreSnapshot(snapshotId: string): Promise<void>;
}
```

### 4. Session Manager

Manages all active shells and C2 implants.

**Session Types:**
```typescript
enum SessionType {
  SSH = 'ssh',
  METERPRETER = 'meterpreter',
  POSHC2 = 'poshc2',
  SLIVER = 'sliver',
  COVENANT = 'covenant',
  SHELL = 'shell',
  WMI = 'wmi',
  WINRM = 'winrm',
  PYTHON = 'python',
  POWERSHELL = 'powershell'
}

interface Session {
  id: string;
  type: SessionType;
  hostId: string;
  
  // Connection info
  localAddr: string;
  remoteAddr: string;
  
  // Authentication
  user: string;
  privileges: string;
  
  // Status
  status: 'active' | 'stale' | 'dead';
  lastSeen: Date;
  createdAt: Date;
  
  // Metrics
  bytesIn: number;
  bytesOut: number;
  commandCount: number;
  
  // Metadata
  via?: string; // Exploit used
  parentSession?: string; // For pivoting
  platform: string;
  arch: string;
}
```

**Operations:**
```typescript
class SessionManager {
  async list(): Promise<Session[]>;
  async get(id: string): Promise<Session>;
  async create(config: SessionConfig): Promise<Session>;
  async kill(id: string): Promise<void>;
  
  // Interaction
  async execute(sessionId: string, command: string): Promise<CommandResult>;
  async upload(sessionId: string, localPath: string, remotePath: string): Promise<void>;
  async download(sessionId: string, remotePath: string, localPath: string): Promise<void>;
  
  // Health monitoring
  async ping(sessionId: string): Promise<boolean>;
  async getStats(sessionId: string): Promise<SessionStats>;
  
  // Integration
  async toGhostTerminal(sessionId: string): Promise<void>;
}
```

### 5. Context Engine

Provides context-aware intelligence for suggestions and automation.

**Capabilities:**
- Analyzes current engagement state
- Suggests next actions based on discovered information
- Correlates data from multiple sources
- Learns from user behavior (optional ML)

**Example:**
```typescript
class ContextEngine {
  async analyzeHost(hostId: string): Promise<HostAnalysis> {
    const host = await this.workspace.getHost(hostId);
    const vulns = await this.workspace.getVulnerabilitiesForHost(hostId);
    
    const analysis: HostAnalysis = {
      hostId: host.id,
      riskScore: this.calculateRiskScore(host, vulns),
      suggestedActions: [],
      attackPaths: []
    };
    
    // Suggest exploits for vulnerabilities
    for (const vuln of vulns) {
      if (vuln.severity === 'critical' || vuln.severity === 'high') {
        const exploits = await this.exploitDB.search(vuln.cve);
        if (exploits.length > 0) {
          analysis.suggestedActions.push({
            type: 'exploit',
            description: `Exploit ${vuln.cve}`,
            exploits: exploits,
            priority: vuln.severity === 'critical' ? 1 : 2
          });
        }
      }
    }
    
    // Suggest privilege escalation if compromised
    if (host.status === 'compromised') {
      const sessions = await this.session.getByHost(host.id);
      for (const session of sessions) {
        if (session.privileges !== 'SYSTEM' && session.privileges !== 'root') {
          analysis.suggestedActions.push({
            type: 'privesc',
            description: 'Attempt privilege escalation',
            tools: host.os.includes('Windows') ? ['WinPEAS'] : ['LinPEAS'],
            priority: 2
          });
        }
      }
    }
    
    // Check for attack paths (BloodHound)
    if (host.type === 'domain-controller') {
      const paths = await this.bloodhound.findPathsTo(host.id);
      analysis.attackPaths = paths;
    }
    
    return analysis;
  }
  
  async suggestNextAction(workspaceId: string): Promise<Suggestion> {
    const workspace = await this.workspace.get(workspaceId);
    const hosts = workspace.hosts;
    
    // If no hosts discovered yet
    if (hosts.length === 0) {
      return {
        action: 'scan',
        description: 'Start by discovering hosts on the target network',
        command: `nmap -sn ${workspace.scope.included[0]}`
      };
    }
    
    // If hosts discovered but not scanned
    const unscannedHosts = hosts.filter(h => !h.scanned);
    if (unscannedHosts.length > 0) {
      return {
        action: 'scan',
        description: `Scan ${unscannedHosts.length} discovered hosts`,
        command: `nmap -sV ${unscannedHosts.map(h => h.ip).join(' ')}`
      };
    }
    
    // If critical vulnerabilities found but not exploited
    const criticalVulns = workspace.vulnerabilities.filter(
      v => v.severity === 'critical' && !v.exploited
    );
    if (criticalVulns.length > 0) {
      const vuln = criticalVulns[0];
      return {
        action: 'exploit',
        description: `Exploit ${vuln.cve} on ${vuln.hostId}`,
        targetHostId: vuln.hostId
      };
    }
    
    // Default: continue reconnaissance
    return {
      action: 'recon',
      description: 'Run vulnerability scan on all hosts',
      command: 'nuclei -l hosts.txt'
    };
  }
}
```

### 6. Workflow Engine

Automates common offensive security workflows.

**Built-in Workflows:**

1. **Full Reconnaissance**
   ```yaml
   name: "Full Reconnaissance"
   steps:
     - name: "Host Discovery"
       tool: nmap
       command: "nmap -sn ${TARGET}"
       
     - name: "Port Scan"
       tool: nmap
       command: "nmap -sV ${DISCOVERED_HOSTS}"
       depends: ["Host Discovery"]
       
     - name: "Vulnerability Scan"
       tool: nuclei
       command: "nuclei -l ${DISCOVERED_HOSTS}"
       depends: ["Port Scan"]
       
     - name: "Web Screenshots"
       tool: gowitness
       command: "gowitness scan --cidr ${TARGET}"
       depends: ["Port Scan"]
       parallel: true
   ```

2. **Active Directory Attack**
   ```yaml
   name: "AD Attack Path"
   steps:
     - name: "Enumerate Domain"
       tool: bloodhound
       command: "SharpHound.exe -c All"
       
     - name: "Analyze Paths"
       action: analyze-bloodhound
       depends: ["Enumerate Domain"]
       
     - name: "Kerberoasting"
       tool: impacket
       command: "GetUserSPNs.py ${DOMAIN}/${USER}:${PASS}"
       parallel: true
       
     - name: "ASREP Roasting"
       tool: impacket
       command: "GetNPUsers.py ${DOMAIN}/ -usersfile users.txt"
       parallel: true
   ```

**Implementation:**
```typescript
class WorkflowEngine {
  async execute(workflowId: string, params: WorkflowParams): Promise<WorkflowRun> {
    const workflow = await this.loadWorkflow(workflowId);
    const run = await this.createRun(workflow, params);
    
    // Execute steps
    for (const step of workflow.steps) {
      // Check dependencies
      if (step.depends) {
        await this.waitForSteps(run.id, step.depends);
      }
      
      // Execute step
      if (step.parallel) {
        this.executeStepAsync(run.id, step, params);
      } else {
        await this.executeStep(run.id, step, params);
      }
    }
    
    return run;
  }
  
  private async executeStep(runId: string, step: WorkflowStep, params: any): Promise<void> {
    const command = this.interpolateCommand(step.command, params);
    
    const result = await this.toolExecutor.execute({
      tool: step.tool,
      command: command
    });
    
    // Store result
    await this.storeStepResult(runId, step.name, result);
    
    // Emit event
    this.eventBus.emit({
      type: EventType.WORKFLOW_STEP_COMPLETED,
      data: { runId, step: step.name, result }
    });
  }
}
```

---

## Data Flow

### 1. Tool Execution Flow

```
┌─────────┐
│  User   │
│ (Forge) │
└────┬────┘
     │ Drag tool onto target
     ▼
┌────────────────┐
│ Execution      │
│ Dialog         │
└────┬───────────┘
     │ Configure & Execute
     ▼
┌────────────────┐
│ Tool Executor  │──────┐
└────┬───────────┘      │
     │                  │ Store config
     │ Spawn process    ▼
     ▼            ┌──────────┐
┌────────────────┐│PostgreSQL│
│ Tool Process   ││          │
│ (nmap, etc.)   │└──────────┘
└────┬───────────┘
     │ Output
     ▼
┌────────────────┐
│ Output Parser  │
└────┬───────────┘
     │ Structured data
     ▼
┌────────────────┐
│  Event Bus     │
└────┬───────────┘
     │ Emit events
     ├─────────────────┬─────────────────┬─────────────────┐
     ▼                 ▼                 ▼                 ▼
┌─────────┐      ┌─────────┐      ┌─────────┐      ┌─────────┐
│ Orpheus │      │ Argus   │      │ Ghost   │      │ Hades   │
│ (Update │      │ (Alert) │      │ (Log)   │      │ (Report)│
│  Map)   │      │         │      │         │      │         │
└─────────┘      └─────────┘      └─────────┘      └─────────┘
```

### 2. Real-Time Update Flow

```
┌──────────────┐
│ Tool Adapter │ (Nmap discovers host)
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Event Bus   │
└──────┬───────┘
       │ host:discovered
       ├────────────────────┐
       ▼                    ▼
┌──────────────┐    ┌───────────────┐
│ Workspace    │    │ WebSocket     │
│ Manager      │    │ Server        │
│ (Persist)    │    └───────┬───────┘
└──────────────┘            │
                            ▼
                    ┌───────────────┐
                    │ All Connected │
                    │ Clients       │
                    └───────┬───────┘
                            │
       ┌────────────────────┼────────────────────┐
       ▼                    ▼                    ▼
┌──────────────┐    ┌───────────────┐   ┌──────────────┐
│ Orpheus      │    │ Argus         │   │ Context      │
│ (Add Node)   │    │ (Show Alert)  │   │ Engine       │
└──────────────┘    └───────────────┘   │ (Analyze)    │
                                        └──────────────┘
```

### 3. Session Interaction Flow

```
┌─────────┐
│  User   │
│ (Ghost) │
└────┬────┘
     │ Type command
     ▼
┌────────────────┐
│ Ghost Terminal │
└────┬───────────┘
     │ Parse command
     ▼
┌────────────────┐
│ Session        │
│ Manager        │
└────┬───────────┘
     │ Route to correct session
     ▼
┌────────────────┐
│ Session Adapter│ (Meterpreter, SSH, etc.)
└────┬───────────┘
     │ Send command
     ▼
┌────────────────┐
│ Remote Host    │
└────┬───────────┘
     │ Output
     ▼
┌────────────────┐
│ Session Adapter│
└────┬───────────┘
     │ Parse output
     ▼
┌────────────────┐
│ Ghost Terminal │ (Display)
└────────────────┘
```

---

## Technology Stack

### Frontend

```javascript
{
  "core": {
    "runtime": "Electron 28+ (Desktop) / Modern Browser (Cloud)",
    "framework": "React 18.2+",
    "language": "TypeScript 5.3+",
    "bundler": "Vite 5.0+"
  },
  "ui": {
    "styling": "Styled Components + Emotion",
    "3d": "Three.js + React Three Fiber",
    "animation": "Framer Motion",
    "charts": "D3.js",
    "icons": "React Icons + Custom SVGs"
  },
  "state": {
    "global": "Redux Toolkit",
    "server": "RTK Query",
    "local": "Zustand",
    "forms": "React Hook Form"
  },
  "utilities": {
    "routing": "React Router 6",
    "i18n": "i18next",
    "dates": "date-fns",
    "validation": "Zod"
  }
}
```

### Backend

```javascript
{
  "core": {
    "runtime": "Node.js 20 LTS",
    "framework": "NestJS 10+",
    "language": "TypeScript 5.3+",
    "realtime": "Socket.IO"
  },
  "databases": {
    "relational": "PostgreSQL 16",
    "cache": "Redis 7",
    "document": "MongoDB 7",
    "search": "Elasticsearch 8"
  },
  "integrations": {
    "metasploit": "msgpack-rpc",
    "burp": "REST API",
    "bloodhound": "Neo4j Cypher",
    "c2frameworks": "Custom adapters"
  },
  "utilities": {
    "validation": "class-validator",
    "orm": "Prisma",
    "auth": "Passport.js + JWT",
    "logging": "Winston + Pino"
  }
}
```

### Infrastructure

```yaml
Development:
  - Docker Compose for local environment
  - Hot reload for frontend and backend
  - Mock data generators

Production:
  - Kubernetes for Cloud deployment
  - Docker containers for all services
  - Nginx as reverse proxy
  - Let's Encrypt for SSL

Monitoring:
  - Prometheus for metrics
  - Grafana for dashboards
  - Sentry for error tracking
  - ELK stack for log aggregation
```

---

## Scalability & Performance

### Performance Targets

```yaml
UI Responsiveness:
  - 60 FPS in Orpheus 3D map
  - < 100ms command execution latency in Ghost
  - < 50ms UI interaction response time

Data Handling:
  - Support 10,000+ hosts in single workspace
  - Handle 100+ concurrent tool executions
  - Process 1000+ events per second

Network:
  - < 200ms WebSocket message latency
  - Support 100+ concurrent users (Enterprise)
  - < 1MB/s bandwidth per active user
```

### Optimization Strategies

1. **Frontend Optimization**
   - Virtual scrolling for large lists
   - Memoization for expensive calculations
   - Code splitting for faster initial load
   - Web Workers for heavy processing
   - Instanced rendering for 3D objects

2. **Backend Optimization**
   - Database indexing on frequently queried fields
   - Redis caching for hot data
   - Connection pooling
   - Query optimization
   - Background job processing

3. **Network Optimization**
   - WebSocket for real-time updates
   - Compression (gzip/brotli)
   - CDN for static assets
   - Request debouncing/throttling

---

## Security Architecture

### Threat Model

AEGIS handles highly sensitive data (compromised credentials, exploitation paths, etc.). Security is critical.

**Threats:**
1. Unauthorized access to engagement data
2. Interception of C2 communications
3. Malicious tool injections
4. Data exfiltration
5. Workspace tampering

### Security Controls

#### 1. Authentication & Authorization

```typescript
// Multi-factor authentication required
interface AuthConfig {
  mfa: {
    enabled: true,
    methods: ['totp', 'webauthn', 'backup-codes']
  },
  sessionTimeout: 3600, // 1 hour
  maxFailedAttempts: 5,
  lockoutDuration: 900 // 15 minutes
}

// Role-based access control
enum Role {
  ADMIN = 'admin',
  OPERATOR = 'operator',
  ANALYST = 'analyst',
  VIEWER = 'viewer'
}

interface Permission {
  resource: string;
  actions: ('read' | 'write' | 'delete' | 'execute')[];
}
```

#### 2. Data Encryption

```yaml
At Rest:
  - AES-256 encryption for workspace data
  - Separate encryption keys per workspace
  - Key management via KMS (AWS KMS, HashiCorp Vault)

In Transit:
  - TLS 1.3 for all network communication
  - Certificate pinning for desktop app
  - Encrypted WebSocket connections
```

#### 3. C2 Security

```typescript
interface C2SecurityConfig {
  // Encrypt all C2 traffic
  encryption: {
    enabled: true,
    algorithm: 'AES-256-GCM',
    keyRotation: 3600 // 1 hour
  },
  
  // Obfuscate C2 traffic
  obfuscation: {
    enabled: true,
    method: 'domain-fronting' | 'steganography'
  },
  
  // Certificate validation
  certificates: {
    pinning: true,
    selfSigned: true // For red team ops
  }
}
```

#### 4. Audit Logging

```typescript
interface AuditLog {
  timestamp: Date;
  userId: string;
  workspaceId: string;
  action: string;
  resource: string;
  result: 'success' | 'failure';
  ipAddress: string;
  userAgent: string;
  details: Record<string, any>;
}

// Log all sensitive operations
const auditableActions = [
  'login',
  'workspace.create',
  'workspace.delete',
  'tool.execute',
  'session.create',
  'data.export',
  'settings.change'
];
```

#### 5. Network Isolation

```yaml
Desktop (Pro):
  - Runs locally, no external connections required
  - Optional cloud sync for backups
  - Data never leaves machine unless explicitly exported

Cloud (Enterprise):
  - Dedicated VPC per customer
  - Network segmentation
  - Firewall rules restricting access
  - DDoS protection via CloudFlare
```

---

## Deployment Models

### 1. AEGIS Pro (Desktop)

**Target:** Individual pentesters, small teams

**Architecture:**
```
┌────────────────────────────────┐
│      User's Machine            │
│  ┌──────────────────────────┐  │
│  │   Electron App           │  │
│  │  ┌────────────────────┐  │  │
│  │  │ React Frontend     │  │  │
│  │  └────────────────────┘  │  │
│  │  ┌────────────────────┐  │  │
│  │  │ Node.js Backend    │  │  │
│  │  └────────────────────┘  │  │
│  │  ┌────────────────────┐  │  │
│  │  │ SQLite Database    │  │  │
│  │  └────────────────────┘  │  │
│  └──────────────────────────┘  │
│                                │
│  ┌──────────────────────────┐  │
│  │ Integrated Tools         │  │
│  │ (Nmap, Metasploit, etc.) │  │
│  └──────────────────────────┘  │
└────────────────────────────────┘
```

**Installation:**
```bash
# Download installer
wget https://aegis-platform.io/download/aegis-pro-latest.dmg

# Install
open aegis-pro-latest.dmg

# First run setup
aegis setup --install-tools
```

### 2. AEGIS Enterprise (On-Premise)

**Target:** Corporate red teams, large organizations

**Architecture:**
```
┌─────────────────────────────────────────┐
│         Corporate Network               │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │   AEGIS Core Server               │  │
│  │  ┌─────────────┬─────────────┐    │  │
│  │  │ Web App     │ API Server  │    │  │
│  │  └─────────────┴─────────────┘    │  │
│  │  ┌─────────────┬─────────────┐    │  │
│  │  │ PostgreSQL  │   Redis     │    │  │
│  │  └─────────────┴─────────────┘    │  │
│  └───────────────────────────────────┘  │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │   Tool Execution Nodes            │  │
│  │  (Isolated VMs for running tools) │  │
│  └───────────────────────────────────┘  │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │   Load Balancer                   │  │
│  └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
                    │
                    │ VPN/Zero Trust
                    ▼
        ┌─────────────────────┐
        │  Team Members       │
        │  (Browser Access)   │
        └─────────────────────┘
```

**Deployment:**
```bash
# Kubernetes deployment
kubectl apply -f aegis-enterprise.yaml

# Helm chart
helm install aegis aegis/aegis-enterprise \
  --set ingress.enabled=true \
  --set postgres.size=100Gi \
  --set replicas=3
```

### 3. AEGIS Cloud (SaaS)

**Target:** Teams without infrastructure

**Architecture:**
```
┌──────────────────────────────────────────────┐
│            AWS / Azure / GCP                  │
│                                              │
│  ┌────────────────────────────────────────┐  │
│  │  Global Load Balancer (CloudFlare)    │  │
│  └─────────────────┬──────────────────────┘  │
│                    │                         │
│     ┌──────────────┼──────────────┐          │
│     ▼              ▼              ▼          │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐      │
│  │Region US│  │Region EU│  │Region AP│      │
│  │         │  │         │  │         │      │
│  │┌───────┐│  │┌───────┐│  │┌───────┐│      │
│  ││K8s Cl.││  ││K8s Cl.││  ││K8s Cl.││      │
│  │└───────┘│  │└───────┘│  │└───────┘│      │
│  │┌───────┐│  │┌───────┐│  │┌───────┐│      │
│  ││RDS/DB ││  ││RDS/DB ││  ││RDS/DB ││      │
│  │└───────┘│  │└───────┘│  │└───────┘│      │
│  └─────────┘  └─────────┘  └─────────┘      │
│                                              │
│  ┌────────────────────────────────────────┐  │
│  │  Central Services                      │  │
│  │  • Auth (Auth0)                        │  │
│  │  • Monitoring (Datadog)                │  │
│  │  • Logging (Splunk)                    │  │
│  └────────────────────────────────────────┘  │
└──────────────────────────────────────────────┘
```

**Access:**
```
https://app.aegis-platform.io
  │
  ├─ Login with SSO
  ├─ Select workspace
  └─ Launch Nexus Interface
```

---

## Conclusion

AEGIS's architecture is designed for maximum performance, security, and extensibility. The modular design allows independent development of components while maintaining tight integration. The event-driven approach ensures real-time responsiveness across all interfaces. And the multiple deployment models provide flexibility for different customer needs—from solo operators to enterprise red teams.
