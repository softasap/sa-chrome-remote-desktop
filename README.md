sa-chrome-remote-desktop
========================

[![Build Status](https://github.com/softasap/sa-chrome-remote-desktop/actions/workflows/ci.yml/badge.svg)](https://github.com/softasap/sa-chrome-remote-desktop/actions/workflows/ci.yml)

Installs [Google Chrome Remote Desktop](https://chrome.google.com/remotedesktop) host
on Debian/Ubuntu based boxes. The host package is pulled from Google's official
`_current` rolling deb (`dl.google.com/linux/direct/chrome-remote-desktop_current_amd64.deb`)
and installed with its full X/display dependency set (`xvfb`, `xserver-xorg-video-dummy`,
X11/GLib/GTK/NSS libraries) resolved by apt. The shipped `chrome-remote-desktop`
systemd host daemon is enabled and started, and is restarted automatically whenever
a newer rolling build gets picked up.

Example of usage:

Simple

```YAML

     - {
         role: "sa-chrome-remote-desktop"
       }


```

Advanced

```YAML

     - {
         role: "sa-chrome-remote-desktop"
       }


```



Role variables
--------------

| Variable | Default | Description |
|----------|---------|-------------|
| `crd_deb_url` | `https://dl.google.com/linux/direct/chrome-remote-desktop_current_amd64.deb` | Rolling `_current` host deb. Google publishes no version-pinned URLs, so the role tracks the latest build by design. |
| `crd_deb_cache_dir` | `/var/cache/chrome-remote-desktop` | Where the fetched deb is cached before install. |
| `crd_deb_cache_path` | `{{ crd_deb_cache_dir }}/chrome-remote-desktop_current_amd64.deb` | Full path of the cached deb (re-downloaded via conditional GET only when Google ships a new build). |
| `crd_service_name` | `chrome-remote-desktop` | Systemd unit shipped by the deb and driven by the role. |


Remote desktop activation (Google OAuth - manual step)
------------------------------------------------------

This role installs the host package and enables the shipped `chrome-remote-desktop`
systemd service, but it deliberately does not force-start it: the host daemon
refuses to run until the machine is registered (it exits with
"Failed to open the config file" until `/etc/chrome-remote-desktop/host#<hash>.json`
exists). Registering the host requires authorizing it against your Google account
through the [Chrome Remote Desktop Web Store app](https://chrome.google.com/remotedesktop)
(interactive OAuth — one-time code handoff). This step is intentionally NOT
automated by the role and cannot be exercised in CI; after registration the daemon
starts and stays active. See `--help` output of
`/opt/google/chrome-remote-desktop/chrome-remote-desktop` for available commands.


Supported platforms
-------------------

* Ubuntu resolute (26.04 LTS)
* Debian trixie (13)

Google ships the Linux Chrome Remote Desktop host only as an `amd64` deb, and
the current build depends on `libxtst6 (>= 2:1.2.5)`, which older LTS repos do
not carry — so older releases are dropped with evidence (checked 2026-12-30):

* Ubuntu noble (24.04): libxtst6 candidate `2:1.2.3-1.1ubuntu0.1`
  (noble-updates) — live-verified on a freshly updated VM: the deb fails with
  "Dependency is not satisfiable: libxtst6 (>= 2:1.2.5)". jammy (22.04)
  carries the same pre-1.2.5 X stack.
* Debian bookworm (12): libxtst6 `2:1.2.3-1.1` — same gap.
* RPM/EL builds: none — probe of
  `https://dl.google.com/linux/direct/chrome-remote-desktop_current_x86_64.rpm`
  returns HTTP 404, so EL (rocky9) support is dropped.
* Alpine/musl builds: none — the package requires dpkg and a glibc X stack,
  so alpine319 support is dropped.

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-chrome-remote-desktop` role using the command


`
   ansible-galaxy install softasap.sa-chrome-remote-desktop
`

the role will be available in the folder `library/softasap.sa-chrome-remote-desktop`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-chrome-remote-desktop"
       }

```


Development / testing
---------------------

Local libvirt (KVM) run over the ubuntu2604 + debian13 matrix:

```
make molecule-libvirt
```

Docker-only run (Ubuntu 24.04 / 26.04 containers, CI suite):

```
make molecule-docker
```

Both go through the repo's Poetry environment (`poetry run molecule ...`).
What the molecule suite proves: package installed with version report,
installed version equals the fetched `_current` artifact, X/display
prerequisites in place, host daemon enabled (libvirt scenario), the daemon's
deterministic unconfigured behavior across a service restart (it refuses to
run until the Google OAuth registration described above), and a functional
`--get-status` CLI probe. A real remote-desktop session needs that Google
OAuth registration and is out of CI scope.


Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
