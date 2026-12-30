# Xylolabs/d1-3B-NVFP4

## Resumen

Xylolabs/d1-3B-NVFP4 es una cuantizacion NVFP4 (W4A16, pesos en 4 bits y activaciones en 16) de LiquidAI/d1-3B, un modelo multimodal de decision de 3,12B parametros desarrollado por Liquid AI sobre LFM2.5-VL-3B. No es un modelo de chat: recibe un estado (texto, JSON, imagenes o una mezcla) junto a un conjunto de preguntas y devuelve respuestas tipadas y calibradas en una sola pasada, sin generar tokens de salida. La cuantizacion la firma Xylolabs, con el formateo y la validacion necesarios para servirlo en vLLM con el backend ModelOpt FP4.

Esta variante cuantizada ocupa 3,28 GB y reduce los requisitos de memoria frente al BF16 original, manteniendo una divergencia KL media de 0,04786 y un 88,78% de acuerdo top-1 respecto al modelo BF16 sobre ventanas de 512 tokens. Su relevancia actual radica en que permite ejecutar modelos de decision en GPU de consumo y en plataformas como NVIDIA DGX Spark o Apple M5 Pro, con latencias de milisegundos por decision.

La cuantizacion es relevante especialmente en pipelines de agentes y moderacion, donde el cuello de botella son las decisiones frecuentesmas y de baja latencia (routing, triage, guardrails), no la generacion de texto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de decision (image-text-to-text), tipo `lfm2_vl` con codificador visual SigLIP2 NaFlex shape-optimized de 400M |
| Parametros totales | 3,12B (codificador visual incluido) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits, activaciones en 16 bits), esquema ModelOpt FP4 |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors |

Otros datos: tamano del repositorio 3,3 GB; vocabulario de 128.000 tokens; requiere `transformers>=5.14` y `trust_remote_code=True`; pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

d1-3B se construye a partir de LFM2.5-VL-3B, un modelo vision-language de proposito general de 3,1B parametros, mediante un post-entrenamiento orientado a decisiones calibradas en una sola pasada. Incluye un codificador visual SigLIP2 NaFlex con optimizacion de forma de 400M parametros, admite imagenes y texto en el mismo estado de entrada y trabaja con una ventana de 32.768 tokens y un vocabulario de 128.000 entradas.

El modelo original no genera texto: procesa el estado y las preguntas y devuelve respuestas tipadas (si/no, seleccion entre opciones nombradas o una valoracion) con calibracion, usando tecnicas de rafaga unica cero tokens de salida. La version NVFP4 aplica cuantizacion de pesos en 4 bits con escalas compartidas en capas que vLLM fusiona; segun la model card, los pesos se actualizaron el 2026-12-23 y se corrigio la configuracion. No se publican detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Decisiones tipadas en una sola pasada: respuestas si/no, seleccion entre opciones nombradas, clasificacion de intencion o tema, extraccion con verosimilitud y valoraciones tipo LLM-as-a-judge.
- Entrada multimodal: imagenes y texto combinados en el mismo estado, con codificador SigLIP2 NaFlex.
- Entrada estructurada: acepta textos, JSON e imagenes como estado, lo que facilita integrarlo en pipelines de agentes.
- Calibracion de confianza: las respuestas buscan ser calibradas, util para guardrails y filtros en automatico.
- Latencia baja: 8 ms por decision en NVIDIA RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro (datos del original BF16).
- Razonamiento multi-paso: no disponible; el modelo esta pensado para decisiones de un solo paso y no como chat.
- Tool calling / function calling: no disponible de forma especifica.
- Generacion de texto: no disponible; segun la model card, no escribe texto ni es un modelo conversacional.

## Casos de uso

- Routing y triage de peticiones: el modelo evalua un estado (por ejemplo un ticket de soporte en JSON) y decide a que cola, departamento o politica enviarlo en una sola pasada, con 32K de contexto para incluir el historial completo.
- Moderacion de contenido: clasifica texto e imagenes con respuestas si/no o categorias nombradas, a 8 ms por decision en RTX 4090, lo que permite filtrar en tiempo real.
- Guardrails para agentes: intercepta la salida de un agente y emite un veredicto tipado (permitir, bloquear, escalar) antes de ejecutar acciones, con la calibracion como control de confianza.
- Inspeccion visual automatizada: con el codificador SigLIP2 puede revisar imagenes (defectos, etiquetas, contenido) y responder preguntas concretas sobre ellas sin consumir tokens de salida.
- Reranking y evaluacion LLM-as-a-judge: puntua opciones o respuestas candidatas en una pasada, util en pipelines de recuperacion o en validacion de salidas de otros modelos.
- Clasificacion de intencion y tema en produccion: procesa lotes de conversaciones o feedback de cliente en JSON y devuelve etiquetas tipadas, con un despliegue compacto (3,3 GB de pesos) en GPU de 8 GB.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al modelo BF16, medidas sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas de held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,28 GB | 0,05311 | 0,03333 | 0,05714 | 0,04786 | 88,78% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 56,4 | 34,1 |
| BF16, NVIDIA DGX Spark | - | 53,8 | 32,5 |

Con activaciones de 4 bits ademas de pesos, la perplejidad en DGX Spark fue de 57,9 y 35,6 en lugar de 56,4 y 34,1.

La model card del modelo base indica adicionalmente que d1-3B obtiene 48,57 en el Decision Index 0.2.1 (mejor modelo de decision por debajo de 10B, por delante de Decider 35B-A3B con 47,11) y 74,1 en 11 benchmarks publicos de imagen (LFM2.5-VL-3B: 73,9). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,3 GB de pesos mas 0,5 GB de cache para una ventana de 32K; la model card recomienda planificar una GPU de 8 GB contando los buffers de vLLM.
- GPU recomendadas: NVIDIA DGX Spark validada como plataforma de referencia (vLLM 0.35.0rc1.dev499); AMD MI325X y NVIDIA RTX 4090 aparecen con latencias medidas en la model card del modelo original.
- GPU de consumo: cabe en GPU de consumo; 8 GB de VRAM es el objetivo, y el modelo original se midio a 8 ms por decision en RTX 4090.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando de inicio publicado en la model card); el modelo usa `lfm2_vl`, por lo que el soporte de llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: latencias de la model card original para el d1-3B BF16: 8 ms por decision en NVIDIA RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro; no se publican cifras de throughput para la version NVFP4.
- Almacenamiento: 3,3 GB de repositorio en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Xylolabs/d1-3B-NVFP4 | 3,12B | 32.768 | LFM Open License v1.0 | HF, vLLM (ModelOpt FP4) | Cuantizacion NVFP4 de d1-3B; 0,04786 de KL medio frente a BF16 |
| LiquidAI/d1-3B | 3,12B | 32.768 | LFM Open License v1.0 | HF, espacios de demo | Base BF16; mejor modelo de decision bajo 10B en Decision Index 0.2.1 (48,57) |
| LiquidAI/LFM2.5-VL-3B | 3,1B | no disponible | no disponible | HF | General-purpose vision-language, base sin post-entrenamiento de decisiones |
| Decider 35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo de decision comparado en la model card: 47,11 frente a 48,57 de d1-3B |

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto libre; solo sirve para respuestas tipadas en una pasada.
- Sesgos: no se describen en la model card; al no publicarse la composicion del dataset, no hay informacion sobre sesgos de entrenamiento.
- Alucinacion: las respuestas calibradas reducen el riesgo pero no lo eliminan; en decisiones criticas conviene combinar con umbrales de confianza y revision humana.
- Idiomas: la lista de idiomas soportados no esta disponible; no asumir cobertura multilingue amplia sin validar.
- Licencia: LFM Open License v1.0, no open source estricta; revisar las condiciones de uso comercial antes de produccion.
- Cuantizacion: los pesos se actualizaron el 2026-12-23 y la configuracion se corrigio; las descargas anteriores pueden ser incorrectas.
- Requiere codigo propio: `trust_remote_code=True` y `transformers>=5.14`; no hay soporte documentado en llama.cpp, Ollama o TGI.
- La cuantizacion NVFP4 se valida en vLLM a traves del backend ModelOpt FP4; otras herramientas pueden no soportar el formato.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/d1-3B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Modelo LFM2.5-VL-3B: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/d1-3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Blog de Liquid AI sobre open d1: https://www.liquid.ai/blog/open-d1
- Demos (Open d1 Arcade): https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Documentacion y playground de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome y https://playground.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Ficheros de la cuantizacion: https://huggingface.co/Xylolabs/d1-3B-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/d1-3B-NVFP4/blob/main/accuracy-by-size.csv
- Paper referenciado en los tags: https://arxiv.org/abs/2511.23404
