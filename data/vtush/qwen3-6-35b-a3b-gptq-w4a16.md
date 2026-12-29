# vtush/Qwen3.6-35B-A3B-GPTQ-w4a16

## Resumen

vtush/Qwen3.6-35B-A3B-GPTQ-w4a16 es una version cuantizada en W4A16 con GPTQ del modelo Qwen/Qwen3.6-35B-A3B, un transformer MoE multimodal (image-text-to-text) de 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion la ha realizado el usuario independiente vtush sobre el checkpoint base de Qwen, con el objetivo declarado de facilitar el despliegue eficiente en GPUs sin soporte nativo de fp4 o fp8, en particular las NVIDIA de arquitectura Ampere (SM80, como la A100).

El aspecto diferencial de esta ficha es el proceso de calibracion: se han usado 576 muestras (mas de 1,4 millones de tokens) que combinan trazas agenticas en ingles (49,4 %), conversaciones en ruso (35,0 %) y conversaciones generales en ingles (15,7 %), con el fin de preservar la precision de los expertos responsables de cada capacidad. La cuantizacion aplica W4A16 a las proyecciones gate_proj, up_proj y down_proj tanto de los expertos como del experto compartido.

Es relevante ahora porque ofrece una alternativa practica para servir este MoE en vLLM sobre hardware Ampere con una perdida de precision medida muy baja: entre el 92,7 % y el 103,6 % de recuperacion frente al modelo en BF16 segun el benchmark, y con una ventana de contexto de hasta 131.072 tokens en la configuracion de despliegue documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (transformer Mixture-of-Experts, multimodal image-text-to-text), clase Qwen3_5MoeForConditionalGeneration |
| Parametros totales | 35B (segun nombre e ID del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre e ID del modelo; recuento no verificado) |
| Longitud de contexto | 131.072 tokens (configuracion de servidor vLLM documentada) |
| Tipos de cuantizacion | W4A16 int4, GPTQ, group size 128, formato compressed-tensors |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (comprimido, compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts multimodal (image-text-to-text) de la familia Qwen3.5, con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion se ha realizado en el repositorio original, por tanto los detalles concretos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) del modelo base no estan disponibles en la informacion proporcionada.

El proceso de cuantizacion si esta documentado en detalle. Se ejecuto con llmcompressor 0.13.0 y compressed-tensors 0.18.0 sobre una NVIDIA A100-SXM4-80GB (drivers 580.173.02, CUDA 13.0), con transformers 5.14.1 y torch 2.13.0+cu130. El esquema fue GPTQModifier en W4A16 con `actorder="static"`, `dampening_frac=0.01`, calibracion sobre 576 muestras con longitud maxima de 4096 tokens, `moe_calibrate_all_experts=True` y pipeline secuencial. Las capas objetivo son `mlp.experts.{i}.{gate_proj,up_proj,down_proj}` y `shared_expert.{gate_proj,up_proj,down_proj}`, y se conservan los tensores MTP con `save_mtp_tensors_to_checkpoint`. El dataset de calibracion proviene de nvidia/Open-SWE-Traces v1.1, pyromind/agentic-tool-call-dataset-12k, ZeroAgency/ru-big-russian-dataset y mlabonne/open-perfectblend; su desglose es 231 muestras agenticas (727.262 tokens), 212 rusas (515.638 tokens) y 133 inglesas (230.621 tokens).

## Capacidades

- Generacion de texto y conversacion multi-turno en ruso e ingles.
- Razonamiento y matematicas de nivel competitivo: el modelo base obtiene 98,84 en GSM8K-Platinum, 98,0 en MATH-500 (4-shot) y 81,7 en AIME 2025 en BF16.
- Capacidades agenticas y de uso de herramientas: el repo incluye ajustes para `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`, y la calibracion se centro en trazas agenticas de herramientas.
- Razonamiento multi-paso con parser de razonamiento dedicado (`--reasoning-parser qwen3`), lo que implica un modo de pensamiento con etiquetas think.
- Entrada multimodal image-text-to-text segun la arquitectura declarada del modelo base.
- Cumplimiento de instrucciones: 87,43 en IFEval en BF16.
- Capacidad de razonamiento en ruso medido con MGSM ru native-CoT (78,8 en BF16) y Global-MMLU ru (77,88 en BF16).
- Compatible con endpoints (`endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Atencion al cliente bilingue ruso-ingles: con una ventana de hasta 131.072 tokens, el modelo puede mantener conversaciones largas con historial extenso y, gracias al parser de razonamiento qwen3, manejar peticiones que requieran varios pasos antes de responder.
- Agentes con uso de herramientas en produccion: el soporte de tool calling qwen3_coder y la calibracion especifica sobre trazas agenticas (49,4 % del dataset) lo hacen adecuado para asistentes que consultan APIs, buscan informacion y planifican tareas encadenadas.
- Resolucion de problemas matematicos y analisis tecnico: los resultados en GSM8K-Platinum (98,59 tras cuantizar) y MATH-500 (98,0, 4-shot) permiten usarlo como asistente de calculo, verificado por el usuario, en entornos educativos o de ingenieria.
- Generacion y revision de codigo en pipelines: al ofrecer tool calling y compatibilidad con vLLM, puede integrarse como servicio en flujos de integracion para revisar diffs, sugerir correcciones o ejecutar analisis asistido.
- Extraccion y clasificacion de informacion en corpus rusos: los 35.000 millones de parametros con 3.000 activos permiten procesar volumen alto con coste por token contenido, usando el idioma ruso con calidad respaldada por MGSM ru y Global-MMLU ru.
- Despliegue en infraestructura Ampere existente: el objetivo declarado del repo es correr en GPUs sin fp4/fp8 nativo (por ejemplo, A100 80GB), con lo que organizaciones con esa flota pueden servir un MoE de 35B sin migrar a H100.
- Asistentes multimodales de documentos: la arquitectura image-text-to-text permite procesar imagenes y texto, por ejemplo para interpretar capturas o diagramas en soporte tecnico, con la cautela de que su licencia Apach

## Benchmarks y rendimiento

| Benchmark | BF16 | W4A16-GPTQ | Recuperacion |
|---|---|---|---|
| GSM8K-Platinum | 98,84 | 98,59 | 99,75 % |
| MATH-500 (4-shot) | 98,0 | 98,0 | 100,0 % |
| MATH-500 (0-shot) | 87,2 | 86,8 | 99,5 % |
| IFEval | 87,43 | 88,72 | 101,5 % |
| AIME 2025 | 81,7 | 80,0 | 98,0 % |
| Global-MMLU ru | 77,88 | 76,95 | 98,8 % |
| MGSM ru native-CoT | 78,8 | 79,6 | 101,0 % |
| GPQA Diamond | 45,45 | 42,93 | 94,4 % (±3,5 pp stderr) |

Resultados en MERA v2 (MERA Text 2.0):

| Subconjunto | BF16 | W4A16-GPTQ | Recuperacion |
|---|---|---|---|
| Aggregated | 0,391 | 0,387 | 99,0 % |
| Reasoning | 0,522 | 0,525 | 100,6 % |
| Human Centric | 0,385 | 0,357 | 92,7 % |
| Agentic | 0,360 | 0,373 | 103,6 % |
| Culture Specific | 0,322 | 0,320 | 99,4 % |

La medicion se hizo con lm-eval 0.4.14.dev0; los detalles de generacion y de evaluacion de opcion multiple se documentan en la model card. No se han publicado resultados de benchmarks de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 23,9 GB, coherente con pesos cuantizados a 4 bits mas escalas y tensores MTP; la model card documenta un despliegue completo en una unica NVIDIA A100 80GB con `--gpu-memory-utilization 0.90`, que es la referencia empirica disponible.
- GPU recomendadas: NVIDIA A100 80GB (probado); el repo apunta explicitamente a GPUs Ampere (SM80) sin calculo nativo en fp4/fp8. No hay datos de otros modelos de GPU en la informacion disponible.
- GPU de consumo: no se dokumenta que quepa en una GPU de consumo; con 23,9 GB de pesos cuantizados y cache KV para 131.072 tokens, una GPU de 24 GB no da margen para la ventana completa, y no hay pruebas publicadas al respecto. No disponible como conclusion firme.
- Opciones de despliegue: vLLM 0.29.0, con la orden de ejemplo `vllm serve ... --language-model-only --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder --max-model-len 131072`; el repo es compatible con endpoints y con la libreria transformers.
- Latencia y throughput: no disponibles. La model card solo indica que los benchmarks se ejecutaron contra un servidor vLLM local con `num_concurrent=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vtush/Qwen3.6-35B-A3B-GPTQ-w4a16 | 35B totales, 3B activos (segun nombre) | 131.072 tokens | Recuperacion del 92,7 %-103,6 % frente a su BF16 en MERA v2 | Apache 2.0 | Hugging Face (30 descargas, 0 likes) |
| Qwen/Qwen3.6-35B-A3B | 35B totales, 3B activos | no disponible en la informacion | BF16: 98,84 GSM8K-Platinum, 87,43 IFEval, 81,7 AIME 2025 | Apache 2.0 | Hugging Face, modelo base oficial |
| Alternativas cuantizadas de terceros sobre Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible | No disponibles en la informacion proporcionada |

La unica comparacion con datos solidos es frente al modelo base en BF16: esta version mantiene entre el 98 % y el 100 % del rendimiento en la mayoria de benchmarks y cae hasta el 92,7 % en Human Centric de MERA v2 y el 94,4 % en GPQA Diamond (con ±3,5 pp de error estandar).

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision medible: GPQA Diamond baja de 45,45 a 42,93 y Human Centric de MERA v2 cae un 7,3 % frente a BF16.
- La calibracion se ha sesgado deliberadamente hacia ruso e ingles y tareas agenticas; el comportamiento fuera de esos dominios o con otras familias de modelos de calibracion no esta medido.
- La model card solo declara soporte de ruso e ingles; no hay evidencia de otros idiomas en esta version, incluido el castellano.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 3B parametros activos por token; no hay evaluaciones de datos factuales o de halucinacion en la informacion disponible.
- Aunque la licencia es Apache 2.0, que permite uso comercial, la versi

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vtush/Qwen3.6-35B-A3B-GPTQ-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Datasets de calibracion citados en la model card:
  - nvidia/Open-SWE-Traces v1.1 (CC-BY-4.0, © NVIDIA Corporation)
  - pyromind/agentic-tool-call-dataset-12k
  - ZeroAgency/ru-big-russian-dataset
  - mlabonne/open-perfectblend
