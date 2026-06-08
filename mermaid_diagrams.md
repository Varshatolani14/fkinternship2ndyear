# MERMAID DIAGRAMS FOR INTERNSHIP PRESENTATION

## PROJECT 1: LOKIN-WATCHER - DATABASE VALIDATION & ALERTING

### System Architecture
```mermaid
graph TD
    A[Client Layer<br/>REST API Endpoints] --> B[API Layer<br/>Controllers<br/>Host/Policy]
    B --> C[Service Layer<br/>Business Logic<br/>Strategy Pattern]
    C --> D[Data Layer<br/>JOOQ + MySQL<br/>Type-safe DB]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
```

### Host Management Flow
```mermaid
graph LR
    A[Database<br/>Credentials] --> B[Host<br/>Onboarding]
    B --> C[Connection<br/>Testing]
    C --> D[Validation<br/>& Store]
    D --> E[Active Host]
    E --> F[Policy<br/>Creation]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
```

### Policy Execution Flow
```mermaid
graph LR
    A[Query<br/>Definition] --> B[Threshold<br/>Check]
    B --> C[Execution<br/>Rundeck]
    C --> D[Validation<br/>Result]
    D --> E[Breach<br/>Detected]
    E --> F[Email<br/>Alert]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
```

---

## PROJECT 2: COIN MANAGER ONBOARDING AUTOMATION

### API Orchestration Flow
```mermaid
graph LR
    A[OAuth<br/>Token] --> B[Create<br/>Partner]
    B --> C[Activate<br/>Partner]
    C --> D[Create<br/>Merchant]
    D --> E[Activate<br/>Merchant]
    E --> F[Create<br/>Wallet]
    F --> G[Activate<br/>Wallet]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
    style G fill:#e0f2f1
```

### UI Architecture
```mermaid
graph TD
    A[Flask Web<br/>Application<br/>Single Page UI] --> B[OAuth 2.0<br/>Authentication<br/>Client Credentials]
    B --> C[API<br/>Orchestration<br/>Sequential API Calls]
    C --> D[Progress<br/>Tracking &<br/>Result Display]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
```

### Before vs After Comparison
```mermaid
graph TD
    subgraph "BEFORE: Manual Process"
        A1[Manual API 1] --> A2[Manual API 2]
        A2 --> A3[Manual API 3]
        A3 --> A4[Manual API 4]
        A4 --> A5[15-20 minutes]
    end
    
    subgraph "AFTER: Automated Process"
        B1[Single Click] --> B2[Auto API 1]
        B2 --> B3[Auto API 2]
        B3 --> B4[Auto API 3]
        B4 --> B5[1-2 minutes]
    end
    
    style A1 fill:#ffcdd2
    style A2 fill:#ffcdd2
    style A3 fill:#ffcdd2
    style A4 fill:#ffcdd2
    style A5 fill:#ffcdd2
    style B1 fill:#c8e6c9
    style B2 fill:#c8e6c9
    style B3 fill:#c8e6c9
    style B4 fill:#c8e6c9
    style B5 fill:#c8e6c9
```

---

## PROJECT 3: CNC NFR EVALUATION & ANALYSIS

### Performance Testing Framework
```mermaid
graph LR
    A[Locust<br/>Load Test] --> B[Kubernetes<br/>Container<br/>Orchestration]
    B --> C[Prometheus<br/>Metrics<br/>Collection]
    C --> D[Grafana<br/>Dashboard]
    D --> E[Performance<br/>Analysis]
    E --> F[AlertZ<br/>Alerts]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
```

### Test Scenarios
```mermaid
graph TD
    A[10 Users<br/>Baseline Testing] --> D[RPS: XXX<br/>CPU: XXX%<br/>Mem: XXX%]
    B[20 Users<br/>Moderate Load Test] --> E[RPS: XXX<br/>CPU: XXX%<br/>Mem: XXX%]
    C[100 Users<br/>High Load Testing] --> F[RPS: XXX<br/>CPU: XXX%<br/>Mem: XXX%]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
```

### Performance Analysis Flow
```mermaid
graph LR
    A[Load<br/>Generation] --> B[Monitor<br/>Metrics]
    B --> C[Analyze<br/>Bottlenecks]
    C --> D[Optimize<br/>Performance]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
```

---

## PROJECT 4: EMAIL/SMTP INTEGRATION

### Email System Architecture
```mermaid
graph LR
    A[System<br/>Event] --> B[Email<br/>Template]
    B --> C[SMTP<br/>Server]
    C --> D[Email<br/>Delivery]
    D --> E[Delivery<br/>Tracking]
    E --> F[Error<br/>Handling]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
    style F fill:#f1f8e9
```

### Template System Flow
```mermaid
graph LR
    A[Dynamic<br/>Content] --> B[Variable<br/>Substitution]
    B --> C[Template<br/>Engine]
    C --> D[Final<br/>Email]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
```

### Integration with Archival Manager
```mermaid
graph LR
    A[Archival<br/>Manager<br/>Automated Triggers] --> B[Email/SMTP<br/>Integration<br/>Event-driven Email]
    B --> C[Notification<br/>System<br/>Operational Alerts]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
```

---

## TECHNICAL SKILLS DIAGRAM

### Technology Stack Overview
```mermaid
graph TD
    A[Backend Development<br/>• Java 17<br/>• Spring Boot<br/>• Python<br/>• Flask] --> D[Design Patterns<br/>• Strategy<br/>• Factory<br/>• DAO]
    B[Database & ORM<br/>• MySQL<br/>• JOOQ<br/>• Type-safe Queries] --> D
    C[DevOps & Monitoring<br/>• Kubernetes<br/>• Prometheus<br/>• Grafana<br/>• AlertZ] --> D
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
```

### Project Impact Summary
```mermaid
graph LR
    A[Project 1<br/>Automated<br/>Database<br/>Validation] --> E[Technical Excellence<br/>Full-stack Development<br/>Business Impact<br/>Operational Efficiency]
    B[Project 2<br/>90% Time<br/>Reduction<br/>API Automation] --> E
    C[Project 3<br/>Performance<br/>Evaluation<br/>Bottleneck Analysis] --> E
    D[Project 4<br/>Automated<br/>Email<br/>Alerts] --> E
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
```

### Complete Project Flow
```mermaid
graph TD
    A[Project 1<br/>Database Validation<br/>& Alerting] --> E[Internship Success<br/>Technical Excellence<br/>Business Impact<br/>Career Growth]
    B[Project 2<br/>API Automation<br/>90% Efficiency] --> E
    C[Project 3<br/>Performance Testing<br/>& Analysis] --> E
    D[Project 4<br/>Email Integration<br/>& Notifications] --> E
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#fce4ec
```

---

## USAGE INSTRUCTIONS

### Where to Use These Mermaid Diagrams:

1. **GitHub/GitLab**: Add to README files or documentation
2. **Notion**: Paste directly into Notion pages
3. **Confluence**: Use Mermaid plugin
4. **Markdown Files**: Any platform supporting Mermaid
5. **Documentation**: Technical documentation and wikis

### How to Use:

1. **Copy the Mermaid code** from any diagram above
2. **Paste into your platform** that supports Mermaid
3. **The diagram will render automatically** in supported platforms
4. **Customize colors** by modifying the style statements
5. **Adjust layout** by modifying the graph direction (TD, LR, etc.)

### Customization Tips:

- **Change colors**: Modify the `fill:#colorcode` in style statements
- **Change direction**: Use `graph TD` (top-down) or `graph LR` (left-right)
- **Add nodes**: Follow the same pattern as existing nodes
- **Modify text**: Change the text inside the square brackets

---

*These Mermaid diagrams provide interactive, professional visualizations that can be embedded in any platform supporting Mermaid syntax.* 