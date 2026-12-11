# Wyrmalist

Juego de fantasía y criaturas elementales de Games of Tag. Proyecto en desarrollo.

## Arquitectura

- Godot 4.5.1 estable + GDScript.
- Android e iOS como plataformas objetivo; Web como preview de desarrollo.
- Compatibility Renderer; Web sin hilos.
- El GPS, los mapas reales y el ESP32 no son requisitos del juego.

## Probar

- [Versión estable](https://diegosdlc.github.io/Wyrmalist/)
- [Previews por rama y PR](https://diegosdlc.github.io/Wyrmalist/preview/)
- [GitHub Actions — APK Android y resultados](https://github.com/diegosdlc/Wyrmalist/actions)

El prototipo inicial contiene un botón y un contador. Abrir `game/project.godot` con Godot 4.5.1 (también en Android) y ejecutar la escena principal.

## Desarrollo

```sh
godot --headless --path game --editor --import
godot --headless --path game --script res://tests/smoke_test.gd
```

Las exportaciones Web y Android se validan en CI de forma independiente. Los APK de depuración se firman con una clave temporal del runner; para reemplazar un APK anterior firmado con otra clave puede ser necesario desinstalarlo (se perderían datos locales). No sirven para distribución de producción.

iOS: instalar las plantillas coincidentes, abrir el proyecto en Godot para macOS, configurar el equipo Apple y exportar el preset iOS a un proyecto Xcode. Configurar firma y compilar en Xcode para el dispositivo. No se han configurado credenciales Apple ni validado aún esa exportación.

## Documentación

- [Arquitectura técnica](docs/TechnicalDesignDocument.md)
- [Cambio OpenSpec: Godot móvil](openspec/changes/godot-mobile/proposal.md)
- [Directrices de desarrollo](guidelines/Development.md)
- [Plantillas del toolkit](https://github.com/diegosdlc/game-design-toolkit)

El experimento Deki/ESP32 se conserva en la PR histórica #1, fuera de la arquitectura activa.
