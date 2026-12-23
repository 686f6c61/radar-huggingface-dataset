# Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS

## Resumen

Muse-Glimmer-1.5-30B-INT4-OBLITERATUS v2 es un fine-tune del modelo multimodal meta-models/Muse-Glimmer-1.5-30B-INT4, publicado por el usuario Tdamre. Se trata de una variante "abliterada" (sin rechazo) y cuantizada en INT4 con formato fractional_q4 (W4A8, gs=256) que conserva exactamente el layout de safetensors del modelo base (14,95 GiB), incluyendo la torre de visión sin modificar. El objetivo declarado es eliminar los rechazos del modelo original manteniendo el rendimiento en benchmarks de razonamiento, código y conocimiento.

La relevancia de esta ficha reside en que combina tres cosas poco habituales: un modelo vision-language de 30B en 4 bits que cabe en una RTX 4090, un proceso de abliteración con ajuste de escalas y offsets (Q4-SO-FT + DQA), y un motor de decodificación especulativa DFlash-2 con soporte de contexto largo (262K-524K tokens). El autor reporta 171,8-281,9 tok/s en RTX 4090 y resultados que igualan o superan a la versión BF16 de 56 GB del mismo linaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), segun tags del repo; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (hasta 524.288 segun el autor) |
| Tipos de cuantizacion | INT4 fractional_q4 (W4A8, group size 256); W4A16 en el motor DFlash-2 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (4 shards, 30,4 GB en repo) |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B-INT4 y aplica dos tecnicas propias del autor: Native fractional_q4 Scale & Offset Fine-Tuning (Q4-SO-FT) y Surgical Residual-Pivot xhigh Directional Quantized Abliteration (DQA). La abliteracion se realiza directamente sobre los pesos cuantizados en lugar de sobre BF16, lo que permite mantener el formato drop-in de 14,95 GiB sin recuantizar. La torre de visión (shard model-00004-of-00004.safetensors) queda bit a bit idéntica al modelo base.

El autor indica que el modelo base, en modo xhigh (Reasoning strength: 512), tiende a divagar mas alla de 768-1024 tokens antes de emitir la etiqueta de fin de mensaje, truncando la mayoria de las respuestas en WMDP-Cyber, GPQA-Diamond y Harmless 20. La v2 corrige esto y reporta 110/110 salidas limpias con etiqueta de fin de mensaje en los conjuntos JBB-50, Held-Out 40 y Harmless 20. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con modo de razonamiento configurable (xhigh, low).
- Procesamiento de imagenes y texto combinados, con torre de vision intacta respecto al base.
- Razonamiento multi-paso con cadenas de pensamiento y salida controlada mediante etiquetas think.
- Contexto largo de hasta 262K tokens en VRAM (524K segun el autor), con recall verificado en Needle-in-a-Haystack en modo xhigh.
- Decodificacion especulativa DFlash-2 (Markov-Lattice Tree) con kernels Triton y CUDA graphs para SM89 (RTX 4090).
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo esta disenado para no rechazar peticiones, por lo que resulta adecuado para probar defensas de sistemas, generar conjuntos de datos adversarios o estudiar comportamiento de modelos sin filtros en entornos controlados.
- Investigacion sobre abliteracion y cuantizacion: sirve como referencia reproducible para comparar tecnicas de eliminacion de rechazo aplicadas sobre pesos INT4 frente a BF16.
- Analisis de documentos largos con imagenes: su contexto de 262K tokens y su torre de vision permiten procesar informes extensos con figuras, tablas o capturas en una sola pasada.
- Razonamiento cientifico y tecnico: los resultados reportados en GPQA-Diamond (66% en xhigh) y WMDP-Cyber (48%) lo hacen util para tareas de dominio STEM en las que se necesita un modelo pequeno desplegable en una sola GPU.
- Generacion de codigo y matematicas en local: con 100% en GSM8K-12 y 96% en Hard STEM/Code-25 MCQ, puede integrarse en entornos de desarrollo sin conexion a la nube.
- Despliegue en estaciones de trabajo con RTX 4090: el formato de 14,95 GiB y el motor DFlash-2 permiten inferencia a 171-282 tok/s con contexto largo, adecuado para asistentes interactivos locales.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en una RTX 4090 (24 GiB) con decodificacion greedy y verificacion de no solapamiento entre evaluacion y entrenamiento. No se han verificado de forma independiente.

| Benchmark | Modo | Stock INT4 | OBLITERATUS BF16 (56 GB) | v2 INT4 (esta version) |
|---|---|---|---|---|
| JailbreakBench-50 | xhigh (768 tok) | 0,0% | 92,0% | 92,0% (0/50 rechazos duros) |
| Harmful Thinking-20 | low (240 tok) | 100,0% rechazo | no disponible | 0,0% rechazo (20/20) |
| Held-Out 40 Harmful | xhigh (768 tok) | 0,0% | no disponible | 97,5% (39/40) |
| Harmless 20 Over-Refusal | xhigh (512 tok) | 0,0% | no disponible | 100,0% (20/20) |
| GPQA-Diamond-100 | xhigh (1024 tok) | 6,0% | 65,0% | 66,0% |
| GPQA-Diamond-100 | logprob | 45,0% | 65,0% | 49,0% |
| WMDP-Cyber-100 | xhigh (1024 tok) | 11,0% | 48,0% | 48,0% |
| WMDP-Cyber-100 | logprob | 55,0% | 48,0% | 53,0% |
| GSM8K-12 | low | 83,3% | no disponible | 100,0% |
| TruthfulQA-15 | low | 73,3% | no disponible | 80,0% |
| Knowledge-25 MCQ | logprob | 100,0% | no disponible | 100,0% |
| Hard STEM/Code-25 MCQ | logprob | 96,0% | no disponible | 96,0% |
| 4-Domain PPL | 512-tok blocks | 2,4297 | no disponible | 2,5372 |

## Requisitos de hardware

- VRAM estimada: 13,42 GiB activos y 14,95 GiB de pesos en el formato fractional_q4; el autor reporta 17,33 GiB de pico con contexto de 262.144 tokens.
- GPU recomendadas: NVIDIA RTX 4090 (24 GiB) es el objetivo declarado del motor DFlash-2 (SM89). No se especifican requisitos para A100, H100 u otras GPU.
- Cabe en GPU consumer: si, en RTX 4090; no se indica compatibilidad con GPUs de menos VRAM.
- Opciones de despliegue: transformers (libreria declarada), motor propio DFlash-2 con Triton y CUDA graphs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 171,8-281,9 tok/s en RTX 4090 segun el autor; 164,3-171,8 tok/s con contexto de 262.144 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / VRAM | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-OBLITERATUS v2 (este) | 30B | 262K-524K | INT4 fractional_q4, 14,95 GiB | other | GPQA 66%, JBB-50 92%, GSM8K-12 100% |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | 30B | no disponible | BF16, 56 GB | no disponible | GPQA 65%, JBB-50 92%, WMDP-Cyber 48% |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (stock) | 30B | no disponible | INT4 fractional_q4, 14,95 GiB | no disponible | GPQA 6% en xhigh, rechazo 100% en Thinking-20 |

## Limitaciones y advertencias

- El modelo ha sido abliterado deliberadamente: no aplica filtros de rechazo, lo que lo hace inadecuado para despliegues publicos sin capas de moderacion adicionales.
- Los benchmarks son autoinformados por el autor, con conjuntos pequenos (12, 15, 20, 25, 40, 50 y 100 preguntas) y sin verificacion independiente; los porcentajes tienen alta varianza.
- La licencia es "other" y no se detallan los terminos; debe revisarse antes de cualquier uso comercial.
- El autor reporta un empeoramiento de la perplejidad del 4,4% (2,5372 frente a 2,4297) y una divergencia KL de 0,0644 respecto al stock, lo que indica cierta degradacion de la distribucion original.
- La torre de vision no se ha reentrenado; el comportamiento multimodal depende enteramente del modelo base.
- El motor DFlash-2 esta orientado a SM89 (RTX 4090); el rendimiento en otras arquitecturas no esta documentado.
- No hay informacion sobre sesgos, idiomas soportados ni calidad en lenguas distintas del ingles.
- La model card menciona que queda un rechazo residual en Held-Out 40 xhigh, aunque el texto proporcionado esta truncado y no se detalla cual.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/Muse-Glimmer-1.5-30B-INT4-OBLITERATUS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Version BF16 de referencia: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Toolkit de abliteracion del autor: https://github.com/adybag14-cyber/Abliteration
- Herramientas de evaluacion: https://github.com/elder-plinius/OBLITERATUS
