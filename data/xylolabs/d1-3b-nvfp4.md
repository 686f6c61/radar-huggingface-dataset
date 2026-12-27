# Xylolabs/d1-3B-NVFP4

## Resumen

d1-3B-NVFP4 es la version cuantizada en NVFP4 (4 bits) de d1-3B, un modelo de decision multimodal de 3.120 millones de parametros desarrollado por LiquidAI sobre la base del modelo vision-lenguaje LFM2.5-VL-3B. La cuantizacion, firmada por Xylolabs, reduce el peso del modelo a 3,28 GB manteniendo una divergencia KL media de 0,04786 y un 88,78 % de acuerdo top-1 respecto a BF16.

A diferencia de un modelo conversacional, d1-3B no genera texto: recibe un estado (texto, JSON, imagenes o una combinacion de ellos) junto con un conjunto de preguntas y devuelve respuestas tipadas y calibradas en una unica pasada hacia delante, con cero tokens de salida. Esa peculiaridad lo situa en el terreno de los modelos de decision (*system one*), pensados para enrutamiento, moderacion, clasificacion y puntuacion de baja latencia.

La relevancia del artefacto reside en la combinacion de tamano reducido, contexto de 32.768 tokens, capacidad multimodal con un codificador de vision SigLIP2 NaFlex de 400 millones de parametros y un peso de 3,28 GB que permite servirlo en GPU consumer o en dispositivos de memoria unificada como el NVIDIA DGX Spark. Segun LiquidAI, el modelo alcanza 48,57 en el Decision Index 0.2.1, el mejor resultado bajo 10B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador de vision SigLIP2 NaFlex (shape-optimized, 400M) y codigo de modelo propio (`lfm2_vl`), cargable con `transformers` y `trust_remote_code=True` |
| Parametros totales | 3,12B (3.120 millones, segun la model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits): 3,28 GB. El autor menciona otras cuantizaciones en `BENCHMARKS.md` y `accuracy-by-size.csv` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`), identica a la del modelo base |
| Formato de pesos | safetensors (libreria `transformers`, 3,3 GB de tamano de repositorio) |

## Arquitectura y entrenamiento

d1-3B esta construido sobre LFM2.5-VL-3B, un modelo vision-lenguaje de 3,1B parametros. d1-3B anade un post-entrenamiento especifico para producir decisiones calibradas en una sola pasada, sin emision de tokens de texto. La arquitectura combina un codificador de vision SigLIP2 NaFlex (400M de parametros, con soporte de resolucion variable) con un tronco de lenguaje de vocabulario 128.000; el modelo se distribuye con codigo propio (`custom_code`), por lo que requiere `transformers>=5.14` y `trust_remote_code=True`.

En la variante d1-3B-NVFP4, Xylolabs aplica cuantizacion NVFP4 (pesos a 4 bits, W4A16) gestionada mediante NVIDIA ModelOpt; las capas que vLLM fusiona comparten una unica escala de cuantizacion. No se publican en la informacion disponible detalles concretos sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO), mas alla del post-entrenamiento para decisiones citado en la model card del base. El repositorio se actualizo el 23 de diciembre de 2026 para reemplazar pesos y corregir la configuracion.

## Capacidades

- Generacion de respuestas tipadas y calibradas (si/no, seleccion entre opciones nombradas, puntuaciones) en una unica pasada con cero tokens de salida.
- Procesamiento multimodal: entrada de texto, JSON, imagenes o combinaciones de ellos en un mismo estado.
- Razonamiento de decision (*system one*) con calibracion orientada a umbrales.
- Soporte de multiples preguntas formuladas sobre el mismo estado en una sola llamada.
- Vision para inspeccion visual y puntuacion de imagenes (74,1 de media en 11 benchmarks publicos de imagen, frente a 73,9 del base LFM2.5-VL-3B).
- No es un modelo conversacional: no redacta texto libre ni gestiona dialogo multi-turno.
- Soporte de tool calling / function calling: no disponible especificamente; su uso previsto es como componente de clasificacion o puntuacion dentro de pipelines y guardrails de agentes.
- Capacidades multilingues: no disponibles.
- Compatible con puntos de conexion de vLLM con cuantizacion `modelopt_fp4`.

## Casos de uso

- Enrutamiento y triaje de peticiones: dada una entrada de usuario (texto y eventualmente imagen) y un conjunto de categorias, el modelo devuelve la categoria elegida en una sola pasada, lo que permite enrutar trafico hacia modelos especializados con latencia de milisegundos.
- Moderacion de contenido: clasificacion de texto o imagenes como aptas o no aptas mediante respuestas si/no calibradas, con umbrales configurables para ajustar la tasa de falsos positivos.
- Clasificacion de intencion y tema: extraccion de etiquetas de intento o de tema en un flujo de atencion al cliente a partir de estado JSON y contexto de hasta 32.768 tokens.
- Comprobacion de extracciones (extraction checks): validar si un campo extraido de un documento o de una imagen es correcto, como paso de verificacion en pipelines de automatizacion documental.
- Reranking: puntuacion de candidatos generados por un recuperador o por otro modelo, empleando el contexto largo para evaluar relevancia respecto a una consulta.
- Puntuacion tipo LLM-as-a-judge: asignacion de notas calibradas a respuestas o salidas de modelos en procesos de evaluacion automatizada.
- Guardrails de agentes: verificacion en cada paso de un agente de si la siguiente accion propuesta es segura o coherente, antes de ejecutarla.
- Inspeccion visual industrial: deteccion de defectos o verificacion de estado en imagenes con entrada multimodal y respuesta si/no de baja latencia.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo top-1 sobre 80 ventanas de WikiText-2, 39 de chat y 40 reservadas de 512 tokens, usando las escalas de peso que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Reservado KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,28 GB | 0,05311 | 0,03333 | 0,05714 | 0,04786 | 88,78 % | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad reservado |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 56,4 | 34,1 |
| BF16, NVIDIA DGX Spark | - | 53,8 | 32,5 |

Con activaciones tambien en 4 bits, la perplejidad en el DGX Spark fue de 57,9 y 35,6 en lugar de 56,4 y 34,1.

Metricas del modelo de decision base (d1-3B), segun LiquidAI: 48,57 en el Decision Index 0.2.1 (por delante de Decider 35B-A3B con 47,11) y 74,1 de media en 11 benchmarks publicos de imagen. No se han publicado resultados de MMLU, HumanEval o GSM8K aplicables, dado que el modelo no es de generacion de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso cuantizado ocupa 3,28 GB; en vLLM con `--max-model-len 32768` hay que anadir el sobrecoste de cache KV y activaciones. El autor recomienda `--gpu-memory-utilization 0.8` en el DGX Spark (memoria compartida entre CPU y GPU).
- GPU recomendadas: NVIDIA DGX Spark (plataforma validada por el autor con vLLM 0.35.0rc1.dev499); el modelo base reporta 8 ms por decision en NVIDIA RTX 4090, 9 ms en AMD MI325X y 30 ms en Apple M5 Pro.
- GPU consumer: si, gracias a los 3,28 GB de pesos cabe en GPUs consumer con soporte de NVFP4 o en las que vLLM permita emular/compatibilizar el formato; la latencia reportada en RTX 4090 (8 ms por decision) corresponde al modelo base.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/d1-3B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`) y `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`. No se documentan en la informacion disponible configuraciones para llama.cpp, Ollama ni TGI.
- Latencia estimada: 8 ms por decision en RTX 4090, 9 ms en MI325X y 30 ms en Apple M5 Pro para el modelo base; no se publica latencia concreta para la version NVFP4. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/d1-3B-NVFP4 | 3,12B (cuantizado 4 bits, 3,28 GB) | 32.768 | KL media 0,04786; top-1 88,78 %; perplejidad WikiText-2 56,4 (DGX Spark) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-3B (BF16) | 3,12B | 32.768 | KL 0 (referencia); top-1 100 %; perplejidad WikiText-2 53,8 (DGX Spark); Decision Index 48,57 | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-VL-3B | 3,1B | no disponible | 73,9 de media en 11 benchmarks de imagen | LFM Open License v1.0 | Hugging Face |
| Decider 35B-A3B | 35B totales (MoE) | no disponible | Decision Index 47,11 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo conversacional ni escribe texto: cualquier expectativa de generacion libre o de chat multi-turno no se cumple.
- Riesgo de alucinacion inherente a respuestas si/no o de seleccion: las salidas estan calibradas, pero no exentas de error; conviene aplicar umbrales y verificacion adicional en dominios sensibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados no disponibles; la cobertura linguistica del modelo base no esta documentada en esta ficha.
- Licencia LFM Open License v1.0: es preciso revisar el archivo `LICENSE` para conocer las restricciones de uso comercial, dado que no es una licencia permisiva estandar.
- Requiere `transformers>=5.14` y `trust_remote_code=True` por el codigo personalizado del modelo, lo que implica revisar el codigo remoto antes de ejecutarlo en produccion.
- Los pesos y la configuracion se actualizaron el 23 de diciembre de 2026; las descargas anteriores a esa fecha deben repetirse.
- El rendimiento con activaciones en 4 bits degrada frente a W4A16 (perplejidad 57,9 y 35,6 frente a 56,4 y 34,1).
- La cuantizacion NVFP4 exige soporte especifico en vLLM (`modelopt_fp4`); no se garantiza compatibilidad con otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/d1-3B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Modelo base de vision-lenguaje: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Blog de LiquidAI sobre d1: https://www.liquid.ai/blog/open-d1
- Demos de d1-3B (Open d1 Arcade): https://huggingface.co/spaces/LiquidAI/system-one-arcade
- Playground de LFM: https://playground.liquid.ai/
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Discord de LiquidAI: https://discord.com/invite/liquid-ai
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia arXiv asociada en los tags: arxiv:2511.23404
