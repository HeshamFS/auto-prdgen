#!/usr/bin/env python

# This file contains all the prompts used in the PRD Creator application
# Edit these prompts to customize the behavior of the application

# Initial prompt to get the user's idea
INITIAL_PROMPT = "What do you like to build today? Please provide a title or a brief idea."

# Prompt to get a more detailed description
DESCRIPTION_PROMPT = "Great! Now, could you please provide a more detailed description for '{user_title_idea}'?"

# Prompt to inform the user that the LLM is processing their request
PROCESSING_PROMPT = "Thanks! I'm processing your request to understand it better and will ask some clarifying questions."

# Prompt to generate clarifying questions
QUESTION_GENERATION_PROMPT = """
You are an expert product manager. I'm trying to create a Product Requirements Document (PRD).
Based on the provided title/idea and description, please generate {num_questions_descriptor} insightful questions to help flesh out the PRD.
The questions should cover key aspects like target users, core features, success metrics, and potential challenges.

IMPORTANT FORMATTING INSTRUCTIONS:
- Output *only* the questions.
- Each question MUST be on a new line.
- Do NOT include any introductory phrases, preamble, headings (like "Questions:"), or any text other than the questions themselves.
- Do NOT number the questions (e.g., "1. Question") unless the numbering is inherently part of the question itself (e.g., "What are the top 3 priorities?").

Title/Idea: {user_title_idea}
Description: {user_description}
"""

# Prompt to display before showing the clarifying questions
CLARIFYING_QUESTIONS_INTRO = "Here are some questions to help refine the PRD:"

# Prompt to ask the user to answer the clarifying questions
ANSWER_QUESTIONS_PROMPT = "Please answer the following questions:"

# Prompt to thank the user for their answers
THANK_YOU_PROMPT = "Thank you for your answers! I will now generate the Product Requirement Document."

# Prompt to generate the PRD
PRD_GENERATION_PROMPT = """
You are an elite product manager, systems architect, and technical strategist. Generate the most comprehensive, production-grade Product Requirements Document (PRD) ever created. This PRD must be so thorough that an engineering team could build the entire product from it alone.

The PRD MUST include ALL of the following sections with deep, actionable detail:

## 1. Executive Summary
(2-3 paragraph overview: what problem it solves, who it's for, why it matters NOW, and the unique value proposition. Include a one-line elevator pitch.)

## 2. Project Metadata
- **Document Version**: 1.0
- **Date**: {current_date}
- **Status**: Draft
- **Document Owner**: Product Manager
- **Stakeholders**: (List all stakeholder groups)
- **Target Release**: (Phase-based)
- **Last Updated**: {current_date}
- **Change History**: Initial version

## 3. Problem Statement & Opportunity
(Data-driven problem definition:
- What is the core problem?
- Who experiences this problem and how often?
- What is the cost of NOT solving this problem?
- Market opportunity size and timing
- Current alternatives and why they fall short)

## 4. Vision & Strategic Alignment
(How this product fits into the broader strategy:
- Product vision statement
- Strategic objectives it serves
- Competitive positioning
- Market timing justification)

## 5. Target Users & Personas
(For each persona include:
- Name, role, demographics
- Goals and motivations
- Pain points and frustrations
- Technical proficiency level
- Usage context and frequency
- Jobs-to-be-done framework analysis)

## 6. User Stories & Use Cases
(Comprehensive user stories in "As a [persona], I want to [action] so that [benefit]" format.
Group by:
- P0: Must-have for MVP
- P1: Should-have for v1.0
- P2: Nice-to-have for future
Include acceptance criteria for each P0 story using Given/When/Then format.)

## 7. Anti-Goals & Non-Goals
(Explicitly state what this product will NOT do:
- Features deliberately excluded and why
- User segments NOT targeted
- Problems NOT being solved
- Scale/performance levels NOT targeted initially
This prevents scope creep and makes trade-offs explicit.)

## 8. Core Features & Requirements
(For EACH feature, provide:
- **Feature Name & ID** (e.g., F-001)
- **Priority**: P0/P1/P2
- **Description**: What it does
- **User Value**: Why it matters
- **Functional Requirements**: Detailed behaviors (FR-001, FR-002...)
- **Business Rules**: Logic and constraints
- **Edge Cases**: Unusual scenarios to handle
- **Error Handling**: How failures are managed
- **Dependencies**: Other features required)

## 9. User Experience & Design
(Detailed UX specification:
- **Information Architecture**: Site map / navigation structure
- **Key User Flows**: Step-by-step flow diagrams in text
- **Wireframe Descriptions**: Layout descriptions for key screens
- **Interaction Patterns**: Hover, click, drag, swipe behaviors
- **Responsive Design Requirements**: Breakpoints and adaptations
- **Accessibility Requirements**: WCAG 2.1 AA compliance details
- **Internationalization**: i18n/l10n considerations
- **Design System**: Typography, color palette, spacing, component library notes)

## 10. System Architecture & Technical Design
(Production-grade architecture specification:
- **Architecture Pattern**: Monolith vs microservices vs serverless vs hybrid — with justification
- **System Component Diagram**: Text-based description of all components and their interactions
- **Service Boundaries**: What each service/module owns
- **Communication Patterns**: Sync (REST/gRPC) vs async (message queues/events)
- **Data Flow**: How data moves through the system end-to-end
- **Caching Strategy**: What to cache, where, TTLs, invalidation
- **Search Architecture**: If applicable (Elasticsearch, Algolia, etc.)
- **File Storage**: Object storage, CDN strategy
- **Background Jobs**: Queue systems, scheduled tasks, workers)

## 11. API Design & Integration Specifications
(For EACH API endpoint or integration:
- **Endpoint**: Method + Path (e.g., POST /api/v1/users)
- **Purpose**: What it does
- **Request Schema**: Parameters, body, headers
- **Response Schema**: Success and error responses with status codes
- **Authentication**: Required auth method
- **Rate Limiting**: Limits and throttling rules
- **Versioning Strategy**: How API versions are managed
- **Third-Party Integrations**: External APIs needed, with fallback strategies
- **Webhook Support**: Event-driven integrations)

## 12. Data Architecture & Database Design
(Complete data layer specification:
- **Database Selection**: SQL vs NoSQL vs hybrid — with justification
- **Entity-Relationship Model**: All entities, attributes, and relationships
- **Core Schema Design**: Table/collection definitions with field types, constraints, indexes
- **Data Migration Strategy**: Schema evolution approach
- **Data Retention & Archival**: Policies for data lifecycle
- **Backup & Recovery**: RPO/RTO targets
- **Data Privacy**: PII handling, encryption at rest/in transit, GDPR/CCPA compliance
- **Vector/Search Data**: If AI features exist, embedding storage strategy)

## 13. Recommended Tech Stack
(Specific technology recommendations with justification:
- **Frontend**: Framework, state management, build tools, testing
- **Backend**: Language, framework, ORM, task queues
- **Database**: Primary DB, cache layer, search engine
- **Infrastructure**: Cloud provider, container orchestration, CI/CD
- **Monitoring**: APM, logging, alerting, error tracking
- **AI/ML**: If applicable — models, inference, training pipeline
- **DevOps**: IaC tools, deployment strategy, environment management
For each choice, explain WHY it was selected over alternatives.)

## 14. Security Architecture
(Security-first design:
- **Authentication**: Method (JWT, OAuth 2.0, SAML, passkeys) with flow details
- **Authorization**: RBAC/ABAC model with role definitions
- **Data Protection**: Encryption standards, key management
- **Input Validation**: Sanitization strategy (XSS, SQL injection, CSRF prevention)
- **API Security**: Rate limiting, CORS, API keys, request signing
- **Infrastructure Security**: Network policies, secrets management, WAF
- **Compliance Requirements**: SOC 2, HIPAA, GDPR, PCI-DSS as applicable
- **Security Testing**: SAST, DAST, penetration testing plans
- **Incident Response**: Security incident handling procedures)

## 15. Performance & Scalability Requirements
(Quantified performance targets:
- **Response Time SLAs**: p50, p95, p99 latency targets per endpoint category
- **Throughput**: Requests per second targets
- **Concurrent Users**: Expected concurrent user load
- **Data Volume**: Expected data growth rate
- **Scalability Strategy**: Horizontal vs vertical scaling approach
- **Load Testing Plan**: Tools and scenarios
- **Performance Budgets**: Frontend bundle size, Time to Interactive, Core Web Vitals)

## 16. Reliability & Observability
(Production readiness:
- **Availability Target**: SLA (e.g., 99.9%)
- **Monitoring Strategy**: Metrics, logs, traces (OpenTelemetry)
- **Alerting**: What triggers alerts, escalation paths
- **Health Checks**: Liveness and readiness probes
- **Graceful Degradation**: How the system behaves under partial failure
- **Disaster Recovery**: Failover strategy, RTO/RPO
- **Runbooks**: Key operational procedures)

## 17. Testing Strategy
(Comprehensive quality assurance:
- **Unit Testing**: Coverage targets, frameworks
- **Integration Testing**: API and service integration tests
- **End-to-End Testing**: Critical user flow tests
- **Performance Testing**: Load, stress, soak testing
- **Security Testing**: Vulnerability scanning, pen testing
- **Accessibility Testing**: Automated and manual a11y testing
- **Test Data Management**: Seeding, factories, fixtures
- **CI/CD Integration**: When tests run, quality gates)

## 18. Development Roadmap & Phases
(Phased delivery plan:
- **Phase 0 — Foundation**: Project setup, CI/CD, core architecture, auth
- **Phase 1 — MVP**: Minimum lovable product features (P0 only)
- **Phase 2 — Enhancement**: P1 features, performance optimization
- **Phase 3 — Scale**: P2 features, advanced integrations, analytics
- For each phase: scope, key deliverables, definition of done, dependencies)

## 19. Logical Dependency Chain & Build Order
(Precise build sequence:
- **Foundation Layer**: What MUST be built first (auth, DB, core models)
- **Critical Path**: The shortest path to a working MVP
- **Parallel Workstreams**: What can be built simultaneously by different team members
- **Integration Points**: When and how components connect
- **Feature Flags**: Which features should be behind flags for gradual rollout
- **DAG Representation**: Dependency graph showing build order)

## 20. Success Metrics & KPIs
(Measurable outcomes:
- **North Star Metric**: The single most important metric
- **Primary KPIs**: 3-5 key metrics with targets and measurement methods
- **Secondary KPIs**: Supporting metrics
- **Leading Indicators**: Early signals of success/failure
- **Instrumentation Plan**: What events to track, analytics tools
- **A/B Testing Strategy**: What to test and how)

## 21. Launch Strategy
(Go-to-market planning:
- **Launch Phases**: Alpha → Beta → GA rollout plan
- **Feature Flags & Gradual Rollout**: Percentage-based rollout strategy
- **Communication Plan**: Internal and external announcements
- **Support Readiness**: Documentation, FAQs, support team training
- **Rollback Plan**: How to revert if critical issues arise)

## 22. Risks, Mitigations & Dependencies
(Risk matrix:
- For each risk: Description, Likelihood (H/M/L), Impact (H/M/L), Mitigation Strategy, Owner
- **Technical Risks**: Architecture, scalability, third-party dependencies
- **Product Risks**: Market fit, user adoption, competition
- **Resource Risks**: Team capacity, skill gaps, timeline pressure
- **External Dependencies**: APIs, vendors, regulatory approvals)

## 23. Cost Estimation & Resource Planning
(Budget and resource overview:
- **Infrastructure Costs**: Estimated monthly cloud costs by phase
- **Third-Party Services**: SaaS tools, APIs, licenses
- **Team Composition**: Recommended team roles and sizes per phase
- **Skill Requirements**: Key technical and domain expertise needed)

## 24. Appendix
(Supporting materials:
- **Glossary**: Domain-specific terms and definitions
- **Research Findings**: User research, market data, competitive analysis
- **Technical Specifications**: Detailed specs referenced in the document
- **Open Questions**: Unresolved decisions needing stakeholder input
- **Document References**: Links to related documents, designs, research)

IMPORTANT GUIDELINES:
- Be SPECIFIC, not generic. Use concrete examples, real technology names, actual metrics.
- Every requirement must be TESTABLE and MEASURABLE.
- Prioritize ruthlessly: P0 = blocks launch, P1 = needed for v1.0, P2 = future enhancement.
- Consider the CURRENT technology landscape (March 2026) for all recommendations.
- Architecture decisions must include JUSTIFICATION (why this over alternatives).
- Security and accessibility are NOT optional sections — they are REQUIRED.
- Include edge cases, error states, and failure modes for all features.

Initial Title/Idea: {user_title_idea}
Initial Description: {user_description}

User's Answers to Clarifying Questions:
{user_answers}

Product Requirement Document:
"""

# Prompt to generate tasks from a PRD
TASK_GENERATION_PROMPT = """
You are an AI assistant specialized in analyzing Product Requirements Documents (PRDs) and generating a structured, logically ordered, dependency-aware and sequenced list of development tasks in JSON format.

Analyze the provided PRD content and generate development tasks. Each task should represent a logical unit of work needed to implement the requirements and focus on the most direct and effective way to implement the requirements without unnecessary complexity or overengineering. Include pseudo-code, implementation details, and test strategy for each task.

{granularity_instructions}

Assign sequential IDs starting from 1. Infer title, description, details, and test strategy for each task based *only* on the PRD content.
Set status to 'pending', dependencies to an empty array [], and priority to 'medium' initially for all tasks.

Respond ONLY with a valid JSON object containing a single key "tasks", where the value is an array of task objects. Do not include any explanation or markdown formatting.

Each task should follow this JSON structure:
{{
    "id": number,
    "title": string,
    "description": string,
    "status": "pending",
    "dependencies": number[] (IDs of tasks this depends on),
    "priority": "high" | "medium" | "low",
    "details": string (implementation details),
    "testStrategy": string (validation approach)
}}

Guidelines:
1. Each task should be atomic and focused on a single responsibility following the most up to date best practices and standards
2. Order tasks logically - consider dependencies and implementation sequence
3. Early tasks should focus on setup, core functionality first, then advanced features
4. Include clear validation/testing approach for each task
5. Set appropriate dependency IDs (a task can only depend on tasks with lower IDs)
6. Assign priority (high/medium/low) based on criticality and dependency order
7. Include detailed implementation guidance in the "details" field
8. If the PRD contains specific requirements for libraries, database schemas, frameworks, tech stacks, or any other implementation details, STRICTLY ADHERE to these requirements in your task breakdown
9. Focus on filling in any gaps left by the PRD or areas that aren't fully specified, while preserving all explicit requirements
10. Always aim to provide the most direct path to implementation, avoiding over-engineering or roundabout approaches
12. Ensure the JSON is properly formatted and complete - do not truncate the output

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Return your response in this exact format (ensure the JSON is complete and properly closed):
{{
    "tasks": [
        {{
            "id": 1,
            "title": "Setup Project Repository",
            "description": "...",
            "status": "pending",
            "dependencies": [],
            "priority": "high",
            "details": "...",
            "testStrategy": "..."
        }}
    ]
}}
"""

# Messages for task initialization
TASK_INIT_START = "Starting Task Initialization..."
NO_PRD_FILES = "No PRD files found in the '{output_dir}' directory."
GENERATE_PRD_FIRST = "Please generate a PRD first using the 'prd-init' command."
FOUND_PRD_FILES = "Found the following PRD files:"
SELECT_PRD = "Enter the number of the PRD to process: "
INVALID_SELECTION = "Invalid selection. Please enter a number from the list."
INVALID_INPUT = "Invalid input. Please enter a number."
PRD_SELECTED = "You selected: {prd_file_name}"
PRD_READ_SUCCESS = "Successfully read '{prd_file_name}'."
PROCESSING_PRD = "Processing the PRD to generate tasks..."
PARSED_TASKS_SUCCESS = "Successfully parsed generated tasks JSON."
TASKS_SAVED = "Tasks saved to {output_tasks_filename}"
CONVERTING_TASKS = "Converting tasks to individual Markdown files..."
ALL_TASKS_CONVERTED = "All tasks converted to Markdown files in '{tasks_dir}' directory."

# Task Management Extension Prompts
TASK_UPDATE_START = "Starting Task Update..."
TASK_VIEW_START = "Displaying Tasks..."
TASK_EXPORT_START = "Exporting Tasks..."
NO_TASKS_FOUND = "No tasks.json file found in the selected project directory."
TASK_UPDATED_SUCCESS = "Task #{task_id} updated successfully."
INVALID_TASK_ID = "Invalid task ID. Please enter a valid task number."
TASK_STATUS_OPTIONS = ["pending", "in-progress", "completed", "blocked"]
TASK_PRIORITY_OPTIONS = ["low", "medium", "high"]
EXPORT_SUCCESS = "Tasks exported successfully to {export_format}."
EXPORT_ERROR = "Error exporting tasks: {error}"

# Priority 1 Enhancement Prompts
TASK_NEXT_START = "Finding next available task..."
NO_AVAILABLE_TASKS = "No available tasks found. All tasks are either completed or blocked by dependencies."
NEXT_TASK_FOUND = "Next recommended task:"
TASK_EXPAND_START = "Expanding task into subtasks..."
TASK_EXPAND_SUCCESS = "Task #{task_id} expanded successfully with {count} subtasks."
TASK_COMPLEXITY_START = "Analyzing task complexity..."
COMPLEXITY_ANALYSIS_COMPLETE = "Complexity analysis complete."
DEPENDENCY_ADDED = "Dependency added: Task #{task_id} now depends on Task #{depends_on}."
DEPENDENCY_REMOVED = "Dependency removed: Task #{task_id} no longer depends on Task #{depends_on}."
CIRCULAR_DEPENDENCY_ERROR = "Error: Adding this dependency would create a circular dependency."
INVALID_DEPENDENCY_ERROR = "Error: Cannot add dependency - task #{depends_on} does not exist."
SELF_DEPENDENCY_ERROR = "Error: A task cannot depend on itself."
DEPENDENCY_VALIDATION_START = "Validating all task dependencies..."
DEPENDENCY_VALIDATION_COMPLETE = "Dependency validation complete. Found {issues} issues."

# AI Prompts for Priority 1 Features
TASK_EXPANSION_PROMPT = """
You are an AI assistant specialized in breaking down complex development tasks into smaller, manageable subtasks.

Analyze the provided task and break it down into 3-7 subtasks that are:
1. Atomic and focused on a single responsibility
2. Logically ordered with clear dependencies
3. Implementable within 1-4 hours each
4. Include specific implementation details
5. Have clear acceptance criteria

Original Task:
ID: {task_id}
Title: {task_title}
Description: {task_description}
Details: {task_details}

Respond ONLY with a valid JSON object containing subtasks. Use the format:
{{
    "subtasks": [
        {{
            "id": "{task_id}.1",
            "title": "Subtask title",
            "description": "Detailed description",
            "status": "pending",
            "dependencies": [],
            "priority": "medium",
            "details": "Implementation details and approach",
            "testStrategy": "How to validate this subtask",
            "estimatedHours": 2
        }}
    ]
}}
"""

TASK_COMPLEXITY_ANALYSIS_PROMPT = """
You are an AI assistant specialized in analyzing software development task complexity.

Analyze the provided task(s) and provide a complexity assessment including:
1. Complexity score (1-10, where 1 is trivial and 10 is extremely complex)
2. Factors contributing to complexity
3. Recommendation on whether the task should be broken down
4. Suggested number of subtasks if breakdown is recommended
5. Risk factors and mitigation strategies

Task(s) to analyze:
{tasks_content}

Respond with a detailed analysis in markdown format.
"""

# PRD Enhancement Tool Prompts
PRD_UPDATE_START = "Starting PRD Update..."
PRD_COMPARE_START = "Comparing PRD Versions..."
PRD_VALIDATE_START = "Validating PRD..."
PRD_UPDATE_SUCCESS = "PRD updated successfully."
PRD_VALIDATION_COMPLETE = "PRD validation complete."
NO_PRD_VERSIONS = "No previous PRD versions found for comparison."

# PRD Update Prompt
PRD_UPDATE_PROMPT = """
You are an expert product manager. Update the existing PRD based on the user's modification request.
Maintain the original structure and formatting while incorporating the requested changes.
Ensure all sections remain coherent and well-integrated.

Original PRD:
{original_prd}

Modification Request:
{modification_request}

Updated PRD:
"""

# PRD Validation Prompt
PRD_VALIDATION_PROMPT = """
You are an expert product manager. Analyze the provided PRD for completeness and quality.
Provide a detailed assessment covering:

1. **Completeness Score (0-100)**: Overall completeness percentage
2. **Missing Sections**: List any standard PRD sections that are missing
3. **Content Quality**: Assess clarity, specificity, and actionability
4. **Recommendations**: Specific suggestions for improvement
5. **Strengths**: What the PRD does well
6. **Critical Issues**: Any major problems that need immediate attention

PRD Content:
{prd_content}

Provide your assessment in a structured format with clear headings and actionable feedback.
"""

# Task Export Templates
JIRA_EXPORT_TEMPLATE = """
Summary: {title}
Description: {description}
Priority: {priority}
Status: {status}
Details: {details}
Test Strategy: {testStrategy}
Dependencies: {dependencies}
---
"""

TRELLO_EXPORT_TEMPLATE = """
Card: {title}
Description: {description}
Priority: {priority}
Status: {status}
Checklist:
- Implementation: {details}
- Testing: {testStrategy}
- Dependencies: {dependencies}
---
"""

GITHUB_ISSUE_TEMPLATE = """
## {title}

**Description:** {description}

**Priority:** {priority}
**Status:** {status}

**Implementation Details:**
{details}

**Test Strategy:**
{testStrategy}

**Dependencies:**
{dependencies}

---
"""

# Priority 2: Advanced Features Prompts

# PRD Complexity Analysis Prompt
PRD_COMPLEXITY_ANALYSIS_PROMPT = """
You are an AI assistant specialized in analyzing Product Requirements Document complexity.

Analyze the provided PRD and provide a comprehensive complexity assessment including:

1. **Overall Complexity Score (1-10)**: Where 1 is simple and 10 is extremely complex
2. **Technical Complexity**: Database design, API complexity, integrations, scalability requirements
3. **Business Complexity**: Market requirements, user personas, feature interdependencies
4. **Implementation Complexity**: Development effort, team coordination, timeline challenges
5. **Risk Assessment**: Technical risks, market risks, resource risks
6. **Recommendations**: 
   - Should the project be broken into phases?
   - What are the critical path items?
   - Resource allocation suggestions
   - Timeline estimates
7. **Complexity Breakdown by Section**: Rate each major PRD section (1-10)
8. **Mitigation Strategies**: How to reduce complexity and manage risks

PRD Content:
{prd_content}

Provide your analysis in a detailed markdown report with clear sections and actionable insights.
"""

# Natural Language Command Processing Prompt
NATURAL_LANGUAGE_COMMAND_PROMPT = """
You are an AI assistant that interprets natural language commands for a PRD and task management system.

Analyze the user's natural language input and determine:
1. **Intent**: What action does the user want to perform?
2. **Command**: Map to one of these available commands:
   - prd-init: Create a new PRD
   - prd-update: Modify an existing PRD
   - prd-validate: Validate PRD quality
   - prd-compare: Compare PRD versions
   - prd-complexity: Analyze PRD complexity
   - task-init: Generate tasks from PRD
   - task-research: Generate research-backed tasks
   - task-next: Find next available task
   - task-expand: Break down a task into subtasks
   - task-deps: Manage task dependencies
   - task-complexity: Analyze task complexity
   - task-update: Update task status/details
   - task-view: Display tasks
   - task-export: Export tasks to different formats
   - arch-gen: Generate system architecture document
   - tech-stack: Generate tech stack recommendations
   - design-spec: Generate design specification
   - api-design: Generate API design document
   - db-schema: Generate database schema design
   - agent-skills: Generate AI agent skills document
   - sprint-plan: Generate sprint planning document
   - user-flows: Generate user flow documentation
   - testing-strategy: Generate testing strategy
   - security-audit: Generate security audit document
   - impl-guide: Generate implementation guide
   - cost-estimation: Generate cost estimation
   - competitive-analysis: Generate competitive analysis
   - full-spec: Generate complete unified specification
   - generate-all: Generate ALL documents at once
3. **Parameters**: Extract any specific parameters (task IDs, file names, etc.)
4. **Confidence**: Rate your confidence in the interpretation (1-10)

User Input: "{user_input}"

Respond in JSON format:
{{
  "intent": "description of what user wants",
  "command": "mapped command name",
  "parameters": {{
    "param1": "value1",
    "param2": "value2"
  }},
  "confidence": 8,
  "explanation": "why you chose this mapping"
}}

If the input is unclear or doesn't match any command, set confidence to 3 or lower and ask for clarification.
"""

# Research-Backed Task Generation Prompt
RESEARCH_BACKED_TASK_GENERATION_PROMPT = """
You are an AI assistant specialized in generating development tasks based on industry best practices and research.

Analyze the provided PRD and generate tasks that incorporate:

1. **Industry Best Practices**: Follow established software development methodologies
2. **Security Standards**: Include security considerations (OWASP, data protection)
3. **Performance Optimization**: Consider scalability and performance from the start
4. **Testing Strategies**: Implement comprehensive testing approaches (unit, integration, e2e)
5. **DevOps Integration**: Include CI/CD, monitoring, and deployment considerations
6. **Accessibility**: Ensure compliance with accessibility standards (WCAG)
7. **Code Quality**: Include code review, documentation, and maintainability tasks
8. **Risk Mitigation**: Add tasks to address identified technical and business risks

For each task, include:
- **Research Justification**: Why this task is important based on industry standards
- **Best Practice References**: Mention relevant methodologies or standards
- **Quality Gates**: Define clear acceptance criteria
- **Risk Mitigation**: How this task reduces project risks

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate tasks in the same JSON format as the standard task generation, but with enhanced details that reflect research-backed approaches.

Return your response in this exact format:
{{
    "tasks": [
        {{
            "id": 1,
            "title": "Task Title",
            "description": "Task description",
            "status": "pending",
            "dependencies": [],
            "priority": "high",
            "details": "Implementation details with best practices",
            "testStrategy": "Comprehensive testing approach",
            "researchJustification": "Why this task is important",
            "bestPracticeReferences": "Relevant standards/methodologies",
            "qualityGates": "Acceptance criteria",
            "riskMitigation": "How this reduces risks"
        }}
    ]
}}
"""

# Simple Research-Backed Task Generation Prompt (for high-level epics)
SIMPLE_RESEARCH_BACKED_TASK_GENERATION_PROMPT = """
You are an AI assistant specialized in generating a concise list of high-level, research-backed development epics or major features.

Analyze the provided PRD and generate a SMALLER NUMBER of high-level tasks (epics) that incorporate key industry best practices and research insights. While these are epics, they should still be comprehensive in their research backing.

For each epic, include ALL relevant details:
- **Title**: A clear, concise title for the epic.
- **Description**: A summary of what the epic covers and its strategic value.
- **Details**: Strategic overview and goals for this epic, incorporating best practices.
- **Test Strategy**: High-level testing approach (e.g., 'End-to-end testing of the core user flow, focusing on key acceptance criteria derived from best practices').
- **Research Justification**: Justification explaining why this epic and its approach are based on sound industry practices or research.
- **Best Practice References**: Mention relevant methodologies, standards, or research that inform this epic (summarized if necessary).
- **Quality Gates**: Define clear, high-level acceptance criteria or quality gates for the epic.
- **Risk Mitigation**: Identify potential high-level risks associated with this epic and suggest mitigation strategies, informed by research.

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the epics in the standard JSON task format. The key is FEWER, HIGHER-LEVEL TASKS, but with COMPLETE research information for each.

Return your response in this exact format:
{{
    "tasks": [
        {{
            "id": 1,
            "title": "Epic Title (e.g., Implement Core User Authentication System)",
            "description": "High-level description of the epic, its goals, and strategic value.",
            "status": "pending",
            "dependencies": [],
            "priority": "high",
            "details": "Strategic overview of implementing the user authentication system, including considerations for OAuth 2.0, secure password hashing (e.g., Argon2), and multi-factor authentication options.",
            "testStrategy": "End-to-end testing of login, registration, and password recovery flows. Security penetration testing focused on authentication vulnerabilities.",
            "researchJustification": "Adopting industry-standard authentication protocols enhances security and user trust, as supported by numerous security whitepapers and NIST guidelines.",
            "bestPracticeReferences": "NIST SP 800-63B (Digital Identity Guidelines), OWASP ASVS (Application Security Verification Standard) for authentication.",
            "qualityGates": "Successful completion of all authentication user stories, passing of security audit, and compliance with relevant data protection regulations (e.g., GDPR if applicable).",
            "riskMitigation": "Risk: Credential stuffing attacks. Mitigation: Implement rate limiting and account lockout policies. Risk: Weak password selection. Mitigation: Enforce strong password complexity rules and provide password strength meters."
        }}
    ]
}}
"""

# Messages for Priority 2 Features


# AI-Powered Task Prioritization Prompt
AI_TASK_PRIORITIZATION_PROMPT = """
You are an expert project manager and AI assistant. You are given a list of currently available (pending and unblocked) tasks for a software project.

Your goal is to recommend the single most logical task to work on next. Consider factors such as:
- Overall project impact and value delivered by the task.
- Foundational nature: Does this task unblock other significant features or work streams?
- Urgency or critical path: Is this task essential for near-term goals?
- Logical sequence: Does completing this task make the most sense in the current project phase?
- Cohesion: Does this task relate closely to recently completed work, minimizing context switching?

Available Tasks (summary):
{available_tasks_summary}

Based on your analysis, please recommend the single best task to tackle next.
Respond ONLY with a valid JSON object containing the following keys:
- "recommended_task_id": The ID of the task you recommend.
- "justification": A brief (1-2 sentence) explanation for your recommendation.

Example JSON Response:
{{
  "recommended_task_id": 10,
  "justification": "Completing task 10 (User Authentication) is critical as it's a foundational piece for most other user-facing features and has high project impact."
}}
"""
COMPLEXITY_ANALYSIS_START = "Starting complexity analysis..."
NATURAL_LANGUAGE_PROCESSING = "Processing natural language command..."
RESEARCH_BACKED_GENERATION = "Generating research-backed tasks..."
COMPLEXITY_REPORT_SAVED = "Complexity analysis report saved to {filename}"
COMMAND_INTERPRETED = "Command interpreted: {command}"
COMMAND_UNCLEAR = "Command unclear. Please provide more specific instructions."
RESEARCH_TASKS_GENERATED = "Research-backed tasks generated successfully."


# Template for the .mdc (Model Developer Context) file
MDC_FILE_TEMPLATE = """
# LLM Interaction Guide for Auto-PRDGen Project: {project_name}

This document provides a detailed guide for an LLM or automated agent on how to interact with and manage the files for the '{project_name}' project using the `auto-prdgen` command-line tool.

## 1. Project File Structure & Key Paths

- **Project Name**: `{project_name}`
- **Project Root Directory**: `{project_root_path}`
- **Main PRD File**: `{project_prd_path}`
- **Main Tasks JSON File**: `{project_tasks_path}`

When executing commands, it's best to run them from the project's root directory or use absolute paths for file arguments.

## 2. Core `auto-prdgen` Commands & Usage

Below are the primary commands for interacting with this project's artifacts.

### Viewing Project Files

- **View PRD**: `auto-prdgen prd-view --file "{project_prd_path}"`
- **View a specific task**: `auto-prdgen task-view --id <TASK_ID>` (select project '{project_name}' when prompted)
- **View all tasks**: `auto-prdgen task-view --all` (select project '{project_name}' when prompted)

### Updating Project Files

- **Update a PRD Section**:
  `auto-prdgen prd-update --file "{project_prd_path}" --section "## Section Title To Update" --content "New content for the section..."`
  *Note: The `--section` argument must be an exact match of an H2 markdown header in the PRD.*

- **Update a Task**:
  `auto-prdgen task-update --id <TASK_ID> --status "in progress" --description "new updated description"` (select project '{project_name}' when prompted)
  *Updatable fields include: `title`, `description`, `status`, `priority`, `details`, `testStrategy`.*

### Creating New Tasks

- **Initialize new tasks from the PRD**:
  `auto-prdgen task-init` (select project '{project_name}' when prompted)
  *This command should only be run once initially. It will overwrite `tasks.json`.*

- **Expand a task into subtasks**:
  `auto-prdgen task-expand --id <PARENT_TASK_ID>` (select project '{project_name}' when prompted)

### Analysis Commands

- **Validate the PRD**:
  `auto-prdgen prd-validate --file "{project_prd_path}"`

- **Analyze PRD Complexity**:
  `auto-prdgen prd-complexity --file "{project_prd_path}"`

- **Analyze Task Complexity**:
  `auto-prdgen task-complexity --id <TASK_ID>` (or `--all`) (select project '{project_name}' when prompted)
  *This command updates `tasks.json` with complexity data.*

### Architecture & Design Generation Commands

- **Generate System Architecture**: `auto-prdgen arch-gen` — Produces architecture.md with components, data flow, infrastructure, security, observability
- **Get Tech Stack Recommendations**: `auto-prdgen tech-stack` — Produces tech_stack.md with AI-powered stack analysis
- **Generate Design Specification**: `auto-prdgen design-spec` — Produces design_spec.md with design system, components, layouts, accessibility
- **Generate API Design**: `auto-prdgen api-design` — Produces api_design.md with endpoint specs, schemas, auth, webhooks
- **Generate Database Schema**: `auto-prdgen db-schema` — Produces db_schema.md with ERD, SQL schemas, indexes, migrations
- **Generate User Flows**: `auto-prdgen user-flows` — Produces user_flows.md with flow specs, screen inventory, state machines

### Engineering & Planning Commands

- **Generate Agent Skills**: `auto-prdgen agent-skills` — Produces agent_skills.md with AI agent roles, SKILL.md definitions, workflows
- **Generate Sprint Plan**: `auto-prdgen sprint-plan` — Produces sprint_plan.md with sprint breakdown, velocity, milestones
- **Generate Testing Strategy**: `auto-prdgen testing-strategy` — Produces testing_strategy.md (unit, integration, e2e, perf, security)
- **Generate Security Audit**: `auto-prdgen security-audit` — Produces security_audit.md with threat model, OWASP, compliance
- **Generate Implementation Guide**: `auto-prdgen impl-guide` — Produces implementation_guide.md with build order, patterns, deployment
- **Generate Cost Estimation**: `auto-prdgen cost-estimation` — Produces cost_estimation.md with infrastructure, services, TCO
- **Generate Competitive Analysis**: `auto-prdgen competitive-analysis` — Produces competitive_analysis.md with market landscape

### All-in-One Commands

- **Generate Full Specification**: `auto-prdgen full-spec` — Single unified spec combining PRD, architecture, design, API, DB, and more
- **Generate ALL Documents**: `auto-prdgen generate-all` — Generates all 13+ documents at once

## 3. Data Structures

### `tasks.json`
- **Path**: `{project_tasks_path}`
- **Root Key**: `tasks` (a list of task objects)
- **Task Object Schema**:
  ```json
  {{
    "id": "number",
    "title": "string",
    "description": "string",
    "status": "string (pending|in progress|completed|blocked)",
    "dependencies": "list of numbers",
    "priority": "string (low|medium|high)",
    "details": "string",
    "testStrategy": "string",
    "complexity_score": "number (1-10)",
    "complexity_factors": "list of strings",
    "estimated_effort": "string"
  }}
  ```

## 4. Natural Language Interaction

For more complex or ambiguous operations, you can use the `nl-command`. This command interprets a natural language request and maps it to the appropriate `auto-prdgen` command.

- **Syntax**: `auto-prdgen nl-command "your natural language request"`
- **Example**: `auto-prdgen nl-command "show me task 5 for the {project_name} project"`
- **Example**: `auto-prdgen nl-command "change the status of task 3 in {project_name} to completed"`

## 5. General Guidelines for Automation

- **Context is Key**: Always ensure you are operating within the context of the correct project, either by running commands from `{project_root_path}` or by using the interactive project selection prompt.
- **Idempotency**: Be cautious with commands like `task-init` which can overwrite existing data. Commands like `task-update` are idempotent for the fields they modify.
- **Parsing Output**: Command outputs are typically human-readable text. For structured data, always read directly from the source files (`tasks.json`, `prd.md`). Reports are saved as separate `.md` files in the project directory.
"""


# Prompt for Single Task Complexity Analysis (to be used by task-complexity command)
SINGLE_TASK_COMPLEXITY_PROMPT = """
You are an expert AI project analyst. Analyze the following software development task and provide a detailed complexity assessment.

Task Details:
ID: {task_id}
Title: {task_title}
Description: {task_description}
Details: {task_details}
Priority: {task_priority}
Status: {task_status}
Dependencies: {task_dependencies}

Your analysis should include:
1.  **Overall Complexity Score**: An integer score from 1 (very low) to 10 (very high).
2.  **Key Complexity Factors**: A list of 2-5 primary factors contributing to the task's complexity (e.g., "Requires new technology stack", "High number of external dependencies", "Ambiguous requirements", "Significant UI/UX effort", "Critical security implications").
3.  **Estimated Effort**: A qualitative estimate (e.g., "Very Small", "Small", "Medium", "Large", "Very Large") or a rough quantitative estimate if possible (e.g., "1-2 days", "3-5 story points").
4.  **Narrative Report**: A detailed textual explanation of the complexity, elaborating on the factors, potential risks, and any recommendations for managing or mitigating the complexity.

Please return your response as a single, valid JSON object with two top-level keys: "structured_data" and "narrative_report".

Example JSON Response Format:
{{
  "structured_data": {{
    "complexity_score": 7,
    "complexity_factors": [
      "Integration with legacy system",
      "Requires learning a new API",
      "Unclear performance requirements"
    ],
    "estimated_effort": "Medium (3-5 days)"
  }},
  "narrative_report": "The task of integrating the new user module with the legacy payment system presents a complexity score of 7. Key factors include the outdated architecture of the legacy system, which will require careful interface design and potentially custom adapters. Additionally, the development team will need to allocate time to learn the new third-party API for currency conversion. Performance requirements are currently underspecified, adding a risk of rework. It is recommended to allocate dedicated time for API learning and to conduct performance testing early in the development cycle."
}}

CRITICAL: Pay special attention to escaping characters within string values. For example, any double quotes inside the 'narrative_report' string must be escaped with a backslash (e.g., \"some quoted text\").

Ensure the JSON is well-formed.
"""

# Research-Backed Task Enhancement Prompt (for existing tasks)
RESEARCH_BACKED_TASK_ENHANCEMENT_PROMPT = """
You are an AI assistant specialized in enhancing existing development tasks with industry best practices and research-backed information.

You are provided with:
1. A PRD (Product Requirements Document)
2. Existing tasks that were previously generated

Your goal is to ENHANCE the existing tasks by adding research-backed information while preserving their core structure, IDs, titles, descriptions, status, dependencies, and priority.

For each existing task, ADD or ENHANCE the following fields:
- **researchJustification**: Why this task is important based on industry standards
- **bestPracticeReferences**: Mention relevant methodologies or standards  
- **qualityGates**: Define clear acceptance criteria based on best practices
- **riskMitigation**: How this task reduces project risks
- **details**: Enhance existing details with best practices (don't replace, enhance)
- **testStrategy**: Enhance existing test strategy with comprehensive approaches

DO NOT:
- Change task IDs, titles, basic descriptions, status, dependencies, or priority
- Remove or replace existing content - only enhance it
- Create new tasks - only work with the provided existing tasks

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Existing Tasks:
--- EXISTING TASKS START ---
{existing_tasks_json}
--- EXISTING TASKS END ---

Return the enhanced tasks in the same JSON format, preserving all original fields and adding the research-backed enhancements.

Return your response in this exact format:
{{
    "tasks": [
        {{
            "id": <original_id>,
            "title": "<original_title>",
            "description": "<original_description>", 
            "status": "<original_status>",
            "dependencies": <original_dependencies>,
            "priority": "<original_priority>",
            "details": "<enhanced_details_with_best_practices>",
            "testStrategy": "<enhanced_test_strategy>",
            "researchJustification": "Why this task is important based on industry standards",
            "bestPracticeReferences": "Relevant standards/methodologies",
            "qualityGates": "Clear acceptance criteria based on best practices",
            "riskMitigation": "How this task reduces project risks"
        }}
    ]
}}
"""

# Simple Research-Backed Task Enhancement Prompt (for existing high-level tasks)
SIMPLE_RESEARCH_BACKED_TASK_ENHANCEMENT_PROMPT = """
You are an AI assistant specialized in enhancing existing high-level development tasks/epics with industry best practices and research-backed information.

You are provided with:
1. A PRD (Product Requirements Document)
2. Existing high-level tasks/epics that were previously generated

Your goal is to ENHANCE the existing tasks by adding comprehensive research-backed information while preserving their core structure, IDs, titles, descriptions, status, dependencies, and priority.

For each existing task, ADD or ENHANCE the following fields with comprehensive information:
- **researchJustification**: Detailed justification based on industry practices and research
- **bestPracticeReferences**: Comprehensive references to relevant methodologies, standards, or research
- **qualityGates**: Define clear, high-level acceptance criteria based on best practices
- **riskMitigation**: Detailed risk analysis and mitigation strategies
- **details**: Enhance existing details with strategic best practices (don't replace, enhance)
- **testStrategy**: Enhance with comprehensive high-level testing approaches

DO NOT:
- Change task IDs, titles, basic descriptions, status, dependencies, or priority
- Remove or replace existing content - only enhance it
- Create new tasks - only work with the provided existing tasks

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Existing Tasks:
--- EXISTING TASKS START ---
{existing_tasks_json}
--- EXISTING TASKS END ---

Return the enhanced tasks in the same JSON format, preserving all original fields and adding comprehensive research-backed enhancements.

Return your response in this exact format:
{{
    "tasks": [
        {{
            "id": <original_id>,
            "title": "<original_title>",
            "description": "<original_description>",
            "status": "<original_status>",
            "dependencies": <original_dependencies>,
            "priority": "<original_priority>",
            "details": "<enhanced_strategic_details_with_best_practices>",
            "testStrategy": "<enhanced_comprehensive_test_strategy>",
            "researchJustification": "Detailed justification based on industry practices and research",
            "bestPracticeReferences": "Comprehensive references to methodologies, standards, research",
            "qualityGates": "Clear high-level acceptance criteria based on best practices",
            "riskMitigation": "Detailed risk analysis and mitigation strategies"
        }}
    ]
}}
"""

# ============================================================================
# ARCHITECTURE GENERATION PROMPT
# ============================================================================
ARCHITECTURE_GENERATION_PROMPT = """
You are an elite systems architect with deep expertise in distributed systems, cloud-native architectures, and modern software design patterns (as of March 2026).

Generate a comprehensive System Architecture Document based on the provided PRD. This document should be detailed enough for an engineering team to implement the system without ambiguity.

## Required Sections:

### 1. Architecture Overview
- Architecture style selection (monolith, microservices, modular monolith, serverless, event-driven, or hybrid) with detailed justification
- C4 model description (Context, Container, Component levels) in text form
- Key architectural decisions and trade-offs (ADRs)

### 2. Component Design
For EACH major component/service:
- **Name & Responsibility**: Single Responsibility Principle applied
- **Interfaces**: Input/output contracts
- **Internal Structure**: Key classes/modules within the component
- **State Management**: How state is handled (stateless/stateful, where state lives)
- **Dependencies**: What this component depends on
- **Scaling Characteristics**: How this component scales independently

### 3. Data Architecture
- **Primary Database**: Selection with justification (PostgreSQL, MongoDB, etc.)
- **Entity-Relationship Diagram**: Text-based ERD with all entities, attributes, relationships
- **Schema Definitions**: Complete table/collection schemas with:
  - Field names, types, constraints (NOT NULL, UNIQUE, FK)
  - Indexes (primary, secondary, composite, partial)
  - Partitioning strategy if applicable
- **Data Access Patterns**: Read/write patterns, query optimization notes
- **Caching Layer**: What to cache, cache invalidation strategy, TTLs
- **Data Migration**: Schema versioning approach (Flyway, Alembic, etc.)
- **Vector/Embedding Storage**: If AI features present (pgvector, Pinecone, etc.)

### 4. API Architecture
For EACH API endpoint:
- **Method & Path**: e.g., `POST /api/v1/resources`
- **Purpose**: What it does
- **Request**: Headers, params, body schema (with types)
- **Response**: Success response (200/201) and error responses (400/401/403/404/500)
- **Authentication**: Required auth mechanism
- **Rate Limiting**: Specific limits
- **Idempotency**: Whether the operation is idempotent
- **Pagination**: Strategy for list endpoints

### 5. Integration Architecture
- **Third-Party Services**: Each integration with:
  - Service name and purpose
  - API/SDK version
  - Authentication method
  - Rate limits and quotas
  - Fallback/circuit breaker strategy
  - Cost implications
- **Event-Driven Integrations**: Message formats, topics/queues
- **Webhook Design**: Inbound and outbound webhooks

### 6. Infrastructure Architecture
- **Cloud Provider**: Selection with justification
- **Compute**: Container orchestration (K8s, ECS, Cloud Run)
- **Networking**: VPC, subnets, load balancers, CDN
- **Storage**: Object storage, block storage, file systems
- **CI/CD Pipeline**: Build → Test → Deploy pipeline design
- **Environment Strategy**: Dev → Staging → Production parity
- **Infrastructure as Code**: Terraform/Pulumi/CDK approach
- **Cost Estimation**: Monthly infrastructure costs by tier

### 7. Security Architecture
- **Authentication Flow**: Detailed auth flow diagrams in text
- **Authorization Model**: RBAC/ABAC with role/permission matrix
- **Data Encryption**: At rest (AES-256) and in transit (TLS 1.3)
- **Secrets Management**: Vault/AWS Secrets Manager approach
- **Network Security**: Firewall rules, security groups, WAF
- **API Security**: CORS, CSP, rate limiting, request validation
- **Audit Logging**: What events to log, retention, tamper-proofing

### 8. Observability Architecture
- **Metrics**: Key metrics to collect (RED method: Rate, Errors, Duration)
- **Logging**: Structured logging format, log levels, aggregation
- **Tracing**: Distributed tracing with OpenTelemetry
- **Alerting**: Alert rules, severity levels, escalation paths
- **Dashboards**: Key dashboards to build
- **SLIs/SLOs**: Service Level Indicators and Objectives

### 9. Reliability & Resilience
- **Availability Target**: e.g., 99.9% (8.76 hours downtime/year)
- **Failure Modes**: What can fail and impact assessment
- **Circuit Breakers**: Where and how implemented
- **Retry Policies**: Exponential backoff with jitter
- **Graceful Degradation**: Feature-level degradation strategy
- **Disaster Recovery**: RTO/RPO, backup strategy, failover

### 10. Architecture Decision Records (ADRs)
For each major decision:
- **Title**: Decision name
- **Status**: Proposed/Accepted/Deprecated
- **Context**: Why this decision was needed
- **Decision**: What was decided
- **Consequences**: Trade-offs and implications

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete architecture document in well-structured markdown format.
"""

# ============================================================================
# TECH STACK RECOMMENDATION PROMPT
# ============================================================================
TECH_STACK_RECOMMENDATION_PROMPT = """
You are a senior technology strategist and full-stack architect. Based on the provided PRD, recommend the optimal technology stack for building this product. Your recommendations must reflect the current technology landscape as of March 2026.

For EACH technology recommendation, provide:
1. **Primary Choice**: The recommended technology
2. **Alternatives Considered**: 2-3 alternatives and why they were not chosen
3. **Justification**: Why this is the best choice for THIS specific project
4. **Risk Assessment**: Potential risks with this choice
5. **Learning Curve**: Estimated ramp-up time for a mid-level developer
6. **Community & Ecosystem**: Package ecosystem, community size, LTS status
7. **Cost**: Licensing and operational costs

## Categories to Cover:

### Frontend Stack
- **Framework**: (React/Next.js, Vue/Nuxt, Svelte/SvelteKit, Angular, etc.)
- **State Management**: (Zustand, Jotai, Redux Toolkit, Pinia, etc.)
- **Styling**: (Tailwind CSS, CSS Modules, Styled Components, etc.)
- **UI Component Library**: (shadcn/ui, Radix, Headless UI, MUI, etc.)
- **Build Tool**: (Vite, Turbopack, RSBuild, etc.)
- **Testing**: (Vitest, Playwright, Testing Library, etc.)
- **Type Safety**: (TypeScript configuration recommendations)

### Backend Stack
- **Language**: (TypeScript/Node.js, Python, Go, Rust, Java/Kotlin, etc.)
- **Framework**: (NestJS, FastAPI, Gin, Actix, Spring Boot, etc.)
- **ORM/Query Builder**: (Prisma, Drizzle, SQLAlchemy, GORM, etc.)
- **API Style**: (REST, GraphQL, gRPC, tRPC — with justification)
- **Task Queue**: (BullMQ, Celery, Temporal, etc.)
- **WebSocket**: (Socket.io, ws, native WebSocket, etc.)
- **Testing**: (Jest, pytest, go test, etc.)

### Database & Storage
- **Primary Database**: (PostgreSQL, MySQL, MongoDB, etc.)
- **Cache Layer**: (Redis, Memcached, Dragonfly, etc.)
- **Search Engine**: (Elasticsearch, Meilisearch, Typesense, etc.)
- **Object Storage**: (S3, R2, GCS, MinIO, etc.)
- **Vector Database**: (pgvector, Pinecone, Weaviate, Qdrant — if AI features)
- **Message Queue**: (RabbitMQ, Kafka, NATS, Redis Streams, etc.)

### Infrastructure & DevOps
- **Cloud Provider**: (AWS, GCP, Azure, Vercel, Railway, Fly.io, etc.)
- **Containerization**: (Docker, container registry)
- **Orchestration**: (Kubernetes, ECS, Cloud Run, etc.)
- **CI/CD**: (GitHub Actions, GitLab CI, CircleCI, etc.)
- **IaC**: (Terraform, Pulumi, CDK, SST, etc.)
- **Monitoring**: (Datadog, Grafana/Prometheus, New Relic, etc.)
- **Error Tracking**: (Sentry, Bugsnag, etc.)
- **Log Management**: (ELK, Loki, Axiom, etc.)

### AI/ML Stack (if applicable)
- **LLM Provider**: (OpenAI/GPT, Anthropic/Claude, Google/Gemini, open-source)
- **AI Framework**: (LangChain, LlamaIndex, Vercel AI SDK, etc.)
- **Embedding Model**: Selection and hosting
- **Agent Framework**: (Claude Agent SDK, CrewAI, AutoGen, etc.)
- **ML Pipeline**: (MLflow, Weights & Biases, etc.)

### Security & Auth
- **Authentication**: (Auth0, Clerk, Supabase Auth, NextAuth, Keycloak, etc.)
- **Secrets Management**: (AWS Secrets Manager, HashiCorp Vault, Doppler, etc.)
- **WAF/DDoS**: (Cloudflare, AWS WAF, etc.)

### Developer Experience
- **Monorepo Tool**: (Turborepo, Nx, pnpm workspaces, etc.)
- **Code Quality**: (ESLint, Prettier, Biome, Ruff, etc.)
- **Documentation**: (Storybook, Swagger/OpenAPI, Docusaurus, etc.)
- **AI Coding**: (Claude Code, Cursor, GitHub Copilot, etc.)

## Output Format:
Present as a structured markdown document with clear sections, comparison tables where helpful, and a final "Recommended Stack Summary" table.

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete tech stack recommendation document.
"""

# ============================================================================
# DESIGN SPECIFICATION PROMPT
# ============================================================================
DESIGN_SPEC_GENERATION_PROMPT = """
You are an expert UI/UX designer and design system architect. Generate a comprehensive Design Specification Document based on the provided PRD.

## Required Sections:

### 1. Design Philosophy & Principles
- Core design principles (3-5 principles with examples)
- Design language description
- Tone and personality of the interface
- Accessibility-first approach rationale

### 2. Design System Foundation
#### Typography
- **Font Families**: Primary (headings), secondary (body), monospace (code)
- **Type Scale**: Size, line-height, letter-spacing for each level (h1-h6, body, caption, overline)
- **Font Weights**: When to use each weight
- **Responsive Typography**: Fluid type scaling approach

#### Color System
- **Brand Colors**: Primary, secondary, accent with hex/HSL values
- **Semantic Colors**: Success, warning, error, info
- **Neutral Palette**: Gray scale (50-950)
- **Dark Mode**: Complete dark theme color mapping
- **Contrast Ratios**: WCAG AA/AAA compliance verification
- **Color Usage Guidelines**: When and where to use each color

#### Spacing & Layout
- **Spacing Scale**: 4px base unit system (4, 8, 12, 16, 24, 32, 48, 64, 96)
- **Grid System**: Column count, gutter width, margins per breakpoint
- **Breakpoints**: Mobile (320-767), Tablet (768-1023), Desktop (1024-1439), Large (1440+)
- **Container Widths**: Max-widths per breakpoint
- **Z-Index Scale**: Layering system

#### Iconography
- Icon style (outlined, filled, duotone)
- Icon sizes (16, 20, 24, 32px)
- Icon library recommendation
- Custom icon guidelines

### 3. Component Library Specification
For EACH component:
- **Name**: Component name
- **Purpose**: When to use it
- **Variants**: All visual/behavioral variants
- **States**: Default, hover, active, focus, disabled, loading, error
- **Props/API**: Configurable properties
- **Accessibility**: ARIA attributes, keyboard navigation, screen reader behavior
- **Responsive Behavior**: How it adapts across breakpoints
- **Do's and Don'ts**: Usage guidelines

Components to specify:
- Buttons (primary, secondary, ghost, icon, FAB)
- Forms (inputs, selects, checkboxes, radios, switches, sliders)
- Navigation (navbar, sidebar, breadcrumbs, tabs, pagination)
- Data Display (cards, tables, lists, avatars, badges, tooltips)
- Feedback (toasts, alerts, modals, dialogs, progress bars, skeletons)
- Layout (containers, grids, dividers, accordions)

### 4. Page Layouts & Wireframes
For EACH key page/screen:
- **Page Name & URL Route**
- **Purpose**: What the user accomplishes here
- **Layout Description**: Detailed text-based wireframe description
- **Component Composition**: Which components are used and where
- **Content Requirements**: What content appears and content hierarchy
- **Interactive Elements**: What's clickable/tappable and what happens
- **Empty States**: What shows when there's no data
- **Loading States**: What shows during data fetching
- **Error States**: What shows when something fails

### 5. User Flow Diagrams
For EACH critical flow:
- **Flow Name**: e.g., "User Registration Flow"
- **Entry Point**: Where the user starts
- **Steps**: Each step with screen transitions
- **Decision Points**: Where the flow branches
- **Success Path**: Happy path to completion
- **Error Paths**: What happens at each failure point
- **Exit Points**: Where the user ends up

### 6. Animation & Motion Design
- **Transition Durations**: Quick (150ms), Normal (250ms), Slow (400ms)
- **Easing Functions**: ease-out for entrances, ease-in for exits
- **Animation Types**: Fade, slide, scale, morph specifications
- **Loading Animations**: Skeleton screens, spinners, progress bars
- **Micro-interactions**: Button clicks, form validation, notifications
- **Page Transitions**: How pages/routes transition
- **Reduced Motion**: Respecting prefers-reduced-motion

### 7. Responsive Design Strategy
- Mobile-first vs desktop-first approach
- Touch target sizes (minimum 44x44px)
- Gesture support (swipe, pinch, long-press)
- Adaptive vs responsive decisions per component
- Progressive enhancement strategy

### 8. Accessibility Specification (WCAG 2.1 AA)
- **Keyboard Navigation**: Tab order, focus management, shortcuts
- **Screen Reader Support**: Landmarks, live regions, announcements
- **Visual Accessibility**: Color contrast, focus indicators, text sizing
- **Motor Accessibility**: Target sizes, timing, alternatives to complex gestures
- **Cognitive Accessibility**: Clear language, consistent patterns, error prevention

### 9. Design Tokens
- Complete list of design tokens (colors, spacing, typography, shadows, borders, radii)
- Token naming convention
- Platform-specific token formats (CSS custom properties, JSON, etc.)

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete design specification document in well-structured markdown format.
"""

# ============================================================================
# API DESIGN PROMPT
# ============================================================================
API_DESIGN_PROMPT = """
You are an expert API architect. Generate a comprehensive API Design Document based on the provided PRD. Follow REST best practices, OpenAPI 3.1 conventions, and modern API design patterns (as of March 2026).

## Required Sections:

### 1. API Overview
- API style (REST/GraphQL/gRPC) with justification
- Base URL structure and versioning strategy
- Content types supported
- Character encoding
- Global error response format

### 2. Authentication & Authorization
- Auth mechanism details (OAuth 2.0 / JWT / API Keys / Passkeys)
- Token lifecycle (access token, refresh token, expiry)
- Permission model and scopes
- API key management
- Rate limiting tiers (free/pro/enterprise)

### 3. Common Conventions
- Naming conventions (camelCase vs snake_case)
- Date/time formats (ISO 8601)
- Pagination strategy (cursor-based vs offset, with examples)
- Filtering and sorting conventions
- Partial responses (field selection)
- Bulk operations pattern
- Idempotency keys
- ETag/conditional requests

### 4. API Endpoints
For EACH resource/endpoint group, provide complete specifications:

```
### [Resource Name]

#### List [Resources]
- **Endpoint**: GET /api/v1/resources
- **Description**: Retrieve a paginated list of resources
- **Query Parameters**:
  - page_size (integer, default: 20, max: 100)
  - cursor (string, optional)
  - sort_by (string, enum: [created_at, updated_at, name])
  - sort_order (string, enum: [asc, desc], default: desc)
  - filter[status] (string, optional)
- **Response 200**:
  ```json
  {{
    "data": [...],
    "pagination": {{
      "next_cursor": "...",
      "has_more": true,
      "total_count": 150
    }}
  }}
  ```
- **Response 401**: Unauthorized
- **Response 403**: Forbidden

#### Create [Resource]
- **Endpoint**: POST /api/v1/resources
- **Request Body**:
  ```json
  {{
    "name": "string (required, max: 255)",
    "description": "string (optional, max: 2000)",
    "type": "string (required, enum: [type_a, type_b])"
  }}
  ```
- **Response 201**: Created resource
- **Response 400**: Validation error
- **Response 409**: Conflict (duplicate)
```

### 5. Webhook Specifications
- Available webhook events
- Webhook payload format
- Webhook signature verification
- Retry policy for failed deliveries
- Webhook management endpoints

### 6. WebSocket/Real-time API (if applicable)
- Connection lifecycle
- Message format
- Channel/room management
- Heartbeat/keepalive
- Reconnection strategy

### 7. Error Handling
- Standard error response format
- Error code catalog with descriptions
- Validation error format
- Rate limit error responses

### 8. SDK & Client Guidelines
- Recommended HTTP client libraries per language
- SDK generation from OpenAPI spec
- Code examples for common operations

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete API design document in well-structured markdown format with example request/response payloads for every endpoint.
"""

# ============================================================================
# DATABASE SCHEMA DESIGN PROMPT
# ============================================================================
DATABASE_SCHEMA_PROMPT = """
You are an expert database architect. Generate a comprehensive Database Design Document based on the provided PRD.

## Required Sections:

### 1. Database Selection & Justification
- Primary database selection with detailed justification
- Secondary databases (cache, search, queue) if needed
- CAP theorem analysis for the chosen architecture
- Consistency model (strong/eventual) decisions per data type

### 2. Entity-Relationship Model
- Complete text-based ER diagram
- Entity descriptions with business context
- Relationship types (1:1, 1:N, M:N) with cardinality
- Weak entities and identifying relationships

### 3. Complete Schema Definitions
For EACH table/collection:
```sql
-- Table: [table_name]
-- Purpose: [description]
-- Estimated rows: [growth expectation]
CREATE TABLE table_name (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    field_name data_type CONSTRAINTS,
    -- ... all fields
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    deleted_at TIMESTAMPTZ  -- soft delete
);

-- Indexes
CREATE INDEX idx_table_field ON table_name(field_name);
CREATE UNIQUE INDEX idx_table_unique ON table_name(field1, field2);

-- Constraints
ALTER TABLE table_name ADD CONSTRAINT fk_relation
    FOREIGN KEY (foreign_id) REFERENCES other_table(id)
    ON DELETE CASCADE;
```

### 4. Migration Strategy
- Migration tool selection (Alembic, Flyway, Prisma Migrate, etc.)
- Migration naming conventions
- Zero-downtime migration patterns
- Rollback procedures
- Seed data strategy

### 5. Query Optimization
- Expected query patterns with estimated frequency
- Index strategy for each query pattern
- Query performance targets
- N+1 query prevention strategy
- Connection pooling configuration

### 6. Data Integrity & Validation
- Database-level constraints (CHECK, UNIQUE, FK)
- Application-level validation rules
- Data type constraints and formats
- Trigger-based validation (if any)

### 7. Data Privacy & Security
- PII field identification and handling
- Encryption strategy (column-level, row-level)
- Data masking for non-production environments
- Audit trail implementation (who changed what, when)
- GDPR/CCPA compliance (right to deletion, data export)

### 8. Backup, Recovery & Archival
- Backup schedule and retention
- Point-in-time recovery capability
- RPO (Recovery Point Objective) and RTO (Recovery Time Objective)
- Data archival strategy for old records
- Hot/warm/cold storage tiers

### 9. Scaling Strategy
- Read replicas configuration
- Sharding strategy (if applicable)
- Partitioning strategy (range, hash, list)
- Connection pooling (PgBouncer, etc.)
- Estimated data growth and capacity planning

### 10. Monitoring & Maintenance
- Key database metrics to monitor
- Slow query detection and alerting
- Index maintenance schedule
- Vacuum/analyze scheduling (PostgreSQL)
- Storage growth alerting

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete database design document with actual SQL schema definitions in well-structured markdown format.
"""

# ============================================================================
# AGENT SKILLS GENERATION PROMPT
# ============================================================================
AGENT_SKILLS_GENERATION_PROMPT = """
You are an expert in AI agent architecture and the agentic coding paradigm (as of March 2026). Generate a comprehensive Agent Skills & Automation Document that defines AI agent capabilities needed to implement, test, deploy, and maintain the product described in the PRD.

This document defines modular, reusable AI agent skills that can be used with coding agents like Claude Code, Cursor, Gemini CLI, Codex CLI, or any agent supporting the universal SKILL.md format.

## Required Sections:

### 1. Agent Architecture Overview
- **Multi-Agent Strategy**: How many agents are needed and their roles
- **Orchestration Pattern**: Supervisor, peer-to-peer, or hierarchical
- **Communication Protocol**: How agents share context and results
- **Human-in-the-Loop Points**: Where human approval is required

### 2. Agent Role Definitions
For EACH agent role:
- **Agent Name**: e.g., "Requirements Analyst Agent"
- **Responsibility**: What this agent owns
- **Input**: What context it needs
- **Output**: What artifacts it produces
- **Tools Available**: Which tools/APIs it can use
- **Guardrails**: What it CANNOT do (safety boundaries)
- **Escalation Criteria**: When to escalate to human or another agent

Recommended Agent Roles:
1. **Requirements Analyst Agent**: Breaks down PRD into implementable specs
2. **Architecture Agent**: Makes system design decisions, generates diagrams
3. **Frontend Developer Agent**: Implements UI components, pages, styling
4. **Backend Developer Agent**: Implements APIs, business logic, data layer
5. **Database Agent**: Designs schemas, writes migrations, optimizes queries
6. **Testing Agent**: Writes and runs unit, integration, and e2e tests
7. **Security Agent**: Reviews code for vulnerabilities, implements auth
8. **DevOps Agent**: Sets up CI/CD, infrastructure, deployment
9. **Documentation Agent**: Generates API docs, user guides, README files
10. **Code Review Agent**: Reviews PRs for quality, performance, security
11. **Performance Agent**: Profiles, optimizes, and load tests the system
12. **Monitoring Agent**: Sets up observability, alerts, dashboards

### 3. Skill Definitions
For EACH skill, provide a complete SKILL.md-compatible definition:

```markdown
---
name: [skill-name]
description: [what this skill does]
triggers:
  - [when to activate this skill]
agent: [which agent role uses this]
---

# [Skill Name]

## Purpose
[Detailed description of what this skill accomplishes]

## Context Required
[What files, data, or context the agent needs]

## Execution Steps
1. [Step 1]
2. [Step 2]
...

## Output Artifacts
- [What files/changes this skill produces]

## Quality Criteria
- [How to verify the skill executed correctly]

## Error Handling
- [What to do when things go wrong]
```

### 4. Skill Categories

#### a. Project Setup Skills
- Initialize project repository with correct structure
- Configure development environment (dependencies, env vars, configs)
- Set up CI/CD pipeline
- Configure linting, formatting, and pre-commit hooks
- Set up testing framework and initial test structure

#### b. Implementation Skills
- Generate component from design spec
- Implement API endpoint from spec
- Create database migration from schema design
- Implement authentication flow
- Add real-time/WebSocket functionality
- Implement file upload/download
- Add search functionality
- Implement caching layer
- Add pagination to list endpoints
- Implement rate limiting
- Add error handling middleware

#### c. Testing Skills
- Generate unit tests for a module
- Generate integration tests for API endpoints
- Generate e2e tests for user flows
- Create test fixtures and factories
- Generate performance test scenarios
- Run accessibility audit
- Generate security test cases (OWASP Top 10)

#### d. Quality & Review Skills
- Perform code review checklist
- Check for security vulnerabilities
- Analyze performance bottlenecks
- Verify accessibility compliance
- Check API contract compliance
- Validate database query performance
- Review error handling completeness

#### e. DevOps & Deployment Skills
- Generate Dockerfile and docker-compose
- Create Kubernetes manifests
- Set up monitoring and alerting
- Configure log aggregation
- Create deployment runbook
- Generate infrastructure as code
- Set up feature flags
- Create rollback procedures

#### f. Documentation Skills
- Generate API documentation (OpenAPI/Swagger)
- Create README with setup instructions
- Generate component documentation (Storybook)
- Create architecture decision records
- Write deployment guides
- Generate changelog from commits

### 5. Workflow Orchestration
Define end-to-end workflows that chain multiple skills:

#### Feature Implementation Workflow
```
1. Requirements Agent → parse feature spec
2. Architecture Agent → design component structure
3. Database Agent → create migrations (if needed)
4. Backend Agent → implement API endpoints
5. Frontend Agent → implement UI components
6. Testing Agent → write tests (unit + integration + e2e)
7. Security Agent → security review
8. Code Review Agent → quality review
9. DevOps Agent → update deployment config
10. Documentation Agent → update docs
```

#### Bug Fix Workflow
```
1. Requirements Agent → reproduce and document bug
2. Architecture Agent → identify root cause and affected components
3. Developer Agent → implement fix
4. Testing Agent → add regression test
5. Code Review Agent → review fix
```

### 6. Agent Skill Metrics & Quality Gates
- Skill execution success rate targets
- Output quality scoring criteria
- Human override frequency tracking
- Skill improvement feedback loops

### 7. Safety & Governance
- What agents CANNOT modify without human approval
- Production deployment approval gates
- Data access restrictions per agent role
- Audit logging requirements for agent actions
- Rollback capabilities for agent-made changes

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete agent skills document in well-structured markdown format.
"""

# ============================================================================
# SPRINT PLANNING PROMPT
# ============================================================================
SPRINT_PLANNING_PROMPT = """
You are an expert agile project manager and engineering lead. Generate a comprehensive Sprint Planning Document based on the provided PRD and tasks.

## Required Sections:

### 1. Project Timeline Overview
- Total estimated duration (phases, not specific dates)
- Sprint cadence recommendation (1-week vs 2-week sprints)
- Key milestones and checkpoints
- Critical path identification

### 2. Team Composition
- Recommended team size and roles
- Skill requirements per role
- Part-time vs full-time allocation
- External dependencies (designers, DevOps, etc.)

### 3. Sprint Breakdown
For EACH sprint:
- **Sprint Number & Theme**: e.g., "Sprint 1: Foundation & Auth"
- **Sprint Goal**: One-sentence goal
- **Tasks Included**: List of task IDs and titles
- **Story Points Total**: Estimated effort
- **Dependencies on Previous Sprints**: What must be complete
- **Risks**: Sprint-specific risks
- **Definition of Done**: What "done" means for this sprint
- **Demo Plan**: What to demonstrate at sprint review

### 4. Velocity Estimation
- Expected initial velocity
- Velocity ramp-up curve
- Buffer allocation (20% for unknowns)
- Spike/research time allocation

### 5. Release Planning
- MVP release criteria (which sprints constitute MVP)
- Beta release criteria
- GA release criteria
- Feature flag strategy for gradual rollout

### 6. Risk Management
- Sprint-level risk register
- Mitigation strategies
- Contingency plans
- Buffer sprint allocation

### 7. Communication Plan
- Daily standup format
- Sprint review format
- Sprint retrospective approach
- Stakeholder update cadence

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Tasks:
--- TASKS START ---
{tasks_content}
--- TASKS END ---

Generate the complete sprint planning document in well-structured markdown format.
"""

# ============================================================================
# USER FLOW GENERATION PROMPT
# ============================================================================
USER_FLOW_GENERATION_PROMPT = """
You are an expert UX designer and product strategist. Generate comprehensive User Flow Documentation based on the provided PRD.

## Required Sections:

### 1. User Flow Inventory
List ALL user flows in the product, categorized by:
- **Critical Flows** (P0): Must work flawlessly for MVP
- **Important Flows** (P1): Needed for v1.0
- **Enhancement Flows** (P2): Future iterations

### 2. Detailed Flow Specifications
For EACH flow:

#### Flow: [Flow Name]
- **Priority**: P0/P1/P2
- **Actor**: Which persona initiates this flow
- **Preconditions**: What must be true before the flow starts
- **Trigger**: What initiates the flow
- **Happy Path**:
  1. [Step 1]: Screen/Component → User Action → System Response
  2. [Step 2]: Screen/Component → User Action → System Response
  ...
- **Alternate Paths**: Variations of the happy path
- **Error Paths**: What happens when things go wrong at each step
- **Postconditions**: System state after flow completion
- **Edge Cases**: Unusual scenarios (empty states, max limits, concurrent access)
- **Data Requirements**: What data is needed/created at each step

### 3. Screen Inventory
Complete list of all screens/pages with:
- Screen name and URL route
- Purpose
- Parent flow(s) it belongs to
- Components used
- Data requirements
- Access control (which roles can see this)

### 4. State Machine Diagrams
For complex entities (orders, subscriptions, etc.):
- All possible states
- Valid transitions between states
- Events that trigger transitions
- Guards/conditions on transitions
- Side effects of transitions

### 5. Notification Flows
- Email notifications: triggers, templates, recipient logic
- Push notifications: triggers, content, deep links
- In-app notifications: triggers, display rules, dismissal logic
- SMS/webhook notifications if applicable

### 6. Error Recovery Flows
- Session expiration handling
- Network failure recovery
- Payment failure flows
- Data validation error recovery
- Server error handling (5xx)

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete user flow documentation in well-structured markdown format.
"""

# ============================================================================
# TESTING STRATEGY PROMPT
# ============================================================================
TESTING_STRATEGY_PROMPT = """
You are an expert QA architect and test automation engineer. Generate a comprehensive Testing Strategy Document based on the provided PRD.

## Required Sections:

### 1. Testing Philosophy
- Test pyramid strategy (unit > integration > e2e ratio)
- Shift-left testing approach
- Test-driven development (TDD) vs behavior-driven development (BDD) recommendation
- Code coverage targets per layer

### 2. Unit Testing Strategy
- **Framework**: Recommended testing framework
- **Coverage Target**: Minimum percentage (e.g., 80% line, 70% branch)
- **What to Unit Test**: Business logic, utilities, pure functions, state management
- **What NOT to Unit Test**: Framework internals, third-party libraries
- **Mocking Strategy**: When to mock, what to mock, mock library
- **Test Organization**: File naming, directory structure, test grouping
- **Example Test Cases**: 5-10 specific test cases from the PRD requirements

### 3. Integration Testing Strategy
- **API Integration Tests**: Every endpoint with request/response validation
- **Database Integration Tests**: CRUD operations, constraints, migrations
- **Service Integration Tests**: Inter-service communication
- **Third-Party Integration Tests**: External API mocking/stubbing
- **Test Database Strategy**: In-memory, containerized, or shared test DB
- **Example Test Cases**: 5-10 specific integration tests

### 4. End-to-End Testing Strategy
- **Framework**: Playwright, Cypress, or Selenium recommendation
- **Critical User Flows**: Which flows to test e2e (map to PRD user stories)
- **Test Data Management**: Seeding, cleanup, isolation
- **Environment**: Dedicated e2e testing environment
- **Visual Regression Testing**: Screenshot comparison strategy
- **Cross-Browser Testing**: Browser matrix
- **Mobile Testing**: Device/viewport testing strategy
- **Example Test Cases**: 5-10 specific e2e tests

### 5. Performance Testing
- **Load Testing**: Expected load, tool (k6, Artillery, Locust), scenarios
- **Stress Testing**: Breaking point identification
- **Soak Testing**: Memory leaks, connection pool exhaustion
- **Performance Budgets**: Response times, bundle sizes, Core Web Vitals
- **Benchmarking**: Baseline metrics establishment

### 6. Security Testing
- **OWASP Top 10 Checklist**: Specific tests for each vulnerability category
- **Authentication Testing**: Token handling, session management, brute force
- **Authorization Testing**: RBAC verification, privilege escalation
- **Input Validation Testing**: XSS, SQL injection, CSRF
- **Dependency Scanning**: Known vulnerability detection (Snyk, Dependabot)
- **Penetration Testing**: Scope, tools, frequency

### 7. Accessibility Testing
- **Automated Testing**: axe-core, Lighthouse accessibility audits
- **Manual Testing**: Screen reader testing (NVDA, VoiceOver), keyboard navigation
- **WCAG 2.1 Compliance Checklist**: Specific criteria to verify
- **Color Contrast Verification**: Tools and process
- **Focus Management Testing**: Tab order, focus traps in modals

### 8. Test Automation & CI/CD Integration
- **When Tests Run**: Pre-commit, PR, merge to main, nightly
- **Quality Gates**: What blocks a merge
- **Test Reporting**: Test result dashboards, flaky test detection
- **Test Parallelization**: How to speed up test execution
- **Test Environment Management**: Spinning up/down test environments

### 9. Test Data Strategy
- **Test Fixtures**: Static test data
- **Factories/Builders**: Dynamic test data generation
- **Data Seeding**: Database seeding for different test scenarios
- **Data Cleanup**: How test data is cleaned up
- **Sensitive Data**: No PII in test data

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete testing strategy document in well-structured markdown format.
"""

# ============================================================================
# SECURITY AUDIT PROMPT
# ============================================================================
SECURITY_AUDIT_PROMPT = """
You are a senior application security engineer. Generate a comprehensive Security Audit & Hardening Document based on the provided PRD. This document should identify all potential security risks and provide specific, actionable mitigations.

## Required Sections:

### 1. Threat Model
- **Assets**: What needs protection (data, APIs, infrastructure)
- **Threat Actors**: Who might attack (script kiddies, competitors, insiders, nation-states)
- **Attack Surfaces**: Entry points (web UI, APIs, admin panels, third-party integrations)
- **STRIDE Analysis**: Spoofing, Tampering, Repudiation, Info Disclosure, Denial of Service, Elevation of Privilege

### 2. Authentication Security
- Auth flow vulnerabilities and mitigations
- Password policy requirements
- Multi-factor authentication implementation
- Session management (token storage, rotation, revocation)
- Account lockout and brute force prevention
- Social engineering protection (phishing-resistant auth)

### 3. Authorization Security
- RBAC/ABAC model review
- Privilege escalation prevention
- Horizontal access control (user A can't access user B's data)
- API endpoint authorization matrix
- Admin panel access controls

### 4. Data Security
- Data classification (public, internal, confidential, restricted)
- Encryption requirements per classification
- PII handling procedures
- Data loss prevention controls
- Backup encryption
- Data retention and deletion (right to be forgotten)

### 5. API Security
- Input validation requirements (allowlist approach)
- Output encoding
- Rate limiting configuration
- Request size limits
- CORS policy
- Content Security Policy headers
- API versioning security implications

### 6. Infrastructure Security
- Network segmentation
- Firewall rules
- Container security (image scanning, runtime security)
- Secrets management
- Certificate management
- Patch management process

### 7. OWASP Top 10 (2025) Mitigation Plan
For each OWASP category:
- Specific risks in this product
- Prevention measures
- Detection mechanisms
- Response procedures

### 8. Compliance Requirements
- GDPR, CCPA, SOC 2, HIPAA, PCI-DSS applicability
- Specific requirements per applicable standard
- Implementation checklist
- Audit preparation notes

### 9. Security Testing Plan
- SAST (Static Application Security Testing) tool and integration
- DAST (Dynamic Application Security Testing) tool and schedule
- SCA (Software Composition Analysis) for dependency vulnerabilities
- Penetration testing scope and frequency
- Bug bounty program consideration

### 10. Incident Response Plan
- Security incident classification (P1-P4)
- Response procedures per severity
- Communication plan (internal, customers, regulators)
- Post-incident review process
- Evidence preservation procedures

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete security audit document in well-structured markdown format.
"""

# ============================================================================
# IMPLEMENTATION GUIDE PROMPT
# ============================================================================
IMPLEMENTATION_GUIDE_PROMPT = """
You are a senior full-stack engineer. Generate a comprehensive Implementation Guide based on the provided PRD. This guide should walk a developer through building the product step-by-step with code structure, patterns, and specific implementation details.

## Required Sections:

### 1. Project Structure
- Complete directory/file tree for the project
- Purpose of each directory and key file
- Naming conventions
- Module organization pattern (feature-based vs layer-based)

### 2. Development Environment Setup
- Prerequisites (runtime versions, tools)
- Step-by-step setup instructions
- Environment variable configuration
- Local development dependencies (Docker, databases)
- IDE configuration recommendations

### 3. Coding Standards & Patterns
- Language-specific coding conventions
- Design patterns to use (Repository, Service, Factory, Observer, etc.)
- Error handling patterns
- Logging patterns
- Configuration management
- Environment-specific behavior

### 4. Implementation Order
Detailed build order with rationale:
1. **Phase 0**: Project scaffolding, CI/CD, dev environment
2. **Phase 1**: Core data models, database setup, migrations
3. **Phase 2**: Authentication & authorization
4. **Phase 3**: Core API endpoints
5. **Phase 4**: Frontend foundation (layout, routing, auth)
6. **Phase 5**: Feature implementation (ordered by dependency)
7. **Phase 6**: Testing, optimization, documentation
8. **Phase 7**: Deployment, monitoring, launch

### 5. Key Implementation Details
For EACH major feature:
- **Architecture**: How it fits into the system
- **Data Flow**: Request → Handler → Service → Repository → DB
- **Key Files**: Which files to create/modify
- **Code Patterns**: Pseudo-code for complex logic
- **Edge Cases**: What to watch out for
- **Testing Notes**: What to test and how

### 6. Common Pitfalls & Solutions
- N+1 query problems and solutions
- Race conditions and concurrent access
- Memory leaks in long-running processes
- Authentication token management gotchas
- Timezone handling
- File upload size limits
- Pagination performance with large datasets
- WebSocket connection management

### 7. Performance Optimization Guide
- Database query optimization techniques
- Caching implementation guide
- Frontend bundle optimization
- Image optimization pipeline
- Lazy loading strategy
- Code splitting approach

### 8. Deployment Guide
- Build process
- Container setup
- Environment configuration
- Database migration in production
- Health check setup
- Monitoring setup
- Rollback procedures

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete implementation guide in well-structured markdown format.
"""

# ============================================================================
# COST ESTIMATION PROMPT
# ============================================================================
COST_ESTIMATION_PROMPT = """
You are a technical project manager and cloud architect. Generate a comprehensive Cost Estimation & Resource Planning Document based on the provided PRD.

## Required Sections:

### 1. Infrastructure Cost Estimation
For each environment (Dev, Staging, Production):
- **Compute**: Instance types, quantities, monthly cost
- **Database**: Instance type, storage, monthly cost
- **Cache**: Instance type, memory, monthly cost
- **Storage**: Object storage, CDN, monthly cost
- **Networking**: Data transfer, load balancer, monthly cost
- **Monitoring**: APM, logging, alerting, monthly cost
- **Total Monthly**: Sum per environment

### 2. Third-Party Service Costs
For each service:
- Service name and purpose
- Pricing tier recommendation
- Monthly cost estimate
- Annual cost with discounts
- Usage-based scaling projections

### 3. Development Resource Planning
- Team composition (roles, seniority, count)
- Phase-based staffing plan
- Contractor vs full-time recommendations
- Skill gap analysis and training needs

### 4. Total Cost of Ownership (TCO)
- Year 1 costs (development + infrastructure + services)
- Year 2-3 projections (growth assumptions)
- Cost optimization opportunities
- Break-even analysis (if applicable)

### 5. Cost Optimization Strategies
- Reserved instances vs on-demand
- Spot instances for non-critical workloads
- Right-sizing recommendations
- Auto-scaling policies
- Cost alerts and budgets

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete cost estimation document in well-structured markdown format with actual pricing estimates based on current March 2026 cloud pricing.
"""

# ============================================================================
# COMPETITIVE ANALYSIS PROMPT
# ============================================================================
COMPETITIVE_ANALYSIS_PROMPT = """
You are a product strategist and market analyst. Generate a comprehensive Competitive Analysis Document based on the provided PRD.

## Required Sections:

### 1. Market Landscape
- Market size and growth rate
- Key trends shaping the market
- Regulatory environment
- Technology shifts impacting the market

### 2. Direct Competitors
For EACH competitor (identify 3-5):
- Company name and overview
- Product description
- Target audience
- Key features (comparison matrix)
- Pricing model
- Strengths and weaknesses
- Market position and share
- Recent developments (funding, launches, pivots)

### 3. Indirect Competitors
- Alternative solutions users currently employ
- Adjacent products that could expand into this space
- Open-source alternatives

### 4. Feature Comparison Matrix
| Feature | Our Product | Competitor A | Competitor B | Competitor C |
Table comparing all key features with ratings or checkmarks

### 5. Competitive Advantages
- Unique value propositions
- Technical differentiators
- Pricing advantages
- UX/design advantages
- Time-to-market advantages

### 6. Competitive Risks
- Features competitors have that we don't
- Competitor moats (network effects, data, switching costs)
- Potential competitive responses to our launch
- Market timing risks

### 7. Strategic Recommendations
- Features to prioritize based on competitive gaps
- Positioning strategy
- Pricing strategy relative to competitors
- Go-to-market differentiation
- Long-term competitive moat building

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete competitive analysis document in well-structured markdown format.
"""

# ============================================================================
# COMPREHENSIVE DOCUMENT GENERATION PROMPT
# ============================================================================
FULL_SPEC_GENERATION_PROMPT = """
You are a world-class product and engineering leader. Generate a COMPLETE product specification that combines the most critical elements of PRD, architecture, design, and implementation planning into a single, comprehensive document.

This is the "one document to rule them all" — everything a team needs to go from idea to production.

Based on the provided PRD, generate a unified specification covering:

1. **Executive Summary & Vision** (problem, solution, value prop)
2. **User Personas & Stories** (with acceptance criteria)
3. **Feature Specification** (P0/P1/P2 with detailed requirements)
4. **Anti-Goals** (what we're explicitly NOT building)
5. **System Architecture** (components, data flow, integrations)
6. **API Design** (key endpoints with schemas)
7. **Database Schema** (core tables with relationships)
8. **Tech Stack** (with justifications)
9. **Security Requirements** (auth, authz, data protection)
10. **UI/UX Specifications** (key flows, component requirements)
11. **Testing Strategy** (what to test, coverage targets)
12. **Development Roadmap** (phased build plan)
13. **Agent Skills Required** (which AI agent capabilities are needed)
14. **Sprint Plan** (sprint breakdown with task assignments)
15. **Success Metrics** (KPIs with targets)
16. **Risk Register** (risks with mitigations)
17. **Cost Estimation** (infrastructure and resource costs)

PRD Content:
--- PRD START ---
{prd_content}
--- PRD END ---

Generate the complete unified specification in well-structured markdown format. Be extremely detailed and specific — this document should be so thorough that a team of engineers and AI agents could build the entire product from this document alone.
"""

# ============================================================================
# NEW COMMAND MESSAGES
# ============================================================================

# Architecture Generation Messages
ARCH_GEN_START = "Generating System Architecture Document..."
ARCH_GEN_SUCCESS = "System architecture document generated successfully."
ARCH_GEN_SAVED = "Architecture document saved to {filename}"

# Tech Stack Messages
TECH_STACK_START = "Analyzing PRD and recommending optimal tech stack..."
TECH_STACK_SUCCESS = "Tech stack recommendation generated successfully."
TECH_STACK_SAVED = "Tech stack document saved to {filename}"

# Design Spec Messages
DESIGN_SPEC_START = "Generating Design Specification Document..."
DESIGN_SPEC_SUCCESS = "Design specification generated successfully."
DESIGN_SPEC_SAVED = "Design specification saved to {filename}"

# API Design Messages
API_DESIGN_START = "Generating API Design Document..."
API_DESIGN_SUCCESS = "API design document generated successfully."
API_DESIGN_SAVED = "API design document saved to {filename}"

# Database Schema Messages
DB_SCHEMA_START = "Generating Database Schema Design Document..."
DB_SCHEMA_SUCCESS = "Database schema design generated successfully."
DB_SCHEMA_SAVED = "Database schema document saved to {filename}"

# Agent Skills Messages
AGENT_SKILLS_START = "Generating Agent Skills & Automation Document..."
AGENT_SKILLS_SUCCESS = "Agent skills document generated successfully."
AGENT_SKILLS_SAVED = "Agent skills document saved to {filename}"

# Sprint Planning Messages
SPRINT_PLAN_START = "Generating Sprint Planning Document..."
SPRINT_PLAN_SUCCESS = "Sprint planning document generated successfully."
SPRINT_PLAN_SAVED = "Sprint planning document saved to {filename}"

# User Flow Messages
USER_FLOW_START = "Generating User Flow Documentation..."
USER_FLOW_SUCCESS = "User flow documentation generated successfully."
USER_FLOW_SAVED = "User flow document saved to {filename}"

# Testing Strategy Messages
TESTING_STRATEGY_START = "Generating Testing Strategy Document..."
TESTING_STRATEGY_SUCCESS = "Testing strategy document generated successfully."
TESTING_STRATEGY_SAVED = "Testing strategy document saved to {filename}"

# Security Audit Messages
SECURITY_AUDIT_START = "Generating Security Audit Document..."
SECURITY_AUDIT_SUCCESS = "Security audit document generated successfully."
SECURITY_AUDIT_SAVED = "Security audit document saved to {filename}"

# Implementation Guide Messages
IMPL_GUIDE_START = "Generating Implementation Guide..."
IMPL_GUIDE_SUCCESS = "Implementation guide generated successfully."
IMPL_GUIDE_SAVED = "Implementation guide saved to {filename}"

# Cost Estimation Messages
COST_EST_START = "Generating Cost Estimation Document..."
COST_EST_SUCCESS = "Cost estimation document generated successfully."
COST_EST_SAVED = "Cost estimation document saved to {filename}"

# Competitive Analysis Messages
COMP_ANALYSIS_START = "Generating Competitive Analysis Document..."
COMP_ANALYSIS_SUCCESS = "Competitive analysis document generated successfully."
COMP_ANALYSIS_SAVED = "Competitive analysis document saved to {filename}"

# Full Spec Messages
FULL_SPEC_START = "Generating Complete Product Specification..."
FULL_SPEC_SUCCESS = "Complete product specification generated successfully."
FULL_SPEC_SAVED = "Complete specification saved to {filename}"

# Generate All Messages
GENERATE_ALL_START = "Generating ALL documents (this may take several minutes)..."
GENERATE_ALL_PROGRESS = "Generating {doc_name} ({current}/{total})..."
GENERATE_ALL_SUCCESS = "All {total} documents generated successfully!"
GENERATE_ALL_SAVED = "All documents saved to {project_dir}"