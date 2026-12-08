# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una cuantización del modelo multimodal Qwen/Qwen4-35B-A3B publicada por Xylolabs bajo el formato propietario `.strata` v1.2. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen-texto-a-texto, desarrollado por el equipo Qwen (Alibaba). Esta versión cuantizada empaqueta los pesos en tres niveles de precisión (Compact, Balanced y Ultra) más un drafter MTP para decodificación especulativa, una torre de visión en BF16 sin pérdida y tablas PLE (per-layer n-gram) en dos precisiones.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo, algo imposible con los pesos originales en BF16. Strata aplica técnicas de cuantización post-entrenamiento con rotación FWHT-128, Hessian Block-OBS y asignación global de códecs mediante MCKP, logrando niveles de divergencia KL medidos frente a la referencia BF16 en PyTorch.

El resultado es un paquete de cuantización orientado a despliegue local y autoalojado, con licencia Apache 2.0 heredada del modelo base, que requiere el runtime `strata-q4-lite` (v0.1.74 o superior) para su ejecución. El repositorio ocupa 96,7 GB e incluye todos los módulos del modelo original sin omisiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto) |
| Parámetros totales | 20.480.395.008 (según safetensors del repo cuantizado) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Strata `.strata` v1.2: Compact (<4,5 bits/peso), Balanced (S8_K/S6_K trunk + S3..S6_K experts), Ultra (S8_K trunk + S4..S8_K experts); PLE en IQ4_NL y Q8_0; visión en BF16 sin pérdida |
| Idiomas soportados | no disponible (la model card menciona evaluación en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v1.2 (propietario), `.gguf` para tablas PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE) de tipo ultra-sparse, diseñada para aplicaciones agénticas de largo horizonte. La nomenclatura "A3B" indica aproximadamente 3 mil millones de parámetros activos por token sobre un total que, según los safetensors del repositorio cuantizado, asciende a 20.480.395.008 parámetros. Incluye una torre de visión para entrada de imágenes y un módulo MTP (multi-token prediction) que actúa como drafter para decodificación especulativa.

La cuantización Strata aplica varias técnicas combinadas: rotación FWHT-128 con Full-Hessian Block-OBS para las capas lineales densas del tronco, SmoothQuant con escalas `S_xd` óptimas por experto, selección `argmin(S2_K, S2_E8P)` por experto y asignación global de códecs asimétricos `(gate_up, down)` mediante MCKP lagrangiano. Las normas, el router y las capas `conv1d` se mantienen en BF16/FP32. La torre de visión se preserva íntegra en BF16 (333 tensores), y el drafter MTP combina tronco BF16/FP32 con expertos en S4_K. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento de imágenes (pipeline image-text-to-text) mediante torre de visión BF16 sin pérdida.
- Generación de código, con evaluación específica en fragmentos de código held-out.
- Capacidades multilingües, con evaluación documentada en coreano e inglés.
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la inferencia.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (según la model card del base, se sirve con herramientas integradas en Qwen Cloud).
- Capacidades agénticas de largo horizonte, según la descripción del modelo base.
- Tres niveles de cuantización para adaptarse a distintos presupuestos de VRAM y RAM.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el tier Compact (11,49 GB) cabe en GPUs de 12-16 GB de VRAM, lo que permite ejecutar un MoE multimodal en un equipo personal sin infraestructura cloud.
- Asistente multimodal en el borde: con la torre de visión BF16 incluida, el modelo puede procesar capturas de pantalla, documentos escaneados o imágenes junto con texto, adecuado para aplicaciones de accesibilidad o digitalización de documentos.
- Generación de código asistida en IDE: el modelo base está orientado a tareas de código y el tier Balanced (22,63 GB) ofrece una divergencia KL baja (0,0429 media) que preserva la calidad de generación en producción.
- Atención al cliente automatizada: un MoE con 3B de parámetros activos ofrece latencia baja por token y capacidad de conversación multi-turno, adecuado para despliegues con requisitos de privacidad donde los datos no pueden salir del servidor.
- Investigación en cuantización: el repositorio incluye métricas detalladas de KL y top-1 frente a BF16 en WikiText-2, chat y chunks de coreano/código, lo que lo convierte en un caso de estudio reproducible para evaluar técnicas de compresión post-entrenamiento.
- Servicio de inferencia autoalojado con decodificación especulativa: el drafter MTP (0,36 GB) permite acelerar la generación en despliegues con `strata-q4-lite --serve`, útil para aplicaciones interactivas de baja latencia.
- Procesamiento de documentos multilingües: la evaluación held-out incluye coreano, lo que sugiere utilidad en pipelines que combinan texto e imagen en varios idiomas.

## Benchmarks y rendimiento

Los datos publicados miden divergencia KL y acuerdo top-1 frente a log-probabilidades BF16 exactas en PyTorch, no benchmarks de tarea estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación los resultados de cuantización:

| Tier | Tamaño | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---|---|---|---|
| Compact | 11,49 GB | 0,337735 | 0,417236 / 75,97% | 0,238948 / 79,05% | 0,357021 / 72,57% |
| Balanced | 22,63 GB | 0,042947 | 0,052017 / 90,62% | 0,025514 / 92,81% | 0,051308 / 88,93% |
| Ultra | 28,08 GB | 0,032505 | 0,037684 / 91,87% | 0,018979 / 93,70% | 0,040851 / 90,22% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB (Compact), 24 GB (Balanced), 32 GB o más (Ultra).
- RAM del host: 16-32 GB para la tabla PLE-Q4 (11,52 GB); 32 GB o más para PLE-Q8_0 (21,76 GB).
- GPU recomendadas: RTX 4090 (24 GB) para Balanced; A100, H100 o GPUs de 32 GB o más para Ultra; GPUs de 12-16 GB (RTX 4080, 4070 Ti Super, etc.) para Compact.
- Cabe en GPU de consumo: sí, el tier Compact en GPUs de 12-16 GB y el tier Balanced en una RTX 4090.
- Opciones de despliegue: exclusivamente mediante `strata-q4-lite` (Niko1221/Strata, v0.1.74+), con modo `--serve`. No compatible directamente con vLLM, llama.cpp, Ollama o TGI, ya que el formato `.strata` es propietario.
- Latencia y throughput: no disponibles. La inclusión del drafter MTP sugiere aceleración por decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata (este) | 20,48B totales / 3B activos | no disponible | Strata `.strata` (3 tiers) + PLE | Apache 2.0 | Hugging Face, runtime `strata-q4-lite` |
| Qwen/Qwen4-35B-A3B (base) | 20,48B totales / 3B activos | no disponible | BF16 original | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud (API) |

No se dispone de datos de benchmarks de tarea para comparar el rendimiento cualitativo frente a alternativas de la misma categoría. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El formato `.strata` es propietario y requiere el runtime `strata-q4-lite`; no es compatible con ecosistemas estándar como Transformers, vLLM, llama.cpp u Ollama.
- El tier Compact presenta una divergencia KL media de 0,338 y un acuerdo top-1 del 75,97% en WikiText-2, lo que implica degradación notable de calidad respecto a BF16; no es recomendable para tareas sensibles a la precisión.
- El tier Balanced y Ultra reducen la divergencia, pero siguen siendo cuantizaciones; pueden aparecer artefactos en generaciones largas o dominios poco representados.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no se detalla la lista completa; la evaluación se limita a inglés, coreano y código.
- Longitud de contexto: no disponible; conviene verificarla en la model card del modelo base antes de desplegar en producción.
- La licencia Apache 2.0 permite uso comercial, pero el runtime necesario (`strata-q4-lite`) puede tener sus propias condiciones, no especificadas en la información disponible.
- El repositorio ocupa 96,7 GB; la descarga completa incluye todos los tiers y sidecars, aunque solo se necesita un tier y un PLE para ejecutar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Strata: https://huggingface.co/Niko1221/Strata
- Repositorio del runtime (GitHub): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio del modelo base): https://www.qwencloud.com
- Overview del modelo base en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata/blob/main/BENCHMARKS.md
