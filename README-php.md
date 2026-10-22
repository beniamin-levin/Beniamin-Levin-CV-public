**BENIAMIN LEVIN**

**Hands-on Engineering Team Lead | Java / Spring Boot | Kubernetes | AI-Assisted Engineering**

benlevin0213@gmail.com | Israeli citizen

[linkedin.com/in/beniaminlevin](https://www.linkedin.com/in/beniaminlevin/)

[github.com/beniamin-levin](https://github.com/beniamin-levin)

**PROFESSIONAL SUMMARY**

I'm an engineering team lead and backend engineer building **Java** and **Spring Boot** **microservices** and **distributed systems** on **Kubernetes**, most recently at Netcracker on order-entry, CPQ, and product-catalog platforms for telecom operators including T-Mobile, Vodafone, and Telefónica/O2. I led distributed teams of up to **11 direct reports** across Europe and India and brought an **AI triage agent** and **AI-assisted development** into their daily engineering work.

Delivery record: owned **13 microservices**; L3 support for **30+ operators**; incoming defects reduced **~75%**; defect triage reduced from **~2h to ~30min** with an AI agent now used by **40 teams**; order-entry latency reduced from **~4s to ~0.5s**; personal projects **FixedYet**, an AI agent that reproduces GitHub bug reports, and **ikite.fyi**, a live wind-monitoring platform.

**CORE COMPETENCIES & TECHNICAL SKILLS**

- **Technical Leadership & Delivery:** Engineering Leadership, People Management, Hiring & Interviewing, Performance Reviews, Team Mentoring, Code Review; System Design, **Distributed Systems**, SOLID Principles; L3 Production Support, Agile/Scrum, Kanban, Sprint Planning, Jira, Story Mapping
- **Backend:** **Java**, Spring Boot 3, Spring Framework 6, Spring Cloud, JPA, Tomcat, JUnit, Maven, Gradle, Quarkus; **Microservices**, REST, GraphQL, OAuth; Go, Node.js, Python; PHP, Laravel, WordPress, WooCommerce
- **Messaging & Data:** Kafka, RabbitMQ; Redis, Elasticsearch, NoSQL, Cassandra; SQL, PostgreSQL, Oracle, MySQL
- **Cloud & DevOps:** **AWS**, GCP, Azure, Oracle Cloud; **Kubernetes**, Docker, Helm, OpenShift, Terraform; **CI/CD**, Git, Jenkins, GitLab, Argo CD; Observability, Prometheus, Grafana, JMX, JFR; Linux, systemd
- **Frontend:** JavaScript, TypeScript; React, Angular, jQuery; HTML5, CSS3, Bootstrap
- **AI-Assisted Engineering:** LLM Prompt Engineering, Agent Skill Design, RAG-Grounded Agents, MCP Agent Tooling; Claude Code, Cursor; AI-Assisted Defect Triage, Repository-Aware Code Analysis; LLMs (Claude, GPT, Gemini, Kimi), Grok (xAI) API, natural-language-to-SQL
- **Earlier:** WebLogic, GWT; C#, ASP.NET; SOAP; Android

**PROFESSIONAL EXPERIENCE**

**Netcracker Technology, Ra'anana | Lead Software Engineer	2017 – 2026**

- Led teams of up to **11 direct reports** across Europe and India: hiring, sprint planning for concurrent customer releases, performance reviews, and critical-incident resolution, while staying hands-on in Java/Spring.
- Built a **5-engineer pod in three months** from 70+ interviews and ramped it up through two multi-month on-site handovers in Pune.
- Owned technical design and feature delivery of the team's **13 microservices** for telecom OSS/BSS platforms (order entry, CPQ, product catalog, validation) on Java/Spring, deployed on Kubernetes across AWS and GCP, releasing to **5–6 operators a year**.
- Delivered the Telenet, Rakuten, and Vodafone launches end to end.
- Resolved **~2,000 L3 tickets** for **30+ operators**, fixing integration, performance, and security blockers.
- Decreased incoming defect volume for the Order Capture component by **~75% over two years** by tracing recurring defects to their root causes, fixing them at the source, and tightening code reviews and CI/CD validation.
- Shortened average defect-triage time from **~2 hours to ~30 minutes** by writing the agent skill for Netcracker's multi-model (Claude, Kimi, GPT) ticket-assessment agent for Order Capture, now used by **40 teams** on **1,000+ tickets a month**, grounded through MCP tools for Jira, GitLab, and Jenkins and RAG over product docs and prior tickets (the agent itself runs on Go, TypeScript, React).
- Lowered unit-test creation time by **~40%** by rolling out AI-assisted development with Cursor across Java/Spring and Angular/React teams.

**Netcracker Technology, Nizhny Novgorod | Senior Software Engineer	2015 – 2017**

- Reduced key order-entry response times from **~4s to ~0.5s** (30–88% across critical workflows) by removing duplicate service calls, adding caching, and tuning SQL queries in the Java/Spring backend.

**Symphony Teleca Corporation (now Harman), Nizhny Novgorod | Principal Software Engineer	2011 – 2015**

- Engineered the Java server side and Android client of SiriusXM's connected-vehicle infotainment platform, shown live at CES.
- Optimized core messaging infrastructure for flagship Samsung Android devices on-site at Samsung HQ in Suwon, South Korea, and built Android UI and widgets for Nokia and Savelli.

**Onlyoffice (then TeamLab), Nizhny Novgorod | Software Engineer	2009 – 2011**

- Built C# and ASP.NET modules for an enterprise collaboration and document-management platform.

**MERA NN, Nizhny Novgorod | Software Engineer	2006 – 2009**

- Built high-availability Java web applications for remote administration and monitoring of Nortel communication infrastructure.

**Freelance & Personal Projects — Part-Time / Outside Full-Time Employment**

**Sure Communications — Freelance Software Engineer	2019 – Present | Part-time freelance**
*Telecom and web integration solutions for business clients*

- Delivered end-to-end PHP/MySQL/JavaScript web applications, WordPress and WooCommerce sites with custom plugins and themes, customer portals, CRM integrations, and back-office tooling for telecom and business clients, including Shopify e-commerce integrations, Memento platform delivery, and the flagship dealer/consumer sales platform for Morgan Motor Company, covering requirements analysis, deployment, support, and iterative enhancement.
- Extended and maintained TeamHub, a Laravel staff portal, adding timesheet approval and export, annual-leave requests with per-country bank holidays, email notifications and chasers, and role-based access for managers.
- Led technical architecture, backend automation, performance optimization, and technical oversight for enterprise platforms crm.sur.co.uk, morgan-sales.com, sur.co.uk, altis.co.uk, and melodycare.co.uk; built file-rendering services, cron task runners, email to comment synchronization, database tuning, an OpenAI ChatGPT-powered email-reply generator (context-aware drafting with greeting personalization, thread trimming, and chase-email detection), and an AI ticket comment generator that drafts support responses from full ticket context and conversation history.
- Designed and built "SurAI", a natural-language business-intelligence copilot embedded in the CRM that converts questions in plain English into schema-aware SQL via the Grok (xAI) API, injecting table/column metadata and comments to ground the model and prevent hallucinated fields; enforced safety through a read-only database connection, guardrails allowing SELECT statements only, and column validation against the live schema, then auto-rendered results as hyperlinked record tables and Chart.js visualizations (bar/pie/line) for non-technical staff.

**ikite.fyi	2023 – Present | Personal project**
*Israeli Mediterranean wind monitoring platform for kitesurfing/windsurfing*

- Designed, built, and operate a production wind-monitoring web app hosted on Oracle Cloud (OCI), covering live wind readings from multiple stations, time-series charts, beach cameras, and a secured admin settings page; originally built in PHP (2023) and fully rewritten in Go in 2026.
- Implemented scheduled collectors that poll Windguru and local Israeli station feeds every minute into MySQL and push real-time wind and storm alerts through Telegram and browser notifications with per-user thresholds; added forecast jobs including Hebrew AI report ingestion with English translation and daily Windguru model forecasts.
- Own end-to-end delivery: schema migrations, Docker-based local/dev setup, systemd timers/cron for background jobs, and ongoing production hosting.

**[FixedYet](https://fixedyet.benlevin.fyi/)	2026 – Present | Personal project**

- Built an AI agent that checks GitHub bug reports before anyone answers them: NVIDIA Nemotron on Nebius Token Factory writes a pytest reproduction, Docker sandboxes run it at the reported version and on main, and a rule-based verdict says fixed, open or not reproduced; it then verifies a backport or a model-written fix and opens a draft pull request.
- Evaluated it on SWE-bench Verified (10–12 of 15 reproduced at about $0.03 per issue, no false "open bug" verdicts after a rules revision) and on 10 live issues (8 correct); its work led to three open upstream pull requests (pydantic, RDFLib, cog). Wrote it in Python with asyncio, FastAPI, Pydantic and an MCP server, with 1,700+ tests. Live at fixedyet.benlevin.fyi; code at github.com/beniamin-levin/fixedyet.

**Business FM — Custom CRM	2012 – 2015 | Personal project / part-time**
*Full-stack CRM for a radio/media business client*

- Designed, built, deployed, and maintained a bespoke PHP/MySQL CRM for client, contact, and sales-workflow management, owning architecture, cloud provisioning, production migration, and ongoing support as sole developer.
- Initially deployed on Microsoft Azure before migrating production infrastructure to AWS EC2/RDS for improved cost and operational control.

**EDUCATION**

**Master's in Applied Informatics (Computer Science) with Honors	2003 – 2008**
*N. I. Lobachevsky State University of Nizhny Novgorod, Faculty of Computational Mathematics and Cybernetics*

**LANGUAGES**

English: fluent   Hebrew: professional working proficiency   Russian: native
