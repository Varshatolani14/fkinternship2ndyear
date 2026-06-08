# FLIPKART INTERNSHIP PRESENTATION DOCUMENTATION
## Summer Internship - Flipkart Loyalty Team

---

## 📋 **PRESENTATION OVERVIEW**

**Intern:** Varsha Tolani  
**Role:** Flipkart Runway Intern  
**Team:** Loyalty (SuperCoins)  
**Duration:** 2 months  
**Email:** varsha.tolani@flipkart.com  

---

## 🎯 **PROJECT PORTFOLIO**

### **Project 1: Lokin-watcher - The Alerting Service of Lockin**
**Duration:** 2 months | **Team:** Loyalty | **Domain:** SuperCoins  
**Tech Stack:** Java 17, Spring Boot 3.2.0, JOOQ, MySQL, Lombok

#### **Problem Statement**
Manual execution of database validation queries requiring constant monitoring, with no automated system to validate query outputs against thresholds. Rundeck email functionality not working, leading to lack of automated alerting for failures.

**Specific Challenges:**
- Manual process to check if data is greater/lesser than expected values
- Need to validate database query outputs automatically against defined thresholds
- Manual process for running 50+ queries across multiple databases
- Rundeck limitations: email alerts not functional, manual job creation required
- No centralized system for managing database credentials and connections

#### **Solution Approach**
Automated Host & Policy Management System with:
- **Host Management:** Database connections with credentials and validation
- **Policy Management:** Query definitions with thresholds and scheduling
- **Automated Scheduling:** Integration with Rundeck for job execution
- **Alerting System:** Email notifications for threshold breaches and failures
- **Centralized Management:** Single system for all database operations

#### **Technical Implementation**
- **Design Patterns:** Strategy Pattern for different host and policy types
- **Key Classes:** Host, Policy, HostStrategy, PolicyStrategy, DatabaseHostStrategy
- **Database:** MySQL with JOOQ for type-safe operations
- **API:** RESTful endpoints for host and policy management
- **Integration:** Rundeck for job scheduling and execution

#### **Business Impact**
- Automated database query validation and alerting
- Eliminated manual monitoring of database queries
- Centralized host and policy management system
- Enhanced operational efficiency for on-call teams
- Production-ready service with robust architecture

---

### **Project 2: Coin Manager Onboarding Automation**
**Duration:** 2 months | **Team:** Loyalty | **Domain:** SuperCoins  
**Tech Stack:** Python, Flask, Requests, OAuth 2.0, Auto-dependency Management

#### **Problem Statement**
Manual onboarding process where on-call team manually executes 6 sequential APIs for each partner onboarding. Process involves creating Partner, Merchant, and Wallet entities with manual payload creation and API testing.

**Specific Challenges:**
- On-call had to wake up at midnight to run all APIs and test them manually
- Complex OAuth 2.0 token generation for API authentication
- Sequential API dependencies (Partner → Merchant → Wallet)
- Manual payload creation for each API call
- 15-20 minutes per onboarding request

#### **Solution Approach**
Automated UI-Based Solution with:
- **Single-page Flask web application**
- **OAuth 2.0 client credentials flow for authentication**
- **Sequential API orchestration with error handling**
- **Real-time progress tracking and validation**
- **Auto-dependency management for seamless deployment**

#### **Technical Implementation**
**API Orchestration Flow:**
1. OAuth Token Generation (Client Credentials Grant)
2. Create Partner API with validation
3. Activate Partner API
4. Create Merchant API with partner reference
5. Activate Merchant API
6. Create Wallet API with merchant reference
7. Activate Wallet API

#### **Business Impact**
- **Time Reduction:** 15-20 minutes → 1-2 minutes (90% reduction)
- **Bandwidth Reduction:** 90% decrease in on-call task load
- **Error Reduction:** Automated validation eliminates manual errors
- **Efficiency Gain:** Single-click operation vs. manual API execution

---

### **Project 3: CNC NFR Evaluation & Analysis**
**Duration:** 2 months | **Team:** Loyalty | **Domain:** SuperCoins  
**Tech Stack:** Locust, Grafana, Kubernetes, Prometheus, AlertZ

#### **Problem Statement**
Need for comprehensive Non-Functional Requirements (NFR) evaluation and analysis for CNC service which is used in SuperCoins calculation. Performance testing and bottleneck identification required.

#### **Solution Approach**
Performance Testing & Analysis Framework:
- **Load Testing:** Locust for simulating user traffic
- **Monitoring:** Grafana dashboards for real-time metrics
- **Container Orchestration:** Kubernetes for scalable deployment
- **Metrics Collection:** Prometheus for performance data
- **Alerting:** AlertZ for performance threshold alerts

#### **Technical Implementation**
- **Test Scenarios:** 10, 20, 100 users with varying load patterns
- **Performance Metrics:** RPS (Requests Per Second), CPU usage, Memory usage
- **Bottleneck Analysis:** Identified performance bottlenecks and optimization opportunities
- **Monitoring:** Real-time performance monitoring and alerting

#### **Business Impact**
- Comprehensive performance evaluation of CNC service
- Identified performance bottlenecks and optimization opportunities
- Enhanced service reliability and scalability
- Improved user experience through performance optimization

---

### **Project 4: Email/SMTP Integration**
**Duration:** 2 months | **Team:** Loyalty | **Domain:** SuperCoins  
**Tech Stack:** SMTP, Email Service, Template System

#### **Problem Statement**
Need for automated email notification system for operational alerts and system notifications. Integration with archival manager for automated email sending capabilities.

#### **Solution Approach**
Email Integration System:
- **SMTP Protocol:** Secure email transmission
- **Automated Sending:** Template-based email system
- **Error Handling:** Comprehensive error handling and retry mechanisms
- **Integration:** Seamless integration with archival manager

#### **Technical Implementation**
- **SMTP Configuration:** Secure email server configuration
- **Template System:** Dynamic email templates with variable substitution
- **Automated Triggers:** Event-driven email notifications
- **Monitoring:** Email delivery tracking and failure handling

#### **Business Impact**
- Automated email notifications for operational alerts
- Improved communication and alerting capabilities
- Enhanced system monitoring and notification
- Streamlined operational processes

---

## 🎯 **PRESENTATION STRUCTURE**

### **Opening (2-3 minutes)**
- Introduction and role overview
- Team and domain context
- Project portfolio overview

### **Project 1: Lokin-watcher (8 slides - 8-10 minutes)**
1. **Project Overview** - High-level introduction
2. **Problem Statement** - Manual database validation challenges
3. **Solution Approach** - Automated host & policy management
4. **Technical Implementation** - Core components and design patterns
5. **Host Management System** - Database connection management
6. **Policy Management System** - Query validation and scheduling
7. **Results & Impact** - Business achievements and technical excellence
8. **Conclusion & Future Work** - Project summary and enhancements

### **Project 2: Coin Manager Onboarding (5 slides - 5-7 minutes)**
1. **Project Overview** - Automated onboarding tool
2. **Problem Statement** - Manual API execution challenges
3. **Solution Approach** - UI-based automation
4. **Technical Implementation** - API orchestration and OAuth
5. **Solution Impact & Results** - 90% efficiency improvement
6. **Conclusion & Future Enhancements** - Success summary and roadmap

### **Project 3: CNC NFR Evaluation (2 slides - 2-3 minutes)**
1. **Project Overview** - Performance testing framework
2. **Problem Statement** - NFR evaluation requirements
3. **Solution & Results** - Performance analysis and optimization

### **Project 4: Email/SMTP Integration (3 slides - 3-4 minutes)**
1. **Project Overview** - Email notification system
2. **Problem Statement** - Automated alerting requirements
3. **Solution & Impact** - SMTP integration and business value

### **Closing (2-3 minutes)**
- Summary of achievements
- Technical skills demonstrated
- Learning outcomes
- Future aspirations

---

## 📊 **KEY METRICS & ACHIEVEMENTS**

### **Quantified Impact**
- **Project 1:** Automated database validation eliminating manual monitoring
- **Project 2:** 90% reduction in onboarding time (15-20 mins → 1-2 mins)
- **Project 3:** Comprehensive performance evaluation and bottleneck identification
- **Project 4:** Automated email notification system for operational alerts

### **Technical Skills Demonstrated**
- **Backend Development:** Java 17, Spring Boot, Python, Flask
- **Database:** MySQL, JOOQ, Type-safe queries
- **Design Patterns:** Strategy Pattern, Factory Pattern, DAO Pattern
- **API Integration:** OAuth 2.0, REST APIs, HTTP clients
- **Performance Testing:** Locust, Grafana, Kubernetes, Prometheus
- **DevOps:** Container orchestration, monitoring, alerting
- **Web Development:** HTML5, CSS3, JavaScript, Bootstrap

### **Business Impact**
- **Operational Efficiency:** Automated processes reducing manual work
- **Error Reduction:** Automated validation eliminating human errors
- **Scalability:** Performance optimization and monitoring capabilities
- **User Experience:** Streamlined processes and improved response times

---

## 🎯 **PRESENTATION TIPS**

### **Technical Depth**
- Emphasize design patterns and architectural decisions
- Highlight problem-solving approach and technical challenges
- Demonstrate understanding of business impact

### **Storytelling**
- Start with problem statement to create context
- Show solution approach and technical implementation
- End with quantifiable results and business impact

### **Confidence Points**
- All projects are production-ready with comprehensive error handling
- Demonstrated full-stack development capabilities
- Showed ability to work with multiple technologies and frameworks
- Delivered quantifiable business value and operational improvements

### **Q&A Preparation**
- Be ready to explain technical decisions and trade-offs
- Understand the business context and impact of each project
- Prepare to discuss future enhancements and scalability considerations
- Know the technology stack and implementation details thoroughly

---

## 📁 **FILES & RESOURCES**

### **Web Portfolio**
- `index.html` - Main portfolio page
- `project1.html` - Detailed Project 1 page
- `project2.html` - Detailed Project 2 page
- `project3.html` - Detailed Project 3 page
- `project4.html` - Detailed Project 4 page

### **Slide Content**
- `project1_slides.txt` - 8 slides for Project 1
- `project2_slides.txt` - 5 slides for Project 2
- `project3_slides.txt` - 2 slides for Project 3 (to be created)
- `project4_slides.txt` - 3 slides for Project 4

### **Technical Files**
- `cm_onboarding_automation_ui.py` - Project 2 implementation
- Various diagram files for Project 1 visualizations

---

## 🚀 **PRESENTATION DELIVERY**

### **Total Duration:** 20-25 minutes
### **Q&A Time:** 10-15 minutes
### **Total Session:** 35-40 minutes

### **Key Messages to Convey**
1. **Technical Excellence:** Demonstrated full-stack development capabilities
2. **Problem-Solving:** Addressed real business challenges with innovative solutions
3. **Business Impact:** Delivered quantifiable improvements in operational efficiency
4. **Learning & Growth:** Showed ability to work with diverse technologies
5. **Future Potential:** Ready for challenging technical roles

---

*This documentation serves as a comprehensive guide for your internship presentation, ensuring you cover all key aspects of your projects while demonstrating technical excellence and business impact.* 