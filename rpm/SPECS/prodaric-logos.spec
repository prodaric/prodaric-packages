Name:           prodaric-logos
Version:        45
Release:        4
Summary:        Logos y fondos de Prodaric OS (GDM, Plymouth, GRUB)
License:        MIT
URL:            https://github.com/prodaric/ProdaricOS
Vendor:         Coderic Corporation
BuildArch:      noarch
Requires:       prodaric-release

Source0:        wallpaper.png
Source1:        wallpaper.svg
Source2:        logo-gdm.png
Source3:        logo-gdm.svg
Source4:        logo-login.png
Source5:        logo-login.svg
Source6:        logo-grub.png
Source7:        prodaric.xml
Source8:        theme.txt
Source9:        grub-logo.png
Source10:       grub-background.png
Source11:       zz-prodaric-background.gschema.override
Source12:       plymouth-watermark.png
Source13:       system-gdm-logo.png
Source14:       system-logo-white.png
Source15:       charge-throbber.png
Source16:       charge-progress.png

Provides:       system-logos = %{version}-%{release}
Provides:       gnome-logos = %{version}-%{release}
Provides:       redhat-logos = %{version}-%{release}
Provides:       fedora-logos = %{version}-%{release}
Obsoletes:      fedora-logos < 43
Conflicts:      fedora-logos
Conflicts:      generic-logos

%description
Wallpaper Workstation canónico de Prodaric OS, engranaje oficial en
GDM/login/Plymouth y tema GRUB. Provee system-logos y desplaza el
paquete de logos del SO base. Rutas estables bajo /usr/share/prodaric/.

%prep
cp -a %{SOURCE0} wallpaper.png
cp -a %{SOURCE1} wallpaper.svg
cp -a %{SOURCE2} logo-gdm.png
cp -a %{SOURCE3} logo-gdm.svg
cp -a %{SOURCE4} logo-login.png
cp -a %{SOURCE5} logo-login.svg
cp -a %{SOURCE6} logo-grub.png
cp -a %{SOURCE7} prodaric.xml
cp -a %{SOURCE8} theme.txt
cp -a %{SOURCE9} grub-logo.png
cp -a %{SOURCE10} grub-background.png
cp -a %{SOURCE11} zz-prodaric-background.gschema.override
cp -a %{SOURCE12} plymouth-watermark.png
cp -a %{SOURCE13} system-gdm-logo.png
cp -a %{SOURCE14} system-logo-white.png
cp -a %{SOURCE15} charge-throbber.png
cp -a %{SOURCE16} charge-progress.png

%install
install -D -m 0644 wallpaper.png %{buildroot}/usr/share/backgrounds/prodaric/prodaric-default.png
install -D -m 0644 wallpaper.svg %{buildroot}/usr/share/backgrounds/prodaric/prodaric-default.svg
install -D -m 0644 prodaric.xml %{buildroot}/usr/share/gnome-background-properties/prodaric.xml
install -D -m 0644 logo-gdm.png %{buildroot}/usr/share/prodaric/pixmaps/logo-gdm.png
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/prodaric/pixmaps/logo-gdm.svg
install -D -m 0644 logo-login.png %{buildroot}/usr/share/prodaric/pixmaps/logo-login.png
install -D -m 0644 logo-login.svg %{buildroot}/usr/share/prodaric/pixmaps/logo-login.svg
install -D -m 0644 logo-grub.png %{buildroot}/usr/share/prodaric/pixmaps/logo-grub.png
install -D -m 0644 theme.txt %{buildroot}/usr/share/grub/themes/prodaric/theme.txt
install -D -m 0644 grub-logo.png %{buildroot}/usr/share/grub/themes/prodaric/logo.png
install -D -m 0644 grub-background.png %{buildroot}/usr/share/grub/themes/prodaric/background.png
install -D -m 0644 zz-prodaric-background.gschema.override \
  %{buildroot}/usr/share/glib-2.0/schemas/zz-prodaric-background.gschema.override

install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_lightbackground.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_darkbackground.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_logo.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/fedora-logos/fedora_logo_darkbackground.svg
install -D -m 0644 system-gdm-logo.png %{buildroot}/usr/share/pixmaps/fedora-gdm-logo.png
install -D -m 0644 system-logo-white.png %{buildroot}/usr/share/pixmaps/system-logo-white.png
install -D -m 0644 logo-gdm.png %{buildroot}/usr/share/pixmaps/fedora-logo.png
install -D -m 0644 logo-login.png %{buildroot}/usr/share/pixmaps/fedora-logo-small.png
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/pixmaps/fedora-logo-sprite.svg
install -D -m 0644 logo-gdm.png %{buildroot}/usr/share/pixmaps/fedora-logo-sprite.png
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/icons/hicolor/scalable/places/start-here.svg
install -D -m 0644 logo-gdm.svg %{buildroot}/usr/share/icons/hicolor/scalable/apps/start-here.svg
install -D -m 0644 logo-login.png %{buildroot}/etc/favicon.png

install -D -m 0644 plymouth-watermark.png \
  %{buildroot}/usr/share/plymouth/themes/spinner/watermark.png
mkdir -p %{buildroot}/usr/share/plymouth/themes/charge
for n in 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15; do
  install -m 0644 charge-throbber.png \
    %{buildroot}/usr/share/plymouth/themes/charge/throbber-${n}.png
done
for n in 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18; do
  install -m 0644 charge-progress.png \
    %{buildroot}/usr/share/plymouth/themes/charge/progress-${n}.png
done

%files
/etc/favicon.png
/usr/share/backgrounds/prodaric/prodaric-default.png
/usr/share/backgrounds/prodaric/prodaric-default.svg
/usr/share/gnome-background-properties/prodaric.xml
/usr/share/prodaric/pixmaps/logo-gdm.png
/usr/share/prodaric/pixmaps/logo-gdm.svg
/usr/share/prodaric/pixmaps/logo-login.png
/usr/share/prodaric/pixmaps/logo-login.svg
/usr/share/prodaric/pixmaps/logo-grub.png
/usr/share/grub/themes/prodaric/theme.txt
/usr/share/grub/themes/prodaric/logo.png
/usr/share/grub/themes/prodaric/background.png
/usr/share/glib-2.0/schemas/zz-prodaric-background.gschema.override
/usr/share/fedora-logos/
/usr/share/pixmaps/fedora-gdm-logo.png
/usr/share/pixmaps/system-logo-white.png
/usr/share/pixmaps/fedora-logo.png
/usr/share/pixmaps/fedora-logo-small.png
/usr/share/pixmaps/fedora-logo-sprite.svg
/usr/share/pixmaps/fedora-logo-sprite.png
/usr/share/icons/hicolor/scalable/places/start-here.svg
/usr/share/icons/hicolor/scalable/apps/start-here.svg
/usr/share/plymouth/themes/spinner/watermark.png
/usr/share/plymouth/themes/charge/

%changelog
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-4
- Wallpaper Workstation canónico; engranaje oficial en GDM, Plymouth y GRUB
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-3
- Namespace prodaric (paths, XML, gschema); display Prodaric OS; Vendor Coderic Corporation
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-2
- Sustituye system-logos: GDM watermark, Plymouth spinner y pixmaps Prodaric
* Thu Dec 10 2026 Coderic <coderic@coderic.org> - 45-1
- Paquete mock de logos, fondos y tema GRUB; rutas estables
