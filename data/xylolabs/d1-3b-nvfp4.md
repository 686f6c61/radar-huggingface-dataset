# Xylolabs/d1-3B-NVFP4

## Resumen

d1-3B-NVFP4 es una version cuantizada en NVFP4 del modelo de decision multimodal LiquidAI/d1-3B, publicada por Xylolabs. El modelo base, desarrollado por Liquid AI, es un modelo de 3,12B parametros construido sobre LFM2.5-VL-3B y post-entrenado para emitir decisiones calibradas y tipadas (si/no, eleccion entre opciones, puntuaciones) en un unico forward pass sin generar tokens de salida. Esta cuantizacion reduce el peso del modelo a 3,28 GB en formato NVFP4, pensada para inferencia en GPUs NVIDIA con soporte de FP4.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo coste computacional para tareas de enrutamiento, moderacion, clasificacion y evaluacion automatica, con soporte multimodal (texto e imagen) y una latencia muy baja: 8 ms por decision en una RTX 4090 segun los datos del autor. El modelo no es un modelo conversacional y no genera texto libre; su salida es estructurada y tipada.

La cuantizacion NVFP4 de Xylolabs mantiene la licencia LFM Open License v1.0 del modelo base y se distribuye en safetensors con codigo propio, requiriendo `trust_remote_code=True` y `transformers>=5.14`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: LFM2.5-VL-3B, multimodal vision-lenguaje con encoder SigLIP2 NaFlex 400M) |
| Parametros totales | 3,12B (modelo base); tamano del repo cuantizado: 3,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), 8-bit segun tags, modelopt |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (NVFP4 cuantizado, 3,28 GB) |

## Arquitectura y entrenamiento

El modelo base d1-3B se construye sobre LFM2.5-VL-3B, un modelo vision-lenguaje de 3,1B parametros con un encoder visual SigLIP2 NaFlex de 400M y un vocabulario de 128.000 tokens. Sobre esa base, Liquid AI aplica un post-entrenamiento orientado a decisiones de un solo paso: el modelo recibe un estado (texto, JSON, imagenes o una mezcla) y un conjunto de preguntas tipadas, y devuelve respuestas calibradas sin generar tokens de salida. El modelo cuantizado por Xylolabs aplica cuantizacion NVFP4 con dos variantes, W4A16 y W4A4, mediante modelopt.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La cuantizacion se evalua frente al modelo base en BF16 sobre 80 fragmentos de WikiText-2, 39 de chat sintetico y 40 de prosa retenida, a 512 tokens, midiendo divergencia KL y acuerdo Top-1.

## Capacidades

- Decisiones calibradas y tipadas en un unico forward pass: preguntas de tipo si/no, eleccion entre opciones nombradas y puntuacion sobre criterios.
- Procesamiento multimodal: texto, JSON, imagenes o combinaciones de ellos como estado de entrada.
- Clasificacion de intencion y tema, enrutamiento y triaje.
- Moderacion de contenido y guardrails para agentes.
- Reranking y evaluacion automatica (LLM-as-a-judge) con puntuaciones.
- Inspeccion visual: la imagen puede constituir el estado completo de la decision.
- No es un modelo conversacional: no genera texto libre ni mantiene dialogos multi-turno.
- Soporte de tool calling y agentes: no disponible como capacidad propia; el modelo se orienta a decisiones dentro de pipelines, no a la orquestacion de herramientas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de preguntas tipadas (equipo responsable, urgencia, si requiere reembolso) y devuelve la decision en un solo paso, con latencia de milisegundos, lo que permite integrarlo en la primera linea de un pipeline de atencion al cliente.
- Moderacion de contenido en plataformas: clasificacion si/no y por categorias sobre texto e imagenes, aprovechando la ventana de 32.768 tokens para evaluar publicaciones largas o hilos completos sin trocear.
- Guardrails para agentes LLM: verificacion de si una accion propuesta por un agente cumple politicas (por ejemplo, si una solicitud implica un reembolso o una operacion sensible) antes de ejecutarla, con coste de inferencia minimo.
- Triaje de imagenes en inspeccion visual: el modelo evalua una fotografia como estado completo y responde preguntas de si/no o eleccion entre categorias, adecuado para control de calidad o deteccion de defectos en lineas de produccion.
- Reranking y evaluacion automatica: puntuacion de respuestas generadas por otros modelos (LLM-as-a-judge) con criterios definidos, usando la salida tipada como senal de seleccion en pipelines de RAG o generacion.
- Extraccion y validacion de datos estructurados: comprobacion de si un JSON o un formulario cumple condiciones concretas antes de enviarlo a un sistema posterior, sin necesidad de generar texto explicativo.
- Clasificacion de intencion en asistentes de voz o chat: determinacion de la intencion del usuario entre opciones nombradas en una sola pasada, con latencia de 8 ms en RTX 4090, compatible con requisitos de tiempo real.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la cuantizacion frente al modelo base en BF16 sobre NVIDIA H200, con 80 fragmentos de WikiText-2, 39 de chat sintetico y 40 de prosa retenida a 512 tokens:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,28 GB | 0,05076 | 0,03127 | 0,06114 | 0,04772 | 88,90% | 7/7 |
| Xylolabs NVFP4 (W4A4) | 3,28 GB | 0,16764 | 0,09712 | 0,14492 | 0,13656 | 81,72% | 7/7 |

Datos del modelo base d1-3B segun la model card: Decision Index 0.2.1 de 48,57 (mejor modelo de decision por debajo de 10B, por delante de Decider 35B-A3B con 47,11); 74,1 en 11 benchmarks publicos de imagen (LFM2.5-VL-3B: 73,9); latencia de 8 ms por decision en NVIDIA RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 3,3 GB en NVFP4 (3,28 GB de pesos), por lo que se requiere aproximadamente 4-6 GB de VRAM contando overhead de activaciones y el encoder visual SigLIP2.
- GPU recomendadas: NVIDIA H200 (usada para la evaluacion de precision), GPUs NVIDIA con soporte de FP4 para la cuantizacion NVFP4; el modelo base reporta latencias en RTX 4090 y AMD MI325X.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en GPUs NVIDIA con al menos 6-8 GB de VRAM y soporte de la cuantizacion; en Apple M5 Pro el modelo base reporta 30 ms por decision.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/d1-3B-NVFP4 --quantization modelopt_fp4`; tambien transformers con `trust_remote_code=True` y `transformers>=5.14`. No se indica soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 8 ms por decision en RTX 4090, 9 ms en MI325X y 30 ms en M5 Pro (datos del modelo base); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/d1-3B-NVFP4 | 3,12B (cuantizado NVFP4) | 32.768 | No disponible para la version cuantizada (base: 48,57) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-3B | 3,12B | 32.768 | 48,57 | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-VL-3B | 3,1B | No disponible | No disponible (modelo base generalista, no de decision) | No disponible | Hugging Face |
| Decider 35B-A3B | 35B (MoE) | No disponible | 47,11 | No disponible | No disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros modelos de decision de tamano similar.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto libre ni mantiene dialogos multi-turno; su uso esta restringido a decisiones tipadas.
- La variante W4A4 presenta una divergencia KL notablemente mayor que W4A16 (Mean KL 0,13656 frente a 0,04772) y un acuerdo Top-1 inferior (81,72% frente a 88,90%), por lo que W4A16 es preferible cuando la precision importa.
- Riesgo de alucinacion en las decisiones: aunque la salida es tipada, el modelo puede asignar categorias incorrectas en entradas ambiguas; se recomienda validacion en produccion.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: LFM Open License v1.0 (license: other); es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial.
- Requiere `trust_remote_code=True` y `transformers>=5.14`, lo que implica ejecutar codigo propio del modelo.
- La cuantizacion NVFP4 depende de soporte hardware y de software (vLLM con `modelopt_fp4`); no se garantiza su funcionamiento en todas las plataformas.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/d1-3B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Modelo LFM2.5-VL-3B: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Blog de Liquid AI sobre d1: https://www.liquid.ai/blog/open-d1
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de LFM: https://playground.liquid.ai/
- Demo Open d1 Arcade: https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv): https://arxiv.org/abs/2511.23404
- Benchmarks completos: https://huggingface.co/Xylolabs/d1-3B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/d1-3B-NVFP4/blob/main/accuracy-by-size.csv
