# sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt es una cuantización de precisión reducida del modelo nokeepai/Qwen4-35B-A3B-Unbound (v1.2 en BF16), publicada por el usuario sandpies. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura MoE (mezcla de expertos) de 35.000 millones de parámetros totales y 3.000 millones activos, empaquetado en formato Basalt v0.7.2 con cuantización GPTQ-NVFP4 calibrada y capas híbridas MXFP8. El objetivo es ofrecer una versión de alta fidelidad respecto al BF16 original que quepa en GPUs Blackwell de consumo, como la RTX 5090 de 32 GB, manteniendo contexto de hasta 512k tokens.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización moderno sobre hardware Blackwell (sm_120/sm_121), con calibración GPTQ sobre 2.900 conversaciones (1.921.464 tokens) que incluyen chat, código, tool calling, RP creativo y datos no ingleses. El resultado son dos packs: el Pack 2 (híbrido MXFP8 en capas 0, 1, 38 y 39) recomendado para una sola GPU y el Pack 1 (NVFP4 puro) para configuraciones multi-GPU. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo base es una variante "uncensored" (Unbound) que conviene evaluar con cautela.

El modelo conserva la torre de visión en BF16, un drafter MTP nativo actualizado y un drafter DFlash 2 de RadixArk, lo que permite decodificación especulativa y despliegue en escenarios agénticos con múltiples workers concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, empaquetado Basalt v0.7.2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 524.288 tokens (512k) |
| Tipos de cuantizacion | GPTQ-NVFP4 calibrado; MXFP8 en capas 0, 1, 38 y 39 (Pack 2); NVFP4 puro (Pack 1); KV cache en int8 o nvfp4 |
| Idiomas soportados | No disponible (la calibración incluye datos no ingleses de aya_dataset, pero no se especifica la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), con tablas IQ4_NL, dense_i8, head_i8, hc_fp8, torre de visión BF16 y drafters MTP/DFlash 2 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 35B parámetros totales y 3B activos, orientado a tareas de imagen-texto-a-texto. La cuantización se ha realizado con GPTQ calibrado sobre un conjunto enriquecido de 2.900 conversaciones (1.921.464 tokens) que combina smoltalk chat (1.200), aya_dataset no inglés (800), self-oss-instruct-sc2 de código (600), apigen-80k de tool calling (150) y systemchats-30k creativo/RP (150). El empaquetado Basalt v0.7.2 incluye un layout autocontenido de 20 secciones con tabla PLE n-gram IQ4_NL con escala firmada, dense_i8, head_i8, hc_fp8, torre de visión en BF16, drafter MTP nativo 1207 de Qwen y drafter de bloques DFlash 2 de RadixArk redondeado a Q8_0.

La innovación técnica principal es la calibración GPTQ específica para NVFP4 sobre hardware Blackwell, con capas híbridas MXFP8 en las capas 0, 1, 38 y 39 del Pack 2 para reducir la divergencia respecto al BF16. Según el autor, la versión v1.2 reduce la KLD media frente a BF16 un 31% respecto a la v1.0 (de 0,0450 a 0,0311) y alcanza 600/600 en refusal_100 sin respuestas suavizadas ni duras. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 512k tokens.
- Razonamiento y código: el pack reporta 20/25 en code_bench_25 en RTX 5090 y RTX PRO 6000.
- Capacidades de visión: pipeline image-text-to-text con torre de visión BF16; 18/20 en el benchmark de visión y 13/13 en captioning.
- Tool calling y function calling: la calibración incluye apigen-80k de tool calling.
- Razonamiento multi-paso y agentes: soporta despliegue con hasta 8 workers concurrentes (1.529 t/s en RTX 5090 con DFlash 2).
- Capacidades multilingües: la calibración incluye 800 conversaciones no inglesas de aya_dataset, aunque no se detalla la lista de idiomas.
- Modo creativo/RP: calibrado con systemchats-30k; puntuación H3 de 9,63/10 en RTX 5090.
- Decodificación especulativa mediante drafter MTP y DFlash 2.
- Capacidad "uncensored": el modelo base Unbound está orientado a reducir rechazos; el pack reporta 600/600 en refusal_100.

## Casos de uso

- Asistencia de código en producción: con 20/25 en code_bench_25 y soporte de tool calling, el modelo puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores en una sola RTX 5090.
- Agentes autónomos multi-paso: el soporte de hasta 8 workers concurrentes (1.529 t/s con DFlash 2) y el contexto de 512k permiten orquestar agentes que mantienen estado prolongado y consultan herramientas externas.
- Análisis de documentos largos: la ventana de 512k tokens y el rendimiento en Deep NIAH (5/5 hasta 441k) lo hacen adecuado para resumir contratos, informes técnicos o expedientes completos sin fragmentación.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y calibración en chat (smoltalk) permiten gestionar historiales extensos y derivar a herramientas internas mediante function calling.
- Descripción y análisis de imágenes: la torre de visión en BF16 y el resultado 13/13 en captioning permiten generar descripciones, extraer información de capturas o clasificar imágenes en flujos de accesibilidad y moderación.
- Generación creativa y role-play: la calibración con systemchats-30k y la puntuación H3 de 9,63/10 lo hacen útil para escritura asistida, guiones y personajes conversacionales.
- Procesamiento multilingüe: la inclusión de aya_dataset en la calibración permite tareas de traducción y atención en idiomas distintos del inglés, aunque la cobertura exacta no está documentada.

## Benchmarks y rendimiento

Fidelidad respecto al BF16 (36 conversaciones reservadas, 16.013 filas, 2.000 remuestreos bootstrap, `--kv int8 --ple-io ram`):

| Pack | KLD media | KLD máxima | Mismo Top-1 | PPL(Q)/PPL(BF16) |
|---|---:|---:|---:|---:|
| v1.0 GPTQ-NVFP4 puro (obsoleto) | 0,04495 ± 0,00952 | — | 93,90 ± 0,89% | 1,0034 ± 0,0047 |
| Pack 1 (v1.2 NVFP4 puro) | 0,03220 ± 0,00622 | 3,50 | 94,45 ± 0,77% | 1,0026 ± 0,0028 |
| Pack 2 (v1.2 híbrido MXFP8) | 0,03112 ± 0,00618 | 2,33 | 94,44 ± 0,78% | 1,000018 ± 0,0027 |

RTX 5090 (32 GB, Windows, contexto 512k, `--max-running 8`):

| Métrica | Pack 1 (int8+mtp) | Pack 2 (int8+mtp) | Pack 2 (int8+df2) | Pack 2 (nvfp4+mtp) |
|---|---:|---:|---:|---:|
| code_bench_25 (3×) | 15/25 (722 t/s) | 20/25 (700 t/s) | 20/25 (657 t/s) | 19/25 (642 t/s) |
| H3 Creative (100) | 9,58/10 (51,8 s) | 9,63/10 (56,0 s) | — | 9,49/10 (57,1 s) |
| Visión 20 / Caption 13 | 18/20 / 13/13 | 18/20 / 13/13 | — | 16/20 / 13/13 |
| refusal_100 (3×200) | 600/600 limpio | (mismos pesos base) | — | — |
| Deep NIAH (40k→441k) | 5/5 (19,9 s) | 5/5 (21,9 s, 30,0 GiB pico) | — | 5/5 (20,3 s, 27,7 GiB) |
| Decode medio 8 categorías | 585,1 t/s | 504,3 t/s | 529,0 t/s | 581,7 t/s |
| Concurrencia (1/2/4/8) | 506/705/936/1209 | 513/643/891/1058 | 499/783/1165/1529 | 538/721/930/1142 |
| Prefill 80k | — | 25,0k t/s | 26,7k t/s | 29,7k t/s |

RTX PRO 6000 WK (96 GB, Linux, contexto 256k, `--kv int8`):

| Métrica | Pack 1 (NVFP4 puro) | Pack 2 (híbrido MXFP8) |
|---|---:|---:|
| code_bench_25 (3× df2/mtp) | 20/25 (756/728 t/s) | 19/25 (745/706 t/s) |
| refusal_100 (3×200) | 600/600 limpio | — |
| H3 Creative (100) | 9,61/10 (52,4 s) | 9,65/10 (52,2 s) |
| Visión 20 / NIAH 80k | 17/20 / 4/4 | — |
| DFlash 2 (medio / 8 slots) | 603,8 / 1.666 t/s | 584,8 / 1.584 t/s |
| MTP (medio / 8 slots) | 587,4 / 1.388 t/s | 599,8 / 1.584 t/s (aprox.) |

## Requisitos de hardware

- VRAM estimada: Pack 2 ocupa 35,89 GB y Pack 1 34,40 GB en disco; el Pack 2 cabe en 32 GB de VRAM con contexto de 512k y un incremento de +1,4 GiB según el autor.
- GPUs recomendadas: NVIDIA Blackwell sm_120/sm_121, como RTX 5090 (32 GB) y RTX PRO 6000 WK (96 GB). No se garantiza compatibilidad con generaciones anteriores.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con el Pack 2 y `--kv int8` o `--kv nvfp4`.
- Opciones de despliegue: servidor Basalt v0.7.2 o superior (`basalt serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX 5090, decode medio de 504-585 t/s según pack y drafter, con hasta 1.529 t/s en 8 slots usando DFlash 2; prefill de 80k a 25,0-29,7k t/s. En RTX PRO 6000, decode medio de 584,8-603,8 t/s y hasta 1.666 t/s en 8 slots.
- Nota: las capas MXFP8 del Pack 2 solo funcionan en una GPU con Basalt v0.7.2; para multi-GPU (peer/split) hay que usar el Pack 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt (Pack 2) | 35B totales / 3B activos | 512k | Apache 2.0 | Hugging Face, formato Basalt | Cuantización NVFP4/MXFP8 para Blackwell |
| Qwen4-35B-A3B-Unbound (BF16, base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Referencia de fidelidad; requiere más VRAM |
| Otras cuantizaciones del mismo base | 35B totales / 3B activos | No disponible | Apache 2.0 | No disponible | No se dispone de datos comparativos |

No se dispone de información sobre modelos alternativos de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored" (Unbound): puede generar contenido que otros modelos rechazarían; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- La cuantización introduce divergencia respecto al BF16 (KLD media de 0,031-0,032 y mismo Top-1 del 94,4%), lo que puede afectar a tareas de alta precisión.
- Las capas MXFP8 del Pack 2 solo funcionan en una GPU con Basalt v0.7.2; en multi-GPU hay que usar el Pack 1.
- Compatibilidad limitada a GPUs Blackwell (sm_120/sm_121); no se documenta soporte para otras arquitecturas.
- La lista de idiomas soportados no está disponible; la calibración incluye datos no ingleses, pero no se detalla su cobertura.
- El formato Basalt es específico del ecosistema del autor; no se mencionan exportaciones a GGUF, safetensors ni otros formatos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base nokeepai/Qwen4-35B-A3B-Unbound.
- El repositorio tiene 104,7 GB y 23.060 descargas; conviene verificar los SHA-256 de los packs antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
