# Security

Report a vulnerability through [private reporting on GitHub](https://github.com/Mampiz/idp-backstage/security/advisories/new), not in a public issue.

## What this repository handles

- **A GitHub token that can create repositories.** The scaffolder reads it from a Kubernetes secret, or from the environment on a laptop. It is never written to disk by the tooling here.
- **Write access to the cluster**, limited to what the scaffolder needs to apply a `WebApp`. The status service only reads.

## Known limits

- **The two Go services do not authenticate their callers.** Whoever reaches the scaffolder can create repositories with its token. The manifests expose both on a node port, for a local cluster. Anywhere else, put them behind something that authenticates, or keep them inside the cluster.
- **Backstage signs everyone in as a guest.** There are no users and no permissions.
- **It runs on a laptop, on kind.** It has not been hardened for a shared environment.
