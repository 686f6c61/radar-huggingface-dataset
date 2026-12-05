# SergiioB/Qwen4-35B-A3B-XeBit8.6

## Resumen

Qwen4-35B-A3B-XeBit8.6 es una cuantizacion de 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el desarrollador independiente SergiioB en formato nativo para el runtime xe-serve sobre GPUs Intel Arc Xe2 (Battlemage). No se trata de un modelo nuevo, sino de un checkpoint cuantizado de un modelo base MoE con vision: 35.484.935.331 parametros totales con arquitectura de mezcla de expertos (256 expertos enrutados) y pipeline image-text-to-text.

El modelo resuelve un problema de despliegue concreto: permitir ejecutar un MoE de 35B con calidad cercana a BF16 en hardware consumer y profesional de Intel, con un formato de pesos propio (xe-serve, safetensors) y tablas de embeddings n-grama externas en host/NVMe. La receta es All-W8A16 INT8 sobre cada capa densa, compartida y los 256 expertos enrutados, con lm_head W8A16 por fila (opcional en BF16).

Es relevante ahora porque demuestra inferencia de un MoE grande con contexto muy largo (hasta 896K verificado en 2x Arc Pro B70) sobre GPUs Intel, un ecosistema tradicionalmente fuera del circuito CUDA. El checkpoint ocupa 39,1 GB en repositorio (34,9 GiB de shards del decoder mas 851,8 MiB de vision) y requiere el runtime xe-serve v0.5.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision; 256 expertos enrutados, capas densas y compartidas |
| Parametros totales | 35.484.935.331 (35,0376B parametros del decoder, excluyendo tabla PLE host/NVMe) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 896K verificado en 2x B65/B70 con --tp 2; 256K en 2x B60 |
| Tipos de cuantizacion | INT8 W8A16 (8,56 bits/peso efectivos); lm_head opcional BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato xe-serve), con manifiesto tensor_sha256_manifest.json |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados, capas densas y capas compartidas, mas un modulo de vision empaquetado aparte (qwen4_vision.safetensors, 851,8 MiB). La cuantizacion XeBit8.6 aplica INT8 W8A16 a todas las capas densas, compartidas y a los 256 expertos enrutados (gate_up y down_proj), con lm_head W8A16 por fila y opcion de mantener la cabeza en BF16 (--bf16-head).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF/DPO) en la documentacion proporcionada. La innovacion tecnica del checkpoint es el formato nativo xe-serve para Intel Arc Xe2, con tabla PLE (n-gram) en host/NVMe compartida entre las cuatro variantes de la escalera, decodificacion especulativa MTP-2 y DFlash-2, y soporte experimental de adaptador en bucle (--loop) compatible con el modelo Looped-Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal imagen-texto (image-text-to-text) con vision activable mediante --vision.
- Capacidades de codigo: los benchmarks internos reportan PPL de 2,175 en codigo y Top-1 del 93,6% frente a la referencia BF16.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Razonamiento agente multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible (los idiomas no se detallan).
- Contexto largo extremo: hasta 896K tokens verificados en 2x B65/B70.
- Modo thinking: no se menciona en la model card.

## Casos de uso

- Analisis de documentos extensos: con 896K tokens de contexto verificado en 2x Arc Pro B70, permite procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado.
- Procesamiento de imagenes y texto combinados: el modulo de vision empaquetado (851,8 MiB, +1,0 GiB de VRAM) habilita tareas de image-text-to-text como descripcion de capturas, extraccion de datos de formularios escaneados o respuesta a preguntas sobre diagramas.
- Asistencia a la generacion de codigo: el checkpoint mantiene Top-1 del 93,6% en codigo frente a BF16, adecuado para autocompletado y generacion en entornos de desarrollo sobre hardware Intel.
- Despliegue en estaciones de trabajo con GPUs Intel Arc: pensado para equipos con B570, B580, B50, B60, B65 o B70, evitando la dependencia de CUDA en infraestructura ya basada en Intel.
- Atencion al cliente automatizada: la ventana de contexto larga permite mantener historiales de conversacion extensos y documentacion de producto en memoria, con decodificacion especulativa MTP-2 a 53,8 tok/s en 2x B70.
- Investigacion y evaluacion de cuantizacion: la escalera de cuatro niveles (XeBit4.3, 4.9, 6.1, 8.6) con metricas KL y Top-K frente a BF16 permite estudiar el compromiso calidad-memoria en MoE de 35B.
- Inferencia por lotes en servidor con multiples GPUs: el modo --tp 2 reparte 33,58 GiB de pesos en 16,79 GiB por GPU, util para servicios con throughput moderado y contexto muy largo.

## Benchmarks y rendimiento

| Metrica | Valor (XeBit8.6) | Valor con --bf16-head |
|---|---|---|
| WikiText-2 KL (95% CI) | 0,0455 [0,041, 0,051] | 0,0318 |
| WikiText-2 Top-1 / 5 / 10 | 90,6% / 99,7% / 99,9% | 92,2% / 99,9% / 99,95% |
| WikiText-2 PPL | 7,295 | no disponible |
| Codigo KL (95% CI) | 0,0930 [0,080, 0,107] | 0,0683 |
| Codigo Top-1 / 5 / 10 | 93,6% / 99,5% / 99,7% | 94,3% / 99,6% / 99,9% |
| Codigo PPL | 2,175 | no disponible |

Rendimiento medido en xe-serve v0.5.0 sobre silicio B70:

| Configuracion | Serial | MTP-2 | DFlash-2 |
|---|---|---|---|
| 1x Arc Pro B70 | TP=2 only | TP=2 only | TP=2 only |
| 2x Arc Pro B70 (--tp 2) | 61,5 tok/s | 53,8 tok/s | 40,8 tok/s |

Las metricas KL y Top-K se midieron con 4.096 tokens (4x512 WikiText-2 y 4x512 Code) frente a referencia BF16 sin cuantizar, con intervalos de confianza bootstrap del 95% con 1.000 remuestreos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos en GPU: 33,58 GiB en total, 16,79 GiB por GPU con --tp 2.
- Espacio en disco: 34,9 GiB de shards del decoder mas 851,8 MiB de vision (39,1 GB de repositorio).
- Tabla PLE externa en host/NVMe: ngram_int8_row128.bin (tamano no indicado) o variante reducida ngram_lm4_row128.bin de 9,54 GiB para hosts con poca RAM o NVMe pequeno.
- GPUs compatibles: Intel Arc Xe2 Battlemage (B570, B580, B50, B60, B65, B70). Configuraciones verificadas: 2x B60 (256K), 2x B65/B70 con --tp 2 (896K).
- Cabe en consumer GPU: si, en 2x Arc B60; una sola Arc Pro B50 de 16 GB requiere la variante experimental XeBit3 con --no-mtp (~24K de KV en BF16). El soporte de MoE con RAM de host en B570 (10 GB) y B580 (12 GB) esta planificado para xe-serve v0.6.0.
- Despliegue: exclusivamente mediante xe-serve v0.5.0 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 61,5 tok/s en serial con 2x B70; 53,8 tok/s con MTP-2; 40,8 tok/s con DFlash-2.
- Ahorro opcional: --no-mtp recupera ~0,72 GiB de VRAM en configuraciones de 24 GB (B60) o 2x B580.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto verificado | Licencia | Disponibilidad |
|---|---|---|---|---|
| XeBit8.6 (este) | 35,5B totales | 896K (2x B65/B70) | apache-2.0 | Hugging Face, runtime xe-serve |
| XeBit6.1 (Ultra) | 35,5B totales | 1M + vision (2x B65/B70) | apache-2.0 | Hugging Face, runtime xe-serve |
| XeBit4.9 (Standard) | 35,5B totales | 1M (2x B65/B70) | apache-2.0 | Hugging Face, runtime xe-serve |
| XeBit4.3 (Compact) | 35,5B totales | 448K (1x B65/B70) | apache-2.0 | Hugging Face, runtime xe-serve |

Frente al modelo base Qwen4-35B-A3B en BF16, este checkpoint reduce el peso a 8,56 bits/peso con una perdida de calidad medida (KL de 0,0455 en WikiText-2 y 0,0930 en codigo). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime xe-serve: el formato de pesos no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere hardware Intel Arc Xe2 Battlemage; no funciona en GPUs NVIDIA o AMD.
- Necesita descargar una tabla PLE externa adicional (hasta 9,54 GiB en su variante reducida) ademas de los pesos.
- La cuantizacion introduce degradacion medible: KL de 0,0455 frente a BF16 en WikiText-2 y 0,0930 en codigo; el modo --bf16-head reduce la perdida pero no la elimina.
- El contexto maximo depende del numero de GPUs y de la VRAM: 896K solo con 2x B65/B70 y --tp 2; en 2x B60 baja a 256K.
- La activacion de vision consume 1,0 GiB adicionales de VRAM y reduce el KV disponible en configuracion de una sola GPU.
- El adaptador en bucle (--loop) es experimental y sus diferencias de KL y Top-1 frente a T=1 estan dentro del ruido del benchmark.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados del modelo base en la documentacion proporcionada.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Coleccion Qwen4-35B-A3B para Intel Arc: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Adaptador en bucle experimental: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Variante XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Variante XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Variante XeBit6.1: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Variante XeBit3 para B50: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
