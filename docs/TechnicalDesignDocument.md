# Wyrmalist — arquitectura técnica

Estado: decisión de migración, 2026-12-11. Implementación en validación.

## Plataforma
Android e iOS son los destinos principales. Web es el entorno de pruebas y previews. El ESP32 deja de ser un requisito; el experimento Deki queda en el historial de la PR #1.

## Stack
Godot 4.5.1 estable, GDScript, Compatibility renderer, WebAssembly sin hilos. Escenas .tscn editables desde Godot Android. Proyecto en game/project.godot. Vista inicial vertical con adaptación a tablet y navegador; no se reutiliza el recorte circular de la placa.

## Límites
El juego es jugable sin GPS ni móvil auxiliar ni mapas reales. Se podrá explorar un mapa sintético point-and-click antes de considerar geolocalización real opcional. No se solicitan permisos de ubicación en el prototipo.

## Flujo
OpenSpec -> rama -> implementación -> pruebas headless -> exportaciones independientes -> Pages (main y /preview/ por rama y PR) -> revisión y merge. Android produce APK de depuración. iOS requiere macOS/Xcode, equipo Apple y firma para pruebas físicas o distribución; el preset no contiene credenciales.

## Validación
Consultar openspec/changes/godot-mobile/ y los resultados de Actions. No se considera superada una prueba de dispositivo a partir de una exportación exitosa.
