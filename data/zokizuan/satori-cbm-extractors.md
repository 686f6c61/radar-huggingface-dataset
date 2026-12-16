# zokizuan/satori-cbm-extractors

## Resumen

`zokizuan/satori-cbm-extractors` es un paquete de módulos WebAssembly por lenguaje que utiliza la herramienta Satori para la extracción de símbolos (definiciones, referencias y spans de código) mediante gramáticas de tree-sitter compiladas con Emscripten. No es un modelo de lenguaje ni una red neuronal: es un conjunto de binarios de análisis estático de código empaquetados como repositorio de Hugging Face, publicado por el autor `zokizuan`.

El paquete corresponde al "extended pack" de Satori: 101 módulos (120,16 MiB) que se suman a los 39 módulos core (51,46 MiB) incluidos en el paquete npm. Cada módulo compila el extractor de definiciones del proyecto `codebase-memory-mcp` (fijado en el commit `1111d9a9e1380a0429ef2250f63223706af6289a`) junto con la gramática tree-sitter del lenguaje correspondiente. El repositorio ocupa 0,5 GB.

Su relevancia es práctica para pipelines de indexación de código y memoria de base de código: `satori install` descarga este pack en una revisión fijada y verifica cada archivo contra el sha256 registrado en `packages/core/assets/cbm-extractor/manifest.json`, lo que permite reproducibilidad y verificación de integridad en entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo neuronal; módulos WebAssembly de extracción de símbolos con gramáticas tree-sitter) |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (el paquete cubre múltiples lenguajes de programación vía gramáticas tree-sitter, sin listado explícito) |
| Licencia | MIT (extractor); cada gramática conserva su licencia upstream |
| Formato de pesos | Módulos WebAssembly (`.wasm`) compilados con Emscripten 3.1.64 |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal. Cada módulo es un binario WebAssembly que integra el extractor de definiciones de `codebase-memory-mcp` con la gramática tree-sitter vendorizada del lenguaje. La compilación se realizó con Emscripten 3.1.64 y flags `-ffunction-sections -fdata-sections -Wl,--gc-sections` para reducir el tamaño del binario eliminando secciones no referenciadas.

Sobre el extractor original se aplicaron parches específicos de Satori: spans de bytes (`byte-span`) y un parche de span `function_body` para Dart con hermanos. También se eliminaron las fuentes no utilizadas `test_conventions` y `yyjson`. El paquete se distribuye como extended pack (101 módulos, 120,16 MiB) complementario a los 39 módulos core (51,46 MiB) que ya viajan en el paquete npm.

## Capacidades

- Extracción de símbolos y definiciones de código por lenguaje mediante gramáticas tree-sitter.
- Cálculo de spans de bytes y spans de cuerpo de función (incluido soporte específico para Dart).
- Ejecución en WebAssembly, lo que permite integrarlo en entornos Node.js, navegador o sandboxes sin dependencias nativas.
- Verificación de integridad por sha256 contra el manifiesto de Satori.
- Instalación reproducible mediante `satori install` con revisión fijada.
- No dispone de generación de texto, razonamiento, visión, tool calling ni capacidades de agente.

## Casos de uso

- Indexación de repositorios en pipelines de memoria de base de código: Satori carga los módulos `.wasm` para extraer definiciones y referencias de cada archivo, alimentando un índice de símbolos consultable.
- Integración en herramientas de análisis estático en Node.js: al ser WebAssembly, los módulos se ejecutan sin compilación nativa y sin dependencias del sistema, lo que simplifica el despliegue en CI.
- Soporte multi-lenguaje en editores y LSP ligeros: los módulos permiten obtener spans de definiciones y cuerpos de función para resaltado, navegación y extracción de contexto.
- Verificación de integridad en entornos regulados: el manifiesto sha256 permite auditar que los binarios descargados coinciden con la revisión fijada antes de ejecutarlos.
- Análisis de proyectos Dart/Flutter: el parche específico de `function_body` para Dart con hermanos mejora la delimitación de cuerpos de función frente al extractor original.
- Empaquetado offline de herramientas de análisis: el pack extended se puede predescargar y servir desde un espejo interno para entornos sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No requiere GPU: los módulos son WebAssembly y se ejecutan en CPU.
- Memoria: el pack extended ocupa 120,16 MiB en disco y el repositorio completo 0,5 GB; el consumo en ejecución depende del lenguaje y del tamaño de los archivos analizados.
- Compatible con cualquier máquina capaz de ejecutar un runtime WebAssembly (Node.js, navegador, Wasmtime, etc.).
- Despliegue: mediante `satori install` con descarga del pack y verificación sha256; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `zokizuan/satori-cbm-extractors` | Módulos Wasm de extracción de símbolos | 101 módulos extended + 39 core | MIT (extractor) y licencias upstream de gramáticas | Hugging Face y npm vía Satori |
| `codebase-memory-mcp` | Extractor de definiciones original | Base del extractor, sin empaquetado Wasm por lenguaje | No disponible en la información | GitHub |
| Gramáticas tree-sitter sueltas | Gramáticas de parsing | Una por lenguaje, sin extractor de símbolos | Licencias upstream variables | npm, crates, GitHub |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval ni similares.
- La lista exacta de lenguajes cubiertos por los 101 módulos extended no está publicada en la información disponible.
- Las gramáticas conservan sus licencias upstream, que pueden imponer restricciones distintas a la MIT del extractor; es necesario revisar cada una antes de uso comercial.
- El extractor está fijado a un commit concreto de `codebase-memory-mcp`; actualizaciones del proyecto original no se reflejan automáticamente.
- El parche de spans de Satori (byte-span y `function_body` para Dart) puede divergir del comportamiento del extractor original.
- La verificación sha256 depende del manifiesto de Satori; si el manifiesto se altera, la garantía de integridad se pierde.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zokizuan/satori-cbm-extractors
- Repositorio Satori: https://github.com/zokizuan/satori
- Extractor original codebase-memory-mcp: https://github.com/DeusData/codebase-memory-mcp
- Commit fijado del extractor: `1111d9a9e1380a0429ef2250f63223706af6289a`
