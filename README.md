# prodaricos-packages

Canal DNF de **paquetes propios** de [ProdaricOS](https://github.com/prodaric/ProdaricOS).

Este repositorio no es la distribución ni la imagen ISO. Aquí viven los SPECS, SOURCES, scripts de construcción del repositorio y la publicación en GitHub Pages del índice DNF.

## Qué publica

- `prodaric-release` — identidad del sistema
- `prodaric-repos` — archivo `/etc/yum.repos.d/prodaric.repo`
- `prodaric-logos` — wallpaper, logos de GDM/login y tema GRUB (assets mock hasta el diseño final)

## URL del canal

```
https://prodaric.github.io/prodaricos-packages/45/$basearch/
```

Índice: [https://prodaric.github.io/prodaricos-packages/](https://prodaric.github.io/prodaricos-packages/)

```ini
[prodaric]
name=ProdaricOS — paquetes propios
baseurl=https://prodaric.github.io/prodaricos-packages/45/$basearch/
enabled=1
gpgcheck=0
```

## Construir localmente

```bash
./scripts/build-rpms.sh
./scripts/build-repo.sh
```

La salida Pages queda en `$COMPOSE_DIR/pages` (por defecto `/var/tmp/prodaricos-packages-compose/pages`).

## Relación con la distro

La ISO, las ediciones y el kickstart viven en [prodaric/ProdaricOS](https://github.com/prodaric/ProdaricOS). Este canal alimenta `dnf` con los RPM de marca propios.
