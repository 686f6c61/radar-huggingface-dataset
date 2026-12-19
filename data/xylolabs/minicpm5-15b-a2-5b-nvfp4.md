# Xylolabs/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una cuantizacion en NVFP4 del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por Xylolabs. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que permite un rendimiento cercano a modelos densos mucho mayores con un coste de inferencia reducido. La cuantizacion reduce el peso a 10,28 GB repartidos en dos shards, manteniendo en BF16/FP32 los bloques de atencion, embeddings, lm_head, routers y normalizaciones, y aplicando FP4 con grupo de 16 a la MLP de la capa 0 y a los expertos compartidos y enrutados de las 27 capas MoE.

El modelo esta pensado para generacion de texto conversacional y despliegue en entornos con GPUs NVIDIA que soporten NVFP4 (generacion Blackwell o superior). Su relevancia actual radica en que ofrece una alternativa de cuantizacion de 4 bits con una perdida de calidad muy medida (KL de 0,0327 sobre WikiText-2 y 91,42 % de acuerdo top-1 frente a BF16), lo que lo hace atractivo para servir modelos MoE de 15B en hardware con VRAM limitada. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) |
| Parametros totales | 15B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 2,5B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (compressed-tensors), grupo 16; atencion, embeddings, lm_head, routers y norms en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 10,28 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 27 capas MoE, segun se desprende de la descripcion de la cuantizacion (layer-0 MLP y 27 capas MoE con expertos compartidos y enrutados). La cuantizacion NVFP4 aplica FP4 con grupo de 16 a la MLP de la capa 0 y a los expertos compartidos y enrutados de todas las capas MoE, mientras que los bloques de atencion, embeddings, lm_head, routers y normalizaciones se conservan en BF16/FP32 para preservar la precision en las partes mas sensibles del modelo. El resultado son 10,28 GB de pesos en dos shards, lo que supone una reduccion sustancial frente al modelo base en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas especificas del entrenamiento en la informacion proporcionada. La cuantizacion se evaluo en una NVIDIA H200 con PyTorch (transformers 5.27.0) en modo W4A16, comparando frente a BF16 en WikiText-2, chat y texto held-out.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades esperables de un modelo MoE de 15B, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta poblado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia cuantizada en NVFP4 con precision W4A16 (y W4A4 segun la model card), compatible con el ecosistema compressed-tensors y transformers.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo esta etiquetado como conversational y text-generation, y su cuantizacion de 10,28 GB permite desplegarlo en una sola GPU con VRAM moderada, manteniendo un 91,66 % de acuerdo top-1 frente a BF16 en datos de chat.
- Despliegue de un MoE de 15B en hardware Blackwell: al requerir NVFP4, encaja en GPUs NVIDIA de generacion Blackwell donde un modelo denso de 15B en BF16 no cabria con holgura; los 2,5B de parametros activos reducen el coste por token.
- Evaluacion comparativa de tecnicas de cuantizacion: la model card publica metricas de KL y top-1 frente a BF16, lo que lo convierte en una referencia util para investigadores que comparan NVFP4 con otras cuantizaciones (W4A16, W4A4, GPTQ, etc.).
- Generacion de texto en pipelines de transformers: el modelo es compatible con la libreria transformers (version 5.27.0 documentada) y con compressed-tensors, por lo que se integra directamente en flujos existentes de PyTorch.
- Prototipado de asistentes con requisitos de VRAM ajustados: al reducir el peso a 10,28 GB, permite iterar sobre prompts y flujos conversacionales en entornos de desarrollo con una sola GPU.
- Uso comercial en productos derivados: la licencia Apache-2.0 del modelo base y de la cuantizacion permite integrarlo en aplicaciones comerciales sin restricciones de licencia adicionales.
- Benchmarking de inferencia cuantizada: la model card incluye comparativas de tamano de checkpoint frente a KL y top-1, util para decidir el punto de equilibrio entre VRAM y calidad en despliegues reales.

## Benchmarks y rendimiento

La model card publica metricas de la cuantizacion NVFP4 frente al modelo base en BF16, medidas en NVIDIA H200 con PyTorch (transformers 5.27.0, W4A16):

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---|---|
| Tamano | 10,282 GB | no disponible |
| WikiText-2 KL | 0,032656 | 0 (referencia) |
| WikiText-2 top-1 | 91,42 % | no disponible |
| Chat KL | 0,073943 | 0 (referencia) |
| Chat top-1 | 91,66 % | no disponible |
| Held-out KL | 0,033454 | 0 (referencia) |
| Held-out top-1 | 91,77 % | no disponible |
| Answer check | 36/40 | 38/40 |
| W4A4 answer check | 37/40 | 38/40 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo base ni de la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 10,28 GB en disco; en inferencia W4A16 se necesita ademas memoria para el contexto KV y activaciones, por lo que se recomienda al menos 16-24 GB de VRAM (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card) y GPUs NVIDIA con soporte nativo de NVFP4 (generacion Blackwell). El modelo no es compatible con GPUs sin soporte NVFP4 para la ruta cuantizada.
- Cabe en consumer GPU: no disponible de forma confirmada; las RTX 4090 no soportan NVFP4 de forma nativa, por lo que la ejecucion en consumer GPU requeriria de-cuantizar o usar kernels compatibles.
- Opciones de despliegue: transformers (5.27.0 documentado) con compressed-tensors; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 | 15B totales / 2,5B activos | no disponible | NVFP4 (10,28 GB) | Apache-2.0 | Cuantizacion del base; metricas KL/top-1 publicadas |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | BF16 (modelo base) | Apache-2.0 | Modelo original sin cuantizar |
| Otras cuantizaciones NVFP4 de modelos MoE de ~15B | no disponible | no disponible | NVFP4 | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada, por lo que la comparativa se limita al modelo base y a la propia cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de 15B con 2,5B activos pueden alucinar en tareas de conocimiento factual, aunque no hay datos especificos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el campo de idiomas del repositorio no esta poblado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; se debe conservar el aviso de licencia y el NOTICE.
- Caveat para produccion: la cuantizacion NVFP4 requiere hardware con soporte nativo (Blackwell o superior) para aprovechar la ruta W4A16/W4A4; en GPUs sin soporte NVFP4 el modelo puede no ejecutarse o degradar su rendimiento. Ademas, el recuento de parametros no esta verificado por Hugging Face y no debe inferirse el tamano de pesos o VRAM a partir de el.
- La cuantizacion introduce una perdida medible de calidad (KL de 0,0327 en WikiText-2 y 2 respuestas menos correctas en el answer check: 36/40 frente a 38/40 en BF16), relevante para tareas sensibles a la precision.
- El modelo se publico en diciembre de 2026 y cuenta con 164 descargas y 0 likes, por lo que su validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/accuracy-by-size.csv
