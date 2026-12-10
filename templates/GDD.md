# Game Design Document — [Título]

| Campo | Valor |
| --- | --- |
| Estado | Borrador |
| Versión | 0.1 |
| Autoría | [Pendiente] |
| Última revisión | AAAA-MM-DD |
| Plantilla de origen | [Commit del toolkit] |

> Este documento recoge la visión y las decisiones de diseño del juego. Es un documento vivo: sustituye las explicaciones en cursiva por las respuestas del proyecto, adapta las subsecciones y elimina o marca como **No aplica** lo que no corresponda. Usa **Pendiente** para cuestiones abiertas y registra las decisiones en su apartado correspondiente. Incluye imágenes y diagramas cuando ayuden a comunicar una idea.

## 1. Visión del juego

*Resume qué juego queremos crear, para quién y qué lo hace especial.*

### 1.1. Concepto

*Describe el juego en pocas frases: qué hace el jugador, qué experiencia ofrece y qué lo distingue. Este resumen también sirve como elevator pitch.*

### 1.2. Género y plataformas

*¿A qué género o combinación de géneros pertenece? ¿En qué dispositivos se podrá jugar y bajo qué modalidades (individual, cooperativa, competitiva u otras)?*

### 1.3. Público objetivo

*¿A quién va dirigido? Describe sus intereses, motivaciones, hábitos de juego y, si existe, la evidencia de que hay una audiencia interesada.*

### 1.4. Pilares de diseño

*Los pilares de diseño son los principios que definen la identidad del juego y que deben respetarse al diseñar sus mecánicas, contenido y experiencia. Sirven para evaluar nuevas ideas y resolver conflictos entre decisiones de diseño. No son una lista de funcionalidades, sino criterios que explican por qué unas decisiones encajan con el juego y otras no.*

*Define entre tres y cinco pilares. Para cada uno, indica qué experiencia quieres proteger, cómo se traduce en decisiones concretas y qué propuestas quedarían fuera por contradecirlo.*

**Ejemplos orientativos (no obligatorios):**

| Pilar | Qué significa | Implicación en el diseño |
| --- | --- | --- |
| Experimentación sin castigo | El jugador debe sentirse libre de probar ideas. | Permitir deshacer decisiones y evitar penalizaciones irreversibles por experimentar. |
| Decisiones con consecuencias | Las elecciones deben tener un impacto perceptible. | Ofrecer alternativas con ventajas y costes distintos; evitar elecciones cuyo resultado sea siempre idéntico. |
| Dominio mediante la práctica | El progreso debe reflejar lo que aprende el jugador. | Introducir desafíos que aprovechen habilidades adquiridas, en lugar de depender exclusivamente de mejoras numéricas. |

**Pilares del juego:**

| Pilar | Experiencia que protege | Decisiones que favorece | Decisiones que evita |
| --- | --- | --- | --- |
| [Nombre] | | | |

*Prueba de utilidad: ante una nueva propuesta, ¿puedes explicar qué pilares refuerza o contradice? Si el principio no ayuda a tomar decisiones, reformúlalo.*

### 1.5. Referencias y diferenciación

*Identifica juegos u otras obras de referencia, qué elementos te interesan y qué hará que este juego tenga identidad propia.*

## 2. Gameplay

*Describe la experiencia de jugar, desde las acciones recurrentes hasta la evolución de una partida completa.*

### 2.1. Fantasía del jugador

*¿Qué papel adopta el jugador y cómo queremos que se sienta? ¿Qué experiencias, emociones o formas de expresión debe ofrecerle el juego?*

### 2.2. Objetivos

*¿Qué intenta conseguir el jugador? Distingue objetivos principales y secundarios, motivaciones, condiciones de éxito y fracaso o finalización, si existen.*

### 2.3. Core loop

*¿Qué secuencia de acciones, resultados y recompensas se repite durante el juego? Explica por qué el jugador querría repetirla.*

*Ejemplo de diagrama opcional (adaptar al juego):*

```mermaid
flowchart LR
    A[Acción] --> B[Resultado]
    B --> C[Recompensa]
    C --> A
```

### 2.4. Flujo de juego

*Describe cómo se encadenan las acciones, actividades y objetivos durante una sesión y a lo largo de la partida. Incluye bucles secundarios, ritmo y alternancia de actividades cuando corresponda.*

### 2.5. Progresión

*¿Cómo evoluciona la experiencia con el tiempo? Describe desbloqueos, aprendizaje, mejoras, cambios en el mundo y metaprogresión, si existen.*

### 2.6. Dificultad

*Explica cómo se plantean y evolucionan los desafíos, cómo aprende el jugador y si habrá ajustes, niveles de dificultad o mecanismos de recuperación.*

## 3. Mecánicas y sistemas

*Define las reglas y los sistemas que hacen posible el gameplay. Crea una subsección por cada sistema relevante; no presupongas que existen combate, economía, físicas o movimiento.*

### 3.1. Reglas generales

*¿Qué puede hacer el jugador y qué límites o reglas se aplican al conjunto del juego? Distingue las reglas globales de las específicas de cada sistema.*

### 3.2. Sistemas de juego

*Identifica los sistemas necesarios y describe sus responsabilidades e interacciones. Utiliza la ficha siguiente para cada uno; por ejemplo, un sistema de movimiento, diálogo, economía o simulación, únicamente si resulta pertinente.*

#### [Nombre del sistema]

| Aspecto | Descripción |
| --- | --- |
| Propósito | ¿Qué aporta al gameplay y a los pilares de diseño? |
| Funcionamiento | ¿Qué acciones, entradas, estados, reglas y resultados lo definen? |
| Interacción y feedback | ¿Cómo interactúa el jugador con él y cómo entiende sus consecuencias? |
| Interdependencias | ¿Con qué otros sistemas se relaciona? |
| Límites y excepciones | ¿Qué restricciones, casos especiales o condiciones de fallo existen? |
| Balance | ¿Qué variables permiten ajustar el sistema y con qué objetivo? |
| Ejemplos y trazabilidad | ¿Qué casos ilustran su uso? ¿Qué especificaciones de OpenSpec lo desarrollan? |

## 4. Mundo y ambientación

*Describe el contexto en el que sucede el juego y la forma en que el jugador puede recorrerlo o experimentarlo, cuando exista un mundo representado.*

### 4.1. Ambientación

*¿Dónde y cuándo tiene lugar el juego? Define el contexto, las convenciones del universo y los elementos que le dan identidad.*

### 4.2. Estructura del mundo

*¿Cómo está organizado el espacio del juego? Describe su topología, conexiones y formas de acceso o navegación, si las hay.*

### 4.3. Localizaciones

*Identifica los lugares relevantes, su función en el gameplay y su relación con el mundo o la narrativa. Reserva la descripción visual detallada para el Art Bible.*

<!-- ![Mapa del mundo](assets/maps/world-map.png) -->

## 5. Narrativa

*Describe qué historia cuenta el juego y cómo la experimenta el jugador. Puede omitirse en juegos sin narrativa.*

### 5.1. Contexto narrativo

*¿Qué acontecimientos previos, conflictos o temas ayudan a comprender la situación inicial? Incluye solo los antecedentes necesarios.*

### 5.2. Historia y evolución

*Resume la trama, los acontecimientos principales y su evolución. Si existe narrativa emergente o ramificada, explica cómo se construye.*

### 5.3. Técnicas narrativas

*¿Cómo recibe o construye el jugador la historia? Describe recursos como diálogos, acontecimientos, exploración, decisiones o cinemáticas cuando proceda.*

## 6. Personajes y entidades

*Define los personajes, criaturas, unidades, facciones u otras entidades relevantes para la experiencia. Clasifícalos según su función en este juego.*

### 6.1. Clasificación

*¿Qué tipos de entidades existen y qué papel desempeñan? Distingue las controladas por el jugador, aliadas, neutrales, adversarias u otras categorías que tengan sentido.*

### 6.2. Fichas de entidades

*Repite la ficha para cada entidad o familia relevante, ajustando el nivel de detalle a su importancia. Las reglas compartidas pertenecen a los sistemas de juego; las fichas recogen sus particularidades.*

#### [Nombre de la entidad o familia]

| Aspecto | Descripción |
| --- | --- |
| Identidad y función | ¿Qué es y qué papel cumple en el juego? |
| Contexto y personalidad | ¿Qué antecedentes, motivaciones o rasgos la definen, si procede? |
| Comportamiento y capacidades | ¿Qué puede hacer y cómo se relaciona con las mecánicas? |
| Relaciones | ¿Cómo se vincula con otras entidades, el jugador o el mundo? |
| Apariencia y referencias | ¿Qué rasgos permiten reconocerla? Enlaza su diseño visual cuando exista. |

<!-- ![Diseño de entidad](assets/characters/entity.png) -->

## 7. Diseño de contenido

*Define los elementos concretos que componen la experiencia y cómo se organizan. Los tipos de contenido deben adaptarse al juego, sin exigir niveles ni misiones.*

### 7.1. Tipos de contenido

*¿Qué unidades de contenido existen (niveles, puzzles, escenarios, encuentros, objetos, eventos u otras)? Describe su propósito y sus variantes.*

### 7.2. Estructura y variedad

*¿Cómo se diseñan, combinan, distribuyen y desbloquean las unidades de contenido? Explica las reglas para crear variedad sin repetir las de progresión.*

### 7.3. Incorporación y tutoriales

*¿Cómo descubre el jugador las mecánicas y aprende a utilizarlas? Describe los primeros minutos, la introducción de conceptos nuevos y las ayudas contextuales.*

### 7.4. Catálogo de contenido

*Enumera el contenido definido y su función. Para catálogos extensos, enlaza un documento independiente y evita duplicar el inventario de assets.*

| ID | Tipo | Nombre | Función | Estado |
| --- | --- | --- | --- | --- |
| CT-001 | | | | Pendiente |

## 8. Interfaz y experiencia de usuario

*Describe cómo interactúa el jugador con el juego, qué información necesita y cómo se presenta de forma comprensible.*

### 8.1. Cámara y presentación

*¿Desde qué perspectiva se muestra el juego? Define el comportamiento de la cámara o la presentación de información cuando no haya cámara.*

### 8.2. Controles e interacciones

*¿Cómo realiza acciones el jugador? Describe los métodos de entrada, su correspondencia con las acciones y las alternativas disponibles.*

### 8.3. Interfaz y navegación

*Define pantallas, HUD, menús y recorridos de navegación. Explica qué información aparece, cuándo y con qué prioridad.*

<!-- ![Mockup de interfaz](assets/ui/interface.png) -->

### 8.4. Accesibilidad, opciones y localización

*¿Qué barreras debemos evitar? Describe opciones de accesibilidad, ajustes de juego, idioma y personalización de la experiencia.*

### 8.5. Guardado y continuidad

*¿Cómo se inicia, pausa, guarda, reanuda o termina una sesión? Define la experiencia esperada de persistencia y recuperación si procede, no su implementación técnica.*

## 9. Dirección artística

*Resume la identidad audiovisual y su relación con la experiencia deseada. Desarrolla las guías detalladas y las referencias de producción en el Art Bible.*

### 9.1. Identidad visual

*¿Qué aspecto debe tener el juego y por qué? Describe estilo, formas, color, atmósfera, animación y referencias visuales relevantes.*

<!-- ![Moodboard](assets/art/moodboard.png) -->

### 9.2. Dirección sonora

*¿Qué debe transmitir el audio? Describe música, efectos, ambientes, voz, silencio y su papel en el gameplay o la narrativa.*

## 10. Alcance

*Delimita qué se quiere construir y qué queda fuera. Define entregas que permitan validar el diseño y ajustar expectativas de producción.*

### 10.1. Prototipo, MVP y producto final

*¿Qué debe incluir cada etapa para demostrar la experiencia deseada? Identifica prioridades, exclusiones y criterios para considerar cada entrega suficiente.*

| Entrega | Incluye | Excluye | Criterio de éxito |
| --- | --- | --- | --- |
| Prototipo | | | |
| MVP | | | |
| Producto final | | | |

### 10.2. Restricciones y riesgos

*Identifica las limitaciones de tiempo, recursos, equipo, dependencias o alcance que afectan al diseño y cómo podrían condicionar las prioridades.*

### 10.3. Distribución y modelo de negocio

*¿Cómo llegará el juego al público y cómo se financiará o monetizará, si procede? Registra las decisiones que tengan implicaciones sobre el diseño.*

## 11. Validación

*Define cómo comprobar que la experiencia real cumple la visión y los pilares de diseño antes de consolidar decisiones.*

### 11.1. Hipótesis y pruebas de juego

*¿Qué suposiciones de diseño deben comprobarse? Describe pruebas con prototipos o jugadores, qué observar y con qué criterio se considerará validada cada hipótesis.*

| ID | Hipótesis | Prueba | Criterio de éxito | Resultado |
| --- | --- | --- | --- | --- |
| V-001 | | | | Pendiente |

### 11.2. Resultados e iteración

*Registra conclusiones de las pruebas, decisiones derivadas y cambios necesarios. Actualiza los apartados afectados y sus especificaciones asociadas.*

---

*Documentos relacionados:* Game Pitch (concepto y presentación), Art Bible (identidad audiovisual y producción artística), Technical Design Document (arquitectura e implementación) y OpenSpec (requisitos verificables y cambios). Añade enlaces relativos a los documentos de cada juego y evita mantener el mismo detalle en varios sitios.

*Referencia de la plantilla:* adaptación original de Games of Tag a partir de la estructura de GDD de Indie Game Academy, revisada para eliminar redundancias y mantener un enfoque genérico.
