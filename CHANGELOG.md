# Changelog

All notable changes to this project are documented here. This file is maintained
automatically by [semantic-release](https://github.com/semantic-release/semantic-release)
on every release to `main`.

## [1.0.4](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v1.0.3...v1.0.4) (2026-12-22)

### 🐛 Bug Fixes

* **backends:** fixed new-only alert filter comparing the wrong argument ([8ca1ef1](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/8ca1ef1b3ad2a7a40bcc724a19226e69ff56ffd6))
* **backends:** stopped passing backend secrets as task arguments ([60b5afb](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/60b5afbd2a895a16f61d272bb7e2a75b3ba979ae)), closes [#609](https://github.com/bauer-group/CS-ApplicationErrorObservability/issues/609)

## [1.0.3](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v1.0.2...v1.0.3) (2026-12-15)

### 🐛 Bug Fixes

* **backends:** made drop-down settings compatible with Bugsink 2.7 ([e2fde44](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/e2fde4485266eabdd9ee060afc24614c078938f4))

## [1.0.2](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v1.0.1...v1.0.2) (2026-11-05)

### 🐛 Bug Fixes

* **backends:** pinned Webhook and Jira requests to validated IP ([3f9d698](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/3f9d698dd52eab14b9e7a6678810ec78acb4a2fc))
* **ci:** granted scopes the called modules need ([b180333](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/b180333f6c8e0646bd016ea73755e4d5be832eef))
* **patches:** labeled our Teams backend as Enhanced ([1868c69](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/1868c6970bd537235be29b031624a0a1b11450f5))

### 🔧 Maintenance

* **ci:** removed issue AI summary workflow ([33093fd](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/33093fd080db8a218ed9f6d597162a8f4f81768c)), references [bauer-group/automation-templates#105](https://github.com/bauer-group/automation-templates/issues/105)
* **ci:** removed redundant teams notification ([f41987b](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/f41987ba5cad586ddf5b68a13c41b70c484ffe1a))
* **codeowners:** reassigned ownership to core team [skip ci] ([2338057](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/23380571ed5ec4b2ba6e8f8eecc1c1c3592e643b))

## [1.0.1](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v1.0.0...v1.0.1) (2026-05-04)

### 🐛 Bug Fixes

* **env:** aligned PROXY_NETWORK default with EDGEPROXY ([a32071c](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/a32071c5f0ac3f3a2165e1bd8f471325876fa758))

## [1.0.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.11.2...v1.0.0) (2026-04-13)

### ⚠ BREAKING CHANGES

* Requires Bugsink 2.1.0+ base image (BaseWebhookBackend
and webhook_security module). Not compatible with Bugsink 2.0.x.

* feat!(backends): added SSRF protection and Bugsink 2.1.x compatibility ([5fad079](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/5fad0795def060e95b592e4b72411f506ab57ca2))

## [0.11.2](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.11.1...v0.11.2) (2026-02-04)

### 🐛 Bug Fixes

* Add comments to clarify handling of deleted configurations in failure and success info storage ([96996aa](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/96996aa25b5218bce278bce8e1034b76c1451735))

### ♻️ Refactoring

* Update alert filter handling and timeout settings across notification backends ([2c1b485](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/2c1b485ecd5141bb909e41413f4ad9a7a615b083))

## [0.11.1](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.11.0...v0.11.1) (2026-02-04)

### 🐛 Bug Fixes

* Update Bugsink patches for v2.0.12+ compatibility ([9d4452b](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/9d4452b99a919caf5727f46e7f135ba2b2dc238e))

# [0.11.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.10.1...v0.11.0) (2026-01-07)


### Features

* Add Dependabot configuration for Docker and GitHub Actions updates ([60b2910](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/60b2910bee15ba845e8570997acd9d26130ab77b))

## [0.10.1](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.10.0...v0.10.1) (2026-01-03)


### Bug Fixes

* Update issue URL format in multiple backends to match Slack backend structure ([22a4634](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/22a4634867ab93b13a5f214c5c4ff7279ad73fe4))

# [0.10.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.9.1...v0.10.0) (2026-01-03)


### Features

* Add Bugsink issue URL to alerts in various backends ([b21d207](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/b21d207c438b8264850b383791cf3b3382e3931c))

## [0.9.1](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.9.0...v0.9.1) (2026-01-03)


### Bug Fixes

* Prevent changing backend type for existing messaging services ([fccec0b](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/fccec0be1fba1922c3a2f96e8280773e2e1f6fef))

# [0.9.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.8.3...v0.9.0) (2026-01-03)


### Features

* Add 'Only New Issues' option to GitHub and Jira backends to prevent duplicates ([74acacc](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/74acacc11926c917605d227d61a019080c19e499))

## [0.8.3](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.8.2...v0.8.3) (2026-01-03)


### Bug Fixes

* Improve JavaScript injection logic to replace only the last endblock in template ([9628b56](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/9628b56c496779d4c2bf31a087f5fea66b9f642b))

## [0.8.2](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.8.1...v0.8.2) (2026-01-03)


### Bug Fixes

* Dynamically set initial kind for MessagingServiceConfigForm in project messaging service ([4130a2a](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/4130a2af1ce9d4bea79b81ad5cffa6d16873a075))

## [0.8.1](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.8.0...v0.8.1) (2026-01-03)


### Bug Fixes

* Update Microsoft Teams integration documentation for webhook configuration ([55a3658](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/55a3658650fb3beccfd26bce063fb0d40c97b679))

# [0.8.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.7.1...v0.8.0) (2026-01-03)


### Features

* Implement dynamic backend configuration and patching for Bugsink ([9a172c5](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/9a172c5261b159c97f7b57075028ddd64531dfe9))

## [0.7.1](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.7.0...v0.7.1) (2026-01-03)


### Bug Fixes

* Simplify backend file copying in Dockerfile ([e40b471](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/e40b4715998c099c976dea052463946806e1f28c))

# [0.7.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.6.0...v0.7.0) (2026-01-03)


### Features

* Add support for new messaging backends: Microsoft Teams, PagerDuty, and Generic Webhook ([587db4e](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/587db4ef5708d1fa0b33b3a09d30fb4cc3018572))

# [0.6.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.5.0...v0.6.0) (2026-01-03)


### Bug Fixes

* Add debug output for backend registration process in Dockerfile and register_backends.py ([d776f8a](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/d776f8a92177ced2ac356b1cff28e3f89e4b2dea))
* Remove debug output from Dockerfile for cleaner build process ([27bc782](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/27bc7828c5c77b176221f1b250fe1a1e65f691b3))
* Switch to root user for modifying site-packages in Dockerfile ([00d26f2](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/00d26f2ec6d8edd105d2d5e822ed104b54652ecb))


### Features

* Update backend registration and configuration for Jira Cloud and GitHub Issues ([e073a55](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/e073a55931ffcac198ed92105aaad5ab599558bf))

# [0.5.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.4.0...v0.5.0) (2026-01-03)


### Features

* Implement custom messaging backends for Jira Cloud and GitHub Issues ([0483dfb](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/0483dfbf650784201b7e6c0a2e74def6be9c838d))
* Set default initial values for repository and labels in GitHub Issues configuration form ([1f1ce9c](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/1f1ce9ccf15a5e2b9d26a52ce6a3dfd0ac93b786))

# [0.4.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.3.0...v0.4.0) (2026-01-03)


### Features

* Add remote installer scripts for Client-Kit in PowerShell and Bash ([3ea2b51](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/3ea2b51d423392a934196949c8caf982601bc104))
* Implement API mode for automatic project and team creation in Client-Kit ([80716a1](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/80716a120b9767a2fe881356152703ceac06de38))

# [0.3.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.2.0...v0.3.0) (2026-01-03)


### Features

* Add cross-platform installer for Sentry SDK integration ([46d01de](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/46d01dea76689b596f6b57fd293b816d3787946e))

# [0.2.0](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.1.2...v0.2.0) (2026-01-03)


### Features

* Add comprehensive Bugsink/Sentry SDK integration examples for Rust and TypeScript ([c1211fa](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/c1211fa3735e01ca2769217e3d7acceb25d17ffb))

## [0.1.2](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.1.1...v0.1.2) (2026-01-03)


### Bug Fixes

* Update ALLOWED_HOSTS to include IPv6 localhost address ([f514c72](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/f514c72d5e176d74f5e92fc24863e99611941222))

## [0.1.1](https://github.com/bauer-group/CS-ApplicationErrorObservability/compare/v0.1.0...v0.1.1) (2026-01-03)


### Bug Fixes

* Add ALLOWED_HOSTS environment variable for improved host configuration ([5797a48](https://github.com/bauer-group/CS-ApplicationErrorObservability/commit/5797a488f14fda265d34b1cc4f1353ce77877f95))

# [0.1.0](https://github.com/bauer-group/CS-ErrorObservability/compare/v0.0.0...v0.1.0) (2026-01-03)


### Bug Fixes

* Correct port configuration placement in docker-compose for server exposure ([6c995d8](https://github.com/bauer-group/CS-ErrorObservability/commit/6c995d8bf8c3c1800717ed99eebdad7965b83704))
* Inital Release Flow ([5dc35da](https://github.com/bauer-group/CS-ErrorObservability/commit/5dc35da903093ed5a3dfa9e6d20f823d97160a82))
* Refactor code structure for improved readability and maintainability ([a08529d](https://github.com/bauer-group/CS-ErrorObservability/commit/a08529de92f169e7757fb273519f94f9d720c6dc))
* Update configuration and improve Docker scripts for Error Observability tools ([6906f82](https://github.com/bauer-group/CS-ErrorObservability/commit/6906f8244b2ad9fb6a31a457512667e5a49d2d12))


### Features

* Add development settings for local server port in .env.example ([0297342](https://github.com/bauer-group/CS-ErrorObservability/commit/0297342eb9b3c1bf09e30115507378e5ee261b93))
* Implement scripts for generating secrets and managing Docker container for Error Observability setup ([a41c451](https://github.com/bauer-group/CS-ErrorObservability/commit/a41c451e5df317c51b1464c0ae098d7be3596e2f))
* Pre Release Implementation ([0465cdc](https://github.com/bauer-group/CS-ErrorObservability/commit/0465cdc7286e9ae10a0666974f619d6726eca154))
* Update Docker configurations and add comprehensive README for Error Observability setup ([a36cfff](https://github.com/bauer-group/CS-ErrorObservability/commit/a36cfff0b6b7324b10479102c8cdc252ffa46879))
