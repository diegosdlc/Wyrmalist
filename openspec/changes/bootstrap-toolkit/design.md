## Context

Repositorio central de documentación reutilizable para videojuegos de Games of Tag.

## Goals / Non-Goals

- Separar diseño, arquitectura, arte y pitch.
- Facilitar documentación visual versionada y SDD.
- No imponer un motor, plataforma, género ni herramienta gráfica.

## Decisions

- Markdown compatible con GitHub y rutas relativas a imágenes.
- Cada juego copia las plantillas a su propio repositorio y registra su procedencia.
- El GDD recoge intención de diseño; OpenSpec recoge requisitos verificables.
- Las plantillas se escriben en español inicialmente.
- El GDD contiene once secciones acordadas: visión, gameplay, mecánicas y sistemas, mundo y ambientación, narrativa, personajes y entidades, diseño de contenido, interfaz y experiencia de usuario, dirección artística, alcance y validación.
- Cada sección y subsección incluye una pregunta o explicación orientativa; los apartados no aplicables pueden omitirse. El GDD resume decisiones audiovisuales y enlaza el Art Bible, sin duplicar el TDD ni los requisitos de OpenSpec.
- El core loop describe la repetición de acciones; el flujo de juego describe cómo se encadenan a escala de sesión y partida. Las decisiones y dudas se registran dentro de la sección correspondiente, no en capítulos redundantes.

## Risks / Trade-offs

- Las copias pueden divergir: registrar la revisión de origen y migrar cambios de forma explícita.
- Las imágenes pueden pesar demasiado: optimizar y valorar Git LFS según necesidades.
