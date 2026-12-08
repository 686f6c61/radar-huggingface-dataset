# Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8

## Resumen

Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 es una cuantizacion del modelo Ornith-1.5-9B, desarrollado por Ornith AI, adaptada por Xylolabs para su ejecucion en NPUs Tensix de Tenstorrent. El modelo base es un transformer de 9.653.104.368 parametros construido sobre la arquitectura Qwen3.5, que combina capas de atencion con capas DeltaNet (mecanismo de estado recurrente lineal), lo que le permite manejar contextos largos con un coste computacional menor que la atencion cuadratica clasica.

La contribucion de esta ficha no es el modelo en si, sino el formato de pesos: Xylolabs aplica su herramienta tensix-bfp-gptq v0.1.0 para convertir las entradas de DeltaNet, las proyecciones Q/K/V de atencion y las capas MLP a bfloat4 (BFP4), mientras que las salidas de DeltaNet y atencion quedan en bfloat8 (BFP8) y el resto en bf16. El resultado es un checkpoint de 8,231 GB empaquetado que mantiene una divergencia media de 0,0545 en KL respecto al modelo BF16 original.

Es relevante porque demuestra la viabilidad de desplegar modelos de casi 10.000 millones de parametros en hardware de inferencia no-GPU (Tenstorrent Tensix) con perdida de calidad acotada y medible. La licencia MIT del modelo base y la Apache 2.0 del codigo de cuantizacion facilitan su adopcion comercial. El modelo solo declara soporte para ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (estado lineal recurrente) y atencion, base Qwen3.5 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en entradas DeltaNet, Q/K/V y MLP; BFP8 (bfloat8_b) en salidas DeltaNet/atencion; bf16 en el resto |
| Idiomas soportados | en, ko |
| Licencia | MIT (modelo base); Apache 2.0 en el codigo tensix-bfp-gptq |
| Formato de pesos | safetensors (carpeta `bfp4/`, empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B se construye sobre Qwen3.5 e incorpora capas DeltaNet, un mecanismo de atencion lineal con estado recurrente que sustituye parte de la atencion completa para reducir el coste de contexto largo. La model card de esta cuantizacion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base ornith-ai/Ornith-1.5-9B, no incluida aqui.

La innovacion tecnica de esta version es el pipeline de cuantizacion de Xylolabs: tensix-bfp-gptq v0.1.0 aplica GPTQ con formatos de bloque flotante (bfloat4_b y bfloat8_b) especificos del hardware Tensix. La asignacion es selectiva por tipo de tensor, reservando la precision mas baja para las entradas de DeltaNet, Q/K/V y MLP, y bfloat8 para las salidas, con el objetivo de preservar la estabilidad numerica de las activaciones. El repo incluye `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los valores en el dispositivo.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento conmutables: la plantilla admite `enable_thinking=False`, lo que indica soporte de etiquetas think en el modelo base.
- Carga mediante `AutoModelForImageTextToText` en transformers, lo que sugiere soporte de entradas multimodales en el modelo base (no confirmado en esta ficha).
- Ejecucion en NPUs Tenstorrent Tensix tras empaquetado con las herramientas incluidas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el checkpoint esta pensado para ejecutarse en NPUs Tensix, lo que permite servir un modelo de 9.650 millones de parametros sin GPU, usando el flujo de `pack_tensix.py` y `verify_grid.py`.
- Inferencia en entornos con restricciones de memoria: el empaquetado BFP4 reduce el peso a 8,231 GB frente al checkpoint BF16, lo que facilita alojar el modelo en aceleradores con VRAM limitada.
- Asistentes conversacionales en ingles y coreano: la plantilla de chat y el modo sin razonamiento permiten respuestas de baja latencia para atencion al cliente o interfaces de chat.
- Evaluacion de cuantizacion: la metrica de KL media (0,0545) frente a BF16 permite usar este checkpoint como referencia para estudiar el impacto de BFP4 en modelos hibridos con DeltaNet.
- Prototipado de pipelines de cuantizacion: el codigo Apache 2.0 de tensix-bfp-gptq sirve como base para adaptar otros modelos Qwen3.5 a formatos Tensix.
- Investigacion en arquitecturas hibridas: permite experimentar con las capas DeltaNet en un modelo de casi 10.000 millones de parametros sin necesidad de infraestructura GPU de gran escala.
- Generacion de texto en produccion con licencia permisiva: la licencia MIT del modelo base facilita su integracion en productos comerciales.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto al BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (GB) | 8,231 |
| KL media vs BF16 | 0,0545 |

## Requisitos de hardware

- VRAM estimada: el checkpoint empaquetado ocupa 8,231 GB, por lo que se necesita al menos esa cantidad de memoria en el acelerador, mas overhead de activaciones y cache.
- GPU recomendadas: no aplica de forma nativa; el formato esta orientado a NPUs Tensix de Tenstorrent. La carga en transformers con `device_map="auto"` y `dtype=torch.bfloat16` es posible para inspeccion, pero requiere hardware con capacidad suficiente para el modelo en bf16 (aproximadamente 19,3 GB en el repo).
- Cabe en GPU de consumo: en bf16, un modelo de 9.650 millones de parametros requiere alrededor de 19-20 GB, por lo que encaja en GPUs de 24 GB (RTX 3090, RTX 4090) solo si se usa cuantizacion adicional; el formato BFP4 esta pensado para Tensix, no para CUDA.
- Opciones de despliegue: transformers (carga de referencia), herramientas propias `pack_tensix.py` y `verify_grid.py` para Tensix. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8 | 9.653.104.368 | no disponible | MIT | BFP4/BFP8, Tensix |
| ornith-ai/Ornith-1.5-9B (base) | 9.653.104.368 | no disponible | MIT | BF16, GPU |
| Modelos Qwen3.5 de tamano comparable | no disponible | no disponible | Apache 2.0 | safetensors, GPU |

No se dispone de datos de rendimiento de tareas para comparar con alternativas; la unica comparacion publicada es la divergencia KL de 0,0545 frente al modelo base en BF16.

## Limitaciones y advertencias

- Solo se declaran los idiomas ingles y coreano; el rendimiento en castellano no esta garantizado.
- La cuantizacion BFP4 introduce una divergencia medible (KL media 0,0545) respecto a BF16; en tareas sensibles a la precision puede degradarse la calidad.
- El formato esta atado al hardware Tensix; no es un checkpoint generico para GPU y requiere el flujo de empaquetado de Xylolabs.
- No se publican datos de contexto maximo, benchmarks de tareas ni evaluaciones de sesgo o alucinacion.
- La licencia MIT del modelo base es permisiva, pero el codigo de cuantizacion es Apache 2.0 y el modelo base incorpora la licencia Apache 2.0 de Qwen3.5, cuyos avisos deben conservarse.
- La model card no documenta el proceso de entrenamiento del modelo base; para decisiones de produccion conviene consultar la ficha de ornith-ai/Ornith-1.5-9B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix-BFP4-Out8
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Pagina de Ornith-1.5: https://ornith.ai/ornith_1_5.html
