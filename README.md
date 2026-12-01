# Adam

Independent cybersecurity researcher and security tool builder, based in Morocco.

I read source code, test behavior in controlled environments, and report what the evidence supports. I build with Rust, Go, Python, and PowerShell.

![Rust](https://img.shields.io/badge/Rust-000000?style=flat&logo=rust&logoColor=white) ![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=flat&logo=powershell&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Go](https://img.shields.io/badge/Go-00ADD8?style=flat&logo=go&logoColor=white)

## Featured project: AXIOS

[**AXIOS**](https://github.com/Adam-dods/axios-windows-investigation) is an open-source, read-only Windows investigation tool. It collects security evidence across many layers of the OS, correlates related observations, and reports each finding with its sources and its visibility limits.

> A missing signal is not a clean system. An unusual observation is not a confirmed threat.

### Try it

Download `axios-windows-investigation.cmd` from the [latest release](https://github.com/Adam-dods/axios-windows-investigation/releases/latest), compare its SHA-256 with the one on that page, then in Windows PowerShell:

```powershell
cd ~/Downloads
.\axios-windows-investigation.cmd          # extracts only, starts no scan
cd .\AXIOS\axios-windows-investigation
.\axios.cmd -Mode User
```

A matching checksum confirms that the download matches the published digest; it does not prove the software is safe. Review the source or test in a VM first.

### What has been validated

From the [v2026.11.28 release record](https://github.com/Adam-dods/axios-windows-investigation/releases/tag/v2026.11.28):

| Check | Result |
|---|---|
| Administrator run on one Windows 11 PC | 42/42 stages; 11 important findings, 10 context observations, 2 collection gaps |
| Packaged CMD run on Windows Server 2022 | 59 reports, 6 partial, 0 failed |

Partial results are reported as partial, not hidden. These are results from specific environments, not a guarantee for every PC.

## How I work

- **Evidence first:** I separate observed behavior from conclusions and state what remains unknown.
- **Authorized testing, private disclosure:** I test only where permitted and report security issues privately.

For security issues in my projects, follow each repository's `SECURITY.md`.
