<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Aslan Carlos, Machine Identity Security SME, LatAm. A workload proves its identity and receives a short-lived token, with no static secret in the path." src="assets/banner-light.svg" width="100%">
</picture>

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/aslancarlos)
[![Email](https://img.shields.io/badge/Email-asramos%40paloaltonetworks.com-FA582D?style=flat-square&logo=maildotru&logoColor=white)](mailto:asramos@paloaltonetworks.com)
[![News](https://img.shields.io/badge/News-machineidentitysecurity.com-2D2D2D?style=flat-square&logo=rss&logoColor=white)](https://www.machineidentitysecurity.com/?lang=en)
[![X](https://img.shields.io/badge/X-@aslancarlos-000000?style=flat-square&logo=x&logoColor=white)](https://twitter.com/aslancarlos)
[![GitHub followers](https://img.shields.io/github/followers/aslancarlos?style=flat-square&label=Follow&color=181717&logo=github)](https://github.com/aslancarlos)

</div>

### Hi, I'm Aslan

I work at Palo Alto Networks as the Machine Identity Security SME for Latin America. Most of my week goes to platform, DevOps and security teams working on one question: how should a CI pipeline, a Kubernetes pod, a Lambda function or an AI agent get a credential, and how do we keep that credential short-lived, scoped, attested and auditable?

<sub>Falo português · Hablo español · Most repos have PT and ES docs.</sub>

```yaml
role:        Machine Identity Security SME, LatAm @ Palo Alto Networks
focus:       Non-Human Identity (NHI) · AI agent identity · Secrets Management · Certificates
domains:     Kubernetes · CI/CD · SPIFFE/SPIRE · Workload identity federation
based_in:    Brazil, serving all of LatAm
currently:   Turning field patterns into open, hands-on demos and learning material
```

### The pattern behind most of my repos

```mermaid
flowchart LR
  subgraph before["Before: shared secret"]
    direction LR
    A1["CI job / pod / agent"] -->|reads| S1[("API key in a variable<br/>valid for months")]
    S1 -->|calls| R1["Database / cloud API"]
  end
  subgraph after["After: federated identity"]
    direction LR
    A2["CI job / pod / agent"] -->|"proves who it is<br/>(OIDC JWT, SPIFFE SVID, cloud IAM)"| I2["Identity provider /<br/>Secrets Manager"]
    I2 -->|"short-lived credential<br/>(minutes)"| A2
    A2 -->|calls| R2["Database / cloud API"]
  end
  before ~~~ after
```

The left side is what I find in most environments. The repos below show how to move to the right side, one platform at a time.

### Start here

**Learn the concepts**

| Project | What you get |
|---|---|
| [**SPIFFEBook**](https://github.com/aslancarlos/SPIFFEBook) | Unofficial pt-BR and Latin American Spanish translation of *Solving the Bottom Turtle*, the reference book on SPIFFE/SPIRE. Read it at [spiffebook.readthedocs.io](https://spiffebook.readthedocs.io/). MkDocs, CC BY 4.0. |
| [**machine-identity-explainer**](https://github.com/aslancarlos/machine-identity-explainer) | SPIFFE/SPIRE, X.509 SVIDs, mTLS and zero-trust workload identity, with clickable diagrams. TypeScript, React. |
| [**Machine Identity Academy**](https://academy.machineidentitysecurity.com) | Learning site in PT, EN and ES about secrets, machine identity and AI agent identity. Sign-in with a corporate e-mail. |

**Secrets in Kubernetes**

| Project | What you get |
|---|---|
| [**conjur-explainer**](https://github.com/aslancarlos/conjur-explainer) | Interactive tour of IDIRA Secrets Manager on Kubernetes: `authn-jwt`, Spring Boot SDK injection, the .NET Secrets Provider sidecar and External Secrets Operator. |
| [**k8s-eso-shop**](https://github.com/aslancarlos/k8s-eso-shop) | Demo e-commerce app wired to External Secrets Operator, with a live dashboard and a small secret-watcher operator. PT/EN/ES. |
| [**csidriver**](https://github.com/aslancarlos/csidriver) | Secrets mounted into a pod volume through the Secrets Store CSI Driver. |

**CI/CD without stored secrets**

| Project | What you get |
|---|---|
| [**workshop-action**](https://github.com/aslancarlos/workshop-action) | Hands-on workshop: GitHub Actions authenticates to IDIRA Secrets Manager SaaS with its OIDC token. |
| [**conjur-action**](https://github.com/aslancarlos/conjur-action) | Reusable GitHub Action that pulls secrets into workflows. |

**Cloud workload federation**

| Project | What you get |
|---|---|
| [**appengine-java-conjur**](https://github.com/aslancarlos/appengine-java-conjur) | Spring Boot on GCP authenticating with `authn-gcp` and a federated JWT. |
| [**authn-gcp-cf**](https://github.com/aslancarlos/authn-gcp-cf) | The same flow from Google Cloud Functions. |

**Certificates and code signing**

| Project | What you get |
|---|---|
| [**codesign-workshop**](https://github.com/aslancarlos/codesign-workshop) | Terminal workshop (PT/ES) on HSM-backed code signing through PKCS#11 against a cloud signing service. |
| [**vcert-examples**](https://github.com/aslancarlos/vcert-examples) | VCert playbooks for certificate issue and renewal, with hooks, cron and systemd. |
| [**ztpki**](https://github.com/aslancarlos/ztpki) | Web tool to search and revoke certificates in Zero Touch PKI, with HAWK signing kept server-side. |

**Working method**

| Project | What you get |
|---|---|
| [**sdd-template**](https://github.com/aslancarlos/sdd-template) | Fork-friendly Spec-Driven Development template: constitution, specs, ADRs and guidance for AI coding agents. |

### Latest NHI and AI security news

Updated every morning from [machineidentitysecurity.com](https://www.machineidentitysecurity.com/?lang=en), a daily feed I curate.

<!-- NEWS:START -->
- `2026-12-11` [NemesIIS attacks now steal ASP.NET machine keys, which stay valid after the patch](https://www.machineidentitysecurity.com/n/39a082dd1c140134cba83060ff5d9742?lang=en)
- `2026-12-11` [Vite dev server flaw joins KEV after attacks that deploy Havoc](https://www.machineidentitysecurity.com/n/05135b739b79bc5b3ed9981e41f596e9?lang=en)
- `2026-12-11` [Vendor credentials let attackers reach data on 11 million Avant customers](https://www.machineidentitysecurity.com/n/498bc7d2f8719eaf9676750b32d80529?lang=en)
- `2026-12-11` [Microsoft patches exploited IIS flaw, urges rotation of ASP.NET machine keys](https://www.machineidentitysecurity.com/n/57685074f62f8ddeed2f89fd85ec9031?lang=en)
- `2026-12-11` [IIS2Bleed probing begins, putting web.config machine keys at risk of leaking](https://www.machineidentitysecurity.com/n/c88ce3ac6b979191e5cf27d05dc751d1?lang=en)
<!-- NEWS:END -->

### What I think about a lot

**Non-human identities outnumber people.** Service accounts, CI runners, microservices and AI agents all need credentials. In most companies those credentials still sit as long-lived values in CI variables and config files.

**Federation removes the secret.** OIDC and JWT flows (`authn-jwt`, `authn-gcp`, `authn-iam`, IRSA, Workload Identity Federation) let a workload prove who it is without a stored password. I help teams adopt them without rewriting their applications.

**AI agents need their own identity.** An agent that acts on behalf of a user should carry an identity of its own, scoped and short-lived, so you can tell what the agent did from what the user did. SPIFFE gives a good base for that.

**Developer experience is a security control.** If the SDK is awkward, the sidecar breaks or the operator needs ten YAML files, developers will route around it. My demos try to show what the easy path looks like.

<details>
<summary><b>Tech I reach for</b></summary>
<br>

**Languages** &nbsp; ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white) ![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![C#](https://img.shields.io/badge/C%23-512BD4?style=flat-square&logo=dotnet&logoColor=white) ![Shell](https://img.shields.io/badge/Shell-121011?style=flat-square&logo=gnu-bash&logoColor=white)

**Identity & Secrets** &nbsp; ![IDIRA Secrets Manager](https://img.shields.io/badge/IDIRA_Secrets_Manager-FA582D?style=flat-square) ![SPIFFE/SPIRE](https://img.shields.io/badge/SPIFFE%2FSPIRE-2D2D2D?style=flat-square) ![Vault](https://img.shields.io/badge/HashiCorp_Vault-000?style=flat-square&logo=vault&logoColor=white) ![OIDC/JWT](https://img.shields.io/badge/OIDC%20%2F%20JWT-000?style=flat-square&logo=jsonwebtokens&logoColor=white) ![Entra ID](https://img.shields.io/badge/Microsoft_Entra_ID-0078D4?style=flat-square&logo=microsoft&logoColor=white) ![PKI](https://img.shields.io/badge/PKI_%2F_X.509-2D2D2D?style=flat-square&logo=letsencrypt&logoColor=white)

**Cloud & Platform** &nbsp; ![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazon-aws&logoColor=white) ![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square&logo=microsoft-azure&logoColor=white) ![GCP](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white)

**DevSecOps** &nbsp; ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white) ![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=flat-square&logo=jenkins&logoColor=white) ![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=flat-square&logo=ansible&logoColor=white) ![SonarQube](https://img.shields.io/badge/SonarQube-4E9BCD?style=flat-square&logo=sonarqube&logoColor=white) ![External Secrets](https://img.shields.io/badge/External_Secrets_Operator-326CE5?style=flat-square&logo=kubernetes&logoColor=white)

</details>

### A bit about me

I live in Brazil and work across LatAm. Outside work I build home-lab automation and side projects, read a lot and drink long espressos. I'm always up for an architecture conversation.

### Let's talk

If your team is planning how workloads should authenticate, how to retire long-lived secrets from CI/CD, or how to govern non-human and AI agent identities in one place, write to **[asramos@paloaltonetworks.com](mailto:asramos@paloaltonetworks.com)** or reach out on **[LinkedIn](https://linkedin.com/in/aslancarlos)**.
