# samcharles93/Agnes-3.1-Flash-MCF

## Resumen

Agnes-3.1-Flash-MCF es una compilación cuantizada en precisión mixta del modelo Agnes-3.1-Flash, publicada por el usuario samcharles93 en el formato contenedor MCF (Model Container Format) del runtime Mantle. El modelo base, Agnes-AI/Agnes-3.1-Flash, es un transformer híbrido con mezcla de expertos (MoE) de aproximadamente 42.000 millones de parámetros totales y unos 4.400 millones activos, más una tabla n-gram PLE de 20.000 millones de parámetros que se mapea desde disco sin ocupar VRAM.

La compilación emplea cuantización de 4 bits con bloques de 32 y escalas en 8 bits (`nq4-32-q8-plenq4`), y se distribuye como un único fichero de 37,09 GiB con verificación de integridad BLAKE3. Según el autor, es una compilación inicial de redondeo al más cercano (RTN), previa a una barrida de calibración Hessiana, y está pensada para ejecutar un modelo MoE multimodal de ~42B activando solo ~4,4B de parámetros en GPU de 4 GiB, derivando los expertos MoE a memoria del host.

Su relevancia radica en que demuestra una arquitectura híbrida de atención lineal (Gated DeltaNet) más atención dispersa (QSA) escalada a 48 capas con bloques recurrentes compartidos en pesos, y en que publica mediciones de rendimiento reales en una RTX 3050 Laptop de 4 GiB junto a su comparación con Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 3:1 Gated DeltaNet + QSA (atención dispersa) con 4-stream hyper-connections, 48 capas de decodificador (36 DeltaNet + 12 QSA) |
| Parametros totales | ~42B de LM + ~20B de tabla PLE (n-gram, 128 shards, capa 2) |
| Parametros activos | ~4,4B |
| Longitud de contexto | 1.048,6k tokens máximos; 114,7k con auto-QSA ajustado en GPU de 4 GiB |
| Tipos de cuantizacion | nq4-32-q8-plenq4 (4 bits, bloque 32, escalas q8); el autor anuncia packs tc3-64 y tc2-64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (`aligned64`), fichero único de 37,09 GiB (`39.824.538.744` bytes) con raíz Merkle BLAKE3 `integrity.v1` |

## Arquitectura y entrenamiento

El modelo comparte la arquitectura híbrida exacta de Qwen4-35B-A3B: combinación 3:1 de Gated DeltaNet (atención de estado lineal) y QSA (atención dispersa, con `indexer_head_dim = 128`, 4 cabezas de indexador, 1 KV y presupuesto 2.048). El bloque MoE tiene 256 expertos enrutados con top-8 más un experto compartido con puerta siempre activo, y el contexto se gestiona mediante auto-QSA SpeCache. Adicionalmente incorpora 4-stream hyper-connections (`hc_count = 4`, `hc_lowrank = 256`), una tabla n-gram PLE de 128 shards en la capa 2, 1 capa de MTP (multi-token prediction) y un codificador visual de 27 capas para entrada de imagen y texto.

Agnes-3.1-Flash escala la arquitectura a 48 capas de decodificador mediante un bloque recurrente de 4 capas compartido en pesos 3 veces a lo largo de las capas 16 a 27 (192 tensores deduplicados). El contenedor se cuantizó a partir de una base MCF BF16 deduplicada de 105,87 GiB, verificada con un error relativo L2 máximo de `3,180e-5` en la peor capa y una deriva de logits top-16 de `5,436e-4` frente a PyTorch en float32 en las 48 capas. Según el autor, la compilación publicada es RTN inicial; una versión calibrada con Hessiana/importancia y packs más compactos están pendientes de publicación.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados.
- Razonamiento: el autor etiqueta el modelo como `reasoning`, con etiquetas think soportadas.
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`) mediante el codificador visual de 27 capas.
- MoE de 256 expertos enrutados (top-8) más experto compartido, con enrutamiento de expertos a host para reducir VRAM.
- Contexto largo de hasta 1.048,6k tokens con atención dispersa QSA y caché SpeCache sin pérdida de velocidad de decodificación (según el autor).
- Decodificación especulativa mediante capa MTP (1,64 tokens/paso, 63,9 % de aceptación medida en el benchmark).
- Capacidades de agente y tool calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 114,7k tokens de contexto efectivo en una GPU de 4 GiB y hasta 1.048,6k en configuraciones mayores, el modelo puede mantener conversaciones multi-turno que arrastren historial extenso y documentos de soporte sin reentrenamiento.
- Procesamiento de documentos e imágenes: el pipeline `image-text-to-text` permite extraer y resumir información de capturas, formularios o documentos escaneados en un solo paso, combinando el codificador visual con el decodificador MoE.
- Asistente con razonamiento de cadena larga: con etiquetas think y decodificación especulativa MTP, es apto para tareas que requieren pasos intermedios explícitos antes de la respuesta final.
- Prototipado en portátiles con GPU limitada: con ~2,94 GiB de pesos activos en GPU de 4 GiB y 20,3 GiB de expertos en memoria host, permite probar un modelo de ~42B en hardware de consumo, con 24,8 tok/s de decodificación medida en una RTX 3050 Laptop.
- Inferencia sobre contextos extensos en una sola máquina: el benchmark muestra que pasar de 2k a 65k de contexto añade solo 80 MiB de VRAM y mantiene 24,8 tok/s, lo que lo hace viable para análisis de repositorios o corpus largos.
- Evaluación comparativa de arquitecturas híbridas: la publicación de métricas frente a Qwen4-35B-A3B en el mismo binario y máquina sirve como referencia para decisiones de despliegue entre ambos modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica mediciones de rendimiento de inferencia frente a Qwen4-35B-A3B (Mantle v1273, CUDA, caché KV q8, RTX 3050 Laptop 4 GiB, Intel Core i5-12500H):

| Carga de trabajo | Modelo | VRAM | MoE en host | Prompt (tok/s) | Decode (tok/s) | Notas |
|---|---|---|---:|---:|---:|---|
| Default (`-n 128`) | Agnes-3.1-Flash (48L) | 3,34 / 3,7 GiB | 20,30 GiB | 388,9 | 24,8 (pico 25,3) | Plantilla añade 2 turnos de sistema (~270 tok) |
| Default (`-n 128`) | Qwen4-35B-A3B (40L) | 2,98 / 3,7 GiB | 16,91 GiB | 117,3 | 26,6 (pico 27,8) | Prompt más corto (~18 tok) |
| `chat-2k` caliente (`-c 4096 -n 64`) | Agnes-3.1-Flash (48L) | 3,34 / 3,7 GiB | 20,30 GiB | 171,5 | 26,4 (pico 26,9) | 3.688 tok en caché + 88 de turno; TTFT 513,2 ms |
| `chat-2k` caliente (`-c 4096 -n 64`) | Qwen4-35B-A3B (40L) | 2,99 / 3,7 GiB | 16,91 GiB | 203,6 | 30,1 (pico 30,4) | 3.448 tok en caché + 88 de turno; TTFT 432,2 ms |
| Contexto largo (`-c 65536 -n 128`) | Agnes-3.1-Flash (48L) | 3,42 / 3,7 GiB | 20,30 GiB | 266,2 | 24,8 (pico 25,5) | Auto-QSA SpeCache (`proxy_steps=0`) |
| Contexto largo (`-c 65536 -n 128`) | Qwen4-35B-A3B (40L) | 3,05 / 3,7 GiB | 16,91 GiB | 119,3 | 30,3 (pico 30,4) | Auto-QSA SpeCache (`proxy_steps=0`) |
| MTP (`--mtp -n 128`) | Agnes-3.1-Flash (48L) | 3,52 / 3,7 GiB | 20,30 GiB | 269,7 | 21,7 (pico 22,3) | 1,64 tok/paso, 63,9 % de aceptación (99/155) |
| MTP (`--mtp -n 128`) | Qwen4-35B-A3B (40L) | 3,39 / 3,7 GiB | 16,91 GiB | 108,5 | 31,0 (pico 31,8) | 1,81 tok/paso, 81,4 % de aceptación (114/140) |

El autor destaca que en la carga caliente `chat-2k` de prefijo de 88 tokens, Agnes-3.1-Flash alcanza el 87,7 % del decode (26,4 frente a 30,1 tok/s) y el 84,2 % del prompt (171,5 frente a 203,6 tok/s) de Qwen4-35B-A3B, en línea con la ratio de capas 40/48 = 83,3 %.

## Requisitos de hardware

- VRAM de pesos activos: 2,94 GiB (1.357 tensores) en GPU de 4 GiB; el bloque troncal denso, `lm_head` y caché KV permanecen en tarjeta.
- Expertos MoE enrutados desde host: 20,30 GiB de RAM (48/48 capas MoE).
- Tabla PLE en mmap sin copia: 10,73 GiB en disco, 0 GiB de VRAM.
- Fichero MCF completo: 37,09 GiB en almacenamiento (NVMe recomendado por el acceso aleatorio a expertos y PLE).
- Cabe en GPU de consumo: benchmark validado en RTX 3050 Laptop de 4 GiB. Para una GPU de 8-16 GiB, el autor anuncia próximos packs de 3 y 2 bits (`tc3-64`, `tc2-64`) pensados para GPUs de 12-16 GB.
- Despliegue: runtime Mantle (librería `mantle`, formato MCF). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput medidos (RTX 3050 Laptop 4 GiB, i5-12500H, Mantle v1273): 24,8 tok/s de decodificación por defecto; 26,4 tok/s y TTFT de 513,2 ms en `chat-2k` caliente; 24,8 tok/s con contexto de 65k; 21,7 tok/s con MTP activado.

## Comparativa con modelos similares

| Propiedad | Agnes-3.1-Flash (nq4-32-q8-plenq4) | Qwen4-35B-A3B (nq4-32-q8-plenq4) |
|---|---|---|
| Capas de decodificador | 48 (36 DeltaNet + 12 QSA; capas 16-27 compartidas 3×4) | 40 (30 DeltaNet + 10 QSA) |
| Parámetros LM activos / totales | ~4,4B / ~42B (+20B PLE) | ~3B / ~35B (+20B PLE) |
| Dimensión de cabeza del indexador QSA | 128 (4 cabezas, 1 KV, presupuesto 2.048) | 256 (4 cabezas, 1 KV, presupuesto 2.048) |
| Tamaño del fichero MCF | 37,09 GiB (`39.824.538.744` B) | 33,35 GiB (`35.812.424.672` B) |
| Pesos activos en GPU (tarjeta de 4 GiB) | 2,94 GiB (1.357 tensores) | 2,54 GiB |
| Expertos MoE enrutados a host | 20,30 GiB (48/48 capas MoE) | 16,91 GiB (40/40 capas MoE) |
| Tabla PLE en mmap | 10,73 GiB (0 GiB de VRAM) | 10,73 GiB (0 GiB de VRAM) |
| Contexto auto-QSA ajustado (4 GiB) | 114,7k / 1.048,6k | 131k+ / 1.048,6k |
| Decode `chat-2k` (tok/s) | 26,4 | 30,1 |
| Prompt `chat-2k` (tok/s) | 171,5 | 203,6 |
| Licencia | Apache 2.0 | no disponible |
| Multimodalidad | pipeline image-text-to-text (codificador visual de 27 capas) | no disponible |

No hay terceros modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- La compilación publicada es una cuantización inicial de redondeo al más cercano (RTN), sin calibración Hessiana ni por importancia; el propio autor advierte de picos de KL en la cola que se corregirán en la versión calibrada.
- Los expertos MoE (20,30 GiB) y la tabla PLE (10,73 GiB) residen en memoria RAM y almacenamiento respectivamente, por lo que la velocidad depende del ancho de banda de RAM y de la latencia de NVMe.
- Requiere 37,09 GiB de almacenamiento y al menos ~34 GiB de RAM libre para el fichero más expertos en host.
- El modelo solo es ejecutable con el runtime Mantle; no se documentan conversores a GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI.
- El contenedor tiene 0 descargas y 0 likes y se publicó el 2027-01-01, sin comunidad ni validación externa documentada.
- Los idiomas soportados no están declarados; la evaluación multilingüe es desconocida.
- El autor no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), solo rendimiento de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero las obligaciones de atribución aplican al modelo base Agnes-AI/Agnes-3.1-Flash y a esta compilación; verificar los términos del upstream.
- Riesgo de alucinación no cuantificado en la información disponible; el uso en producción debería venir acompañado de validación propia.
- Las mediciones de contexto largo (114,7k) corresponden a un ajuste automático para GPU de 4 GiB; el máximo de 1.048,6k depende de hardware y runtime no especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samcharles93/Agnes-3.1-Flash-MCF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash (commit `1dee682a8f3fd044fe6fc58c4306cb39124db1e5`)
- Comparativa Qwen4-35B-A3B (MCF): https://huggingface.co/samcharles93/Qwen4-35B-A3B-MCF
- Repositorio Mantle: https://github.com/samcharles93/mantle
- Especificación del Model Container Format (MCF): https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
