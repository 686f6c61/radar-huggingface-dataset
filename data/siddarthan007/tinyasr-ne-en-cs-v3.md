# siddarthan007/TinyASR-ne-en-cs-v3

## Resumen

TinyASR-ne-en-cs-v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado por siddarthan007, orientado a la transcripción de audio en nepalí, inglés y, de forma destacada, conversaciones con cambio de código (code-switching) entre nepalí en escritura devanagari e inglés en alfabeto latino. El modelo está pensado para despliegue en el borde (edge), con un peso total de 35,95 MiB tras cuantización INT4-g64 y soporte de streaming con una latencia de ventana de 320 ms.

La arquitectura es un Zapformer-TDT causal de 64 millones de parámetros, entrenado con un proceso de QAT (quantization-aware training) en dos fases con auto-destilación. Ofrece tres modos de operación (ne, ne-Deva y en) con enmascaramiento estructural para evitar fugas de alfabeto entre idiomas. Su relevancia actual radica en que combina ASR multilingüe con code-switching, streaming de baja latencia y un tamaño apto para WASM y CPU sin GPU, algo poco común en modelos con soporte de nepalí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer-TDT (causal, streaming + contexto completo) |
| Parametros totales | 64M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de streaming de 320 ms) |
| Tipos de cuantizacion | INT4-g64 (QAT en dos fases con auto-destilacion); FP32 disponible en la comparativa interna |
| Idiomas soportados | ne (nepalí, devanagari), en (inglés, latino); modo mixto ne-en con code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (formato nativo tinyasr, 35,95 MiB); FP32 ~231 MiB en la auditoría comparativa |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zapformer-TDT (Token-and-Duration Transducer con bloques tipo Zapformer), de naturaleza causal, lo que permite tanto decodificación en contexto completo como streaming con ventana de 320 ms. El modelo se entrenó con un esquema de cuantización consciente del entrenamiento (QAT) en dos fases con auto-destilación, logrando comprimir los pesos de 231,32 MiB en FP32 a 35,95 MiB en INT4-g64 (6,4× de compresión) con una degradación de WER entre 0,16% y 0,59% según el benchmark.

El conjunto de evaluación y entrenamiento incluye corpus como PVSpeech, IndicVoices Nepali, Vaani, FLEURS ne_np, LibriSpeech, Svarah y varios conjuntos de code-switching (DOAIxILPRL-KU, Sailesh STEM, Samafiroz). Svarah se mantuvo estrictamente fuera del entrenamiento, validación, léxicos, hotwords y modelo de lenguaje para permitir una evaluación sin fuga. No se detalla el número exacto de tokens de entrenamiento ni la composición íntegra del dataset en la información disponible.

## Capacidades

- Transcripción de voz a texto en nepalí (devanagari), inglés y conversaciones con code-switching ne-en intra-frase.
- Normalización de dígitos y generación de puntuación en los tres modos.
- Modo estricto ne-Deva con 0,00% de fuga de alfabeto latino y modo en con 0,00% de fuga de devanagari (enmascaramiento estructural en la salida).
- Streaming ASR con ventana de 320 ms y decodificación en contexto completo.
- Decodificación beam search (beam=4) y greedy, con soporte de guardas anti-alucinación (`lost_text`) y fusión de haces O(1) mediante hashing FNV-1a.
- Gestión de vocabulario y hotwords mediante `ContextGraph` (hasta 256 frases con soporte de matras, halant, chandrabindu, anusvara y purnaviram).
- Post-procesado opcional de léxico/fonética (reglas en y ne_symspell) y packs de hotwords por dominio.
- Exportación a WASM (SIMD128, Relaxed-SIMD, MT-SIMD128, MT-Relaxed-SIMD) y runtime nativo en Rust (`tinyasr_vani`).

## Casos de uso

- **Atención al cliente en nepalí e inglés**: el modelo gestiona conversaciones mixtas con code-switching intra-frase y añade puntuación y dígitos normalizados, algo adecuado para centros de contacto bilingües en Nepal.
- **Subtitulado y transcripción en streaming**: con ventana de 320 ms y ~19,5× de tiempo real en CPU de 4 hilos (RTF 0,051), permite subtitular audio en directo en dispositivos sin GPU.
- **Aplicaciones web en el navegador**: los binarios WASM precompilados y el peso de 35,95 MiB facilitan ejecutar ASR local mediante WebAssembly sin enviar audio a la nube.
- **Dictado y notas de voz en dispositivos móviles o de borde**: el tamaño INT4 y la licencia Apache 2.0 permiten integrar el modelo en apps de notas de voz para hablantes de nepalí e inglés.
- **Procesado de audio de dominio técnico o educativo (STEM)**: los benchmarks de Sailesh STEM CS muestran un WER del 30,10% en code-switching, útil para transcripción de clases o contenidos técnicos bilingües.
- **Pipelines de datos con hotwords por dominio**: los packs `hotwords/*.txt` y el `ContextGraph` permiten mejorar el recall de términos específicos (nombres propios, entidades, jerga) en producción.
- **Sistemas con requisito anti-alucinación en silencio**: con 0/100 palabras alucinadas en clips de silencio y ruido en los tres modos, es adecuado para aplicaciones donde los falsos positivos en silencios son críticos.

## Benchmarks y rendimiento

### Resultados del modelo (35,95 MiB, `82df8aa`, beam=4)

| Benchmark | Modo | WER full-context | CER full-context | MER | SCR_en | Streaming 320 ms (WER / CER) |
|---|---|---:|---:|---:|---:|---:|
| PVSpeech (nepalí) | ne-Deva | 17,55% | 5,77% | 17,55% | 0,00% | — |
| IndicVoices Nepali Valid | ne-Deva | 25,92% | 10,78% | 25,94% | 0,00% | — |
| Vaani Nepali Benchmark | ne-Deva | 28,96% | 9,45% | 28,98% | 0,00% | 28,99% / 9,43% |
| FLEURS ne_np Test | ne-Deva | 31,16% | 12,03% | 31,18% | 61,69% | 31,19% / 12,00% |
| DOAIxILPRL-KU (NE-EN CS) | ne | 30,16% | 14,34% | 25,49% | 6,55% | 29,81% / 14,12% |
| Sailesh STEM CS Test | ne | 30,10% | 18,02% | 30,01% | 4,90% | 30,40% / 18,23% |
| Samafiroz CS Val | ne | 32,94% | 17,76% | 32,99% | 5,54% | — |
| Samafiroz CS Test | ne | 35,96% | 20,49% | 35,98% | 6,43% | — |
| LibriSpeech test-clean | en | 17,04% | 6,76% | 17,04% | 0,00% | — |
| Svarah Dev (held out) | en | 28,72% | 14,71% | 28,72% | 0,00% | 28,85% / 14,82% |
| Svarah Dev en modo CS | ne | 32,20% | 18,85% | 32,34% | 4,56% | — |

### Deriva FP32 vs INT4-g64 QAT

| Benchmark | Modo | FP32 Soup (231,32 MiB) | FP32 MBR (231,34 MiB) | INT4-g64 QAT (35,95 MiB) | Δ INT4 vs FP32 Soup |
|---|---|---:|---:|---:|---:|
| doai_ku_eval | ne | 29,71% | 29,68% | 30,16% | +0,45% |
| vaani_benchmark | ne-Deva | 28,39% | 28,36% | 28,96% | +0,57% |
| fleurs_ne | ne-Deva | 30,57% | 30,72% | 31,16% | +0,59% |
| svarah_dev | en | 28,88% | 28,94% | 28,72% | -0,16% |
| sailesh_cs_test | ne | 29,86% | 29,81% | 30,10% | +0,24% |

### Rendimiento CPU (4 hilos, `tinyasr_vani` vs upstream)

| Suite | Modo | Upstream `82df8aa` | `tinyasr_vani` | Speedup | Δ WER |
|---|---|---:|---:|---:|---:|
| fleurs_ne_200_full_4t | ne-Deva | 19,51× | 20,21× | +3,45% | +0,00 |
| doai_ku_100_full_4t | ne | 20,53× | 21,70× | +5,40% | +0,00 |
| svarah_200_full_4t | en | 18,17× | 18,87× | +3,73% | +0,00 |
| fleurs_ne_50_stream_4t | ne-Deva | 1,49× | 1,52× | +2,29% | +0,00 |

## Requisitos de hardware

- **VRAM/RAM de inferencia**: el modelo en INT4-g64 ocupa 35,95 MiB, por lo que funciona íntegramente en CPU y cabe en cualquier dispositivo tipo Raspberry Pi o navegador mediante WASM.
- **GPU**: no se requiere GPU; el benchmark oficial se ejecuta en CPU de 4 hilos sin contención. No se han publicado datos de inferencia en GPU.
- **Consumer GPU**: cabe holgadamente en cualquier GPU consumer, aunque el uso previsto es CPU; no hay benchmarks de GPU en la información disponible.
- **Opciones de despliegue**: runtime nativo Rust `tinyasr` (`tinyasr_vani`, fork incluido), binarios WASM precompilados (SIMD128, Relaxed-SIMD, MT-SIMD128, MT-Relaxed-SIMD) y formato `.tzf.gz`.
- **Latencia y throughput**: RTF = 0,051 en CPU de 4 hilos (≈19,5× tiempo real; hasta 21,70× en `tinyasr_vani` para ne), streaming con ventana de 320 ms a 1,49-1,52× tiempo real.
- **Extras opcionales**: post-procesado de léxico con coste de 0,10-0,14 ms por enunciado.

## Comparativa con modelos similares

| Modelo | Tamaño | Streaming + Puntuación + Dígitos | FLEURS ne_np WER / CER | IndicVoices ne WER | LibriSpeech test-clean |
|---|---:|:---:|---:|---:|---:|
| TinyASR-ne-en-cs-v3 (este) | 35,95 MiB | Sí (320 ms) | 31,16% / 12,03% | 25,92% (10,78% CER) | 17,04% |
| TinyASR-ne-en-cs-v2 | 35,8 MiB | Sí | 31,80% / 13,99% | — | 23,77% |
| udgamlabs/shruti-nepali (Cactus Whistle) | 29,7 MB | No | 42,2-46,0% / 24,94% | 27,1% | 6,01% |

Frente a la versión anterior (v2), la v3 mejora FLEURS ne_np y LibriSpeech (de 23,77% a 17,04% en test-clean) manteniendo un tamaño casi idéntico. Frente a shruti-nepali, la v3 ofrece streaming, puntuación y dígitos, y mejores resultados en FLEURS ne_np e IndicVoices, aunque shruti-nepali obtiene un WER notablemente menor en LibriSpeech (6,01% frente a 17,04%).

## Limitaciones y advertencias

- **Idiomas cubiertos**: solo nepalí e inglés; no se garantiza el rendimiento en otros idiomas del subcontinente ni en variedades dialectales no representadas en el corpus.
- **WER en code-switching**: los WER de los conjuntos CS (30-36%) son superiores a los de nepalí puro en benchmarks más limpios (17,55% en PVSpeech), por lo que en producción con mucho code-switching los errores serán más frecuentes.
- **Alucinación**: la auditoría reporta 0/100 palabras alucinadas en silencio y ruido, pero no se han publicado resultados en condiciones de audio degradado o fuera de dominio; el riesgo de alucinación en entradas ambiguas no está cuantificado.
- **Fugas de alfabeto**: los modos ne-Deva y en tienen 0,00% de fuga por enmascaramiento; sin embargo, el modo ne (CS) muestra SCR_en del 6,55% en DOAIxILPRL-KU y 4,90% en Sailesh STEM, lo que refleja la naturaleza del code-switching y no un fallo, pero conviene verificarlo según el caso de uso.
- **Licencia**: Apache 2.0 permite uso comercial, aunque se recomienda revisar los términos de los conjuntos de datos empleados (PVSpeech, IndicVoices, FLEURS, Svarah, LibriSpeech) si se redistribuyen datos derivados.
- **Formato de pesos**: `.tzf.gz` es un formato propietario del runtime `tinyasr`; no es directamente compatible con vLLM, llama.cpp u Ollama, lo que limita las integraciones estándar.
- **Tamaño y contexto**: el modelo es pequeño (64M parámetros), por lo que su rendimiento en inglés general y acentos fuera de los conjuntos evaluados puede degradarse; no se exponen datos de contexto de entrenamiento ni de cobertura accentual más allá de las benchmarks citadas.
- **Madurez del repositorio**: el modelo tiene 0 descargas y 0 likes, y fue creado el mismo día del análisis; la verificación independiente por terceros es nula.

## Enlaces

- Hugging Face: https://huggingface.co/siddarthan007/TinyASR-ne-en-cs-v3
- Runtime `tinyasr_vani` y binarios WASM: incluidos en el repositorio del modelo (`runtime/tinyasr_vani/`)
- Exras de post-procesado y hotwords: `extras/nepal_cs_postproc.py`, `extras/v3_nepal_lexicon.json.gz`, `hotwords/*.txt` (en el repositorio del modelo)
- Modelo comparable: udgamlabs/shruti-nepali (Cactus Whistle), referencia mencionada en la model card (no se proporciona enlace directo)
- Papers, demos y blogs externos: no disponibles en la información proporcionada.
