# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.1] - 2026-12-30

### Changed
- webapp-operator v1.0.0 -> v1.1.5.

### Removed
- The supplemental `events` ClusterRole, now part of the operator.

### Security
- Go 1.26.12 and `golang.org/x/net` v0.64.0 in both services, to pick up CVE
  fixes, including CVE-2026-97044 (denial of service).

## [0.1.0] - 2026-12-07

First release.

### Added
- A local platform on kind with cert-manager and webapp-operator.
- Backstage on Postgres, with the operator in the catalog.
- A Go scaffolder that creates the GitHub repository, applies the `WebApp`
  resource and registers discovery for personal accounts.
- A software template that calls the scaffolder.
- A Go status API reading `WebApp` resources with client-go.
- A `WebApp` tab in the catalog showing the live state of the cluster.
- Documentation, a recorded demo and the Apache-2.0 license.
- Multi-arch images for the scaffolder and the status API, with manifests
  attached to the release.

### Fixed
- The CI generated for new services uses a lowercase image name.

### Security
- `golang.org/x/net` 0.60.0 in both Go services.

[0.1.1]: https://github.com/Mampiz/idp-backstage/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Mampiz/idp-backstage/releases/tag/v0.1.0
