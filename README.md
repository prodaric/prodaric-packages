# prodaric-packages

Fuente de los **paquetes individuales** de [ProdaricOS](https://github.com/prodaric/ProdaricOS) y canal DNF publicado en GitHub Pages.

Este repositorio no es la distribución ni la imagen ISO. Aquí viven los SPECS, SOURCES, scripts de construcción y la publicación del índice DNF. El metaproyecto de distro (kickstart, compose, verify, ediciones) vive en [prodaric/ProdaricOS](https://github.com/prodaric/ProdaricOS).

## Qué publica

| Paquete | Rol | Copr (previsto) |
| --- | --- | --- |
| `prodaric-release` | Identidad del sistema | `prodaric-release` |
| `prodaric-repos` | Archivo `/etc/yum.repos.d/prodaric.repo` | `prodaric-repos` |
| `prodaric-logos` | Wallpaper, logos GDM/login y tema GRUB | `prodaric-logos` |

Layout Copr-ready: un árbol por paquete bajo `rpm/SPECS/` y `rpm/SOURCES/<paquete>/`. El mapeo paquete → paquete Copr es 1:1 (mismo nombre). En este ciclo no se despliega el proyecto Copr; el árbol y este README quedan listos para publicarlo.

## URL del canal (GitHub Pages)

```
https://prodaric.github.io/prodaric-packages/45/$basearch/
```

Índice: [https://prodaric.github.io/prodaric-packages/](https://prodaric.github.io/prodaric-packages/)

```ini
[prodaric]
name=Prodaric OS — paquetes propios
baseurl=https://prodaric.github.io/prodaric-packages/45/$basearch/
enabled=1
gpgcheck=0
```

## Construir localmente

Requiere `rpm-build`, `createrepo_c` e `ImageMagick` (`magick`) para derivar los PNG de GDM/Plymouth en `prodaric-logos`.

```bash
./scripts/build-rpms.sh
./scripts/build-repo.sh
```

La salida Pages queda en `$COMPOSE_DIR/pages` (por defecto `/var/tmp/prodaric-packages-compose/pages`).

El workflow `Publish DNF repo` instala esos mismos paquetes dentro de `fedora:45`. Si CI falla por `magick: command not found`, el compose de ISO puede usar el árbol local (`PRODARIC_LOCAL_REPO=…/pages/45/x86_64`) hasta republicar Pages.

## Relación con la distro

La ISO, las ediciones y el kickstart viven en el metaproyecto [prodaric/ProdaricOS](https://github.com/prodaric/ProdaricOS). Este canal alimenta `dnf` con los RPM de marca propios y será la fuente que se publique en Copr.
