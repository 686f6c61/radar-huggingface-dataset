# Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 es una cuantizacion NVFP4 (formato W4A16 de ModelOpt) del modelo Qwen/Qwen3-30B-A3B-Thinking-2507, publicada por Xylolabs. El modelo base es un transformer MoE de Qwen con capacidad de razonamiento explicito (etiquetas think) y 30.000 millones de parametros totales con 3.000 millones activos por token. La cuantizacion reduce el peso de 61,07 GB en BF16 a 18,09 GB repartidos en cuatro shards safetensors, lo que permite servirlo en GPUs unicas de memoria moderada sin salir del ecosistema Qwen.

La relevancia de esta ficha es practica: demuestra que una cuantizacion agresiva a 4 bits de los pesos lineales de atencion y de los expertos MoE, manteniendo en BF16 los embeddings, el `lm_head`, las RMSNorm y las 48 compuertas de enrutamiento, preserva una divergencia KL media de 0,02391 frente al BF16 y un acuerdo top-1 del 94,15 %, con una resolucion correcta de 7 de 7 preguntas de control (igual que BF16). El formato esta pensado para vLLM con cuantizacion `modelopt_fp4` y se ha validado en una NVIDIA DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`) con modo de razonamiento explicito |
| Parametros totales | 30B (segun denominacion oficial del modelo base) |
| Parametros activos | 3B por token (MoE, segun denominacion oficial) |
| Longitud de contexto | No disponible en la informacion proporcionada (el comando de ejemplo fija `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16: 4-bit E2M1 con micro-escalas E4M3, `group_size=16` (ModelOpt); embeddings, `lm_head`, RMSNorm y routers en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (4 shards, 18,09 GB) |
| Libreria | transformers |
| Tamano del repositorio | 18,1 GB |
| Descargas / likes | 574 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-24 (pesos reemplazados el 2026-12-23) |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE (`qwen3_moe`) de Qwen, con 30B de parametros totales y 3B activos. La variante "Thinking-2507" anade un modo de razonamiento explicito que el modelo emite mediante etiquetas think antes de la respuesta final. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

La aportacion de esta ficha es la cuantizacion: los 18.624 pesos lineales de atencion y de expertos MoE se reducen a 4 bits E2M1 con micro-escalas E4M3 de grupo 16, mientras que los embeddings, el `lm_head`, las capas RMSNorm y las 48 compuertas de enrutamiento permanecen en BF16 exacto. En la version del 2026-12-23 se unificaron las escalas en las capas que vLLM fusiona, evitando el coste de fusionar 5.711 grupos de escalas que presentan otros archivos similares (por ejemplo, la comparativa con NVFP4/Qwen3-30B-A3B-Thinking-2507-FP4). El modelo se sirve en vLLM con `--quantization modelopt_fp4` y `--reasoning-parser qwen3`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo "thinking" (etiquetas think) antes de la respuesta.
- Codigo y matematicas: heredadas del modelo base Qwen3 MoE, aunque no hay benchmarks publicados en la informacion proporcionada.
- Conversacional multi-turno: pipeline `text-generation` y etiqueta `conversational`.
- Compatible con endpoints (`endpoints_compatible`) y con el parser de razonamiento de Qwen3 en vLLM.
- Capacidad multilingue: no confirmada en la informacion proporcionada.
- Tool calling y function calling: no confirmado de forma explicita en la informacion proporcionada; depende del modelo base.

## Casos de uso

- Servicio de razonamiento en una GPU unica: la cuantizacion a 18,09 GB permite desplegar el modelo con vLLM (`--quantization modelopt_fp4`) en GPUs donde el BF16 de 61 GB no entra, manteniendo una divergencia KL media de 0,024 frente a la version completa.
- Despliegue en NVIDIA DGX Spark: escenario validado por el autor, con `--gpu-memory-utilization 0.8` para dejar memoria al CPU en un entorno de memoria compartida.
- Asistente de razonamiento por lotes: el modo thinking con parser `qwen3` permite separar cadenas de razonamiento de la respuesta final en pipelines programaticos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para decidir entre NVFP4 y otras cuantizaciones segun el presupuesto de memoria.
- Agente de codigo asistido: el autor sugiere un flujo con un agente de programacion que arranque el modelo en vLLM siguiendo la guia "Slowstart for humans".
- Experimentacion academica con MoE cuantizados: permite estudiar el efecto de la cuantizacion W4A16 en routers, atencion y expertos con un modelo de 30B activando solo 3B por token.
- Chat conversacional de contexto medio: con `--max-model-len 32768` configurado en el ejemplo, adecuado para conversaciones largas, aunque el contexto nativo no esta confirmado.

## Benchmarks y rendimiento

Datos publicados por el autor (divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 de held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,02191 | 0,02526 | 0,02456 | 0,02391 | 94,15 % | 7/7 (BF16 7/7) |

| Servido en vLLM | Escalas | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,1 | 9,3 |
| BF16, NVIDIA DGX Spark | - | 9,8 | 9,2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,09 GB; con cache KV y overhead de activacion, un minimo practico de 20-24 GB es razonable, aunque no se publica una cifra exacta.
- Validado en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031 y `--gpu-memory-utilization 0.8`.
- Cabe en GPU de consumo con 24 GB o mas (por ejemplo, RTX 4090) solo si la implementacion soporta NVFP4; vLLM con `modelopt_fp4` esta orientado a GPUs NVIDIA recientes y no se confirma compatibilidad con consumer en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` y `--reasoning-parser qwen3`; llama.cpp, Ollama y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 | 18,09 GB (4-bit W4A16) | no disponible (ejemplo con 32K) | safetensors NVFP4 | Apache 2.0 | Disponible en HF, 574 descargas |
| NVFP4/Qwen3-30B-A3B-Thinking-2507-FP4 | no disponible | no disponible | safetensors NVFP4 (5.711 grupos de escalas) | no disponible | Mencionado en la model card; requiere fusion de escalas en vLLM |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (BF16) | 61,07 GB | no disponible | safetensors BF16 | Apache 2.0 | Modelo base |

Con los datos disponibles, la ventaja del modelo de Xylolabs es el tamano reducido con escalas unificadas que vLLM consume directamente; frente a BF16, la perplejidad en WikiText-2 sube de 9,8 a 10,1 y el KL medio frente al original es 0,02391.

## Limitaciones y advertencias

- Requiere vLLM con soporte `modelopt_fp4`; otros motores (llama.cpp, Ollama, TGI) no estan confirmados.
- El formato NVFP4 esta orientado a hardware NVIDIA reciente; no hay confirmacion de funcionamiento en GPUs de consumo.
- La informacion de idiomas y de contexto nativo no esta publicada en la ficha; el ejemplo usa 32768 tokens.
- Riesgo de alucinacion y sesgos: inherente al modelo base; no se publican evaluaciones de sesgo ni de seguridad.
- La divergencia KL media de 0,02391 y el top-1 del 94,15 % implican un pequeno degradado frente a BF16 que puede notarse en tareas de razonamiento largo o sensibles a precision.
- El recuento de parametros de la plataforma esta sin verificar, segun la propia ficha.
- Licencia Apache 2.0 con obligaciones de preservar avisos y atribucion; no se declaran restricciones adicionales de uso comercial.
- La falta de datos de benchmarks estandar impide comparar con otros modelos MoE de 30B en tareas de codigo, matematicas o conocimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-thinking-2507-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
- Comparativa NVFP4: https://huggingface.co/NVFP4/Qwen3-30B-A3B-Thinking-2507-FP4
