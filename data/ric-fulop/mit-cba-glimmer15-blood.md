# ric-fulop/MIT-CBA-Glimmer15-Blood

## Resumen

MIT-CBA-Glimmer15-Blood es una distribución GGUF cuantizada y un motor de inferencia nativo para Apple Silicon construido sobre el modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario ric-fulop en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un paquete autocontenido que combina los pesos cuantizados del modelo base con un binario nativo de 1,6 MB escrito en Blood y Metal, sin dependencias de Python, PyTorch ni ExecuTorch en tiempo de ejecución.

El proyecto resuelve un problema concreto de despliegue: ejecutar un modelo multimodal de unos 27.850 millones de parámetros con ventana de contexto de 256K en Macs de 16 GB de memoria unificada y en estaciones con Apple Silicon de gama alta. Según la model card, el motor declara mejoras medidas frente a la pila oficial muse-inference: arranque en frío de 0,34 s (frente a 21,1 s), memoria estable de 14,13 GiB (frente a 19,94 GB RSS), 50,6 tok/s de decodificación en streaming y 48,1 tok/s extremo a extremo, con paridad bit a bit en 128/128 tokens en modo codicioso.

Su relevancia actual radica en la combinación de decodificación especulativa (árboles DDTree de 16 nodos con verificación Zero-Entropy y AdaSpark), cuantización INT4 con rotación FWHT para la caché KV paginada, batching continuo para 8 clientes y un agente RLM nativo, todo empaquetado en un único binario para macOS arm64. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal de tipo transformer para image-text-to-text (Muse-Glimmer 1.5); el empaquetado incluye un motor de inferencia nativo en Blood y Metal 4 con decodificación especulativa DFlash-2, árboles DDTree de 16 nodos y verificación Zero-Entropy |
| Parametros totales | 27.854.794.240 (metadatos del Hub, ~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (caché KV global INT4 paginada de forma perezosa) |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS (edición para Mac de 16 GB) y UD-Q2_K_XL (referencia de rendimiento en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con imatrix; binario nativo macOS arm64 (`bin/blood_cpp`) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF derivada de meta-models/Muse-Glimmer-1.5-30B (a su vez tomada de unsloth/Muse-Glimmer-1.5-30B-GGUF). La model card no describe el entrenamiento original del modelo base (número de tokens, composición del conjunto de datos, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada. Lo que sí documenta es la arquitectura del motor de inferencia: 50 capas en el codificador ViT-G/14 de visión, caché KV global INT4 con paginación perezosa, batching continuo para 8 clientes, caché de prefijos en disco con LRU de 8 posiciones y un agente RLM nativo.

Las innovaciones técnicas destacadas se centran en la aceleración sin pérdida de precisión. El motor usa árboles de borrador DDTree de 16 nodos con anchura adaptativa por EMA, fusión de n-gramas del prompt e historial, y modos de verificación Zero-Entropy (`ze` y `mze`). La generación con gramáticas incluye borrador guiado por gramática JSON RFC 8259 y por las llamadas a función, con omisión de `lm_head`. Se añade `D-Cut` para especulación agrupada en multi-cliente, una rotación FWHT de 32 dimensiones solo en registros para la caché KV INT4, y kernels Metal optimizados (top-k paralelo en dos etapas, atención Flash-SplitK y GEMM con MMA en FP16 para el borrador DFlash-2). En Apple M5 y superiores se activan los Neural Accelerators de Metal 4 con detección automática por `MTLGPUFamilyApple10` y retorno a Metal 3.2 en M1–M4. La model card incluye además referencias a los artículos arXiv que respaldan cada técnica.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de razonamiento por pasos y edición de código.
- Comprensión de imágenes y texto multimodal (pipeline image-text-to-text) mediante codificador ViT-G/14 de 50 capas.
- Tool calling y function calling con salida JSON validada por gramática; la model card reporta un 100 % de JSON válido y una aceptación de llamadas a herramientas un 10,1 % superior.
- Decodificación especulativa sin pérdida: 128/128 tokens idénticos en modo codicioso frente a la línea base lineal-7.
- Batching continuo de hasta 8 clientes simultáneos con caché KV paginada de 256K.
- Agente RLM nativo y razonamiento multi-turno con caché de prefijos de disco (LRU de 8 posiciones).
- Aceleración de visión con caché SHA-256 (`VisionCache`) que evita recálculos en turnos repetidos.
- Modos de decodificación estocástica (`T=0.7`) y determinista, con latencia de primer token declarada de 1,07 s.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno en inglés con hasta 256K tokens de contexto gracias a la caché KV paginada y al batching continuo de 8 clientes, lo que permite atender varias sesiones simultáneas en un mismo Mac sin reasignar memoria en cada arranque.
- Asistentes de escritorio en macOS: el binario de 1,6 MB sin dependencias de Python se integra directamente en aplicaciones nativas arm64, con arranque en 0,34 s, adecuado para asistencia contextual sobre documentos e imágenes locales.
- Análisis de documentos e imágenes: el codificador ViT-G/14 de 50 capas permite extraer información de capturas, diagramas o páginas escaneadas y razonar sobre ellas en el mismo turno, con caché de visión para consultas repetidas.
- Generación y edición de código: con tool calling JSON estricto y decodificación especulativa bit-exacta, es viable integrarlo en el flujo local de un desarrollador para refactorización y edición de fragmentos con velocidad de 46,39 tok/s en modo codicioso.
- Automatización de llamadas a funciones en pipelines internos: la gramática RFC 8259 con omisión de `lm_head` asegura salidas JSON válidas al 100 %, lo que reduce el número de reintentos en integraciones con APIs internas.
- Evaluación de técnicas de decodificación especulativa: los benchmarks incluidos y los artículos arXiv referenciados lo convierten en una plataforma reproducible para investigar DDTree, Zero-Entropy, AdaSpark y FWHT en hardware Apple.
- Despliegue en Macs de 16 GB: la edición UD-IQ2_XXS con `--prefill-chunk 128` mantiene el uso en 10,24 GiB, lo que permite ejecutar un modelo de ~27,85B en equipos de gama de entrada.

## Benchmarks y rendimiento

Datos medidos en Apple M5 Max con 128 GB de memoria unificada, según la model card, frente a la pila oficial muse-inference (model.pte 8da4w):

| Metrica | muse-inference (línea base) | Glimmer15-Blood | Mejora |
|---|---:|---:|---|
| Huella del binario / runtime | Python + PyTorch + ExecuTorch + Helion | 1,6 MB (`blood_cpp`) | Sin dependencias |
| Arranque en frío del servidor | 21,1 s | 0,34 s (0,94 s con caché FS fría) | 62x (22x con FS fría) |
| Memoria estable (servidor completo) | 19,94 GB RSS | 14,13 GiB (10,24 GiB edición 16 GB) | -4,8 GB (-24 %) |
| KV en reposo con tope de 256K | Asignación estática inicial | 114,5 MiB (12,17 GB GPU total) | >1,1 GB ahorrados |
| Decodificación pura en streaming (1.024 tokens) | 30,9 tok/s | 50,6 tok/s (`mean_acc = 6,77/8`, 151 ciclos) | +63,8 % |
| Streaming extremo a extremo (1.024 tokens) | 27,7–29,4 tok/s | 48,1 tok/s (TTFT 1,07 s) | +64–74 % |
| Codicioso especulativo, 128 tokens | 25,43 tok/s (r1) | 46,39 tok/s (128/128 bit-exactos) | 1,82x sin pérdida |
| Llamada a herramienta (emisión JSON ipython) | 6,11 s | 6,15 s (JSON exacto) | Paridad |
| Prefill de 1K en M5+ (Metal 4) | 67,6 tok/s | 169,4 tok/s (18,67 s -> 7,45 s) | 2,50x |
| GEMM de prefill M=512 | — | 10,92–12,86 TFLOP/s | 3,59x–3,71x |
| Codificación de visión ViT-G/14 | 2813 ms | 2215 ms (0 B de VRAM persistente) | 1,27x |

No se han publicado en la información disponible resultados de benchmarks académicos estándar como MMLU, HumanEval o GSM8K para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM estimada en inferencia: 10,24 GiB en la edición de 16 GB (`UD-IQ2_XXS` con `--prefill-chunk 128`) y 14,13 GiB en el servidor completo; la caché KV INT4 de 256K ocupa 114,5 MiB en reposo.
- GPU recomendadas: Apple Silicon M5 Max (128 GB) es la plataforma de referencia para los datos publicados; en M5 y superiores se habilitan los Neural Accelerators de Metal 4, con retorno automático a Metal 3.2 en M1–M4.
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA o AMD; el modelo se distribuye como binario nativo macOS arm64 y depende de memoria unificada de Apple. En Macs de 16 GB funciona con la edición dedicada, manteniéndose más de 400 MiB por debajo del límite de working set de Metal de macOS (10,67 GiB) sin swap.
- Opciones de despliegue: binario `bin/blood_cpp` autocontenido con soporte de punto de conexión compatible con la API de OpenAI (`endpoints_compatible`), sin necesidad de vLLM, llama.cpp, Ollama ni TGI. Los pesos GGUF permiten otras vías de inferencia habituales, aunque la model card no las documenta.
- Latencia y throughput: TTFT de 1,07 s, 50,6 tok/s en decodificación pura, 48,1 tok/s extremo a extremo, 169,4 tok/s en prefill de 1K y 2215 ms de codificación de visión en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---:|---|---|
| MIT-CBA-Glimmer15-Blood | ~27,85B | 256K | 50,6 tok/s en decode, 48,1 tok/s e2e en M5 Max | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (modelo base) | no disponible | no disponible en la información proporcionada | Apache 2.0 |
| Pila oficial muse-inference (model.pte 8da4w) | mismo modelo base | no disponible | 30,9 tok/s en decode, 27,7–29,4 tok/s e2e; 19,94 GB RSS | Apache 2.0 |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~30B | no disponible | no disponible en la información proporcionada | Apache 2.0 |

La comparativa directa disponible es con la pila oficial de referencia sobre el mismo modelo base; el resto de cuantizaciones GGUF del mismo modelo no publican cifras de rendimiento en la información consultada. No hay datos para situar esta distribución frente a modelos de otros fabricantes de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Idioma: la model card declara exclusivamente inglés (`en`); no hay garantía de calidad en castellano ni en otras lenguas.
- Alcance de plataforma: el motor nativo es un binario macOS arm64 que depende de Metal; en sistemas Linux con GPU NVIDIA no es utilizable tal cual.
- Resultados de benchmarks: las métricas de velocidad y memoria provienen del autor de la cuantización y no incluyen evaluaciones académicas independientes (MMLU, HumanEval, GSM8K) en la información disponible.
- Cuantización agresiva: la edición de 16 GB usa UD-IQ2_XXS, con pérdida de precisión potencialmente mayor que cuantizaciones de 4 u 8 bits; no se documenta cuantificación de calidad en tareas de razonamiento o código.
- Riesgo de alucinación: no se documenta ninguna mitigación ni evaluación de fiabilidad fuera de las verificaciones de paridad de tokens y de validez JSON.
- Sesgos: no hay información sobre el entrenamiento, filtrado o evaluación de sesgos del modelo base ni de la cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero la cuantización depende de los términos del modelo base (meta-models/Muse-Glimmer-1.5-30B), que no se detallan en la información disponible.
- Madurez: la ficha se publicó el 25 de diciembre de 2026 y se actualizó el 28 de diciembre de 2026, con 3.391 descargas y 0 me gusta; es un paquete reciente sin historial de mantenimiento a largo plazo.
- Advertencia de la model card: el paquete se describe como una edición comunitaria sobre el modelo base; las afirmaciones de rendimiento corresponden a pruebas internas (`verify_live.py`, `ALL_LIVE_CHECKS_PASSED`) ejecutadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/ric-fulop/MIT-CBA-Glimmer15-Blood
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización GGUF de referencia: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Artículo arXiv:2607.19438 (BaseRT-M5 / Metal 4 Neural Accelerators): https://arxiv.org/abs/2607.19438
- Artículo arXiv:2604.12989 (SAW-INT4 FWHT / KV INT4): https://arxiv.org/abs/2604.12989
- Artículo arXiv:2612.38337 (Metal KDA kernel optimizations): https://arxiv.org/abs/2612.38337
- Artículo arXiv:2610.05774 (D-Cut / especulación agrupada): https://arxiv.org/abs/2610.05774
- Artículo arXiv:2607.14647 (DDTree / Zero-Entropy): https://arxiv.org/abs/2607.14647
- Artículo arXiv:2611.28349 (AdaSpark / Grammar-as-a-Drafter): https://arxiv.org/abs/2611.28349
- Artículo arXiv:2604.19157 (DFlash-2): https://arxiv.org/abs/2604.19157
- Binario nativo: https://huggingface.co/ric-fulop/MIT-CBA-Glimmer15-Blood/blob/main/bin/blood_cpp
