# nmarshall/nanobrush

## Resumen

`nmarshall/nanobrush` no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face dedicado a la preservación de MicroBrush y a la planificación de una reconstrucción nativa en Rust, Bevy y Solari para macOS y Linux. El autor, nmarshall, lo publica con las etiquetas `preservation`, `rust` y `bevy`, y el propio README indica explícitamente que la reescritura de la aplicación todavía no ha comenzado. El repositorio almacena los archivos originales (ZIP sin modificar, extracciones literales, inventarios y sumas de verificación) mediante Git LFS y Xet, además de documentación, scripts y código Rust para el códec DAT y la CLI de conversión.

El interés del proyecto es arqueológico y de ingeniería de software: recupera y verifica los datos de un editor de pinceles antiguo (MicroBrush), documenta formatos, APIs de host, plugins y dependencias, y ofrece herramientas reproducibles (`unpack-references`, `map-references`, `analyze-converter`, `inspect-mb3dat`) para estudiar el formato sin ejecutar binarios originales. Incluye un crate `mb3-dat` sin dependencias con lectores y escritores acotados para las dos versiones del formato DAT recuperadas, con 58 salidas capturadas probadas en round-trip byte a byte, y una CLI nativa para inspeccionar, validar y convertir entre TXT, DAT (201501280 y 201512200) y OBJ.

No hay parámetros, contexto, licencia ni idiomas asociados a un modelo, porque el artefacto no es un modelo. Cualquier ficha técnica de IA debe reflejar esa condición y marcar los campos como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA; es un proyecto de preservación en Rust/Bevy) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el README indica que se conservan los textos de licencia originales y que la preservación no otorga una nueva licencia sobre el contenido original) |
| Formato de pesos | no disponible (el repositorio usa Git LFS y Xet para los assets; el código es Rust y los datos son TXT/DAT/ZIP) |

## Arquitectura y entrenamiento

No aplica: no existe un modelo entrenado. El repositorio contiene código Rust organizado en crates (`mb3-dat`, `nanobrush-cli`) y un entorno Nix con filtros locales de Git/LFS/Xet, hooks de pre-commit y pre-push, y scripts de verificación (`check-environment`, `check-storage`, `test-setup`, `assets-check`, `verify-references`, `unpack-references`, `index-references`, `map-references`, `check-reference-map`, `analyze-converter`, `inspect-mb3dat`). El código del códec DAT es dependency-free y trabaja con lectores y escritores acotados para las dos versiones recuperadas del formato.

En cuanto a "entrenamiento", no hay dataset ni proceso de ajuste. Lo que sí hay es un pipeline reproducible de recuperación y verificación de assets: los ZIP originales se almacenan sin modificar, se extraen de forma atómica rechazando miembros inseguros, se indexan con hashes y metadatos de ZIP, y se validan con `SHA256SUMS`. El README subraya que ningún compilador ni ejecutable original se ejecuta durante la configuración o la extracción, y que la investigación del convertidor se realiza bajo Mono con ILSpy fijado en el shell de Nix.

## Capacidades

- Preservación verificable de assets originales mediante Git LFS y Xet, con punteros en Git y transferencia de payload por Xet.
- Extracción segura y atómica de archivos ZIP con verificación de hashes y CRC, rechazo de miembros inseguros y negativa a sobrescribir archivos modificados.
- Indexación y mapeo reproducible de referencias (`map-references`, `check-reference-map`) con índices Markdown de Core y herramientas.
- Códec Rust sin dependencias para el formato DAT en sus dos versiones recuperadas (`crates/mb3-dat`), con round-trip exacto byte a byte sobre 58 salidas capturadas.
- CLI nativa `nanobrush` con subcomandos `inspect`, `validate`, `convert` (a TXT, DAT 201501280, DAT 201512200 y OBJ con `--allow-lossy`) y `preflight`.
- Inspección segura de archivos `mb3dat` en ambas versiones recuperadas (`inspect-mb3dat`).
- Análisis del convertidor gestionado bajo Mono con 101 sondas controladas (`analyze-converter decompile|probes|check`).
- Documentación técnica de formatos, APIs de host, plugins, dependencias, paridad y política geométrica.
- No dispone de generación de texto, razonamiento, código generativo, visión, tool calling, agentes ni capacidades multilingües propias de un LLM.

## Casos de uso

- Arqueología de software: recuperar y verificar los archivos originales de MicroBrush (ZIP sin modificar, extracciones literales y sumas SHA-256) para estudiarlos sin depender de binarios originales; el pipeline `unpack-references` y `verify-references` garantiza integridad y reproducibilidad.
- Reconstrucción nativa en Rust/Bevy/Solari: el repositorio sirve como base documental y de código para reescribir la aplicación en macOS y Linux, con el códec DAT y la CLI ya operativos como primer componente.
- Conversión de formatos de pinceles: usar `nanobrush convert INPUT OUTPUT --to txt|dat-201501280|dat-201512200` para migrar archivos entre versiones del formato DAT y TXT con validación estricta de UTF-8, BOM y números finitos.
- Exportación a OBJ para pipelines 3D: `convert --to obj --allow-lossy --compute` reconstruye geometría nativa de pinceles y parches antes de exportar, útil para llevar assets a herramientas de modelado o render.
- Integración en CI/CD de preservación: los hooks de pre-commit y pre-push, junto con `check-storage`, `assets-check` y `nix build .#checks.aarch64-darwin.rust --no-link`, permiten validar almacenamiento, filtros, formato, Clippy y tests sin descargar assets.
- Investigación de formatos binarios: `inspect-mb3dat` y `analyze-converter probes` permiten inspeccionar y contrastar el contrato binario de DAT y el comportamiento del convertidor gestionado con 101 sondas controladas.
- Auditoría de procedencia: los inventarios JSON por build, los checksums y la estructura `provenance/collection` y `provenance/historical` permiten trazar el origen de cada archivo recuperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de verificación es que las 58 salidas DAT capturadas superan round-trip exacto byte a byte en el códec `mb3-dat`, y que el análisis del convertidor cubre 101 sondas controladas.

## Requisitos de hardware

- No aplica VRAM ni GPU: el proyecto no ejecuta inferencia de modelos.
- Entorno de desarrollo: shell de Nix (`nix develop`) con `my-nix` fijado; soporte opcional de `direnv` mediante `.envrc`.
- Plataformas cubiertas: macOS (se cita el check `aarch64-darwin`) y Linux; el README indica que la cobertura de plataformas restante está documentada en `docs/SETUP.md`.
- Almacenamiento: el repositorio ocupa 0.0 GB según Hugging Face, pero los payloads se transfieren por Xet y requieren hidratación con `assets-fetch`; los tests de integración completos del convertidor necesitan esos assets.
- Despliegue: no hay opciones de servicio (vLLM, llama.cpp, Ollama, TGI); la ejecución es local mediante `nix run .#nanobrush -- ...` o `cargo run -p nanobrush-cli -- ...`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA, por lo que no existen alternativas comparables en parámetros, contexto, rendimiento o licencia dentro de la categoría de modelos. Como referencia de categoría, podría compararse con otros repositorios de preservación de software en Hugging Face, pero no se dispone de datos de esos repositorios en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; los campos de arquitectura, parámetros, contexto, cuantización e idiomas no aplican.
- La reescritura de la aplicación en Rust/Bevy/Solari no ha comenzado; el repositorio es, por ahora, preservación más herramientas de análisis y conversión.
- La licencia no está declarada en los metadatos; el README advierte de que se conservan los textos de licencia originales y que la preservación no otorga una nueva licencia sobre el contenido original, por lo que el uso comercial de los assets recuperados requiere revisar los términos registrados en `docs/FINDINGS.md`.
- El comportamiento nativo del editor permanece sin verificar; la investigación del convertidor se limita a ejecución gestionada bajo Mono.
- Los tests de integración completos del convertidor y del códec requieren hidratar y verificar los fixtures con Xet; los checks de Nix y el paquete nativo excluyen assets.
- Los locks interrumpidos de `unpack-references` requieren inspección manual antes de eliminarse.
- Riesgo de alucinación y sesgos: no aplica al no ser un modelo generativo.
- La cobertura de plataformas (macOS y Linux) puede ser incompleta; consultar `docs/SETUP.md` para el estado real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nmarshall/nanobrush
- Documentación citada en el README (rutas relativas al repositorio): `docs/TODO.md`, `docs/GOALS.md`, `docs/FINDINGS.md`, `docs/SETUP.md`, `docs/FORMATS.md`, `docs/HOST_APIS.md`, `docs/PLUGINS.md`, `docs/DEPENDENCIES.md`, `docs/parity.md`, `docs/CONVERTER.md`, `docs/MB3_DAT.md`, `docs/RUST_DAT.md`, `docs/RUST_TXT.md`, `docs/CLI.md`, `docs/GEOMETRY.md`, `docs/PROPERTIES.md`, `docs/PROGRESS_2026-10-26.md`, `docs/experiments/converter-2026-10-21.md`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
