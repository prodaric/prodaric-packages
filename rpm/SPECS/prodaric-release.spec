Name:           prodaric-release
Version:        45
Release:        18
Summary:        Identidad de Prodaric OS Workstation
License:        MIT
URL:            https://github.com/prodaric/ProdaricOS
Vendor:         Coderic Corporation
BuildArch:      noarch
Source0:        os-release

# El netinst F45 trae common 45-13; el host/updates ya van en 45-14.
Provides:       fedora-release-identity = %{version}-13
Provides:       fedora-release-identity = %{version}-14
Provides:       fedora-release-identity = %{version}-%{release}
Provides:       fedora-release-identity-workstation = %{version}-13
Provides:       fedora-release-identity-workstation = %{version}-14
Provides:       fedora-release-identity-workstation = %{version}-%{release}
Obsoletes:      fedora-release-identity-workstation < 46
Conflicts:      fedora-release-identity-workstation

%description
Identidad de Prodaric OS Workstation (Vendor: Coderic Corporation).
Distribución basada en Fedora, diseñada para empresas. Vida en
Coderic Business.

%prep
cp -a %{SOURCE0} .

%install
install -D -m 0644 os-release %{buildroot}/usr/lib/os-release

%files
/usr/lib/os-release

%changelog
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-18
- NAME/PRETTY_NAME Prodaric OS; Vendor Coderic Corporation
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-17
- ID y DEFAULT_HOSTNAME pasan a prodaric (namespace de la casa)
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-16
- Provides de identidad para 45-13/45-14 (compose con netinst/anaconda)

* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-15
- Alineado con prodaric-repos 45-15 (repo en GitHub Pages)

* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-14
- Hello World Workstation; Provides alineado con Fedora 45-14
