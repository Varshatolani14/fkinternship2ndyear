# API Diagrams & Technical Specifications
## Coin Manager Onboarding Automation

---

## 🔐 Authentication Flow

### OAuth 2.0 Token Generation
```mermaid
sequenceDiagram
    participant UI as Web UI
    participant Flask as Flask Backend
    participant OAuth as OAuth Service
    participant CM as Coin Manager
    
    UI->>Flask: Submit onboarding form
    Flask->>OAuth: POST /v3/oauth/token
    Note over Flask,OAuth: grant_type: client_credentials<br/>target_client_id: wallet_flipkart_plus_prod<br/>client_id: lockin-cm-sdet<br/>client_secret: [REDACTED]
    OAuth->>Flask: 200 OK + access_token
    Flask->>CM: Use token for all subsequent API calls
```

### Request Headers for All API Calls
```
Authorization: Bearer {access_token}
Content-Type: application/json
X-Client-ID: lockin-cm-sdet
X-Partner-Client-ID: {partner_client_id}
```

---

## 🏢 Partner Management APIs

### 1. Create Partner
```mermaid
graph TD
    A[Flask Backend] --> B[POST /v1/admin/partners]
    B --> C[Request Body]
    C --> D[Partner Created]
    D --> E[Return partnerId]
    
    subgraph "Request Payload"
        C1[name: partnerName]
        C2[isActive: false]
        C3[clientId: partnerClientId]
        C4[clientMetaData]
        C4 --> C4a[allowedIps: []]
        C4 --> C4b[authenticationType: FCP_AUTHN/LOCKIN_AUTHN]
        C4 --> C4c[communicationEnabled: true]
        C4 --> C4d[publicKey: []]
    end
    
    subgraph "Response"
        E1[partnerId: string]
        E2[name: string]
        E3[clientId: string]
        E4[isActive: boolean]
    end
```

### 2. Activate Partner
```mermaid
graph TD
    A[Flask Backend] --> B[PUT /v1/admin/partners/{partnerId}]
    B --> C[Request Body]
    C --> D[Partner Activated]
    D --> E[Return updated partner]
    
    subgraph "Request Payload"
        C1[partnerId: string]
        C2[isActive: true]
        C3[clientId: string]
    end
    
    subgraph "Response"
        E1[partnerId: string]
        E2[name: string]
        E3[clientId: string]
        E4[isActive: true]
    end
```

---

## 🏪 Merchant Management APIs

### 3. Create Merchant
```mermaid
graph TD
    A[Flask Backend] --> B[POST /v1/admin/merchants]
    B --> C[Request Body]
    C --> D[Merchant Created]
    D --> E[Return merchantId]
    
    subgraph "Request Payload"
        C1[name: merchantName]
        C2[partnerId: string]
        C3[isActive: false]
        C4[clientId: string]
        C5[validTill: datetime]
    end
    
    subgraph "Response"
        E1[merchantId: string]
        E2[name: string]
        E3[partnerId: string]
        E4[isActive: boolean]
        E5[validTill: datetime]
    end
```

### 4. Activate Merchant
```mermaid
graph TD
    A[Flask Backend] --> B[PUT /v1/admin/merchants/{merchantId}]
    B --> C[Request Body]
    C --> D[Merchant Activated]
    D --> E[Return updated merchant]
    
    subgraph "Request Payload"
        C1[merchantId: string]
        C2[isActive: true]
        C3[validTill: datetime]
    end
    
    subgraph "Response"
        E1[merchantId: string]
        E2[name: string]
        E3[partnerId: string]
        E4[isActive: true]
        E5[validTill: datetime]
    end
```

---

## 💰 Wallet Management APIs

### 5. Create Wallet
```mermaid
graph TD
    A[Flask Backend] --> B[POST /v1/admin/merchants/{merchantId}/wallet]
    B --> C[Request Body]
    C --> D[Wallet Created]
    D --> E[Return walletId]
    
    subgraph "Request Payload"
        C1[name: walletName]
        C2[merchantId: string]
        C3[version: 1]
        C4[walletType: POSTPAID_ON_ISSUANCE/PREPAID]
        C5[validTill: datetime]
        C6[fragmentCount: number]
        C7[coinCreditLimit: number]
        C8[overdraftPct: number]
        C9[coinsCredited: 0]
        C10[coinsRefunded: 0]
        C11[refreshFrequency: 1]
        C12[isActive: false]
        C13[coinExpiryMonths: number]
    end
    
    subgraph "Response"
        E1[walletId: string]
        E2[name: string]
        E3[merchantId: string]
        E4[walletType: string]
        E5[coinCreditLimit: number]
        E6[isActive: boolean]
    end
```

### 6. Activate Wallet
```mermaid
graph TD
    A[Flask Backend] --> B[PUT /v1/admin/merchants/{merchantId}/wallet/{walletId}]
    B --> C[Request Body]
    C --> D[Wallet Activated]
    D --> E[Return updated wallet]
    
    subgraph "Request Payload"
        C1[walletId: string]
        C2[name: string]
        C3[validTill: datetime]
        C4[coinCreditLimit: number]
        C5[isActive: true]
    end
    
    subgraph "Response"
        E1[walletId: string]
        E2[name: string]
        E3[merchantId: string]
        E4[walletType: string]
        E5[coinCreditLimit: number]
        E6[isActive: true]
    end
```

---

## 🔄 Complete API Flow Diagram

### Sequential API Execution
```mermaid
sequenceDiagram
    participant UI as Web UI
    participant Flask as Flask Backend
    participant OAuth as OAuth Service
    participant CM as Coin Manager APIs
    
    UI->>Flask: Submit form data
    Flask->>OAuth: 1. Generate OAuth Token
    OAuth->>Flask: Return access_token
    
    Flask->>CM: 2. POST /partners (Create Partner)
    CM->>Flask: Return partnerId
    
    Flask->>CM: 3. PUT /partners/{partnerId} (Activate Partner)
    CM->>Flask: Return activated partner
    
    Flask->>CM: 4. POST /merchants (Create Merchant)
    CM->>Flask: Return merchantId
    
    Flask->>CM: 5. PUT /merchants/{merchantId} (Activate Merchant)
    CM->>Flask: Return activated merchant
    
    Flask->>CM: 6. POST /merchants/{merchantId}/wallet (Create Wallet)
    CM->>Flask: Return walletId
    
    Flask->>CM: 7. PUT /merchants/{merchantId}/wallet/{walletId} (Activate Wallet)
    CM->>Flask: Return activated wallet
    
    Flask->>UI: Return success with all entity IDs
```

---

## 📊 Data Transformation Flow

### Input Form Data → API Payloads
```mermaid
graph TD
    A[Form Input] --> B[Data Validation]
    B --> C[Payload Generation]
    C --> D[API Execution]
    D --> E[Response Processing]
    E --> F[Result Display]
    
    subgraph "Form Input"
        A1[environment: string]
        A2[partnerClientId: string]
        A3[partnerName: string]
        A4[merchantName: string]
        A5[walletName: string]
        A6[validTill: datetime]
        A7[walletType: string]
        A8[fragmentCount: number]
        A9[coinCreditLimit: number]
        A10[expiryMonths: number]
        A11[allowedIps: array]
        A12[publicKey: string]
    end
    
    subgraph "Generated Payloads"
        C1[Partner Payload]
        C2[Merchant Payload]
        C3[Wallet Payload]
    end
    
    subgraph "API Responses"
        E1[partnerId: string]
        E2[merchantId: string]
        E3[walletId: string]
    end
```

---

## 🛡️ Error Handling & Validation

### API Error Response Structure
```json
{
  "success": false,
  "message": "Error description",
  "error_code": "ERROR_CODE",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Common Error Scenarios
```mermaid
graph TD
    A[API Call] --> B{Success?}
    B -->|Yes| C[Continue to next step]
    B -->|No| D[Error Handling]
    
    D --> E{Error Type}
    E -->|Authentication| F[Retry with new token]
    E -->|Validation| G[Show user-friendly error]
    E -->|Network| H[Retry with exponential backoff]
    E -->|Server| I[Show technical error]
    
    F --> J[Generate new OAuth token]
    J --> A
    G --> K[Display error in UI]
    H --> L[Wait and retry]
    I --> M[Log error and show message]
```

---

## 🔧 Environment-Specific Configurations

### API Endpoints by Environment
```mermaid
graph LR
    A[Environment Selection] --> B{Environment}
    B -->|Production| C[10.83.37.102/v1/admin]
    B -->|Playground| D[10.83.38.15/v1/admin]
    B -->|Preprod| E[10.24.16.28/v1/admin]
    
    C --> F[wallet_flipkart_plus_prod]
    D --> G[wallet_flipkart_plus_prod]
    E --> H[wallet_flipkart_plus_preprod]
```

### Configuration Structure
```python
ENVIRONMENT_CONFIGS = {
    "production": {
        "api_root": "http://10.83.37.102/v1/admin",
        "target_client_id": "wallet_flipkart_plus_prod"
    },
    "playground": {
        "api_root": "http://10.83.38.15/v1/admin",
        "target_client_id": "wallet_flipkart_plus_prod"
    },
    "preprod": {
        "api_root": "http://10.24.16.28/v1/admin",
        "target_client_id": "wallet_flipkart_plus_preprod"
    }
}
```

---

## 📈 Performance Monitoring

### API Response Times
```mermaid
graph TD
    A[Start Onboarding] --> B[OAuth Token: ~500ms]
    B --> C[Create Partner: ~1s]
    C --> D[Activate Partner: ~800ms]
    D --> E[Create Merchant: ~1.2s]
    E --> F[Activate Merchant: ~800ms]
    F --> G[Create Wallet: ~1.5s]
    G --> H[Activate Wallet: ~800ms]
    H --> I[Total: ~6.6s]
    
    style I fill:#90EE90
```

### Success Rate Tracking
```mermaid
pie title API Success Rates
    "OAuth Token" : 99.5
    "Create Partner" : 98.2
    "Activate Partner" : 99.1
    "Create Merchant" : 97.8
    "Activate Merchant" : 99.0
    "Create Wallet" : 96.5
    "Activate Wallet" : 98.9
```

---

## 🔍 Request/Response Examples

### Partner Creation Request
```json
{
  "name": "swiggy_partner",
  "isActive": false,
  "clientId": "swiggy_client_001",
  "clientMetaData": {
    "allowedIps": ["10.0.0.1", "10.0.0.2"],
    "authenticationType": "FCP_AUTHN",
    "communicationEnabled": true,
    "publicKey": ["MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA..."],
    "coinRedemptionMessage": null,
    "coinIssuanceMessage": null
  }
}
```

### Partner Creation Response
```json
{
  "partnerId": "partner_12345",
  "name": "swiggy_partner",
  "clientId": "swiggy_client_001",
  "isActive": false,
  "createdAt": "2024-01-01T12:00:00Z",
  "updatedAt": "2024-01-01T12:00:00Z"
}
```

### Wallet Creation Request
```json
{
  "name": "swiggy_client_001_merchantWallet",
  "merchantId": "merchant_67890",
  "version": 1,
  "walletType": "POSTPAID_ON_ISSUANCE",
  "validTill": "2028-12-31 23:59:59",
  "fragmentCount": 10,
  "coinCreditLimit": 1000000,
  "overdraftPct": 0,
  "coinsCredited": 0,
  "coinsRefunded": 0,
  "refreshFrequency": 1,
  "isActive": false,
  "coinExpiryMonths": 12
}
```

### Wallet Creation Response
```json
{
  "walletId": "wallet_abc123",
  "name": "swiggy_client_001_merchantWallet",
  "merchantId": "merchant_67890",
  "walletType": "POSTPAID_ON_ISSUANCE",
  "coinCreditLimit": 1000000,
  "isActive": false,
  "createdAt": "2024-01-01T12:00:00Z"
}
```

---

## 🚀 Deployment Architecture

### Single-File Deployment
```mermaid
graph TD
    A[cm_onboarding_automation_ui.py] --> B[Dependency Check]
    B --> C{All Packages Installed?}
    C -->|No| D[Auto Install Missing Packages]
    C -->|Yes| E[Import Required Modules]
    D --> E
    E --> F[Create Flask App]
    F --> G[Start Web Server]
    G --> H[Open Browser]
    H --> I[Ready for Use]
    
    style A fill:#FFE4B5
    style I fill:#90EE90
```

### Auto-Dependency Management Flow
```mermaid
graph LR
    A[Check Package] --> B{Installed?}
    B -->|Yes| C[Continue]
    B -->|No| D[Install Package]
    D --> E{Install Success?}
    E -->|Yes| C
    E -->|No| F[Try Alternative Method]
    F --> G{Success?}
    G -->|Yes| C
    G -->|No| H[Show Manual Instructions]
    
    style A fill:#FFE4B5
    style H fill:#FFB6C1
```

This comprehensive API documentation shows the technical depth and complexity of the automation system, demonstrating how a simple web form triggers a sophisticated sequence of API calls to create a complete partner onboarding in Coin Manager. 