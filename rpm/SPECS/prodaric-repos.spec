Name:           prodaric-repos
Version:        45
Release:        18
Summary:        Repositorios de Prodaric OS
License:        MIT
URL:            https://github.com/prodaric/ProdaricOS
Vendor:         Coderic Corporation
BuildArch:      noarch
Source0:        prodaric.repo
Requires:       prodaric-release = %{version}-%{release}

%description
Definición de repositorios de paquetes propios de Prodaric OS.

%prep
cp -a %{SOURCE0} .

%install
install -D -m 0644 prodaric.repo %{buildroot}/etc/yum.repos.d/prodaric.repo

%files
/etc/yum.repos.d/prodaric.repo

%changelog
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-18
- Alineado con prodaric-release 45-18; name DNF Prodaric OS; Vendor
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-17
- Alineado con prodaric-release 45-17 (ID=prodaric)
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-16
- Alineado con prodaric-release 45-16

* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-15
- Repo DNF en GitHub Pages (prodaric.github.io/ProdaricOS)

* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-14
- Hello World Workstation
