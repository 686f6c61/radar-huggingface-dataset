# nerkyor/Qwen4-35B-A3B-Agentic387

## Resumen

Qwen4-35B-A3B-Agentic387 es un ajuste fino (post-entrenamiento) del modelo multimodal Qwen4-35B-A3B, publicado por el usuario nerkyor en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE dispersa (sparse MoE) con 56,85B de parametros almacenados, de los cuales solo unos 3B se activan por token, disenado especificamente para orquestacion agentica multi-turno, sintesis de documentos y razonamiento cientifico.

El modelo combina un tronco MoE de 40 capas con 256 expertos enrutados (top-8), una tabla estatica de lookup PLE de 20,48B parametros, una cabeza especulativa MTP y una torre de vision. Segun la model card, el checkpoint STEP9 obtiene un 89,10% en un conjunto de 798 problemas (GPQA, MMLU y LiveCodeBench) y alcanza velocidades de decodificacion de 503,7 tok/s en un solo flujo sobre GPU Blackwell.

Su relevancia radica en el equilibrio entre capacidad de razonamiento, velocidad de inferencia y despliegue en hardware de consumo (241-246 tok/s en GPUs de 16-24 GB via llama.cpp), aunque el propio autor advierte de que no es recomendable como modelo principal para programacion competitiva pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa: tronco de 40 capas con patron 10 x (3 GDN + 1 QSA), 256 expertos enrutados top-8, tabla PLE de capa 2, cabeza MTP y torre de vision |
| Parametros totales | 56,85B almacenados (56.376.690.560 en metadatos del Hub); 35,04B en el tronco MoE |
| Parametros activos | ~3B por token |
| Longitud de contexto | 102.400 tokens (102,4K) en evaluacion; no se especifica contexto maximo nominal |
| Tipos de cuantizacion | BF16, FP8 dinamico, Block128-FP8 (8,47 bpw), NVFP4-NInfer (4,83 bpw), GGUF (con imatrix), MLX |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, FP8, NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B e incorpora una arquitectura hibrida: 30 de sus 40 capas usan recurrencia lineal de estado fijo GDN (gated delta network) sin capas de atencion completa, combinadas con capas QSA y un esquema MoE de 256 expertos con enrutamiento top-8. Ademas, 20,48B de parametros residen en una tabla estatica de lookup PLE (layer-2) y 0,88B en una cabeza MTP de decodificacion especulativa, junto con una torre de vision de 0,45B. Esta combinacion permite alta velocidad de decodificacion con un coste computacional activo bajo (~3B por token).

El post-entrenamiento incluye SFT (checkpoint SFT v2: 350 muestras, 44 pasos) seguido de RLOO (reinforcement learning) hasta el checkpoint STEP9. La model card menciona etiquetas think y un modo de esfuerzo de razonamiento configurable (`reasoning_effort=xhigh`). El autor documenta una reduccion de truncamientos en el limite de generacion de 94K de 11 a 6 en 823 items emparejados, y de 8 a 3 en LiveCodeBench.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto-a-texto) en ingles y chino.
- Razonamiento cientifico avanzado: GPQA 88,89% y MMLU 90,60% segun la model card.
- Generacion de codigo: LiveCodeBench 82,00%; el autor recomienda modelos densos para programacion competitiva pesada.
- Soporte de tool calling y orquestacion agentica multi-turno, con razonamiento multi-paso.
- Modo de razonamiento configurable mediante etiquetas think y `reasoning_effort`.
- Decodificacion especulativa integrada (cabeza MTP) para acelerar la generacion.
- Capacidades de vision via torre dedicada (pipeline image-text-to-text).

## Casos de uso

- Orquestacion agentica multi-turno: el modelo puede gestionar flujos de herramientas encadenadas con contexto de 102,4K tokens, aprovechando su bajo coste activo (~3B) para mantener alta velocidad en sesiones largas.
- Sintesis de documentos y RAG profundo: su tabla PLE de 20,48B parametros aporta recuerdo enciclopedico, adecuado para resumir y sintetizar grandes corpus recuperados.
- Razonamiento cientifico y tecnico: con un 88,89% en GPQA, es util para asistencia en dominios de fisica, quimica y biologia donde se requiere precision conceptual.
- Atencion al cliente automatizada: la ventana de 102,4K tokens permite mantener historiales extensos de conversacion sin perder contexto.
- Analisis de imagenes combinado con texto: la torre de vision habilita tareas de descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes.
- Despliegue en hardware de consumo: con cuantizaciones GGUF y MLX, puede ejecutarse en GPUs de 16-24 GB y Apple Silicon a 241-246 tok/s en un solo flujo, util para prototipado local y asistentes personales.
- Generacion de codigo asistida en pipelines: aunque no es su punto fuerte, puede integrarse en tareas de autocompletado y revision con tool calling.

## Benchmarks y rendimiento

Datos publicados en la model card (protocolo de paridad estricta, seed=20260519, reasoning_effort=xhigh, contexto 102,4K, juez grade_v2):

| Modelo / Cuantizacion | GPQA (198) | MMLU (500) | LCB (100) | Total 798 (media macro) |
|---|---|---|---|---|
| Qwen4-35B-A3B oficial (base, grade_v2) | 170 (85,86%) | 444 (88,80%) | 79 (79,00%) | 693/798 (84,55%) |
| SFT v2 (350 muestras, 44 pasos) | 173 (87,37%) | 452 (90,40%) | 77 (77,00%) | 702/798 (84,92%) |
| Agentic387 Dynamic FP8 (carga BF16/) | 176 (88,89%) | 453 (90,60%) | 82 (82,00%) | 711/798 (87,16%) |
| Agentic387 Block128-FP8 (8,47 bpw, 56,0 GiB) | 172 (86,87%) | 448 (89,60%) | 80 (80,00%) | 700/798 (85,49%) |
| Agentic387 NInfer NVFP4 (4,83 bpw, 32,0 GiB) | 174 | no disponible | no disponible | no disponible |

Adicionalmente, la model card cita AIME 28/30 (739/828 = 89,25% combinado con las tres suites). El resto de la tabla NVFP4 aparece truncado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~112 GiB en BF16 (56,85B x 2 bytes), ~56,0 GiB en Block128-FP8 (8,47 bpw), ~32,0 GiB en NVFP4-NInfer (4,83 bpw); las cuantizaciones GGUF de menor bit permiten bajar a rangos de 16-24 GB.
- GPUs recomendadas: Blackwell (SM120) para maximo rendimiento; el autor reporta 503,7 tok/s en un solo flujo y 4.719,8 tok/s en batch sobre una GPU Blackwell.
- GPU de consumo: si cabe en GPUs de 16-24 GB via llama.cpp (241-246 tok/s en un solo flujo) y en Apple Silicon via MLX.
- Opciones de despliegue: SGLang (FP8 dinamico y offline con MTP1), ninfer-serve (NVFP4 con MTP K=2), llama.cpp (GGUF con imatrix), MLX, y transformers.
- Latencia y throughput: 503,7 tok/s single-stream y 4.719,8 tok/s batched en Blackwell; 241-246 tok/s single-stream en GPUs de 16-24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (798 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B oficial | 56,85B (MoE, ~3B activos) | 102,4K (evaluado) | 693/798 (84,55%) | Apache 2.0 | Hugging Face |
| Agentic387 (este modelo) | 56,85B (MoE, ~3B activos) | 102,4K (evaluado) | 711/798 (87,16%) | Apache 2.0 | Hugging Face, ModelScope |
| Coder390 (dense, citado por el autor) | 27B | no disponible | no disponible | no disponible | Hugging Face |

El autor posiciona explicitamente Agentic387 como alternativa a modelos densos de 27B para tareas agenticas y de razonamiento cientifico, no para programacion competitiva pesada.

## Limitaciones y advertencias

- El autor advierte de que no recomienda usar este MoE disperso como modelo principal de programacion pesada: solo ~3B parametros activos por token (1/9 de un circuito denso de 27B) y 30 de 40 capas con recurrencia lineal sin atencion completa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se documentan tasas especificas.
- Idiomas: solo ingles y chino; no hay soporte declarado para castellano.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas.
- Caveats de produccion: el rendimiento reportado se basa en evaluacion con juez grade_v2 y protocolo de paridad estricto; las cifras de cuantizaciones NVFP4 estan parcialmente truncadas. El checkpoint recomendado es STEP9. El repositorio pesa 404,3 GB por consolidar cinco formatos de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
- ModelScope: https://modelscope.cn/models/Merkyor/Qwen4-35B-A3B-Agentic387
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo citado (Coder390): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
