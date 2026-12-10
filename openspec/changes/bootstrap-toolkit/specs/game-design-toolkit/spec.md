## ADDED Requirements

### Requirement: Plantillas reutilizables
El toolkit SHALL proporcionar plantillas Markdown independientes para GDD, TDD, Art Bible y Game Pitch.

#### Scenario: Iniciar un videojuego
- **WHEN** se crea un nuevo proyecto de videojuego
- **THEN** se pueden copiar las plantillas necesarias sin arrastrar información de otros juegos

### Requirement: Documentación visual versionada
El toolkit SHALL documentar el uso de imágenes con rutas relativas y recursos versionados.

#### Scenario: Añadir una referencia visual
- **WHEN** un juego incorpora una referencia gráfica a su documentación
- **THEN** se almacena junto a los documentos y se referencia con una ruta relativa válida

### Requirement: Desarrollo dirigido por especificaciones
El toolkit SHALL definir el flujo OpenSpec como estándar para nuevos repositorios.

#### Scenario: Implementar una funcionalidad nueva
- **WHEN** se propone una funcionalidad
- **THEN** se documentan sus requisitos y criterios de aceptación antes de implementar
- **AND** se verifica la implementación y se archiva el cambio cuando esté completado

### Requirement: GDD genérico y orientativo
El GDD SHALL incluir once secciones: visión del juego, gameplay, mecánicas y sistemas, mundo y ambientación, narrativa, personajes y entidades, diseño de contenido, interfaz y experiencia de usuario, dirección artística, alcance y validación. Cada sección y subsección SHALL incluir una explicación breve de su finalidad. La plantilla SHALL ser independiente del género, plataforma y motor, y permitir eliminar o marcar como no aplicables los apartados innecesarios.

#### Scenario: Completar un GDD para cualquier género
- **WHEN** se copia la plantilla a un nuevo juego
- **THEN** cada apartado orienta al autor sobre qué información aportar
- **AND** los sistemas, contenidos y entidades se adaptan al juego sin presuponer mecánicas obligatorias

#### Scenario: Mantener documentos especializados
- **WHEN** una decisión requiere detalle artístico, técnico o requisitos verificables
- **THEN** el GDD resume la intención de diseño y referencia el documento especializado correspondiente sin duplicar su contenido normativo
