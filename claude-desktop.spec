%global claude_version 20.10192.1
%global deb_sha256     0c9cffaaa1a3d0f8e52b950351eeb9338f110a67ebf2a2dfedb017aed05a2b61

# Prebuilt binaries: no debuginfo, no stripping, no other post-processing.
%global debug_package %{nil}
%global __os_install_post %{nil}

Name:           claude-desktop
Version:        %{claude_version}
Release:        1%{?dist}
Summary:        Claude Desktop for Linux
License:        Proprietary
URL:            https://claude.com/download/

# Anthropic's official Linux build. The current version and its SHA256 are listed in
# https://downloads.claude.ai/claude-desktop/apt/stable/dists/stable/main/binary-amd64/Packages
Source0:        https://downloads.claude.ai/claude-desktop/apt/stable/pool/main/c/claude-desktop/claude-desktop_%{claude_version}_amd64.deb

ExclusiveArch:  x86_64
AutoReqProv:    no

BuildRequires:  binutils
BuildRequires:  xz

# Fedora names for the .deb's Depends
Requires:       gtk3
Requires:       libnotify
Requires:       nss
Requires:       alsa-lib
Requires:       at-spi2-core
Requires:       libdrm
Requires:       mesa-libgbm
Requires:       libxcb
Requires:       libsecret
Requires:       libXtst
Requires:       libuuid
Requires:       pipewire-libs
Requires:       xdg-utils
Requires:       xdg-desktop-portal
Requires:       shared-mime-info
Recommends:     libayatana-appindicator-gtk3
Recommends:     bubblewrap
Recommends:     socat
# Only Cowork needs these
Suggests:       qemu-system-x86-core
Suggests:       edk2-ovmf
Suggests:       virtiofsd

%description
Claude Desktop for Linux, repackaged from Anthropic's official .deb.

# The .deb's maintainer scripts are left out on purpose. They set up AppArmor and the
# apt repository, which Fedora does not use, and the GNOME search provider.

%prep
echo "%{deb_sha256}  %{SOURCE0}" | sha256sum -c -
%setup -q -c -T
ar x %{SOURCE0}

%build

%install
mkdir -p %{buildroot}
tar -xf data.tar.* -C %{buildroot} --no-same-owner
rm -rf %{buildroot}%{_datadir}/lintian
install -Dm644 %{buildroot}/usr/lib/claude-desktop/resources/linux-mime/com.anthropic.Claude.xml \
    %{buildroot}%{_datadir}/mime/packages/com.anthropic.Claude.xml

%files
%{_bindir}/claude-desktop
/usr/lib/claude-desktop
%{_datadir}/applications/com.anthropic.Claude.desktop
%{_datadir}/doc/claude-desktop
%{_datadir}/icons/hicolor/*/apps/claude-desktop.png
%{_datadir}/mime/packages/com.anthropic.Claude.xml
%{_datadir}/pixmaps/claude-desktop.png

%changelog
* Thu Dec 31 2026 Claude Desktop Linux Maintainers - 20.10192.1-1
- update to Claude Desktop 20.10192.1
- repackage Anthropic's official Linux .deb instead of patching the Windows build;
  Electron, node-pty and the native module now come from that package
- x86_64 only
