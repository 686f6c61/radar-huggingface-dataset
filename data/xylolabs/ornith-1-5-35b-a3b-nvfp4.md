# Xylolabs/Ornith-1.5-35B-A3B-NVFP4

## Resumen

Ornith-1.5-35B-A3B-NVFP4 es una cuantizacion NVFP4 del modelo multimodal ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs. El modelo base es un transformer MoE (mezcla de expertos) de tipo qwen3_5_moe con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El nombre indica 35B de parametros totales con 3B activos por token, aunque el recuento de parametros de Hugging Face figura como no verificado.

La relevancia de esta ficha reside en la cuantizacion: Xylolabs aplica ModelOpt en modo MIXED_PRECISION con W4A16 (pesos NVFP4, activaciones de 16 bits) y proyecciones de atencion en FP8, manteniendo en BF16 la vision, los routers, las normas, los embeddings y el modulo MTP nativo. El resultado ocupa 23,420 GB en 5 shards, lo que reduce de forma sustancial el peso del checkpoint BF16 original y facilita el despliegue en GPUs con memoria limitada.

El modelo se distribuye bajo licencia MIT, con licencia Qwen upstream incluida, y esta etiquetado como compatible con endpoints. El repositorio tiene 60 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos MoE y lm_head; FP8 en proyecciones de atencion; BF16 en vision, MTP, embeddings, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT (con UPSTREAM_QWEN_LICENSE y NOTICE) |
| Formato de pesos | safetensors (5 shards, 23,420 GB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer de mezcla de expertos (MoE) del tipo qwen3_5_moe, con expertos enrutados y compartidos. La cuantizacion de Xylolabs emplea OBS/GPTQ para asignar precision mixta: los expertos MoE enrutados y compartidos y la cabeza lm_head se almacenan en NVFP4 con activaciones W4A16; las proyecciones de atencion usan FP8; y el modulo de vision (model.visual.*), el MTP nativo (mtp.*), los embeddings, los routers y las normas permanecen en BF16. Esta combinacion busca preservar las capas mas sensibles a la cuantizacion mientras reduce el peso de las capas dominantes en parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. La model card tampoco detalla innovaciones tecnicas del modelo base mas alla de la presencia de un modulo MTP nativo (multi-token prediction), que se mantiene en BF16 en esta cuantizacion. La cuantizacion se realizo sobre la revision 10fbf86fed7ecee4a061f8b499a618f46001cac1 del checkpoint upstream.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational).
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Modulo MTP nativo (multi-token prediction) presente en el checkpoint, mantenido en BF16.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas, fotos de productos o documentos escaneados, combinando la entrada de imagen con texto en un unico pipeline image-text-to-text. La cuantizacion NVFP4 reduce el coste de servir el modelo en produccion.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados mediante la entrada de vision y la generacion de texto estructurado a partir de ella.
- Asistente de soporte tecnico con capturas de pantalla: interpretacion de errores mostrados en imagenes y generacion de respuestas correctivas, aprovechando la ventana de contexto del modelo base (longitud no disponible).
- Despliegue en GPUs de gama alta con memoria limitada: al ocupar 23,420 GB en NVFP4, el checkpoint cabe en GPUs de 24 GB o superiores con margen para el contexto y el runtime, lo que permite servir un modelo de 35B totales en hardware menos costoso que el BF16 original.
- Clasificacion y etiquetado de imagenes con justificacion textual: generacion de descripciones y etiquetas para datasets de imagenes en pipelines de curacion de datos.
- Prototipado de agentes multimodales: integracion en flujos conversacionales que requieren alternar entre texto e imagen, con la ventaja de la licencia MIT para uso comercial y modificacion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y transformers 5.27.0 en modo W4A16:

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0.057174 | 89.70% |
| Chat | 0.080168 | 91.13% |
| Held-out text | 0.055544 | 91.17% |
| Answer check | — | 39/40 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md y accuracy-by-size.csv para la comparativa completa con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 23,420 GB en NVFP4; se necesita al menos esa cantidad mas el overhead de contexto y runtime, por lo que se recomienda una GPU de 24 GB o superior para inferencia basica.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision de la model card); GPUs con soporte NVFP4 (arquitecturas Blackwell) para aprovechar el formato nativo. No se confirma compatibilidad con GPUs anteriores sin conversion.
- Cabe en consumer GPU: si el peso de 23,420 GB encaja en una GPU de 24 GB (por ejemplo RTX 4090), aunque el margen para contexto es reducido; no se dispone de datos de latencia ni throughput.
- Opciones de despliegue: transformers (libreria declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-35B-A3B-NVFP4 | 35B totales / 3B activos (no verificado) | no disponible | NVFP4 + FP8 + BF16 mixto | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | BF16 | MIT | Hugging Face |
| Otras cuantizaciones de Ornith-1.5-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | FP8 y otras (referenciadas en BENCHMARKS.md) | MIT | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision frente al BF16: KL de 0.057 en WikiText-2 y top-1 de 89.70%, segun la model card. Evaluar en la tarea concreta antes de produccion.
- El recuento de parametros de Hugging Face figura como no verificado; el tamano de 35B/3B proviene del nombre del modelo y no de una medicion confirmada.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia es MIT, lo que permite uso comercial, pero se incluyen UPSTREAM_QWEN_LICENSE y NOTICE que deben revisarse y respetarse.
- El formato NVFP4 requiere hardware compatible (Blackwell) para rendimiento nativo; en GPUs anteriores puede no haber soporte o requerir conversion.
- No se confirma soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse para pipelines que dependan de esas capacidades.
- La longitud de contexto no esta disponible, lo que impide dimensionar casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL media: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/resolve/main/accuracy-top1-dark.png
