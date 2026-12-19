# simulacra-inc/mecari-web

## Resumen

mecari-web es un repositorio de distribucion que empaqueta la compilacion WebAssembly del predictor japones de pronunciacion y acento tonal (pitch-accent) Mecari, desarrollado por Google. No es un modelo original de Simulacra, sino una copia fijada (pinned) de los artefactos publicados en la pagina de demostracion de google/mecari, con sumas SHA-256 verificables, para que una pagina web pueda cargar siempre los mismos ficheros desde una revision concreta.

El componente principal es `mecari_prons_pitch.bin.xz` (25.312.888 bytes), un modelo que convierte texto japones en pronunciaciones en hiragana y en patrones de acento tonal por palabra, con informacion de inicio de frase acentual (`phraseStart`) y caida de tono (`accentType`). Se usa como lector de texto para el modelo de sintesis de voz chibi-tts dentro de chibi-runtime, sustituyendo a chibi-yomi.

Su relevancia practica es acotada pero concreta: permite ejecutar G2P y prediccion de pitch-accent para japones integramente en el navegador, sin dependencias de servidor, con un binario WASM de 3,89 MB y un modelo de 25,3 MB comprimido con XZ, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo binario propietario de Mecari; se infiere red neuronal, sin detalle publicado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en un unico fichero binario `.bin.xz`) |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propio de Mecari (`mecari_prons_pitch.bin.xz`, comprimido con XZ); runtime en WebAssembly (`mecari_wasm_wrapper.wasm`) + wrapper JS |
| Tamano del repo | 0,0 GB (segun Hugging Face; los ficheros suman ~29,3 MB) |
| Tarea | G2P (grafema a fonema) y prediccion de pitch-accent |
| Entorno de ejecucion | navegador (WebAssembly, embind) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo `mecari_prons_pitch.bin.xz`, ni el numero de parametros, ni el corpus de entrenamiento, ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado. Tampoco se especifica la composicion del dataset ni el numero de tokens de entrenamiento. Todo ello figura como no disponible.

Lo que si se describe es la interfaz de ejecucion: Mecari se compila a WebAssembly (`mecari_wasm_wrapper.wasm`, 3.898.491 bytes) y se expone mediante un script clasico (`mecari_wasm_wrapper.js`, 122.851 bytes) que define `loadMecariWasm`. El modelo se carga descomprimiendo el fichero XZ por trozos de 1 MiB con `StreamingXzDecompressor` y llamando a `engine.loadModelFromDecompressor("mecari_prons_pitch", decompressor)`. La inferencia se invoca con `engine.analyze("mecari_prons_pitch", texto)`, que devuelve `result.value.tokens`, una lista de tokens por palabra con `pronParts` (pronunciacion en hiragana), `phraseStart` (inicio de frase acentual) y `accentType` (mora tras la cual cae el tono; 0 si no hay caida, cuando `hasAccent` es verdadero). Los objetos devueltos son de embind y requieren `delete()` explicito.

Los artefactos provienen de la release `models-20261217` de google/mecari para el modelo, y del commit `00416d6` para el script y el WASM, tomados de la pagina de demostracion el 2026-12-20. Google no publica checksums de los dos ultimos, por lo que `SHA256SUMS.txt` recoge los del momento de la copia.

## Capacidades

- Conversion de texto japones a pronunciacion en hiragana por palabra (`pronParts`).
- Prediccion de acento tonal (pitch-accent) con `accentType` y `hasAccent`.
- Segmentacion en frases acentuales mediante `phraseStart`.
- Ejecucion integra en el navegador via WebAssembly, sin backend.
- Carga de modelo por streaming con descompresion XZ incremental.
- Verificacion de integridad mediante SHA-256 de los ficheros.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es un componente G2P especializado.
- Capacidad multilingue limitada al japones (`ja`).

## Casos de uso

- Sintesis de voz en navegador: alimentar un TTS japones como chibi-tts con pronunciaciones y acentos correctos sin enviar texto a un servidor, usando el WASM y el modelo cargados desde una revision fijada.
- Lectura asistida de texto japones: mostrar furigana o guias de pronunciacion generadas en cliente para articulos, subtitulos o interfaces, con `pronParts` por palabra.
- Correccion de acento en material didactico de japones: usar `accentType` y `phraseStart` para marcar patrones de pitch en frases de ejemplo y validar ejercicios de pronunciacion.
- Integracion en extensiones de navegador o aplicaciones offline: el binario WASM de 3,89 MB y el modelo de 25,3 MB permiten empaquetar la funcionalidad en una PWA o extension sin dependencias externas.
- Pipeline de doblaje o locucion automatizada: obtener la secuencia de moras y acentos antes de pasar el texto al motor TTS, reduciendo errores de entonacion en nombres propios y compuestos.
- Reproducibilidad en produccion: fijar una revision concreta en la URL (`/resolve/<revision>/...`) y comprobar el SHA-256 para garantizar que la pagina carga siempre los mismos artefactos, evitando roturas por cambios en la pagina de demo de Google.
- Evaluacion comparativa de G2P japones: usar la salida estructurada (`tokens`, `pronParts`, `phraseStart`, `accentType`) como referencia frente a otros sistemas G2P en tareas de lectura y acentuacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en cliente (navegador) mediante WebAssembly; no requiere GPU.
- Memoria: el modelo descomprimido y el heap WASM deben caber en memoria del navegador; el fichero comprimido pesa 25,3 MB y se procesa por trozos de 1 MiB, por lo que el pico de memoria depende del tamano descomprimido (no disponible).
- CPU: cualquier procesador moderno con soporte WebAssembly; no se publican cifras de latencia ni throughput.
- No aplica VRAM ni GPU dedicada (A100, H100, RTX 4090, etc.) porque el artefacto es un binario WASM para navegador.
- Opciones de despliegue: carga directa desde Hugging Face con `fetch` y `loadMecariWasm`, o copia de los ficheros en servidor propio manteniendo la misma estructura de rutas (`mecari_wasm_wrapper.js`, `mecari_wasm_wrapper.wasm`, `models/mecari_prons_pitch.bin.xz`).
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI: no es un modelo de lenguaje con pesos en safetensors o GGUF.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Distribucion |
|---|---|---|---|---|---|---|
| mecari-web (este repo) | G2P + pitch-accent en WASM | ja | no disponible | no disponible | Apache 2.0 | Hugging Face (copia fijada) + demo de Google |
| chibi-yomi | Lector previo usado en chibi-runtime | ja | no disponible | no disponible | no disponible | Hugging Face (simulacra-inc/chibi-yomi) |
| google/mecari (original) | G2P + pitch-accent en WASM | ja | no disponible | no disponible | Apache 2.0 | GitHub releases + pagina de demo |

La comparativa se limita a los artefactos citados en la model card; no se dispone de datos de parametros, contexto ni rendimiento de las alternativas.

## Limitaciones y advertencias

- No es una distribucion oficial de Mecari; Simulacra no esta afiliada a Google.
- La interfaz (`loadMecariWasm`, `MecariWebDemoEngine`, `StreamingXzDecompressor`, `analyze`) no esta documentada por Google como estable y puede cambiar en builds posteriores.
- Solo soporta japones; no hay capacidades multilingues.
- Los objetos devueltos por embind requieren `delete()` manual para evitar fugas de memoria en el heap WASM.
- Los checksums del script y del WASM no los publica Google; `SHA256SUMS.txt` refleja los ficheros tal como se tomaron el 2026-12-20.
- Se recomienda fijar una revision en la URL en lugar de `main` para evitar cambios inesperados.
- Los errores de lectura deben reportarse en google/mecari; los problemas de esta copia o de la integracion con chibi-tts, en chibi-runtime.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero los ficheros son de Google y no deben presentarse como distribucion oficial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura de vocabulario fuera del japones estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simulacra-inc/mecari-web
- Proyecto original google/mecari: https://github.com/google/mecari
- Release del modelo: https://github.com/google/mecari/releases/tag/models-20261217
- Commit del build WASM: https://github.com/google/mecari/commit/00416d6d72baf77b68d848cb88bb68dd93cab6fe
- Pagina de demostracion: https://google.github.io/mecari/
- Incidencias de Mecari: https://github.com/google/mecari/issues
- chibi-tts: https://huggingface.co/simulacra-inc/chibi-tts
- chibi-yomi: https://huggingface.co/simulacra-inc/chibi-yomi
- chibi-runtime: https://github.com/simulacra-inc/chibi-runtime
- Incidencias de chibi-runtime: https://github.com/simulacra-inc/chibi-runtime/issues
