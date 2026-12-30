<h1 align="center">idp-backstage</h1>

<p align="center">
  An internal developer platform. Fill in one form and, before you finish reading<br>
  the confirmation page, you have a repository with CI and a service running on Kubernetes.
</p>

<p align="center">
  <a href="https://github.com/Mampiz/idp-backstage/actions/workflows/go.yml"><img alt="go" src="https://github.com/Mampiz/idp-backstage/actions/workflows/go.yml/badge.svg"></a>
  <a href="https://github.com/Mampiz/idp-backstage/actions/workflows/backstage.yml"><img alt="backstage" src="https://github.com/Mampiz/idp-backstage/actions/workflows/backstage.yml/badge.svg"></a>
  <a href="https://github.com/Mampiz/idp-backstage/actions/workflows/e2e.yml"><img alt="e2e" src="https://github.com/Mampiz/idp-backstage/actions/workflows/e2e.yml/badge.svg"></a>
  <a href="https://github.com/Mampiz/idp-backstage/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/Mampiz/idp-backstage"></a>
  <a href="LICENSE"><img alt="License: Apache 2.0" src="https://img.shields.io/badge/license-Apache%202.0-blue"></a>
</p>

<p align="center">
  <img src="docs/assets/demo.gif" width="820" alt="Eight steps: pick a template, fill in the form, get a repository and a running service, and see its page follow the cluster">
</p>

Nothing in it is staged. The repository is created and the pods start. At the end the number of replicas changes from a terminal, and the page shows two of four ready. The recording is cut and paused so that it can be read.

## What one form gives you

| | |
|---|---|
| **A repository** | A Go service with health checks and metrics, a distroless container build, a GitHub Actions workflow that publishes the image, and its own documentation |
| **A running service** | One `WebApp` resource that [webapp-operator](https://github.com/Mampiz/webapp-operator) turns into a Deployment, a Service and, if you ask, an autoscaler |
| **A page in the catalog** | With a tab that shows what the cluster is running now, not what Git says |

<p align="center">
  <img src="docs/assets/webapp-tab.png" width="820" alt="The WebApp tab: availability, ready and desired replicas, and the image that is running">
</p>

This one was taken in the middle of scaling to three replicas: two are ready, so the page says that it is not available yet.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-dark.svg">
    <img src="docs/assets/architecture-light.svg" width="100%" alt="Backstage calls the scaffolder, which creates a repository on GitHub and then a WebApp on the cluster. The operator makes it a running service, and status-api reports its state back to Backstage">
  </picture>
</p>

- **The logic is in Go, where it can be tested.** Backstage is TypeScript and that cannot be avoided, so its part is a client of two Go services. In the path that creates a service, it is about seventy lines.
- **When it half-fails, it deletes nothing.** If the repository exists and the cluster refuses the resource, undoing it would mean deleting a repository that may not be ours. It is labelled `idp-provisioning-incomplete`, the answer names the step that failed, and sending the same form again finishes the job.
- **The price of that** is that an abandoned attempt leaves a repository behind. [Design decisions](docs/decisions.md) has this one and the others that were not obvious.

## Try it

It needs Docker, `kind`, Go, Node and a GitHub account. The `workflow` permission is required because the new repositories contain a workflow:

```bash
unset GITHUB_TOKEN
gh auth refresh -h github.com -s workflow
export GITHUB_TOKEN=$(gh auth token)   # never written to disk

cp .env.example .env
make bootstrap    # kind cluster, cert-manager and webapp-operator, about 75 seconds
make verify-f0    # prove that much works
make dev          # Postgres, both Go services, Backstage
```

Backstage opens on <http://localhost:3000>. [Getting started](docs/getting-started.md) has every step, and `make help` lists the rest.

## Use the services without Backstage

Each release publishes the two Go services as images for amd64 and arm64, with manifests for a cluster that already has webapp-operator:

```bash
kubectl apply -f https://github.com/Mampiz/idp-backstage/releases/download/v0.1.1/status-api.yaml
kubectl apply -f https://github.com/Mampiz/idp-backstage/releases/download/v0.1.1/scaffolder.yaml
```

The scaffolder reads a GitHub token from the `scaffolder-github` secret (`make scaffolder-secret`) and creates repositories under the `GITHUB_OWNER` of its manifest. [platform-infra](https://github.com/Mampiz/platform-infra) deploys both this way.

## Documentation

| | |
|---|---|
| [Getting started](docs/getting-started.md) | Run the whole platform on a laptop |
| [Creating a service](docs/creating-a-service.md) | The form, the repository, and how to change what runs |
| [Architecture](docs/architecture.md) | The components, and why each one exists |
| [Design decisions](docs/decisions.md) | The choices that were not obvious |
| [Troubleshooting](docs/troubleshooting.md) | The failures you will actually hit |
| [Build log](docs/build-log.md) | How it was built, with the dead ends |
| [Contributing](CONTRIBUTING.md) | Layout, tests, CI |

The portal serves these same pages.

## License

[Apache 2.0](LICENSE)
