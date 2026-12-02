# Changelog

Todos los cambios notables de este proyecto se documentan en este archivo.
Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/);
versiones según [SemVer](https://semver.org/lang/es/).

## [2027-A.0] - 2026-12-02

### Agregado

- **makefile**: reglas de la cátedra, trampas de dredd y grafo en Mermaid (`41528e5`)

### Cambiado

- **includes**: extraer directivas #include con AST de yutani.ts_queries (`20f3228`)
- **cli**: tomar el contrato de línea de comandos y los textos en español de yutani (N-ECO-14) (`845f2ab`)

### Corregido

- **cli**: una ruta que no existe es un error de uso (N-ECO-18) (`f318949`)

### Documentación

- **readme**: actualizar información de contacto (`b9c628c`)
- **readme**: regenerar la referencia de comandos (`a33ddf5`)
- **readme**: códigos de salida y salida JSON en la referencia generada (N-ECO-09) (`da227d9`)
- **manual**: instalar desde git y no desde la ruta local del docente (N-ECO-21) (`d8d19c3`)
- **readme**: referencia generada de requisitos por sistema y comandos (N-ECO-09) (`ee08e89`)

### Mantenimiento

- **workflows**: actualizar actions a versiones con Node.js 24 (`7511bce`)
- **deps**: actualizar pin de yutani a 6e42d7ab (`b2dc2aa`)
- **deps**: actualizar URL de yutani a INGCOM-UNRN y agregar extra [c] (`56cb75a`)
- **mypy**: tipos del paquete sin errores y exigidos en el CI (`a8e8c89`)
- **ruff**: exigir las reglas B (bugbear, sin B008) (`75c912c`)
- **deps**: sube yutani a cf49348 (problemas de YAML en español) y alinea fijaciones (`e7826a1`)
- **deps**: subir yutani a 31f79c9 (taxonomía común de hallazgos) (`d34390d`)
- **deps**: subir yutani a 4b99a42 (N-ECO-14) (`16e4741`)

## [0.2.0] - 2026-09-28

Primera versión con registro de cambios; lo anterior está en el historial de git.

### Agregado

- **cli**: cumplir el contrato de línea de comandos de LINEAMIENTOS §3.2 (N-ECO-04) (`6a22e8f`)

### Documentación

- agregar el texto de la licencia GPL-3.0-or-later que declara pyproject (N-ECO-06) (`a00119d`)
- incorporar manual de uso integral y referencia tecnica (wierzbowski) (`518ecab`)

### Mantenimiento

- **calidad**: verificar errores de Python y dependencias vulnerables (N-ECO-08, N-ECO-13) (`3410873`)
