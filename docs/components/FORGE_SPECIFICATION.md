# Forge - Weaponization & Exploit Module Specification

## Overview

**Forge** is AEGIS's arsenal—a comprehensive, searchable library of every integrated offensive security tool. It's not just a list of applications; it's an intelligent weapon system that understands tool capabilities, suggests optimal usage, and provides drag-and-drop execution against targets.

---

## Core Functionality

### Primary Purpose

Forge provides:
1. **Tool Discovery:** Searchable catalog of all integrated tools
2. **Intelligent Recommendations:** Suggests tools based on target characteristics
3. **Drag-and-Drop Execution:** Intuitive tool-to-target workflow
4. **Module Configuration:** Pre-configured and custom tool parameters
5. **Exploit Database:** Integrated exploit-db with search and filtering
6. **Payload Generation:** On-the-fly payload creation and customization

---

## Layout & Position

Forge occupies the left sidebar of the Nexus interface:

```
┌─────────────────────────┐
│ ╔═══════════════════╗   │
│ ║  FORGE ARSENAL   ║   │
│ ╚═══════════════════╝   │
│                         │
│ [🔍 Search tools...]   │
│                         │
│ ┌─ Categories ───────┐ │
│ │ ▸ Reconnaissance   │ │
│ │ ▾ Web Application  │ │
│ │   • Burp Suite     │ │
│ │   • SQLmap         │ │
│ │   • Ffuf           │ │
│ │ ▸ Exploitation     │ │
│ │ ▸ Post-Exploit     │ │
│ │ ▸ C2 Frameworks    │ │
│ └────────────────────┘ │
│                         │
│ ┌─ Quick Actions ────┐ │
│ │ [Generate Payload] │ │
│ │ [Update Tools]     │ │
│ │ [Import Custom]    │ │
│ └────────────────────┘ │
└─────────────────────────┘
```

### Dimensions
- **Width:** 280px (default), resizable 240-400px
- **Height:** Full viewport minus top bar
- **Collapsible:** Yes, collapses to 48px icon bar
- **Detachable:** Can be popped out to separate window

---

## Tool Categories

### 1. Reconnaissance & OSINT

#### Network Discovery
```javascript
{
  category: 'reconnaissance/network',
  tools: [
    {
      id: 'nmap',
      name: 'Nmap',
      icon: '/assets/tools/nmap.svg',
      description: 'Network scanner and port enumeration',
      version: '7.94',
      installed: true,
      profiles: [
        {
          name: 'Quick Scan',
          command: 'nmap -F ${TARGET}',
          description: 'Fast scan of 100 most common ports'
        },
        {
          name: 'Version Detection',
          command: 'nmap -sV ${TARGET}',
          description: 'Detect service versions'
        },
        {
          name: 'Full Scan',
          command: 'nmap -sS -sV -sC -A -p- ${TARGET}',
          description: 'Comprehensive scan with OS detection'
        }
      ],
      tags: ['scanner', 'network', 'ports', 'essential'],
      compatibleTargets: ['ip', 'hostname', 'cidr'],
      outputFormats: ['xml', 'json', 'txt'],
      documentation: 'https://nmap.org/docs.html'
    },
    {
      id: 'masscan',
      name: 'Masscan',
      icon: '/assets/tools/masscan.svg',
      description: 'High-speed port scanner',
      version: '1.3.2',
      installed: true,
      profiles: [
        {
          name: 'Fast Internet Scan',
          command: 'masscan ${TARGET} -p1-65535 --rate=10000',
          description: 'Scan entire port range at high speed'
        }
      ],
      tags: ['scanner', 'fast', 'network'],
      compatibleTargets: ['ip', 'cidr'],
      outputFormats: ['xml', 'json', 'list']
    }
  ]
}
```

#### Domain Enumeration
```javascript
{
  category: 'reconnaissance/domain',
  tools: [
    {
      id: 'amass',
      name: 'Amass',
      icon: '/assets/tools/amass.svg',
      description: 'Subdomain enumeration and mapping',
      version: '4.2.0',
      installed: true,
      profiles: [
        {
          name: 'Passive Enumeration',
          command: 'amass enum -passive -d ${TARGET}',
          description: 'OSINT-only subdomain discovery'
        },
        {
          name: 'Active Enumeration',
          command: 'amass enum -active -d ${TARGET}',
          description: 'Active + passive discovery with DNS brute-force'
        }
      ],
      tags: ['subdomain', 'osint', 'dns'],
      compatibleTargets: ['domain'],
      outputFormats: ['json', 'txt']
    },
    {
      id: 'subfinder',
      name: 'Subfinder',
      icon: '/assets/tools/subfinder.svg',
      description: 'Fast subdomain discovery tool',
      version: '2.6.3',
      installed: true,
      tags: ['subdomain', 'fast'],
      compatibleTargets: ['domain']
    }
  ]
}
```

### 2. Web Application Testing

```javascript
{
  category: 'web',
  tools: [
    {
      id: 'burp-suite',
      name: 'Burp Suite Professional',
      icon: '/assets/tools/burp.svg',
      description: 'Comprehensive web security testing platform',
      version: '2023.12',
      installed: true,
      integrations: {
        headless: true,
        api: true,
        extensions: ['logger++', 'autorize', 'turbo-intruder']
      },
      profiles: [
        {
          name: 'Passive Crawl',
          description: 'Spider application without active attacks'
        },
        {
          name: 'Active Scan',
          description: 'Full vulnerability scan'
        },
        {
          name: 'Authenticated Scan',
          description: 'Scan with session handling'
        }
      ],
      tags: ['web', 'proxy', 'scanner', 'essential'],
      compatibleTargets: ['url', 'domain']
    },
    {
      id: 'sqlmap',
      name: 'SQLmap',
      icon: '/assets/tools/sqlmap.svg',
      description: 'Automatic SQL injection and database takeover',
      version: '1.7.12',
      installed: true,
      profiles: [
        {
          name: 'Basic Injection Test',
          command: 'sqlmap -u "${TARGET}" --batch',
          description: 'Test URL parameter for SQL injection'
        },
        {
          name: 'Database Enumeration',
          command: 'sqlmap -u "${TARGET}" --dbs --batch',
          description: 'List all databases'
        },
        {
          name: 'Data Dump',
          command: 'sqlmap -u "${TARGET}" -D ${DATABASE} --dump-all',
          description: 'Extract all data from database'
        }
      ],
      tags: ['web', 'sqli', 'database'],
      compatibleTargets: ['url']
    },
    {
      id: 'ffuf',
      name: 'Ffuf',
      icon: '/assets/tools/ffuf.svg',
      description: 'Fast web fuzzer',
      version: '2.1.0',
      installed: true,
      profiles: [
        {
          name: 'Directory Bruteforce',
          command: 'ffuf -u ${TARGET}/FUZZ -w /wordlists/common.txt',
          description: 'Discover hidden directories and files'
        },
        {
          name: 'Subdomain Enumeration',
          command: 'ffuf -u https://FUZZ.${TARGET} -w /wordlists/subdomains.txt',
          description: 'Bruteforce subdomains'
        }
      ],
      tags: ['web', 'fuzzer', 'bruteforce'],
      compatibleTargets: ['url', 'domain']
    }
  ]
}
```

### 3. Vulnerability Analysis

```javascript
{
  category: 'vulnerability-analysis',
  tools: [
    {
      id: 'nuclei',
      name: 'Nuclei',
      icon: '/assets/tools/nuclei.svg',
      description: 'Fast vulnerability scanner with YAML templates',
      version: '3.1.4',
      installed: true,
      templates: {
        total: 8947,
        categories: [
          'cves', 'exposures', 'misconfigurations',
          'vulnerabilities', 'takeovers', 'workflows'
        ],
        lastUpdate: '2024-01-15'
      },
      profiles: [
        {
          name: 'All Templates',
          command: 'nuclei -u ${TARGET} -t /templates/',
          description: 'Scan with all available templates'
        },
        {
          name: 'Critical Only',
          command: 'nuclei -u ${TARGET} -t /templates/ -severity critical',
          description: 'Only critical vulnerabilities'
        },
        {
          name: 'CVE Scan',
          command: 'nuclei -u ${TARGET} -t /templates/cves/',
          description: 'Known CVE detection'
        }
      ],
      tags: ['scanner', 'vulnerabilities', 'cve', 'essential'],
      compatibleTargets: ['url', 'ip', 'hostname']
    },
    {
      id: 'nessus',
      name: 'Nessus Professional',
      icon: '/assets/tools/nessus.svg',
      description: 'Enterprise vulnerability scanner',
      version: '10.6.4',
      installed: true,
      integration: 'api',
      apiEndpoint: 'https://localhost:8834',
      tags: ['scanner', 'enterprise', 'compliance'],
      compatibleTargets: ['ip', 'cidr']
    }
  ]
}
```

### 4. Exploitation

```javascript
{
  category: 'exploitation',
  tools: [
    {
      id: 'metasploit',
      name: 'Metasploit Framework',
      icon: '/assets/tools/metasploit.svg',
      description: 'Penetration testing framework',
      version: '6.3.47',
      installed: true,
      integration: {
        type: 'rpc',
        endpoint: 'http://localhost:55553/api',
        authenticated: true
      },
      modules: {
        exploits: 2437,
        payloads: 892,
        auxiliary: 1289,
        encoders: 47,
        nops: 11,
        evasion: 43
      },
      profiles: [
        {
          name: 'EternalBlue (MS17-010)',
          module: 'exploit/windows/smb/ms17_010_eternalblue',
          description: 'Windows SMB RCE',
          requiredPorts: [445]
        },
        {
          name: 'BlueKeep (CVE-2019-0708)',
          module: 'exploit/windows/rdp/cve_2019_0708_bluekeep_rce',
          description: 'Windows RDP RCE',
          requiredPorts: [3389]
        }
      ],
      tags: ['framework', 'exploitation', 'post-exploit', 'essential'],
      compatibleTargets: ['ip', 'hostname']
    }
  ]
}
```

### 5. Post-Exploitation

```javascript
{
  category: 'post-exploitation',
  tools: [
    {
      id: 'bloodhound',
      name: 'BloodHound',
      icon: '/assets/tools/bloodhound.svg',
      description: 'Active Directory attack path analysis',
      version: '4.3.1',
      installed: true,
      collector: 'SharpHound',
      integration: {
        orpheus: true, // Integrates with Orpheus map
        description: 'Attack paths visualized directly in 3D map'
      },
      profiles: [
        {
          name: 'All Collection',
          command: 'SharpHound.exe -c All',
          description: 'Collect all AD data'
        },
        {
          name: 'Session Collection',
          command: 'SharpHound.exe -c Session',
          description: 'Only user sessions'
        }
      ],
      tags: ['active-directory', 'reconnaissance', 'attack-path'],
      compatibleTargets: ['domain', 'dc']
    },
    {
      id: 'mimikatz',
      name: 'Mimikatz',
      icon: '/assets/tools/mimikatz.svg',
      description: 'Windows credential extraction',
      version: '2.2.0',
      installed: true,
      profiles: [
        {
          name: 'Dump Credentials',
          command: 'privilege::debug\nsekurlsa::logonpasswords',
          description: 'Extract plaintext passwords from LSASS'
        },
        {
          name: 'Dump Hashes',
          command: 'privilege::debug\nlsadump::sam',
          description: 'Dump SAM database hashes'
        }
      ],
      tags: ['credentials', 'windows', 'lsass'],
      compatibleTargets: ['windows-host'],
      requires: ['admin-privileges']
    },
    {
      id: 'linpeas',
      name: 'LinPEAS',
      icon: '/assets/tools/linpeas.svg',
      description: 'Linux privilege escalation scanner',
      version: '2024.01',
      installed: true,
      tags: ['privesc', 'linux', 'enumeration'],
      compatibleTargets: ['linux-host']
    },
    {
      id: 'winpeas',
      name: 'WinPEAS',
      icon: '/assets/tools/winpeas.svg',
      description: 'Windows privilege escalation scanner',
      version: '2024.01',
      installed: true,
      tags: ['privesc', 'windows', 'enumeration'],
      compatibleTargets: ['windows-host']
    }
  ]
}
```

### 6. C2 Frameworks

```javascript
{
  category: 'c2',
  tools: [
    {
      id: 'poshc2',
      name: 'PoshC2',
      icon: '/assets/tools/poshc2.svg',
      description: 'PowerShell C2 framework',
      version: '9.0',
      installed: true,
      integration: {
        unified: true, // Unified C2 dashboard in Argus
        sessionManagement: true
      },
      profiles: [
        {
          name: 'HTTP Listener',
          description: 'Standard HTTP/HTTPS implant'
        },
        {
          name: 'DNS Listener',
          description: 'DNS tunneling for restricted networks'
        }
      ],
      tags: ['c2', 'powershell', 'windows'],
      compatibleTargets: ['windows-host']
    },
    {
      id: 'sliver',
      name: 'Sliver',
      icon: '/assets/tools/sliver.svg',
      description: 'Cross-platform C2 framework',
      version: '1.5.41',
      installed: true,
      integration: {
        unified: true,
        sessionManagement: true
      },
      profiles: [
        {
          name: 'HTTP Implant',
          description: 'HTTP/S beacon'
        },
        {
          name: 'DNS Implant',
          description: 'DNS beacon'
        },
        {
          name: 'mTLS Implant',
          description: 'Mutual TLS beacon'
        }
      ],
      tags: ['c2', 'cross-platform', 'golang'],
      compatibleTargets: ['any']
    },
    {
      id: 'covenant',
      name: 'Covenant',
      icon: '/assets/tools/covenant.svg',
      description: '.NET C2 framework',
      version: '0.7',
      installed: true,
      tags: ['c2', 'dotnet', 'windows'],
      compatibleTargets: ['windows-host']
    }
  ]
}
```

### 7. Cloud & Container Security

```javascript
{
  category: 'cloud',
  tools: [
    {
      id: 'pacu',
      name: 'Pacu',
      icon: '/assets/tools/pacu.svg',
      description: 'AWS exploitation framework',
      version: '1.5.3',
      installed: true,
      tags: ['cloud', 'aws', 'exploitation'],
      compatibleTargets: ['aws']
    },
    {
      id: 'prowler',
      name: 'Prowler',
      icon: '/assets/tools/prowler.svg',
      description: 'AWS security assessment',
      version: '3.12.1',
      installed: true,
      tags: ['cloud', 'aws', 'compliance'],
      compatibleTargets: ['aws']
    },
    {
      id: 'kube-hunter',
      name: 'kube-hunter',
      icon: '/assets/tools/kube-hunter.svg',
      description: 'Kubernetes security scanner',
      version: '0.6.8',
      installed: true,
      tags: ['kubernetes', 'container', 'scanner'],
      compatibleTargets: ['kubernetes']
    }
  ]
}
```

### 8. AI & LLM Security

```javascript
{
  category: 'ai-security',
  tools: [
    {
      id: 'garak',
      name: 'Garak',
      icon: '/assets/tools/garak.svg',
      description: 'LLM vulnerability scanner',
      version: '0.9.0',
      installed: true,
      tags: ['llm', 'ai', 'security'],
      compatibleTargets: ['llm-api']
    },
    {
      id: 'llm-fuzzer',
      name: 'LLM Fuzzer',
      icon: '/assets/tools/llm-fuzzer.svg',
      description: 'Automated LLM testing',
      version: '1.2.0',
      installed: true,
      tags: ['llm', 'fuzzing'],
      compatibleTargets: ['llm-api']
    },
    {
      id: 'prompt-injection-tester',
      name: 'Prompt Injection Tester',
      icon: '/assets/tools/custom.svg',
      description: 'Custom AEGIS module for prompt injection testing',
      version: '1.0.0',
      installed: true,
      custom: true,
      tags: ['llm', 'prompt-injection', 'custom'],
      compatibleTargets: ['llm-api', 'chatbot']
    }
  ]
}
```

---

## User Interface

### Search Bar

Prominent search at the top of Forge:

```
┌───────────────────────────────────┐
│  🔍 Search tools, exploits, CVEs...│
└───────────────────────────────────┘
```

#### Search Features
- **Fuzzy Matching:** Typo-tolerant search
- **Multi-field:** Search across name, description, tags, CVEs
- **Filters:** By category, installation status, compatibility
- **Shortcuts:** Type `cve:2021-44228` to search exploits for specific CVE

```javascript
searchEngine: {
  fuzzy: true,
  fields: ['name', 'description', 'tags', 'profiles.description'],
  filters: [
    { key: 'category', type: 'multiselect' },
    { key: 'installed', type: 'boolean' },
    { key: 'tags', type: 'multiselect' },
    { key: 'compatibleWith', type: 'dynamic' } // Based on selected target
  ],
  shortcuts: {
    'cve:': 'searchCVE',
    'type:': 'searchByType',
    'tag:': 'searchByTag'
  }
}
```

### Category Tree

Collapsible tree structure:

```css
.category-tree {
  list-style: none;
  padding: 0;
  margin: 0;
}

.category-item {
  padding: 8px 12px;
  cursor: pointer;
  transition: all 0.15s ease;
  border-radius: var(--radius-sm);
  user-select: none;
}

.category-item:hover {
  background: rgba(0, 217, 255, 0.1);
}

.category-item.expanded {
  color: var(--primary-base);
}

.category-item .icon {
  margin-right: 8px;
  transition: transform 0.2s ease;
}

.category-item.expanded .icon {
  transform: rotate(90deg);
}
```

### Tool Cards

Each tool is represented as a draggable card:

```html
<div class="tool-card" draggable="true">
  <div class="tool-header">
    <img src="/assets/tools/nmap.svg" class="tool-icon" />
    <div class="tool-info">
      <div class="tool-name">Nmap</div>
      <div class="tool-version">v7.94</div>
    </div>
    <div class="tool-status installed">✓</div>
  </div>
  
  <div class="tool-description">
    Network scanner and port enumeration
  </div>
  
  <div class="tool-tags">
    <span class="tag">scanner</span>
    <span class="tag">network</span>
    <span class="tag">essential</span>
  </div>
  
  <div class="tool-actions">
    <button class="btn-icon" title="Run">▶</button>
    <button class="btn-icon" title="Configure">⚙</button>
    <button class="btn-icon" title="Help">?</button>
  </div>
</div>
```

#### Styling
```css
.tool-card {
  background: rgba(20, 20, 31, 0.6);
  border: 1px solid var(--primary-dim);
  border-radius: var(--radius-md);
  padding: var(--space-md);
  margin-bottom: var(--space-sm);
  cursor: grab;
  transition: all 0.2s ease;
}

.tool-card:hover {
  background: rgba(20, 20, 31, 0.9);
  border-color: var(--primary-base);
  box-shadow: 0 0 15px rgba(0, 217, 255, 0.2);
  transform: translateY(-2px);
}

.tool-card:active {
  cursor: grabbing;
}

.tool-card.dragging {
  opacity: 0.5;
}

.tool-icon {
  width: 32px;
  height: 32px;
  filter: drop-shadow(0 0 4px var(--primary-glow));
}

.tag {
  display: inline-block;
  padding: 2px 8px;
  background: rgba(0, 217, 255, 0.2);
  border: 1px solid var(--primary-dim);
  border-radius: var(--radius-full);
  font-size: var(--text-xs);
  color: var(--primary-base);
  margin-right: 4px;
  margin-bottom: 4px;
}
```

---

## Drag & Drop System

### Initiating Drag

When a tool card is dragged:

1. **Visual Feedback:** Card becomes semi-transparent
2. **Ghost Image:** Tool icon follows cursor with glow effect
3. **Drop Zones Activate:** Valid targets in Orpheus map highlight

```javascript
class ToolDragHandler {
  onDragStart(event, tool) {
    // Set drag data
    event.dataTransfer.setData('application/json', JSON.stringify(tool));
    
    // Create custom drag image
    const dragImage = this.createDragImage(tool);
    event.dataTransfer.setDragImage(dragImage, 25, 25);
    
    // Notify Orpheus to highlight compatible targets
    orpheus.highlightCompatibleTargets(tool.compatibleTargets);
    
    // Add dragging class
    event.target.classList.add('dragging');
  }
  
  createDragImage(tool) {
    const div = document.createElement('div');
    div.className = 'drag-ghost';
    div.innerHTML = `
      <img src="${tool.icon}" />
      <span>${tool.name}</span>
    `;
    document.body.appendChild(div);
    return div;
  }
  
  onDragEnd(event) {
    event.target.classList.remove('dragging');
    orpheus.clearHighlights();
    document.querySelector('.drag-ghost')?.remove();
  }
}
```

### Drop Targets

Valid drop targets in Orpheus map:

```javascript
class OrpheusDropTarget {
  onDragOver(event, node) {
    // Check if tool is compatible with node
    const tool = JSON.parse(event.dataTransfer.getData('application/json'));
    
    if (this.isCompatible(tool, node)) {
      event.preventDefault();
      node.element.classList.add('drop-valid');
    } else {
      node.element.classList.add('drop-invalid');
    }
  }
  
  onDrop(event, node) {
    event.preventDefault();
    const tool = JSON.parse(event.dataTransfer.getData('application/json'));
    
    // Show execution dialog
    this.showExecutionDialog(tool, node);
    
    // Clean up
    node.element.classList.remove('drop-valid', 'drop-invalid');
  }
  
  isCompatible(tool, node) {
    const toolTargets = tool.compatibleTargets;
    const nodeType = node.data.type;
    
    return toolTargets.includes(nodeType) || 
           toolTargets.includes('any');
  }
  
  showExecutionDialog(tool, node) {
    // Open modal with tool configuration
    const dialog = new ToolExecutionDialog({
      tool: tool,
      target: node,
      profiles: tool.profiles,
      onExecute: (config) => this.executeTool(config)
    });
    
    dialog.show();
  }
}
```

---

## Tool Execution Dialog

When a tool is dropped on a target, show configuration dialog:

```
┌─────────────────────────────────────────────────┐
│  Execute: Nmap → 10.10.10.5                     │
├─────────────────────────────────────────────────┤
│                                                  │
│  Profile:                                        │
│  ○ Quick Scan                                   │
│  ● Version Detection  (Recommended)             │
│  ○ Full Scan                                    │
│  ○ Custom Command                               │
│                                                  │
│  Command Preview:                                │
│  ┌──────────────────────────────────────────┐  │
│  │ nmap -sV 10.10.10.5                     │  │
│  └──────────────────────────────────────────┘  │
│                                                  │
│  Options:                                        │
│  ☑ Parse output to Orpheus map                 │
│  ☑ Save raw output to workspace                │
│  ☐ Run in background                           │
│  ☐ Send notification on completion             │
│                                                  │
│  [Cancel]                       [Execute]       │
└─────────────────────────────────────────────────┘
```

### Implementation

```javascript
class ToolExecutionDialog extends Modal {
  constructor(config) {
    super();
    this.tool = config.tool;
    this.target = config.target;
    this.profiles = config.profiles;
    this.selectedProfile = this.getRecommendedProfile();
    this.render();
  }
  
  getRecommendedProfile() {
    // Use AI/heuristics to suggest best profile
    // Based on target characteristics and engagement phase
    return this.profiles[0];
  }
  
  onProfileChange(profile) {
    this.selectedProfile = profile;
    this.updateCommandPreview();
  }
  
  updateCommandPreview() {
    const command = this.selectedProfile.command
      .replace('${TARGET}', this.target.data.ip);
    
    this.commandPreview.textContent = command;
    this.highlightSyntax();
  }
  
  async execute() {
    const config = {
      tool: this.tool.id,
      profile: this.selectedProfile.name,
      target: this.target.id,
      options: this.getOptions()
    };
    
    // Send to execution engine
    const result = await aegis.executeTool(config);
    
    // Show progress
    this.showProgress(result.jobId);
    
    this.close();
  }
}
```

---

## Exploit Database Integration

### Searchable Exploit-DB

Integrated access to exploit-db:

```
┌───────────────────────────────────┐
│  💣 Exploit Database       [⚙] [−]│
├───────────────────────────────────┤
│  [🔍 Search CVE, software...]    │
│                                   │
│  Recent/Trending:                │
│                                   │
│  ┌─────────────────────────────┐ │
│  │ CVE-2024-1234               │ │
│  │ Apache HTTP Server RCE      │ │
│  │ Published: 2024-01-10       │ │
│  │ [View] [Download]           │ │
│  └─────────────────────────────┘ │
│                                   │
│  ┌─────────────────────────────┐ │
│  │ CVE-2023-5678               │ │
│  │ WordPress Plugin SQLi       │ │
│  │ Published: 2023-12-05       │ │
│  │ [View] [Download]           │ │
│  └─────────────────────────────┘ │
└───────────────────────────────────┘
```

### Context-Aware Suggestions

When a vulnerability is discovered in Orpheus:

```javascript
ws.on('vuln:discovered', (vuln) => {
  // Automatically search exploit-db
  const exploits = await exploitDB.search({
    cve: vuln.cve,
    software: vuln.software,
    version: vuln.version
  });
  
  if (exploits.length > 0) {
    // Show notification in Forge
    forge.showNotification({
      type: 'success',
      message: `${exploits.length} exploit(s) found for ${vuln.cve}`,
      action: {
        label: 'View Exploits',
        callback: () => forge.showExploits(exploits)
      }
    });
    
    // Also update Orpheus node
    orpheus.updateNode(vuln.hostId, {
      exploits: exploits
    });
  }
});
```

---

## Payload Generator

### Generate Payloads On-Demand

Built-in payload generator:

```
┌─────────────────────────────────────────────────┐
│  🎯 Payload Generator                           │
├─────────────────────────────────────────────────┤
│                                                  │
│  Type:                                           │
│  [v] Reverse Shell                              │
│                                                  │
│  Platform:                                       │
│  [v] Windows                                    │
│                                                  │
│  Format:                                         │
│  ○ EXE    ● PowerShell    ○ HTA    ○ DLL       │
│                                                  │
│  Listener:                                       │
│  IP: [192.168.1.100]  Port: [4444]             │
│                                                  │
│  Encoding:                                       │
│  [v] Base64                                     │
│  ☑ Obfuscate                                    │
│  ☑ AMSI Bypass                                  │
│                                                  │
│  Preview:                                        │
│  ┌──────────────────────────────────────────┐  │
│  │ powershell -ep bypass -nop -c "$a=[Sy... │  │
│  └──────────────────────────────────────────┘  │
│                                                  │
│  [Generate]  [Copy to Clipboard]  [Save]       │
└─────────────────────────────────────────────────┘
```

### Integration with C2 Frameworks

Generate payloads directly for active C2 listeners:

```javascript
class PayloadGenerator {
  async generate(config) {
    const payload = {
      type: config.type,
      platform: config.platform,
      format: config.format,
      lhost: config.lhost,
      lport: config.lport,
      encoding: config.encoding,
      options: config.options
    };
    
    // Generate using appropriate C2 framework
    let result;
    
    if (config.c2 === 'metasploit') {
      result = await this.generateMsfPayload(payload);
    } else if (config.c2 === 'poshc2') {
      result = await this.generatePoshC2Payload(payload);
    } else if (config.c2 === 'sliver') {
      result = await this.generateSliverPayload(payload);
    }
    
    return result;
  }
  
  async generateMsfPayload(payload) {
    // Use Metasploit RPC
    const msfVenom = aegis.metasploit.msfvenom;
    return await msfVenom.generate({
      payload: 'windows/meterpreter/reverse_https',
      format: payload.format,
      lhost: payload.lhost,
      lport: payload.lport,
      encoder: payload.encoding ? 'x64/shikata_ga_nai' : null
    });
  }
}
```

---

## Tool Management

### Update Tools

Keep all tools up to date:

```
┌───────────────────────────────────┐
│  🔄 Tool Updates Available (3)    │
├───────────────────────────────────┤
│  ☑ Nuclei 3.1.4 → 3.1.5          │
│  ☑ Metasploit 6.3.47 → 6.3.48    │
│  ☑ Nmap 7.94 → 7.95              │
│                                   │
│  [Update Selected]  [Update All]  │
└───────────────────────────────────┘
```

### Install Custom Tools

Import custom/private tools:

```
┌─────────────────────────────────────────────────┐
│  ➕ Import Custom Tool                          │
├─────────────────────────────────────────────────┤
│                                                  │
│  Tool Name: [My Custom Scanner]                 │
│                                                  │
│  Executable Path:                                │
│  [/opt/custom/scanner] [Browse...]              │
│                                                  │
│  Category:                                       │
│  [v] Reconnaissance                             │
│                                                  │
│  Command Template:                               │
│  ┌──────────────────────────────────────────┐  │
│  │ /opt/custom/scanner -t ${TARGET} -o ... │  │
│  └──────────────────────────────────────────┘  │
│                                                  │
│  Compatible Targets:                             │
│  ☑ IP Address    ☑ Hostname    ☐ URL          │
│                                                  │
│  [Cancel]                         [Import]      │
└─────────────────────────────────────────────────┘
```

---

## Technical Implementation

### Tool Registry

```javascript
class ToolRegistry {
  constructor() {
    this.tools = new Map();
    this.categories = new Map();
    this.loadTools();
  }
  
  registerTool(tool) {
    this.tools.set(tool.id, tool);
    
    // Add to category
    if (!this.categories.has(tool.category)) {
      this.categories.set(tool.category, []);
    }
    this.categories.get(tool.category).push(tool);
  }
  
  getTool(id) {
    return this.tools.get(id);
  }
  
  getToolsByCategory(category) {
    return this.categories.get(category) || [];
  }
  
  search(query, filters = {}) {
    const results = [];
    
    for (const tool of this.tools.values()) {
      if (this.matchesTool(tool, query, filters)) {
        results.push(tool);
      }
    }
    
    return this.rankResults(results, query);
  }
  
  matchesTool(tool, query, filters) {
    // Fuzzy search implementation
    const searchFields = [
      tool.name.toLowerCase(),
      tool.description.toLowerCase(),
      ...tool.tags
    ];
    
    const queryLower = query.toLowerCase();
    return searchFields.some(field => field.includes(queryLower));
  }
}
```

---

## Conclusion

Forge transforms the overwhelming landscape of offensive security tools into an intuitive, searchable arsenal. Its drag-and-drop interface, intelligent recommendations, and deep integrations make tool selection and execution effortless. Combined with Orpheus's visual targeting and Ghost's command power, Forge completes AEGIS's trinity of core interfaces, making it the most powerful and user-friendly offensive security platform ever created.
