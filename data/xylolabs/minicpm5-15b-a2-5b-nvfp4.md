# Xylolabs/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una version cuantizada en formato NVFP4 del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por Xylolabs. Se trata de un modelo de generacion de texto con arquitectura MoE (mixture of experts) de la familia MiniCPM5, con 15.000 millones de parametros totales y 2.500 millones activos por token, segun el propio identificador del modelo. La cuantizacion NVFP4 comprimida a traves de compressed-tensors reduce el repositorio a 10,28 GB repartidos en dos shards, lo que permite servir el modelo en una unica GPU de centro de datos como la NVIDIA H200 con vLLM 0.35.0.

El problema que resuelve es doble: por un lado, ofrece una variante de pesos en FP4 de 4 bits con granularidad de grupo 16 para los expertos del MoE, manteniendo atencion, embeddings, lm_head, routers y normalizaciones en BF16/FP32; por otro, los datos publicados por el autor muestran que la perdida de calidad frente al modelo BF16 es muy contenida (KL de 0,032656 en WikiText-2 y concordancia top-1 del 91,42 %, con 36/40 aciertos en una comprobacion de respuestas frente a 38/40 en BF16). Es relevante ahora porque demuestra que es viable cuantizar a 4 bits un MoE de este tamano sin degradar gravemente el rendimiento, facilitando despliegues en produccion con vLLM y una licencia permisiva Apache-2.0.

La informacion disponible es limitada: procede de la model card del cuantizador y de los metadatos de Hugging Face, sin datos detallados del modelo base sobre datos de entrenamiento, contexto maximo nativo ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (27 capas MoE, segun la model card); tipo de modulo minicpm5_moe |
| Parametros totales | 15B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | 2.5B (segun denominacion del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible de forma nativa; el ejemplo de despliegue usa --max-model-len 32768 |
| Tipos de cuantizacion | NVFP4 (FP4, grupo 16) para MLP de la capa 0 y expertos compartidos y enrutados de las 27 capas MoE; atencion, embeddings, lm_head, routers y normas en BF16/FP32; etiquetas: nvfp4, compressed-tensors, 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 10,28 GB) |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B es un transformer de tipo MoE con 15B de parametros totales y 2,5B activos, segun la nomenclatura del identificador. La model card de esta variante cuantizada detalla que existen 27 capas MoE, cada una con expertos compartidos y expertos enrutados, y que el MLP de la capa 0 tambien se cuantiza. La cuantizacion NVFP4 emplea FP4 con grupo de 16 en los modulos MLP y MoE, mientras que los bloques de atencion, los embeddings, el lm_head, los routers y las capas de normalizacion se conservan en BF16/FP32 para preservar precision. Los pesos se empaquetan con compressed-tensors en dos shards que suman 10,282 GB.

No hay informacion disponible en el material proporcionado sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas del modelo base. La model card remite a la card del modelo upstream para completar detalles.

## Capacidades

- Generacion de texto conversacional, con pipeline text-generation y etiqueta conversational.
- Razonamiento y respuesta a instrucciones, inferido del uso conversacional declarado; no se aportan detalles sobre modo de pensamiento ni etiquetas think.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio u otras modalidades: no disponible; el modelo es solo de texto.
- Inferencia en vLLM con cuantizacion NVFP4 nativa (W4A4 y W4A16 segun la model card) y compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Ejecucion con ventana de hasta 32.768 tokens en el ejemplo de servicio proporcionado.

## Casos de uso

- Servicio de chat e instrucciones a escala: el modelo se puede desplegar en vLLM con una unica GPU H200 y hasta 32.768 tokens de contexto, lo que permite atender conversaciones multi-turno con contexto amplio y lotes de hasta 64 secuencias concurrentes.
- Asistentes tecnicos internos: el MoE de 2,5B parametros activos reduce el coste por token respecto a un modelo denso de 15B, adecuado para responder consultas sobre documentacion con baja latencia en hardware de centro de datos.
- Procesamiento por lotes de resumenes y clasificacion: la cuantizacion a 10,3 GB permite cargar el modelo en una sola GPU, lo que simplifica pipelines de inferencia offline con throughput elevado.
- Evaluacion de cuantizaciones: el repositorio publica comparativas de divergencia KL y concordancia top-1 frente a BF16, por lo que sirve como referencia para equipos que estudian la viabilidad de FP4 en MoE antes de cuantizar sus propios modelos.
- Prototipado de agentes y aplicaciones conversacionales: la licencia Apache-2.0 y la integracion con vLLM permiten iterar en entornos de desarrollo sin restricciones comerciales de licencia.
- Despliegue en entornos con memoria VRAM limitada: frente a un BF16 de 15B (que requiere del orden de 30 GB solo para pesos), los 10,3 GB de NVFP4 dejan mas espacio para clave-valor y lotes mayores en GPUs de 80 GB o superiores.

## Benchmarks y rendimiento

La model card publica medidas de calidad de la cuantizacion frente a BF16, realizadas en NVIDIA H200 con PyTorch y transformers 5.27.0 en modo W4A16:

| Metrica | Valor NVFP4 | Referencia BF16 |
|---|---|---|
| Tamano | 10,282 GB | No disponible |
| WikiText-2 KL | 0,032656 | No disponible |
| WikiText-2 top-1 | 91,42 % | No disponible |
| Chat KL | 0,073943 | No disponible |
| Chat top-1 | 91,66 % | No disponible |
| Held-out KL | 0,033454 | No disponible |
| Held-out top-1 | 91,77 % | No disponible |
| Answer check | 36/40 | 38/40 |
| W4A4 answer check | 37/40 | 38/40 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 10,282 GB en dos shards; hay que anadir la memoria de clave-valor, el buffer de activaciones y overhead del runtime. El autor indica que el comando de ejemplo arranca en una NVIDIA H200 con --max-model-len 32768 y --max-num-seqs 64.
- GPU recomendadas: NVIDIA H200 segun la model card (vLLM 0.35.0). No se especifican otras GPU; la compatibilidad NVFP4 depende del soporte nativo de FP4 del hardware, por lo que no es una cuantizacion universal para cualquier GPU.
- Cabe en GPU de consumo: no se acredita en la informacion disponible; el modo NVFP4 no es compatible con arquitecturas consumer tipicas y no se aportan datos para RTX 4090 u similares.
- Opciones de despliegue: vLLM (documentado con el comando vllm serve Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 --max-model-len 32768 --max-num-seqs 64); tambien transformers con compressed-tensors (etiqueta transformers y library_name). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 | 15B totales, 2,5B activos (sin verificar) | 32.768 en el ejemplo de vLLM | NVFP4, 10,28 GB | Apache-2.0 | Hugging Face, vLLM |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, 2,5B activos (sin verificar) | No disponible | BF16 sin cuantizar | No disponible en la informacion | Hugging Face |
| Otros modelos MoE de la familia MiniCPM5 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos del modelo base ni de alternativas equivalentes en el material proporcionado para establecer comparativas de rendimiento.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL de 0,032656 en WikiText-2 y 36/40 frente a 38/40 en las comprobaciones de respuestas; conviene validar la calidad en el caso de uso concreto.
- Al ser una cuantizacion W4A16/W4A4 dependiente de NVFP4, el soporte de hardware y de version de runtime es restrictivo; la model card cita vLLM 0.35.0 y transformers 5.27.0 sobre H200.
- El recuento de parametros no esta verificado en los metadatos de Hugging Face; no debe usarse para estimar VRAM directamente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base, lo que impide evaluar riesgos de alucinacion o sesgo de forma fundamentada.
- El modelo es solo de texto; no incluye vision ni audio.
- La licencia Apache-2.0 permite uso comercial con atribucion y conservacion del LICENSE y NOTICE; aun asi, la card no detalla condiciones adicionales sobre el modelo upstream.
- El repositorio tiene pocas descargas (446) y ninguna interaccion en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de referencia de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/accuracy-by-size.csv
