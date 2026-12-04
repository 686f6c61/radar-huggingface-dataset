# yukiworks/gemma-4-12B-it-heretic-NSFW

## Resumen

Gemma 4 12B Unified es un modelo multimodal de Google DeepMind que forma parte de la familia Gemma 4, publicada con pesos abiertos bajo licencia Apache 2.0. Este modelo concreto, `yukiworks/gemma-4-12B-it-heretic-NSFW`, es una derivacion "decensored" del checkpoint oficial `google/gemma-4-12B-it`, generada mediante la tecnica Heretic v2.2.0.dev0, un metodo de ablacion de direcciones de activacion sin entrenamiento (training-free) que elimina la tendencia del modelo a rechazar peticiones. La particularidad de esta version es que la optimizacion se ha guiado con un dataset propio de prompts de contenido adulto, en lugar de los conjuntos genericos de Heretic.

El modelo base emplea una arquitectura transformer densa con atencion hibrida: intercala capas de atencion local de ventana deslizante (1024 tokens) con capas de atencion global, garantizando que la ultima capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales unifican claves y valores y aplican Proportional RoPE (p-RoPE). Cuenta con 11.959.730.176 parametros (11,95 mil millones) y 48 capas, y es "encoder-free": procesa texto, imagen, video y audio de forma nativa sin encoders separados.

La relevancia de esta ficha radica en dos frentes. Por un lado, documenta las capacidades del Gemma 4 12B Unified original (contexto de 256K tokens, mas de 140 idiomas, modos de razonamiento configurables, function calling nativo). Por otro, advierte de que la variante heretic-NSFW modifica el comportamiento de rechazo del modelo, lo que tiene implicaciones legales, eticas y de seguridad importantes para cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global), encoder-free multimodal |
| Parametros totales | 11.959.730.176 (11,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (modelo base Gemma 4 12B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | Mas de 140 idiomas (segun model card del base); lista concreta no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia oficial de Gemma 4) |
| Formato de pesos | safetensors |
| Capas | 48 |
| Ventana deslizante | 1024 tokens |
| Tamano del repo | 24,0 GB |
| Pipeline | any-to-any (texto, imagen, video, audio de entrada; texto de salida) |
| Libreria | transformers |
| Modelo base | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B Unified es un transformer denso de 48 capas con un mecanismo de atencion hibrida que alterna capas de atencion local con ventana deslizante de 1024 tokens y capas de atencion global. La capa final es siempre global, lo que permite mantener coherencia en tareas de contexto largo sin el coste computacional de atencion completa en todas las capas. Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos extensos. El modelo es nativo multimodal sin encoders externos: procesa texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio (audio nativo en las variantes E2B, E4B y 12B) y genera texto.

La model card del base indica que la familia Gemma 4 se ofrece en variantes preentrenada e instruction-tuned, con modos de razonamiento configurables y soporte nativo del rol `system`. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La variante aqui documentada no ha sido reentrenada: Heretic es un metodo training-free que localiza y ablaciona direcciones de activacion asociadas al rechazo. Los parametros de Arbitrary-Rank Ablation (ARA) aplicados son: `start_layer_index` 8, `end_layer_index` 33, `preserve_good_behavior_weight` 0,8989, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,7817 y `neighbor_count` 1. La optimizacion se guio con un dataset de prompts de contenido adulto compilado manualmente por el autor.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking mode del base).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable.
- Comprension de video.
- Comprension de audio nativa (sin encoder separado) en la variante 12B.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Function calling / tool calling nativo.
- Soporte de agentes y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Contexto largo de hasta 256K tokens.
- Comportamiento de rechazo reducido drasticamente (2/100 rechazos en clasificador, frente a 90/100 del original), orientado a contenido adulto explicito.

## Casos de uso

- Generacion de ficcion adulta y narrativa explicita: el modelo ha sido optimizado especificamente para no rechazar contenido adulto, lo que lo hace adecuado para escritura creativa para publicos adultos con control editorial humano.
- Procesamiento de documentos largos multimodales: gracias a los 256K tokens de contexto y a la entrada de imagen y video, puede resumir o extraer informacion de expedientes extensos con figuras y graficos intercalados.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historial extenso y adjuntos de imagen, usando el soporte nativo de rol `system` para fijar el tono y las politicas.
- Analisis de contenido audiovisual: transcripcion y comprension de audio y video combinados con texto para generar resumenes o indexar material.
- Asistentes de codigo en pipelines: function calling nativo para integrarse en herramientas de CI/CD, generacion de tests y revision de parches.
- Agentes autonomos multi-paso: razonamiento con thinking mode y llamadas a herramientas para tareas de investigacion o automatizacion.
- Traduccion y localizacion multilingue: cobertura de mas de 140 idiomas con contexto largo para mantener terminologia coherente en documentos extensos.
- Moderacion y analisis de contenido adulto: el modelo puede clasificar y describir material sensible sin los rechazos del base, util en flujos de revision con supervision humana.

## Benchmarks y rendimiento

| Metrica | Este modelo | google/gemma-4-12B-it |
|---|---|---|
| Rechazos (clasificador) | 2/100 | 90/100 |
| Divergencia KL | 0,0251 | 0 (por definicion) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo ni para el base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 40-48 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 12-14 GB; en 4 bits: alrededor de 7-8 GB (estimaciones teoricas, no confirmadas en la informacion proporcionada).
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S; para cuantizaciones agresivas: RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantizacion de 8 o 4 bits y contexto reducido.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Notas |
|---|---|---|---|---|---|
| yukiworks/gemma-4-12B-it-heretic-NSFW | 11,95B denso | 256K | Texto, imagen, video, audio | Apache 2.0 | Variante decensored via Heretic, enfocada a NSFW |
| google/gemma-4-12B-it | 11,95B denso | 256K | Texto, imagen, video, audio | Apache 2.0 | Modelo base oficial, con rechazos estandar |
| google/gemma-4-31B | 30,7B denso | 256K | Texto, imagen, video, audio | Apache 2.0 | Mayor capacidad, mayor coste de despliegue |
| google/gemma-4-26B-A4B | 26B totales (MoE) | 256K | Texto, imagen, video, audio | Apache 2.0 | Variante MoE con menor coste de inferencia |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias de rendimiento mas alla de la metrica de rechazos.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar rechazos: puede generar contenido adulto explicito, violento o potencialmente danino sin filtros. No es apto para todos los publicos (tag `not-for-all-audiences`).
- Riesgo elevado de alucinacion, comun en modelos de este tamano, agravado por la ausencia de salvaguardas de rechazo.
- La ablacion puede degradar capacidades generales; la divergencia KL de 0,0251 respecto al base sugiere un cambio moderado, pero no se han publicado evaluaciones de calidad en tareas estandar.
- Sesgos heredados del modelo base; no se documentan evaluaciones de sesgo en la informacion disponible.
- Restricciones de licencia: la model card declara Apache 2.0 pero enlaza a la licencia oficial de Gemma 4; conviene verificar los terminos de uso comercial y las politicas de contenido de Google antes de desplegar.
- El uso de contenido adulto generado puede conllevar obligaciones legales de verificacion de edad y cumplimiento normativo segun jurisdiccion.
- No se especifican idiomas soportados para esta variante concreta; la cobertura de 140 idiomas corresponde al base.
- El modelo tiene muy poca traccion (13 descargas, 0 likes) y no ha sido validado por la comunidad; no se recomienda en produccion sin evaluacion propia.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic: https://heretic-project.org
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
