# unifiedenergy11/PhaseQwen4-35B-A3B

## Resumen

PhaseQwen4-35B-A3B es una edición "Phase-Aware" y "Lattice-Hardened" del modelo Qwen4-35B-A3B en cuantización Q4_K_M, publicada por el usuario unifiedenergy11 bajo licencia Apache 2.0. Se distribuye como un GGUF de tres shards (32.9 GB en total) acompañado de adaptadores LoRA en formato GGUF, un parche de llama.cpp con soporte Vulkan/CPU/CUDA, un script de orquestación multiagente (`.phasepkt`) y un informe técnico con recibo SHA-256 verificable. El objetivo declarado es reducir drásticamente la memoria de la caché KV e indexador QSA para permitir contextos de 1.048.576 tokens en GPU de consumo, manteniendo la calidad del modelo base.

Según la model card, el modelo alcanza contextos de 1M tokens con entre 1,59 y 2,45 GiB de VRAM total de KV+Indexer (frente a 25 GiB en FP16), un 100 % de recuperación en pruebas de aguja a 60K tokens con 1,125 a 1,69 bits por elemento, y soporte de 16 turnos consecutivos de tool calling agéntico sin gramáticas GBNF. El shard 2 (26,07 GB, con los 256 expertos MoE enrutados) es byte a byte idéntico al Qwen4 original; los cambios se concentran en el shard 3 (4,56 GB) y en el indexador compacto.

La relevancia de esta publicación radica en que propone una vía para ejecutar modelos MoE de 35B con contexto de un millón de tokens en hardware local sin sacrificar el banco de conocimiento del modelo base, además de mecanismos de transferencia de estado entre agentes sin volver a hacer prefill.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención QSA (Qwen4exp) y capas Full-Attention en blk.3, 7, 11, 15, 19, 23, 27, 31, 35, 39; parche PhaseAttn (indexador QSA compacto con kpool=4, anillo F16 de 4.096 filas, rotación Walsh-Hadamard H64 y red E8 Conway-Sloane) |
| Parámetros totales | 35B (denominación del modelo; el recuento no está verificado y no se infiere el tamaño de los pesos a partir de él) |
| Parámetros activos | No disponible (la model card indica 256 expertos MoE enrutados en el shard 2, sin detallar los activos) |
| Longitud de contexto | 1.048.576 tokens (1M) según la model card; validado en pruebas de hasta 60K tokens de aguja y 42K de tool calling multi-turno |
| Tipos de cuantización | Q4_K_M (base); modos declarados `phase_q2/e8 + q8_0` y `phase_e8/e8 + q4_0`; cuantizaciones de KV/Indexer en f16, q8_0, q4_0 y variantes phase_q2/e8 y phase_e8/e8 (1,125 a 1,69 bits por elemento) |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards, repositorio de 32,9 GB), adaptadores LoRA GGUF (`--lora`, 13,13 MB y 10,0 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-Q4_K_M, un transformer MoE con 256 expertos enrutados y diez capas de atención completa QSA concentradas en el shard 3. Sobre esa base, el autor introduce un indexador QSA compacto que conserva únicamente las claves agrupadas (`(kv_size / 4 + 512) x 128`) más un anillo F16 de 4.096 filas (10 MiB), eliminando el 87,5 % del VRAM del indexador que el diseño original desperdicia con claves sin agrupar y relleno de ceros. Con ello, la memoria total de KV más indexador a 1M de contexto baja de 25 GiB en FP16 a 2,45 GiB con `phase_q2/e8 + q8_0` y a 1,59 GiB con `phase_e8/e8 + q4_0`, manteniendo paridad bit-exacta en WikiText-2 a 32K (6,6228 en ambos casos).

Además, se entrenó un PhaseLoRA de rango 32 con Straight-Through Estimator que replica la rotación H64 de llama.cpp en K y V y la red E8 de 240 raíces sobre 8.192 tokens diversos (split de entrenamiento de Salesforce/wikitext, código, multi-aguja y JSON), y se integró en los 60 tensores de atención del shard 3 sin tocar el shard 2. Se publica también como adaptador `--lora` independiente. La model card describe además un parche v5 de llama.cpp que preserva la caché KV y los slots DeltaNet en caliente cuando un adaptador solo modifica `attn_q` y `attn_output`, lo que habilita el traspaso de memoria entre agentes mediante archivos `.phasepkt` con sellado SHA-256.

## Capacidades

- Generación de texto y razonamiento en contextos muy largos (hasta 1M tokens declarados).
- Tool calling y function calling con esquemas JSON estrictos (7/7 JSON y 16/16 ARGS con el modo de mayor cuantización en la prueba de 16 turnos).
- Razonamiento agéntico multi-turno: 16 turnos secuenciales sobre 42.254 tokens sin gramáticas GBNF.
- Recuperación de agujas ("needle in a haystack") a 60K y 32K tokens con 10/10 y 100 % de acierto.
- Capacidad multilingüe declarada (etiqueta `multilingual`).
- Transferencia de estado entre agentes (`.phasepkt`) con reutilización de caché KV y verificación SHA-256.
- Hot-swap de adaptadores LoRA en `llama-server` sin rehacer prefill cuando el adaptador solo toca `attn_q` y `attn_output`.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno de larga duración con historial extenso gracias a los 1M tokens de contexto, manteniendo la caché KV en menos de 2,5 GiB en GPU de consumo.
- Agentes de auditoría de seguridad: 16 turnos consecutivos con siete esquemas JSON estrictos y salto de entidades; el modelo resolvió 22/22 saltos en el modo `phase_q2/e8`.
- Generación de código en producción: integración en pipelines de CI/CD mediante tool calling con esquemas JSON validados, sin gramáticas externas.
- Análisis de documentación extensa: recuperación de datos enterrados en archivos de décenas de miles de tokens (100 % de acierto en 60K con 10 claves disjuntas).
- Orquestación multiagente en local: traspaso de memoria entre agentes especialistas con `.phasepkt` (267 MB de estado frente a 781 MB en FP16), evitando rehacer el prefill de 31.998 tokens (10,05x más rápido según la model card).
- Inferencia en GPU de consumo: ejecución de un MoE de 35B con 1M de contexto en hardware AMD (Radeon 8060S, Vulkan 1.4) a 39-43 tokens por segundo, con soporte también en CPU y CUDA.
- Evaluación de investigación sobre atención de largo alcance: reproducción de experimentos de compresión de KV, cuantización por red E8 y rotación Walsh-Hadamard con paridad verificable bit-exacta.

## Benchmarks y rendimiento

Los datos son los publicados por el autor en la model card (hardware: AMD Radeon 8060S, Vulkan 1.4). No hay comparaciones con modelos externos.

| Métrica | phase_q2/e8 + q8_0 | phase_e8/e8 + q4_0 | Stock Qwen4 FP16 |
|---|---|---|---|
| VRAM KV+Indexer a 1M | 2,45 GiB | 1,59 GiB | 25,00 GiB |
| WikiText-2 PPL (32K) | 6,9466 | 7,3929 | 6,6228 (f16) |
| Agentes 16 turnos: XML | 16/16 | 16/16 | No disponible |
| Agentes 16 turnos: JSON | 7/7 | 7/7 | No disponible |
| Agentes 16 turnos: ARGS | 16/16 | 13/16 | 8/16 |
| Agentes 16 turnos: HOPS | 22/22 | 21/22 | 17/22 |
| Velocidad en turno 16 | 39,88 t/s | 40,51 t/s | 39,67 t/s |
| Aguja 60K (10 claves) | 10/10 (1,69 bpe) | 10/10 (1,125 bpe) | No disponible |
| Reutilización KV en caliente | 89,1 % | 89,1 % | No disponible |
| Handoff `.phasepkt` 32K | 7,28 s (10,05x más rápido) | — | No disponible |

Recibo SHA-256 del reparto maestro: `26679611156108e45c61f35585baa24f76153de8900d6629bdcd9c9a74e68424`.

## Requisitos de hardware

- VRAM de KV + Indexer a 1M: 1,59 GiB con `phase_e8/e8 + q4_0` y 2,45 GiB con `phase_q2/e8 + q8_0` (frente a 25 GiB en FP16).
- Tamaño del repositorio: 32,9 GB (los pesos GGUF Q4_K_M ocupan la mayor parte: shard 2 de 26,07 GB y shard 3 de 4,56 GB).
- Hardware de referencia en las pruebas: AMD Radeon 8060S con Vulkan 1.4; el parche soporta Vulkan, CPU y CUDA.
- No se indica explícitamente qué GPUs NVIDIA son suficientes; el tamaño de los pesos (32,9 GB) sugiere que no cabe en GPUs de consumo de 24 GB como una RTX 4090 sin técnicas de offload, pero el dato no está verificado.
- Despliegue: llama.cpp (con el parche v5 proporcionado), llama-server; soporte de `--lora` nativo; etiqueta `llama-cpp` y `vulkan`.
- Rendimiento declarado: 43,1 t/s con `phase_q2/e8 + q8_0` y 43,9 t/s con `phase_e8/e8 + q4_0` en decodificación a 1M; 39,67-40,51 t/s en turno 16 de la prueba agéntica.
- Prefill: 31.998 tokens en 73,11 s en la prueba de handoff con `phase_q2/e8`.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos externos; la model card solo compara con Qwen4-35B-A3B stock.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhaseQwen4-35B-A3B | 35B (no verificado) | 1.048.576 | Apache 2.0 | Hugging Face (GGUF, 3 shards) |
| Qwen4-35B-A3B-Q4_K_M (stock) | 35B | No disponible | Apache 2.0 | No disponible en esta búsqueda |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados provienen del autor y no han sido replicados de forma independiente; el modelo tiene 0 descargas y 1 like en Hugging Face, lo que indica una validación mínima por parte de la comunidad.
- El recuento de parámetros (35B) no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El modelo es una cuantización Q4_K_M modificada (PhaseLoRA integrado y parche de llama.cpp): requiere el parche incluido para reproducir los resultados declarados. Con el llama.cpp estándar, algunas funcionalidades (KV compacto, hot-swap sin re-prefill, `.phasepkt`) no estarán disponibles.
- La cuantización agresiva de KV (`phase_e8/e8 + q4_0`, 1,125 bits por elemento) degrada la calidad: la perplejidad en WikiText-2 sube a 7,3929 frente a 6,6228 en f16.
- No hay documentación de sesgos, alineamiento ni evaluación de seguridad del modelo; la model card se centra en rendimiento y pruebas mecánicas.
- Riesgo de alucinación no cuantificado; las pruebas de aguja y tool calling no caracterizan las tasas de error en dominios abiertos.
- Licencia Apache 2.0: permite uso comercial y modificación, con las obligaciones habituales de conservación de avisos y atribución.
- La arquitectura QSA y el parche dependen de características experimentales (etiqueta `qwen4exp`); la compatibilidad futura con versiones de llama.cpp no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unifiedenergy11/PhaseQwen4-35B-A3B
- Imagen de portada: https://huggingface.co/unifiedenergy11/PhaseQwen4-35B-A3B/resolve/main/assets/phase_qwen4_cover.png
- Recibo maestro SHA-256: `receipts/phase_qwen4_35b_master_receipt.json` (referenciado dentro del repositorio del modelo)
- Paper, adaptadores `.gguf` y parche v5 de llama.cpp: referenciados en la model card dentro del mismo repositorio; no se proporcionan URL externas adicionales en la información disponible.
