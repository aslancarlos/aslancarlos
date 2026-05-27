<div align="center">

# Aslan Carlos

**Sales Engineer · DevSecOps · Machine Identity & Secrets Management**

I help LatAm enterprises secure the identities that don't have a face: workloads, pipelines, services, and AI agents.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/aslancarlos)
[![Email](https://img.shields.io/badge/Email-aslancarlos%40gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:aslancarlos@gmail.com)
[![X](https://img.shields.io/badge/X-@aslancarlos-000000?style=flat-square&logo=x&logoColor=white)](https://twitter.com/aslancarlos)
[![Location](https://img.shields.io/badge/Brazil-009C3B?style=flat-square&logo=googlemaps&logoColor=white)](#)
[![GitHub followers](https://img.shields.io/github/followers/aslancarlos?style=flat-square&label=Follow&color=181717&logo=github)](https://github.com/aslancarlos)

</div>

---

### Hi, I'm Aslan 👋

I spend most of my week with platform, DevOps and security teams across Latin America, helping them answer a question that sounds simple but rarely is: *how should our workloads talk to each other?*

Not the human side. The much messier world where a CI pipeline, a Kubernetes pod, a Lambda function or an AI agent needs a credential, and somebody has to make sure that credential is short‑lived, scoped, attested and auditable. That's the day job, and honestly it's the part of security I find the most fun.

```yaml
role:        Sales Engineer · DevSecOps LatAm
focus:       Non-Human Identity (NHI) · Machine Identity · Secrets Management
domains:     Kubernetes · CI/CD · Cloud-native · Zero-Trust workloads
based_in:    Brazil, serving all of LatAm
currently:   Turning the patterns I deploy in the field into open, hands-on demos
```

### What I'm building publicly

These are the repos I keep open as companions to customer conversations. Real code, real demos, no vendor slides.

| Project | Stack | What it shows |
|---|---|---|
| [**conjur-explainer**](https://github.com/aslancarlos/conjur-explainer) | TypeScript · React | An interactive tour of CyberArk Conjur on Kubernetes, covering Spring Boot `authn-jwt` and the .NET Secrets Provider sidecar pattern. |
| [**machine-identity-explainer**](https://github.com/aslancarlos/machine-identity-explainer) | TypeScript · React | SPIFFE/SPIRE, X.509, mTLS and zero‑trust workload identity, explained with diagrams you can actually click on. |
| [**k8s-eso-shop**](https://github.com/aslancarlos/k8s-eso-shop) | Node.js · Kubernetes | A demo e‑commerce app on Kubernetes wired to External Secrets Operator and Conjur, with a live dashboard and a tiny secret‑watcher operator. i18n in PT/EN/ES. |
| [**workshop-action**](https://github.com/aslancarlos/workshop-action) | Shell · GitHub Actions | Hands‑on workshop integrating GitHub Actions with Palo Alto Networks IDIRA / Secrets Management SaaS. |
| [**conjur-action**](https://github.com/aslancarlos/conjur-action) | Shell · GitHub Actions | A reusable GitHub Action for pulling Conjur secrets safely into workflows. |
| [**appengine-java-conjur**](https://github.com/aslancarlos/appengine-java-conjur) | Java · Spring Boot | Spring Boot on GCP authenticating to Conjur Cloud via `authn-gcp`, using a federated JWT instead of a static secret. |

### Tech I reach for

**Languages** &nbsp; ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![C#](https://img.shields.io/badge/C%23-512BD4?style=flat-square&logo=dotnet&logoColor=white) ![Shell](https://img.shields.io/badge/Shell-121011?style=flat-square&logo=gnu-bash&logoColor=white)

**Identity & Secrets** &nbsp; ![CyberArk Conjur](https://img.shields.io/badge/CyberArk_Conjur-DA291C?style=flat-square) ![SPIFFE/SPIRE](https://img.shields.io/badge/SPIFFE%2FSPIRE-2D2D2D?style=flat-square) ![Vault](https://img.shields.io/badge/HashiCorp_Vault-000?style=flat-square&logo=vault&logoColor=white) ![OIDC/JWT](https://img.shields.io/badge/OIDC%20%2F%20JWT-000?style=flat-square&logo=jsonwebtokens&logoColor=white) ![Entra ID](https://img.shields.io/badge/Microsoft_Entra_ID-0078D4?style=flat-square&logo=microsoft&logoColor=white)

**Cloud & Platform** &nbsp; ![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazon-aws&logoColor=white) ![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoft-azure&logoColor=white) ![GCP](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white)

**DevSecOps** &nbsp; ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white) ![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white) ![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=flat-square&logo=ansible&logoColor=white) ![SonarQube](https://img.shields.io/badge/SonarQube-4E9BCD?style=flat-square&logo=sonarqube&logoColor=white) ![External Secrets](https://img.shields.io/badge/External_Secrets_Operator-326CE5?style=flat-square&logo=kubernetes&logoColor=white)

### What I think about a lot

**Non‑Human Identity is the identity problem of the next decade.** Every service account, CI runner, microservice and AI agent needs short‑lived, attested, auditable credentials, and most companies are still doing the equivalent of writing the master password on a sticky note in their CI variables.

**Federated trust beats shared secrets, every time.** OIDC and JWT‑based flows like `authn-jwt`, `authn-gcp`, `authn-iam`, IRSA and Workload Identity Federation are how we get out of the secret‑sprawl spiral. A big part of my job is helping teams adopt them without rewriting their applications from scratch.

**Developer experience is a security control.** A secrets architecture only works if developers can actually use it. If the SDK is awkward, the sidecar is fragile or the operator hides behind ten YAMLs, people will route around it. Most of my public demos try to model what "easy to use" looks like.

### A bit about me

I'm based in Brazil, I work across all of LatAm, and outside of work I tinker with personal automation, home labs, and the occasional side project that probably should have stayed an idea in my notebook. I read a lot, I'm a fan of long espressos, and I'll always say yes to a good architecture conversation.

### Let's talk

If you're an enterprise in LatAm thinking about how your workloads should authenticate, how to retire long‑lived secrets from your CI/CD, or how to bring Non‑Human Identity under a single governance model, I'd love to chat.

**→ [linkedin.com/in/aslancarlos](https://linkedin.com/in/aslancarlos)**

<div align="center">

<sub>Thanks for stopping by. ⭐ a repo if you find it useful.</sub>

</div>
