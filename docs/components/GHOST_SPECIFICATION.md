# Ghost - Predictive Terminal Specification

## Overview

**Ghost** is AEGIS's integrated, predictive terminal—a command-line interface that feels like an extension of the user's mind. It's not just a bash shell; it's an intelligent, context-aware command environment that understands the state of the engagement and provides real-time assistance, autocomplete, and session management.

---

## Core Functionality

### Primary Purpose

Ghost provides:
1. **Unified Command Interface:** Single terminal for all tools and frameworks
2. **Context-Aware Autocomplete:** Predicts commands based on current engagement state
3. **Multi-Shell Support:** Seamlessly switch between bash, PowerShell, Meterpreter, Python, and more
4. **Session Management:** Manage all active shells from one interface
5. **Syntax Highlighting:** Real-time syntax highlighting with glowing effects
6. **Inline Help:** Instant documentation without leaving the terminal

---

## Visual Design

### Layout

Ghost occupies the bottom panel of the Nexus interface:

```
┌────────────────────────────────────────────────────────────┐
│  [Session Tabs]                                      [···] │
├────────────────────────────────────────────────────────────┤
│  [Terminal Content - Scrollable]                           │
│                                                             │
│  aegis> nmap -sV 10.10.10.0/24                            │
│  Starting Nmap 7.94 ( https://nmap.org )                  │
│  Nmap scan report for 10.10.10.5                          │
│  Host is up (0.00050s latency).                           │
│  PORT    STATE SERVICE      VERSION                        │
│  445/tcp open  microsoft-ds  Microsoft Windows SMB         │
│                                                             │
├────────────────────────────────────────────────────────────┤
│  aegis> █                                                  │
│  [Autocomplete Suggestions]                                │
└────────────────────────────────────────────────────────────┘
```

### Styling

#### Background & Transparency
```css
.ghost-terminal {
  background: rgba(10, 10, 15, 0.92);
  backdrop-filter: blur(10px);
  border-top: 1px solid var(--primary-base);
  box-shadow: 0 -4px 8px rgba(0, 0, 0, 0.4);
  font-family: var(--font-mono);
  font-size: 14px;
  line-height: 1.6;
  color: var(--text-primary);
}
```

#### Prompt
```css
.ghost-prompt {
  color: var(--primary-base);
  text-shadow: 0 0 8px var(--primary-glow);
  font-weight: 600;
  user-select: none;
}

/* Different prompt styles for different contexts */
.ghost-prompt.local::before {
  content: 'aegis> ';
}

.ghost-prompt.meterpreter::before {
  content: 'meterpreter> ';
  color: var(--success-base);
  text-shadow: 0 0 8px var(--success-glow);
}

.ghost-prompt.ssh::before {
  content: 'ssh:user@10.10.10.5> ';
  color: var(--secondary-base);
}
```

#### Cursor
```css
.ghost-cursor {
  display: inline-block;
  width: 8px;
  height: 18px;
  background: var(--primary-base);
  box-shadow: 0 0 10px var(--primary-base);
  animation: blink 1s infinite;
  margin-left: 2px;
}

@keyframes blink {
  0%, 49% { opacity: 1; }
  50%, 100% { opacity: 0; }
}
```

### Syntax Highlighting

#### Command (first word)
```css
.syntax-command {
  color: var(--primary-base);
  font-weight: 600;
  text-shadow: 0 0 6px var(--primary-glow);
}
```

#### Flags & Options
```css
.syntax-flag {
  color: var(--secondary-base);
}
```

#### Arguments (IPs, domains, paths)
```css
.syntax-argument {
  color: var(--success-base);
}

.syntax-argument.ip-address {
  color: var(--success-base);
  text-decoration: underline;
  cursor: pointer;
}
```

#### Strings
```css
.syntax-string {
  color: #ff6b9d;
}
```

#### Numbers
```css
.syntax-number {
  color: #c792ea;
}
```

#### Comments
```css
.syntax-comment {
  color: var(--text-tertiary);
  font-style: italic;
}
```

#### Errors
```css
.syntax-error {
  color: var(--tertiary-base);
  text-shadow: 0 0 8px var(--tertiary-glow);
  text-decoration: wavy underline;
}
```

### Output Styling

#### Standard Output
```css
.terminal-output {
  color: var(--text-primary);
  white-space: pre-wrap;
  word-wrap: break-word;
}
```

#### Error Output
```css
.terminal-error {
  color: var(--tertiary-base);
  background: rgba(255, 0, 85, 0.1);
  padding: 2px 4px;
  border-left: 3px solid var(--tertiary-base);
  margin: 4px 0;
}
```

#### Success Messages
```css
.terminal-success {
  color: var(--success-base);
  text-shadow: 0 0 6px var(--success-glow);
}

.terminal-success::before {
  content: '✓ ';
}
```

#### Warning Messages
```css
.terminal-warning {
  color: var(--secondary-base);
  background: rgba(255, 149, 0, 0.1);
  padding: 2px 4px;
  border-left: 3px solid var(--secondary-base);
  margin: 4px 0;
}

.terminal-warning::before {
  content: '⚠ ';
}
```

---

## Autocomplete System

### Context-Aware Suggestions

Ghost analyzes the current state and provides intelligent suggestions:

#### Level 1: Command Suggestions

As the user types, Ghost suggests commands:

```
User types: "n"
Suggestions:
  nmap        - Network scanner
  nc          - Netcat
  nuclei      - Vulnerability scanner
  netstat     - Network statistics
```

#### Level 2: Contextual Arguments

After a command is typed, suggest relevant arguments:

```
User types: "nmap "
Suggestions based on context:
  -sV 10.10.10.5       - Scan recently discovered host
  -sS -A 10.10.10.0/24 - Full scan of target network
  -p- 10.10.10.5       - All ports on high-value target
```

#### Level 3: Smart Completion

Integrate with Orpheus map data:

```
User types: "exploit "
Suggestions based on selected node:
  ms17_010_eternalblue          - Target is vulnerable
  java_rmi_server               - RMI port open on target
  apache_struts2_rce            - Apache detected on target
```

### Autocomplete UI

```
┌────────────────────────────────────────────────────────────┐
│  aegis> nmap█                                              │
├────────────────────────────────────────────────────────────┤
│  🔍 Suggestions (↑↓ to navigate, Tab to complete, Esc to cancel)
│                                                             │
│  ▸ nmap -sV 10.10.10.5                                     │
│    Scan recently discovered host                           │
│    Quick version detection                                 │
│                                                             │
│    nmap -sS -A 10.10.10.0/24                               │
│    Full scan of target network                             │
│    Aggressive scan with OS detection                       │
│                                                             │
│    nmap -p- --min-rate 10000 10.10.10.5                    │
│    Fast all-port scan                                      │
│    For high-value targets                                  │
└────────────────────────────────────────────────────────────┘
```

Styling:
```css
.autocomplete-panel {
  position: absolute;
  bottom: 100%;
  left: 0;
  right: 0;
  max-height: 300px;
  background: rgba(20, 20, 31, 0.98);
  border: 1px solid var(--primary-base);
  border-bottom: none;
  border-radius: 8px 8px 0 0;
  box-shadow: 0 -4px 12px rgba(0, 217, 255, 0.3);
  overflow-y: auto;
  animation: slideUp 0.2s ease;
}

.autocomplete-item {
  padding: 12px 16px;
  cursor: pointer;
  transition: all 0.15s ease;
  border-left: 3px solid transparent;
}

.autocomplete-item.selected {
  background: rgba(0, 217, 255, 0.1);
  border-left-color: var(--primary-base);
}

.autocomplete-item:hover {
  background: rgba(0, 217, 255, 0.15);
}

.autocomplete-command {
  color: var(--primary-base);
  font-weight: 600;
  font-size: 16px;
  margin-bottom: 4px;
}

.autocomplete-description {
  color: var(--text-secondary);
  font-size: 13px;
  margin-bottom: 2px;
}

.autocomplete-meta {
  color: var(--text-tertiary);
  font-size: 12px;
  font-style: italic;
}
```

---

## Session Management

### Session Tabs

Multiple sessions can be open simultaneously:

```
┌────────────────────────────────────────────────────────────┐
│  [Local] [SSH: 10.10.10.5] [Meterpreter #1] [+]           │
└────────────────────────────────────────────────────────────┘
```

#### Tab Styling
```css
.session-tabs {
  display: flex;
  background: var(--bg-secondary);
  border-bottom: 1px solid var(--primary-dim);
  padding: 0;
  gap: 2px;
}

.session-tab {
  padding: 8px 16px;
  background: var(--bg-primary);
  border: 1px solid var(--primary-dim);
  border-bottom: none;
  border-radius: 8px 8px 0 0;
  color: var(--text-secondary);
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  gap: 8px;
  position: relative;
}

.session-tab.active {
  background: rgba(10, 10, 15, 0.92);
  border-color: var(--primary-base);
  color: var(--primary-base);
  box-shadow: 0 0 10px var(--primary-glow);
}

.session-tab:not(.active):hover {
  background: var(--bg-tertiary);
  color: var(--text-primary);
}

.session-tab-icon {
  width: 16px;
  height: 16px;
}

.session-tab-close {
  margin-left: 8px;
  opacity: 0;
  transition: opacity 0.2s ease;
}

.session-tab:hover .session-tab-close {
  opacity: 1;
}
```

#### Session Types & Icons

Each session type has a distinct icon and color:

```javascript
sessionTypes: {
  local: {
    icon: '🖥️',
    color: '#00d9ff',
    label: 'Local'
  },
  ssh: {
    icon: '🔐',
    color: '#ff9500',
    label: 'SSH'
  },
  meterpreter: {
    icon: '⚡',
    color: '#00ff88',
    label: 'Meterpreter'
  },
  poshc2: {
    icon: '💠',
    color: '#00ff88',
    label: 'PoshC2'
  },
  python: {
    icon: '🐍',
    color: '#ffdd57',
    label: 'Python'
  },
  powershell: {
    icon: '⚙️',
    color: '#0178d4',
    label: 'PowerShell'
  }
}
```

### Session Quick Switch

Keyboard shortcuts for fast switching:

```
Ctrl+1    - Switch to tab 1
Ctrl+2    - Switch to tab 2
...
Ctrl+9    - Switch to tab 9
Ctrl+Tab  - Next tab
Ctrl+Shift+Tab - Previous tab
Ctrl+W    - Close current tab
Ctrl+T    - New local tab
```

---

## Inline Help System

### Help Tooltips

Hover over any command to see instant help:

```
User types: "nmap -sV"
                   ^ hover here
                   
Tooltip appears:
┌─────────────────────────────────────┐
│ -sV (Version Detection)             │
│                                     │
│ Probes open ports to determine      │
│ service/version info                │
│                                     │
│ Example: nmap -sV 10.10.10.5       │
│                                     │
│ Common combinations:                │
│ • -sV -sC  (with scripts)          │
│ • -sV -A   (aggressive)            │
└─────────────────────────────────────┘
```

### Command Documentation

Type `help <command>` or `<command> --help` for detailed docs:

```
aegis> help nmap

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  NMAP - Network Scanner
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Nmap ("Network Mapper") is a network exploration and
  security auditing tool.

  Common Usage:
  
  • Quick Scan
    nmap -F <target>
    
  • Version Detection
    nmap -sV <target>
    
  • Full Scan
    nmap -sS -sV -sC -A <target>

  Integrated Features:
  
  ✓ Results automatically parsed into Orpheus Map
  ✓ Discovered vulnerabilities fed to Nuclei
  ✓ Open ports highlighted in Host Profile

  [View Full Documentation] [Examples] [Video Tutorial]
```

Styling:
```css
.help-document {
  background: rgba(10, 10, 15, 0.98);
  border: 1px solid var(--primary-base);
  border-radius: 8px;
  padding: 24px;
  margin: 16px 0;
  box-shadow: 0 0 20px var(--primary-glow);
}

.help-title {
  font-size: 24px;
  color: var(--primary-base);
  text-shadow: 0 0 10px var(--primary-glow);
  border-bottom: 2px solid var(--primary-base);
  padding-bottom: 8px;
  margin-bottom: 16px;
}

.help-section {
  margin: 16px 0;
}

.help-section-title {
  font-size: 16px;
  color: var(--success-base);
  font-weight: 600;
  margin-bottom: 8px;
}

.help-code {
  background: rgba(0, 217, 255, 0.05);
  border-left: 3px solid var(--primary-base);
  padding: 8px 12px;
  margin: 8px 0;
  font-family: var(--font-mono);
  color: var(--text-primary);
}
```

---

## Command History

### History Navigation

- **Up Arrow:** Previous command
- **Down Arrow:** Next command
- **Ctrl+R:** Reverse search through history

### Persistent History

All commands are saved across sessions:

```javascript
history: {
  maxEntries: 10000,
  persistent: true,
  storageLocation: '~/.aegis/ghost_history',
  excludePatterns: [
    /^password\s/i,
    /^token\s/i,
    /^secret\s/i
  ]
}
```

### History Search

Press `Ctrl+R` to enter reverse search mode:

```
(reverse-i-search)`sql': sqlmap -u http://10.10.10.5/login.php --dbs
                          ^
                          matches "sql"
```

Type to filter, press Enter to execute, Esc to cancel.

---

## Special Features

### Command Aliases

User-defined shortcuts:

```
aegis> alias
Configured aliases:

  qs      → nmap -F
  fs      → nmap -sS -sV -sC -A
  vuln    → nuclei -t /templates/
  shells  → sessions -l

aegis> alias webscan="ffuf -u FUZZ -w wordlist.txt"
✓ Alias 'webscan' created

aegis> webscan http://target.com/
(executes: ffuf -u http://target.com/FUZZ -w wordlist.txt)
```

### Command Chaining

Execute multiple commands in sequence:

```
aegis> nmap -sV 10.10.10.5 && nuclei -u http://10.10.10.5 && burp-scan http://10.10.10.5
       │                        │                               │
       └─ Run nmap first       └─ Then nuclei                  └─ Finally burp
```

Indicators:
- `&&` - Execute next if previous succeeds
- `||` - Execute next if previous fails
- `;` - Execute next regardless

Visual feedback shows progress:

```
[✓] nmap -sV 10.10.10.5 (completed in 15.3s)
[⚙] nuclei -u http://10.10.10.5 (in progress...)
[○] burp-scan http://10.10.10.5 (pending)
```

### Piping & Redirection

Standard Unix-style piping:

```
aegis> nmap -sV 10.10.10.0/24 | grep "open" > open_ports.txt
```

Ghost understands common patterns and visualizes them:

```
┌──────────┐     ┌────────┐     ┌─────────────┐
│   nmap   │ ──▶ │  grep  │ ──▶ │ open_ports  │
└──────────┘     └────────┘     └─────────────┘
  Scanning        Filtering       Writing
```

### Background Jobs

Run long-running commands in the background:

```
aegis> nmap -p- 10.10.10.0/24 &
[1] Background job started: nmap -p- 10.10.10.0/24
Job ID: #1
View logs: job logs 1
Kill job: job kill 1

aegis> jobs
Active Background Jobs:

  [1] nmap -p- 10.10.10.0/24
      Started: 2m 15s ago
      Status: Running (45% complete)
      [View Logs] [Bring to Foreground] [Kill]
```

### Macro Recording

Record and replay command sequences:

```
aegis> macro record recon
● Recording macro 'recon'...

aegis> nmap -sV $TARGET
aegis> nuclei -u http://$TARGET
aegis> whatweb http://$TARGET

aegis> macro stop
✓ Macro 'recon' saved (3 commands)

aegis> macro run recon TARGET=10.10.10.5
Executing macro 'recon'...
  [1/3] nmap -sV 10.10.10.5
  [2/3] nuclei -u http://10.10.10.5
  [3/3] whatweb http://10.10.10.5
✓ Macro completed in 42.3s
```

---

## Integration with AEGIS Components

### Orpheus Map Integration

Commands can reference selected nodes:

```
aegis> select
Selected nodes: 10.10.10.5, 10.10.10.8

aegis> nmap -sV $SELECTED
Executing: nmap -sV 10.10.10.5 10.10.10.8
```

Special variables:
- `$SELECTED` - Currently selected nodes
- `$COMPROMISED` - All compromised hosts
- `$UNSCANNED` - Discovered but not scanned
- `$CRITICAL` - High-value targets

### Argus Dashboard Integration

View active sessions and switch to them:

```
aegis> sessions

Active Sessions:

  [1] meterpreter: CORP\Administrator @ 10.10.10.5
      Opened: 15m ago via ms17_010_eternalblue
      [Interact] [Kill]

  [2] ssh: root @ 10.10.10.8
      Opened: 3m ago via password spray
      [Interact] [Kill]

aegis> session 1
Switching to Meterpreter session #1...

meterpreter> getuid
Server username: CORP\Administrator
```

### Forge Integration

Quick access to tools:

```
aegis> tools
Available Tools:

  Reconnaissance
  • nmap, masscan, amass, subfinder...

  Web
  • burp, sqlmap, ffuf, nikto...

  Exploitation
  • metasploit, exploit-db...

  Post-Exploitation
  • mimikatz, bloodhound, winpeas...

aegis> tool bloodhound
Opening BloodHound interface...
Collector: SharpHound
Upload data to visualize AD attack paths in Orpheus.
```

---

## Advanced Input Features

### Multi-Line Input

For complex commands or scripts:

```
aegis> \
... for ip in $(cat ips.txt); do
...   nmap -sV $ip
... done
```

Enter `\` to enable multi-line mode. Press Enter twice to execute.

### Vim/Emacs Keybindings

Choose your preferred editing style:

```
aegis> set keybindings=vim
✓ Keybindings set to Vim mode

// Now you can use Vim commands
ESC - Command mode
i - Insert mode
dd - Delete line
0 - Jump to start
$ - Jump to end
```

### Clipboard Integration

Copy/paste with smart detection:

```
// User pastes:
10.10.10.5
10.10.10.8
10.10.10.15

Ghost detects IP list and suggests:
┌─────────────────────────────────────┐
│ Detected: IP address list (3)      │
│                                     │
│ Would you like to:                 │
│ • Scan all IPs with Nmap           │
│ • Add to target list               │
│ • Import as custom file            │
└─────────────────────────────────────┘
```

---

## Security Features

### Credential Protection

Ghost never displays credentials in plain text:

```
aegis> ssh user@10.10.10.5
Password: ••••••••
✓ Connected

// In history:
aegis> ssh user@10.10.10.5
// Password omitted
```

### Command Sanitization

Warn about potentially destructive commands:

```
aegis> rm -rf /workspace/*

⚠ WARNING: Destructive Command Detected
This command will permanently delete all workspace data.

Are you sure? Type 'yes' to confirm: _
```

### Audit Logging

All commands logged for compliance:

```javascript
auditLog: {
  enabled: true,
  location: '~/.aegis/audit.log',
  format: 'json',
  includes: [
    'timestamp',
    'user',
    'workspace',
    'command',
    'exitCode',
    'duration'
  ]
}
```

---

## Performance Optimization

### Virtual Scrolling

For large output, use virtual scrolling:
- Only render visible lines
- Maintain smooth scrolling
- Support millions of lines

### Output Throttling

Prevent UI freeze from high-frequency output:

```javascript
outputThrottle: {
  maxLinesPerSecond: 1000,
  bufferSize: 10000,
  pauseThreshold: 50000 // Pause rendering beyond this
}
```

When paused, show:
```
Output paused (127,483 lines buffered)
[Resume Rendering] [Jump to End] [Save to File]
```

---

## Technical Implementation

### Command Parser

```javascript
class CommandParser {
  parse(input) {
    const ast = this.tokenize(input);
    return {
      command: ast.command,
      args: ast.arguments,
      flags: ast.flags,
      pipes: ast.pipes,
      redirects: ast.redirects,
      variables: ast.variables
    };
  }
  
  tokenize(input) {
    // Lexical analysis
  }
  
  validate(ast) {
    // Syntax validation
  }
}
```

### Autocomplete Engine

```javascript
class AutocompleteEngine {
  constructor() {
    this.commandRegistry = new Map();
    this.contextProviders = [];
  }
  
  registerCommand(command, definition) {
    this.commandRegistry.set(command, definition);
  }
  
  async getSuggestions(input, context) {
    const tokens = this.tokenize(input);
    const suggestions = [];
    
    // Get command suggestions
    if (tokens.length === 1) {
      suggestions.push(...this.getCommandSuggestions(tokens[0]));
    }
    
    // Get contextual suggestions
    for (const provider of this.contextProviders) {
      suggestions.push(...await provider.getSuggestions(tokens, context));
    }
    
    return this.rankSuggestions(suggestions, input);
  }
  
  rankSuggestions(suggestions, input) {
    // Fuzzy matching + context ranking
  }
}
```

### Session Manager

```javascript
class SessionManager {
  constructor() {
    this.sessions = new Map();
    this.activeSessionId = null;
  }
  
  createSession(type, config) {
    const session = new Session(type, config);
    this.sessions.set(session.id, session);
    return session;
  }
  
  switchSession(sessionId) {
    this.activeSessionId = sessionId;
    this.emit('session-changed', sessionId);
  }
  
  getActiveSession() {
    return this.sessions.get(this.activeSessionId);
  }
}
```

---

## Conclusion

Ghost is more than a terminal—it's an intelligent command interface that understands the offensive security workflow. Its predictive capabilities, seamless integration with other AEGIS components, and cinematic design make it a powerful tool for red team operations.
