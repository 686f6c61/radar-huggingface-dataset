# Xylolabs/clairic-flash-NVFP4

## Resumen

clairic-flash-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo multimodal Cloudflare/clairic-flash, publicada por Xylolabs el 8 de diciembre de 2026. El modelo trabaja en la tarea image-text-to-text, es decir, recibe imagenes y texto y genera texto, y se distribuye en formato transformers compatible con vLLM mediante la cuantizacion `modelopt_fp4`. Se apoya en una arquitectura de la familia qwen3_5 segun las etiquetas del repositorio, aunque el numero de parametros no esta publicado.

La relevancia de esta publicacion radica en que reduce el peso del modelo a 9,36 GB en safetensors, con pesos de cuantizacion en grupos de 16 pesos y sin escalas de activacion, manteniendo vision y proyector en BF16. Con ello es posible servir el modelo en una unica NVIDIA DGX Spark o en GPUs consumer de gama alta con 24 GB de VRAM, con una degradacion de calidad medida (KL medio de 0,02664 frente a BF16 y un 93,05 % de acuerdo top-1). La licencia es Apache 2.0, heredada de la revision fijada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia qwen3_5 (transformers); no se detalla si es densa o MoE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor usado en el arranque de vLLM documentado) |
| Tipos de cuantizacion | NVFP4 (W4A16) con OBS/GPTQ en grupos de 16 pesos; vision y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, modelo cuantizado ModelOpt) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Cloudflare/clairic-flash en la revision 36ad68b99956. La cuantizacion se ha realizado con ModelOpt usando cuantizacion de segundo orden (OBS/GPTQ) en grupos de 16 pesos, en esquema W4A16: pesos de 4 bits y activaciones de 16 bits. Las capas de vision y el proyector conservan precision BF16, por lo que la rama visual no se ve afectada por la perdida de precision.

El repositorio contiene unicamente los pesos del modelo de lenguaje: no incluye `clair_head.safetensors` ni el `clairic_runtime`, lo que implica que el pipeline de inferencia debe aportar esas piezas por separado si son necesarias. En la actualizacion del 23 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una unica escala y para eliminar las escalas de activacion de los ficheros. No se han publicado datos sobre la composicion del dataset de entrenamiento del modelo base, ni sobre el uso de RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento por pasos: la model card menciona que el modelo produce razonamiento interno mediante etiquetas think antes de responder.
- Respuestas conversacionales de varios turnos, segun la etiqueta conversational del repositorio.
- Comprension de imagenes: responde a preguntas visuales, con vision y proyector en BF16.
- Integracion con vLLM y despliegue compatible con endpoints, segun las etiquetas endpoints_compatible y library transformers.
- Soporte completo de tool calling y function calling: no disponible en la informacion.
- Capacidades de audio u otras modalidades distintas de texto e imagen: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con la consulta del usuario y generar respuestas conversacionales multi-turno, con una ventana de 32768 tokens que permite arrastrar historial extenso.
- Extraccion de informacion de documentos escaneados: procesamiento de facturas, recibos o formularios en imagen para generar campos estructurados en texto, aprovechando que la rama visual mantiene precision BF16.
- Despliegue en estaciones de trabajo de un solo nodo o DGX Spark: al ocupar 9,36 GB en NVFP4 y estar probado en una DGX Spark con vLLM, es adecuado para entornos locales con memoria compartida CPU/GPU y un limite de `--gpu-memory-utilization 0.8`.
- Asistente de analisis de imagenes tecnicas: interpretacion de diagramas, esquemas o fotografias de equipos para generar explicaciones en texto en un flujo de soporte interno.
- Servicio conversacional en produccion con vLLM: el checkpoint documenta una configuracion de arranque (`--max-model-len 32768 --max-num-batched-tokens 8192`), lo que permite servir peticiones batcheadas con API compatible con OpenAI.
- Evaluacion rapida de calidad antes de adoptar el modelo base: la cuantizacion incluye metricas comparativas frente a BF16 (KL y acuerdo top-1) que sirven para decidir si la perdida es aceptable en una tarea concreta antes de desplegar la version completa.
- Prototipado de agentes con codigo: la model card sugiere un flujo de agente de codificacion para arrancar el modelo en vLLM, util para entornos de desarrollo que automatizan el despliegue.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas reservadas de 512 tokens, usando las escalas de peso que aplica vLLM.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 9,36 GB | 0,02256 | 0,02516 | 0,03219 | 0,02664 | 93,05 % | 6/7 (BF16: 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 17,7 | 16,1 |
| BF16, NVIDIA DGX Spark | - | 17,1 | 15,9 |

Notas adicionales de la model card: con activaciones tambien en 4 bits, la perplejidad en DGX Spark sube a 18,3 y 16,7 en lugar de 17,7 y 16,1. En 25 de 243 preguntas sobre imagenes el modelo no dio respuesta final, mayoritariamente porque se detuvo justo despues del razonamiento; BF16 lo hizo en 11 de 243. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 9,36 GB en NVFP4; el arranque sugerido reserva el 80 % de la memoria de GPU (`--gpu-memory-utilization 0.8`) con `--max-model-len 32768` y `--max-num-batched-tokens 8192`.
- GPU recomendadas: NVIDIA DGX Spark es el entorno validado por el autor con vLLM 0.35.0rc1.dev499; en GPUs con memoria dedicada se puede omitir el limite de utilizacion de memoria.
- Cabe en GPU consumer: con 9,36 GB de pesos, encaja en modelos con 24 GB o mas (por ejemplo, la gama RTX 4090 de 24 GB), aunque el autor no documenta pruebas en esas tarjetas. Para activaciones en 4 bits adicionales el consumo puede variar y la model card advierte de la perdida de perplejidad.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` es la via documentada; no se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-NVFP4 | NVFP4 W4A16, 9,36 GB | 32768 tokens (configuracion vLLM) | Apache 2.0 | Hugging Face, 852 descargas | KL medio 0,02664; top-1 93,05 % frente a BF16 |
| Cloudflare/clairic-flash (BF16) | BF16, tamano no disponible | no disponible | Apache 2.0 | Hugging Face | Perplejidad 17,1 (WikiText-2) y 15,9 (held-out) en DGX Spark |
| Otras cuantizaciones de clairic-flash | No documentadas en detalle; se referencian en BENCHMARKS.md y accuracy-by-size.csv | no disponible | Apache 2.0 | Hugging Face | Curvas de KL medio y top-1 por tamano de fichero |
| Modelos comparables de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo puede detenerse justo despues del bloque de razonamiento sin emitir respuesta final; ocurre en 25 de 243 preguntas visuales frente a 11 de 243 en BF16.
- Perdida de calidad por cuantizacion: KL medio de 0,02664 y acuerdo top-1 del 93,05 % frente a BF16; con activaciones en 4 bits adicionales la perplejidad empeora (18,3 y 16,7).
- La cuantizacion de 4 bits de pesos no se compensa en la rama de lenguaje; solo vision y proyector conservan BF16.
- El repositorio no incluye `clair_head.safetensors` ni `clairic_runtime`: una integracion debe obtenerlos de otra fuente para completar el pipeline.
- Los pesos se actualizaron el 23 de diciembre de 2026 para compartir escalas en capas fusionadas por vLLM y eliminar escalas de activacion; versiones anteriores pueden comportarse distinto.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue sin evaluacion previa.
- La etiqueta de parametros del repositorio no esta verificada y no debe usarse para inferir el tamano real ni la VRAM.
- Restricciones de licencia: Apache 2.0 heredada de la revision fijada del modelo base; las notas de atribucion incluyen creditos al autor original y a Xylolabs, por lo que conviene conservar los avisos en redistribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Revision fijada del modelo base: https://huggingface.co/Cloudflare/clairic-flash/tree/36ad68b999560f56b57ef16a22180f8cb83c6d77
- Model card del modelo base: https://huggingface.co/Cloudflare/clairic-flash/blob/36ad68b999560f56b57ef16a22180f8cb83c6d77/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/main/assets
- Benchmarks del autor: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/blob/main/accuracy-by-size.csv
- Grafico de KL medio: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/resolve/main/accuracy-top1-dark.png
