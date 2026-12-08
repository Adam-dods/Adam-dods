<img src="./assets/studio.svg" alt="OXIDUS Pixel Studio — animated commits and four programming language books" width="100%" />

The monitor scrolls my latest commits; the shelf holds a book for each language I write.

[GitHub](https://github.com/Adam-dods)

![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)

<img src="./assets/about.svg" alt="About oxidus_dods — Cybersecurity Researcher, Vulnerability Research and Threat Intelligence" width="100%" />

<img src="./assets/stats.svg" alt="GitHub commits, pull requests, stars and best streak" width="100%" />

[<img src="./assets/project.svg" alt="AXIOS Windows Investigation project" width="100%" />](https://github.com/Adam-dods/axios-windows-investigation)

<img src="./assets/activity.svg" alt="GitHub activity during the last 26 weeks" width="100%" />

<sub>OXIDUS Pixel Studio · Original graphics</sub>

---

<div align="center">

# Adam

**Independent cybersecurity researcher and security tool builder, based in Morocco.**

I read source code, test behavior in controlled environments, and report what the evidence supports.

[AXIOS](#featured-project-axios) · [Try it](#try-it) · [Validation](#what-has-been-validated) · [How I work](#how-i-work)

</div>

---

## Featured project: AXIOS

A source-available, **read-only** Windows investigation tool. It collects security evidence across many layers of the OS, correlates related observations, and reports each finding with its sources and its visibility limits.

> *A missing signal is not a clean system. An unusual observation is not a confirmed threat.*

| Property | Details |
|---|---|
| **Platform** | Windows |
| **Built with** | Rust and PowerShell |
| **License** | Apache 2.0 with Commons Clause v1.0 (no resale) for v2026.12.04; earlier releases retain Apache 2.0 |
| **Behavior** | Investigates and reports. It never kills processes, deletes files, or changes settings. |
| **Latest release** | [v2026.12.04](https://github.com/Adam-dods/axios-windows-investigation/releases/latest) |

[Source](https://github.com/Adam-dods/axios-windows-investigation) · [Architecture](https://github.com/Adam-dods/axios-windows-investigation/blob/main/Architecture.md) · [Release notes](https://github.com/Adam-dods/axios-windows-investigation/releases/tag/v2026.12.04)

### Try it

1. Download `axios-windows-investigation.cmd` from the [latest release](https://github.com/Adam-dods/axios-windows-investigation/releases/latest).
2. Compare its SHA-256 with the digest on that page.
3. In Windows PowerShell:

   ```powershell
   cd ~/Downloads
   .\axios-windows-investigation.cmd          # extracts only, starts no scan
   cd .\AXIOS\axios-windows-investigation
   .\axios.cmd -Mode User
   ```

For a full investigation, open PowerShell as Administrator in the extracted folder and run `.\axios.cmd -Mode Administrator`. Use `.\axios.cmd -Mode Network` for network evidence or `.\axios.cmd -Mode Results` to reopen the latest assessment.

> [!IMPORTANT]
> A matching checksum confirms the download matches the published digest. It does not prove the software is safe. Review the source or test in a VM first.

### What has been validated

From the [v2026.12.04 release record](https://github.com/Adam-dods/axios-windows-investigation/releases/tag/v2026.12.04):

| Check | Result |
|---|---|
| Administrator run on one Windows 11 PC | 42/42 stages; 11 important findings, 10 context observations, 2 collection gaps |

> [!NOTE]
> The universal file audit was partial at its candidate cap. These results describe one Windows 11 environment, not detection accuracy on every PC.

---

## How I work

| Principle | Practice |
|---|---|
| **Evidence first** | I separate observed behavior from conclusions and state what remains unknown. |
| **Authorized testing** | I test only where permitted. |
| **Private disclosure** | I report security issues privately. |

<div align="center">

For security issues in my projects, follow each repository's `SECURITY.md`.

</div>
