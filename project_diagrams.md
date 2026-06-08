# PROJECT DIAGRAMS FOR INTERNSHIP PRESENTATION

## PROJECT 1: LOKIN-WATCHER - DATABASE VALIDATION & ALERTING

### System Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Client Layer  │    │   API Layer     │    │  Service Layer  │
│                 │    │                 │    │                 │
│  REST API       │───▶│  Controllers    │───▶│  Business Logic │
│  Endpoints      │    │  (Host/Policy)  │    │  (Strategy)     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │  Data Layer     │
                                              │                 │
                                              │  JOOQ + MySQL   │
                                              │  Type-safe DB   │
                                              └─────────────────┘
```

### Host Management Flow
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Database  │───▶│   Host      │───▶│  Connection │───▶│  Validation │
│  Credentials│    │  Onboarding │    │   Testing   │    │   & Store   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                                    │
                                                                    ▼
                                              ┌─────────────┐    ┌─────────────┐
                                              │   Policy    │◀───│  Active     │
                                              │  Creation   │    │  Host       │
                                              └─────────────┘    └─────────────┘
```

### Policy Execution Flow
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Query     │───▶│  Threshold  │───▶│  Execution  │───▶│  Validation │
│ Definition  │    │  Check      │    │  (Rundeck)  │    │   Result    │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                                    │
                                                                    ▼
                                              ┌─────────────┐    ┌─────────────┐
                                              │   Email     │◀───│  Breach     │
                                              │  Alert      │    │  Detected   │
                                              └─────────────┘    └─────────────┘
```

---

## PROJECT 2: COIN MANAGER ONBOARDING AUTOMATION

### API Orchestration Flow
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   OAuth     │───▶│  Create     │───▶│  Activate   │───▶│  Create     │
│   Token     │    │  Partner    │    │  Partner    │    │  Merchant   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                                    │
                                                                    ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Activate   │◀───│  Create     │◀───│  Activate   │◀───│  Create     │
│  Wallet     │    │  Wallet     │    │  Merchant   │    │  Merchant   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

### UI Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Flask Web     │    │  OAuth 2.0      │    │  API            │
│   Application   │───▶│  Authentication  │───▶│  Orchestration  │
│                 │    │                 │    │                 │
│  Single Page    │    │  Client         │    │  Sequential     │
│  UI Interface   │    │  Credentials    │    │  API Calls      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │  Progress       │
                                              │  Tracking &     │
                                              │  Result Display │
                                              └─────────────────┘
```

### Before vs After
```
BEFORE: Manual Process
┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐
│ Manual  │─▶│ Manual  │─▶│ Manual  │─▶│ Manual  │─▶│ 15-20   │
│ API 1   │  │ API 2   │  │ API 3   │  │ API 4   │  │ minutes │
└─────────┘  └─────────┘  └─────────┘  └─────────┘  └─────────┘

AFTER: Automated Process
┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐
│ Single  │─▶│ Auto    │─▶│ Auto    │─▶│ Auto    │─▶│ 1-2     │
│ Click   │  │ API 1   │  │ API 2   │  │ API 3   │  │ minutes │
└─────────┘  └─────────┘  └─────────┘  └─────────┘  └─────────┘
```

---

## PROJECT 3: CNC NFR EVALUATION & ANALYSIS

### Performance Testing Framework
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Locust    │───▶│  Kubernetes │───▶│  Prometheus │───▶│  Grafana    │
│  Load Test  │    │  Container  │    │  Metrics    │    │  Dashboard  │
│             │    │  Orchestr.  │    │  Collection │    │             │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                                    │
                                                                    ▼
                                              ┌─────────────┐    ┌─────────────┐
                                              │  AlertZ     │◀───│  Performance │
                                              │  Alerts     │    │  Analysis    │
                                              └─────────────┘    └─────────────┘
```

### Test Scenarios
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   10 Users  │    │   20 Users  │    │  100 Users  │
│  Baseline   │    │  Moderate   │    │  High Load  │
│  Testing    │    │  Load Test  │    │  Testing    │
└─────────────┘    └─────────────┘    └─────────────┘
       │                   │                   │
       ▼                   ▼                   ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  RPS: XXX   │    │  RPS: XXX   │    │  RPS: XXX   │
│  CPU: XXX%  │    │  CPU: XXX%  │    │  CPU: XXX%  │
│  Mem: XXX%  │    │  Mem: XXX%  │    │  Mem: XXX%  │
└─────────────┘    └─────────────┘    └─────────────┘
```

### Performance Analysis Flow
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Load      │───▶│  Monitor    │───▶│  Analyze    │───▶│  Optimize   │
│  Generation │    │  Metrics    │    │  Bottlenecks│    │  Performance │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

---

## PROJECT 4: EMAIL/SMTP INTEGRATION

### Email System Architecture
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  System     │───▶│  Email      │───▶│  SMTP       │───▶│  Email      │
│  Event      │    │  Template   │    │  Server     │    │  Delivery   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                                    │
                                                                    ▼
                                              ┌─────────────┐    ┌─────────────┐
                                              │  Error      │◀───│  Delivery   │
                                              │  Handling   │    │  Tracking   │
                                              └─────────────┘    └─────────────┘
```

### Template System Flow
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Dynamic    │───▶│  Variable   │───▶│  Template   │───▶│  Final      │
│  Content    │    │  Substitution│   │  Engine     │    │  Email      │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

### Integration with Archival Manager
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Archival       │    │  Email/SMTP     │    │  Notification   │
│  Manager        │───▶│  Integration    │───▶│  System         │
│                 │    │                 │    │                 │
│  Automated      │    │  Event-driven   │    │  Operational    │
│  Triggers       │    │  Email Sending  │    │  Alerts         │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## TECHNICAL SKILLS DIAGRAM

### Technology Stack Overview
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Backend        │    │  Database       │    │  DevOps         │
│  Development    │    │  & ORM          │    │  & Monitoring   │
│                 │    │                 │    │                 │
│  • Java 17      │    │  • MySQL        │    │  • Kubernetes   │
│  • Spring Boot  │    │  • JOOQ         │    │  • Prometheus   │
│  • Python       │    │  • Type-safe    │    │  • Grafana      │
│  • Flask        │    │  • Queries      │    │  • AlertZ       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │  Design         │
                                              │  Patterns       │
                                              │                 │
                                              │  • Strategy     │
                                              │  • Factory      │
                                              │  • DAO          │
                                              └─────────────────┘
```

### Project Impact Summary
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Project 1  │    │  Project 2  │    │  Project 3  │    │  Project 4  │
│             │    │             │    │             │    │             │
│  Automated  │    │  90% Time   │    │  Performance│    │  Automated  │
│  Database   │    │  Reduction  │    │  Evaluation │    │  Email      │
│  Validation │    │             │    │             │    │  Alerts     │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

---

*These diagrams are designed to be easily copied and pasted into any document. They use simple ASCII characters and are optimized for readability and presentation purposes.* 