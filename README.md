# Adam

**Independent cybersecurity researcher and tool builder, based in Morocco.**

I research vulnerabilities, collect threat intelligence, and build practical security tooling. My method is simple: read the source, test the behavior in a controlled environment, and write down only what the evidence supports.

![Rust](https://img.shields.io/badge/Rust-000000?style=flat&logo=rust&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat&logo=go&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=flat&logo=powershell&logoColor=white)

---

## What I do

| Area | In practice |
|---|---|
| **Vulnerability research** | Reviewing source code, APIs, and infrastructure, and confirming issues in controlled environments before reporting them |
| **Threat intelligence** | Turning scattered observations into sourced, verifiable findings |
| **Security tooling** | Building tools in Rust, Go, Python, and PowerShell. Some are public, others are in development |
| **Technical reporting** | Clear write-ups: what was tested, what was observed, what the impact is, and what is still unknown |

## Featured project

### [AXIOS: Windows Investigation Platform](https://github.com/Adam-dods/axios-windows-investigation)

An open-source Windows investigation tool built mainly with **Rust** and **PowerShell**. It collects security evidence across many layers of the operating system, correlates related observations, and reports each finding together with its sources and its visibility limits.

> A missing signal is not a clean system. An unusual observation is not a confirmed threat.

It is read-only by design: it investigates and reports, and never kills processes, deletes files, or changes settings.

[Source](https://github.com/Adam-dods/axios-windows-investigation) · [Latest release](https://github.com/Adam-dods/axios-windows-investigation/releases/tag/v2026.11.23) · [Architecture](https://github.com/Adam-dods/axios-windows-investigation/blob/main/Architecture.md)

## How I work

- **Evidence first.** A claim needs a source. If I couldn't verify something, I say so.
- **Controlled testing.** I validate behavior on systems and targets I own or am authorized to test.
- **Responsible disclosure.** Security issues go to the owner privately before anything is published.
- **Documented limits.** Every tool and report states what it did *not* cover.

## Now

- Researching and validating security issues
- Building new security and investigation tools
- Improving test coverage and documentation for public projects
- Publishing more of my work as each project is ready

## Get in touch

For security reports on my projects, follow the private process in each repository's `SECURITY.md`. For collaboration or research inquiries, email [adamouttassi3@gmail.com](mailto:adamouttassi3@gmail.com).
