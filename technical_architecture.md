# Technical Architecture & System Design
## Coin Manager Onboarding Automation

---

## 🏗️ System Architecture Overview

### High-Level Architecture
```mermaid
graph TB
    subgraph "User Layer"
        A[On-call Engineer]
        B[Web Browser]
    end
    
    subgraph "Presentation Layer"
        C[Flask Web Server]
        D[HTML/CSS/JS UI]
        E[Bootstrap 5 Components]
    end
    
    subgraph "Application Layer"
        F[Python Flask App]
        G[Request Handler]
        H[Form Validator]
        I[Progress Tracker]
    end
    
    subgraph "Integration Layer"
        J[OAuth 2.0 Client]
        K[HTTP Request Manager]
        L[API Orchestrator]
    end
    
    subgraph "External Services"
        M[OAuth Service]
        N[Coin Manager APIs]
        O[Partner Management]
        P[Merchant Management]
        Q[Wallet Management]
    end
    
    A --> B
    B --> C
    C --> D
    D --> E
    C --> F
    F --> G
    G --> H
    H --> I
    F --> J
    J --> K
    K --> L
    L --> M
    L --> N
    N --> O
    N --> P
    N --> Q
    
    style A fill:#e1f5fe
    style F fill:#fff3e0
    style L fill:#f3e5f5
    style N fill:#e8f5e8
```

---

## 🔧 Component Architecture

### Flask Application Structure
```mermaid
graph TD
    A[cm_onboarding_automation_ui.py] --> B[Dependency Manager]
    A --> C[Flask App Creator]
    A --> D[Configuration Manager]
    
    B --> E[Package Checker]
    B --> F[Auto Installer]
    B --> G[Import Manager]
    
    C --> H[Route Definitions]
    C --> I[Template Engine]
    C --> J[Error Handlers]
    
    D --> K[Environment Configs]
    D --> L[OAuth Settings]
    D --> M[API Endpoints]
    
    H --> N[/onboard Route]
    H --> O[/index Route]
    
    N --> P[Form Processor]
    N --> Q[API Orchestrator]
    N --> R[Response Handler]
    
    style A fill:#FFE4B5
    style N fill:#90EE90
    style P fill:#87CEEB
```

---

## 🔄 Data Flow Architecture

### Complete Data Flow
```mermaid
graph LR
    A[User Input] --> B[Form Validation]
    B --> C[Data Transformation]
    C --> D[OAuth Token Request]
    D --> E[API Orchestration]
    E --> F[Response Processing]
    F --> G[Result Display]
    
    subgraph "User Input"
        A1[Environment Selection]
        A2[Partner Details]
        A3[Wallet Configuration]
        A4[Advanced Settings]
    end
    
    subgraph "API Orchestration"
        E1[Create Partner]
        E2[Activate Partner]
        E3[Create Merchant]
        E4[Activate Merchant]
        E5[Create Wallet]
        E6[Activate Wallet]
    end
    
    subgraph "Response Processing"
        F1[Partner ID]
        F2[Merchant ID]
        F3[Wallet ID]
        F4[Status Validation]
    end
    
    style A fill:#e1f5fe
    style E fill:#fff3e0
    style G fill:#e8f5e8
```

---

## 🔐 Authentication & Security Architecture

### OAuth 2.0 Flow
```mermaid
sequenceDiagram
    participant U as User
    participant F as Flask App
    participant O as OAuth Service
    participant C as Coin Manager
    
    U->>F: Submit onboarding form
    F->>F: Validate form data
    F->>O: Request OAuth token
    Note over F,O: grant_type: client_credentials<br/>target_client_id: wallet_flipkart_plus_prod<br/>client_id: lockin-cm-sdet
    O->>F: Return access_token
    F->>C: API calls with Bearer token
    C->>F: API responses
    F->>U: Display results
    
    Note over F: All subsequent API calls<br/>use the same token
```

### Security Layers
```mermaid
graph TD
    A[User Input] --> B[Input Validation]
    B --> C[Data Sanitization]
    C --> D[OAuth Authentication]
    D --> E[API Authorization]
    E --> F[Request Headers]
    F --> G[External API Call]
    
    subgraph "Security Measures"
        B1[Form Validation]
        B2[Type Checking]
        B3[Length Validation]
        
        C1[SQL Injection Prevention]
        C2[XSS Prevention]
        C3[Special Character Escaping]
        
        D1[Client Credentials]
        D2[Token Management]
        D3[Token Refresh]
        
        E1[Environment Isolation]
        E2[Request Validation]
        E3[Error Handling]
    end
    
    style A fill:#e1f5fe
    style G fill:#e8f5e8
```

---

## 🎨 User Interface Architecture

### Frontend Component Structure
```mermaid
graph TD
    A[HTML Template] --> B[Bootstrap 5 Framework]
    B --> C[Responsive Layout]
    C --> D[Form Components]
    C --> E[Progress Components]
    C --> F[Modal Components]
    
    D --> G[Environment Selector]
    D --> H[Partner Configuration]
    D --> I[Wallet Configuration]
    D --> J[Advanced Settings]
    
    E --> K[Progress Steps]
    E --> L[Status Indicators]
    E --> M[Loading States]
    
    F --> N[Error Modal]
    F --> O[Loading Modal]
    F --> P[Success Modal]
    
    subgraph "JavaScript Functions"
        Q[Form Validation]
        R[Progress Tracking]
        S[Error Handling]
        T[API Communication]
    end
    
    style A fill:#FFE4B5
    style D fill:#87CEEB
    style E fill:#90EE90
```

### UI State Management
```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> FormFilling: User starts filling form
    FormFilling --> Validation: User submits form
    Validation --> Processing: Form is valid
    Validation --> Error: Form has errors
    Processing --> ProgressTracking: Start API calls
    ProgressTracking --> Success: All APIs succeed
    ProgressTracking --> Error: Any API fails
    Error --> FormFilling: User corrects errors
    Success --> Idle: User starts new onboarding
    Processing --> Idle: User cancels
```

---

## 🔌 API Integration Architecture

### API Orchestration Pattern
```mermaid
graph TD
    A[Form Submission] --> B[Validate Input]
    B --> C[Generate OAuth Token]
    C --> D[Create Partner]
    D --> E[Activate Partner]
    E --> F[Create Merchant]
    F --> G[Activate Merchant]
    G --> H[Create Wallet]
    H --> I[Activate Wallet]
    I --> J[Return Results]
    
    subgraph "Error Handling"
        K[Token Error]
        L[Partner Error]
        M[Merchant Error]
        N[Wallet Error]
    end
    
    C --> K
    D --> L
    F --> M
    H --> N
    
    K --> O[Retry Logic]
    L --> O
    M --> O
    N --> O
    
    O --> P[User Notification]
    
    style A fill:#e1f5fe
    style J fill:#e8f5e8
    style P fill:#ffebee
```

### API Request/Response Flow
```mermaid
sequenceDiagram
    participant UI as Web UI
    participant F as Flask Backend
    participant A as API Orchestrator
    participant O as OAuth Service
    participant C as Coin Manager
    
    UI->>F: Submit form data
    F->>A: Process onboarding request
    A->>O: Request OAuth token
    O->>A: Return access_token
    
    A->>C: POST /partners
    C->>A: Return partnerId
    A->>C: PUT /partners/{partnerId}
    C->>A: Return activated partner
    
    A->>C: POST /merchants
    C->>A: Return merchantId
    A->>C: PUT /merchants/{merchantId}
    C->>A: Return activated merchant
    
    A->>C: POST /merchants/{merchantId}/wallet
    C->>A: Return walletId
    A->>C: PUT /merchants/{merchantId}/wallet/{walletId}
    C->>A: Return activated wallet
    
    A->>F: Return all results
    F->>UI: Display success with IDs
```

---

## 🛡️ Error Handling Architecture

### Comprehensive Error Management
```mermaid
graph TD
    A[API Call] --> B{Success?}
    B -->|Yes| C[Continue Process]
    B -->|No| D[Error Classification]
    
    D --> E{Error Type}
    E -->|Authentication| F[Token Refresh]
    E -->|Validation| G[User Input Error]
    E -->|Network| H[Retry with Backoff]
    E -->|Server| I[Technical Error]
    E -->|Timeout| J[Connection Error]
    
    F --> K[Generate New Token]
    G --> L[Show Form Error]
    H --> M[Exponential Backoff]
    I --> N[Log Technical Error]
    J --> O[Connection Retry]
    
    K --> A
    L --> P[User Correction]
    M --> A
    N --> Q[User Notification]
    O --> A
    
    P --> A
    Q --> R[Graceful Degradation]
    
    style A fill:#e1f5fe
    style C fill:#e8f5e8
    style L fill:#ffebee
```

### Error Recovery Strategies
```mermaid
graph LR
    A[Error Detected] --> B{Error Category}
    
    B -->|Transient| C[Retry Strategy]
    B -->|Permanent| D[User Notification]
    B -->|System| E[Graceful Degradation]
    
    C --> F[Exponential Backoff]
    C --> G[Token Refresh]
    C --> H[Connection Retry]
    
    D --> I[Form Validation Error]
    D --> J[API Error Message]
    D --> K[Configuration Error]
    
    E --> L[Fallback Mode]
    E --> M[Partial Success]
    E --> N[Manual Instructions]
    
    style A fill:#ffebee
    style F fill:#fff3e0
    style I fill:#e8f5e8
```

---

## 🚀 Deployment Architecture

### Single-File Deployment Model
```mermaid
graph TD
    A[cm_onboarding_automation_ui.py] --> B[Entry Point]
    B --> C[Dependency Checker]
    C --> D{All Packages Installed?}
    
    D -->|No| E[Auto Installer]
    D -->|Yes| F[Module Importer]
    
    E --> G[Try Standard Install]
    G --> H{Success?}
    H -->|No| I[Try User Install]
    H -->|Yes| F
    
    I --> J{Success?}
    J -->|No| K[Try Break System Packages]
    J -->|Yes| F
    
    K --> L{Success?}
    L -->|No| M[Show Manual Instructions]
    L -->|Yes| F
    
    F --> N[Flask App Creation]
    N --> O[Route Registration]
    O --> P[Server Startup]
    P --> Q[Browser Launch]
    Q --> R[Ready for Use]
    
    style A fill:#FFE4B5
    style R fill:#90EE90
    style M fill:#FFB6C1
```

### Environment Configuration
```mermaid
graph LR
    A[Environment Selection] --> B{Environment Type}
    
    B -->|Production| C[Production Config]
    B -->|Playground| D[Playground Config]
    B -->|Preprod| E[Preprod Config]
    
    C --> F[API Root: 10.83.37.102]
    C --> G[Client ID: wallet_flipkart_plus_prod]
    C --> H[Safety Warnings]
    
    D --> I[API Root: 10.83.38.15]
    D --> J[Client ID: wallet_flipkart_plus_prod]
    D --> K[Standard Mode]
    
    E --> L[API Root: 10.24.16.28]
    E --> M[Client ID: wallet_flipkart_plus_preprod]
    E --> N[Testing Mode]
    
    style A fill:#e1f5fe
    style C fill:#ffebee
    style D fill:#fff3e0
    style E fill:#e8f5e8
```

---

## 📊 Performance Architecture

### Response Time Optimization
```mermaid
graph TD
    A[User Request] --> B[Form Validation: ~50ms]
    B --> C[OAuth Token: ~500ms]
    C --> D[Create Partner: ~1000ms]
    D --> E[Activate Partner: ~800ms]
    E --> F[Create Merchant: ~1200ms]
    F --> G[Activate Merchant: ~800ms]
    G --> H[Create Wallet: ~1500ms]
    H --> I[Activate Wallet: ~800ms]
    I --> J[Total: ~6.6s]
    
    subgraph "Optimization Strategies"
        K[Parallel Processing]
        L[Connection Pooling]
        M[Token Caching]
        N[Request Batching]
    end
    
    style A fill:#e1f5fe
    style J fill:#90EE90
```

### Scalability Considerations
```mermaid
graph LR
    A[Single User] --> B[Concurrent Users]
    B --> C[Load Balancing]
    C --> D[Horizontal Scaling]
    
    subgraph "Scalability Features"
        E[Stateless Design]
        F[Connection Pooling]
        G[Token Management]
        H[Error Recovery]
    end
    
    subgraph "Performance Monitoring"
        I[Response Time Tracking]
        J[Success Rate Monitoring]
        K[Error Rate Tracking]
        L[Resource Usage]
    end
    
    style A fill:#e1f5fe
    style D fill:#e8f5e8
```

---

## 🔧 Configuration Management

### Environment-Specific Settings
```python
# Environment Configuration Structure
ENVIRONMENT_CONFIGS = {
    "production": {
        "api_root": "http://10.83.37.102/v1/admin",
        "target_client_id": "wallet_flipkart_plus_prod",
        "safety_level": "high",
        "warnings": True
    },
    "playground": {
        "api_root": "http://10.83.38.15/v1/admin",
        "target_client_id": "wallet_flipkart_plus_prod",
        "safety_level": "medium",
        "warnings": False
    },
    "preprod": {
        "api_root": "http://10.24.16.28/v1/admin",
        "target_client_id": "wallet_flipkart_plus_preprod",
        "safety_level": "low",
        "warnings": False
    }
}
```

### Auto-Dependency Management
```python
# Package Management Strategy
REQUIRED_PACKAGES = {
    'requests': 'requests',
    'flask': 'Flask',
    'urllib3': 'urllib3'
}

# Installation Methods (in order of preference)
INSTALLATION_METHODS = [
    [sys.executable, '-m', 'pip', 'install', package_name],
    [sys.executable, '-m', 'pip', 'install', '--user', package_name],
    [sys.executable, '-m', 'pip', 'install', '--break-system-packages', package_name]
]
```

---

## 🎯 System Design Principles

### Design Patterns Used
1. **Single Responsibility Principle:** Each component has one clear purpose
2. **Dependency Injection:** External dependencies are injected
3. **Error Handling Pattern:** Comprehensive error management
4. **Configuration Pattern:** Environment-specific settings
5. **Template Pattern:** Reusable UI components

### Architecture Benefits
- **Modularity:** Easy to maintain and extend
- **Scalability:** Can handle increased load
- **Reliability:** Comprehensive error handling
- **Security:** Multiple security layers
- **Usability:** Intuitive user interface
- **Deployability:** Single-file deployment

This technical architecture demonstrates a well-designed, production-ready system that efficiently automates complex business processes while maintaining high standards of reliability, security, and user experience. 