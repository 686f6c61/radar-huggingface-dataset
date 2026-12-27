# Xylolabs/Qwen2.5-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-NVFP4 es una version cuantizada en NVFP4 de Qwen/Qwen2.5-7B-Instruct, publicada por Xylolabs. Se trata de una cuantizacion realizada con OBS/GPTQ sobre las 28 capas del decodificador, manteniendo embeddings, normas y `lm_head` en BF16, con el formato NVFP4 que produce ModelOpt (group-16 FP4 E2M1 con activaciones W4A16). El resultado ocupa 5,85 GB en safetensors frente al peso en BF16 del modelo original.

El modelo hereda la arquitectura transformer y las capacidades del Qwen2.5-7B-Instruct original, indicado para generacion de texto conversacional, con la ventaja de una huella de memoria reducida que permite servirlo en hardware de menor capacidad y con vLLM (cuantizacion `modelopt_fp4`, `--max-model-len 32768`).

Su relevancia actual es la de disponer de una cuantizacion publicada con metricas de fidelidad frente al modelo en BF16 (divergencia KL y acuerdo top-1), lo que facilita evaluar el compromiso de precision por ahorro de memoria. Aun asi, el uso esta condicionado al soporte de NVFP4 en el stack de inferencia (segun el autor, arranca en vLLM 0.35.0rc1.dev1031 sobre una NVIDIA DGX Spark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, 28 capas de decodificador) |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct); recuento de parametros no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt), group-16 FP4 E2M1, W4A16; embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5,9 GB de repositorio; 5,85 GB de pesos) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c702b33eeacc393d103063234e8bc28`). La cuantizacion aplica OBS/GPTQ a lo largo de todas las 28 capas del decodificador con el esquema NVFP4 de ModelOpt (formato FP4 E2M1 con grupos de 16, activaciones W4A16). Los embeddings, las capas de normalizacion y la cabeza `lm_head` se mantienen en BF16 para preservar la precision en las partes mas sensibles. No se indica en la informacion disponible que se haya realizado un reentrenamiento o fine-tuning adicional; no se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.

Se menciona como innovacion practica una revision de los shards de pesos (22-12-2026) en la que las capas que vLLM fusiona comparten una misma escala, lo que sugiere atencion al encaje con las rutinas de fusion de vLLM. La cuantizacion esta pensada para servirse con `--quantization modelopt_fp4`.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del Qwen2.5-7B-Instruct base.
- Razonamiento, generacion de codigo y matematicas (capacidades propias tutoriales del modelo base).
- Soporte de tool calling / function calling y agentes (segun las capacidades del modelo base; el autor incluso propone usar un agente para lanzarlo).
- Capacidades multilingues del modelo base; la lista concreta de idiomas no esta disponible.
- Contexto extendido hasta 32.768 tokens en la configuracion de servicio indicada.
- Capacidades de vision, audio o "thinking mode": no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat conversacional con contexto largo: el modelo admite hasta 32.768 tokens, lo que permite mantener conversaciones extendidas o procesar documentos largos en una sola ventana con un coste de memoria reducido.
- Despliegue en hardware con VRAM limitada: la cuantizacion NVFP4 (5,85 GB de pesos) reduce el requisito de memoria frente al BF16, haciendo viable el modelo en GPUs con memoria compartida, como una NVIDIA DGX Spark, o en GPUs individuales con margen de sobra.
- Integracion en vLLM/OpenAI-compatible endpoints: el autor proporciona el comando exacto de `vllm serve` y esta etiquetado como `endpoints_compatible`, lo que permite exponerlo como API de generacion de texto en un servicio propio.
- Asistentes de codigo con tool calling: al heredar las capacidades del Qwen2.5-7B-Instruct, se puede usar en pipelines de generacion de codigo y llamadas a herramientas dentro de un agente de desarrollo.
- Evaluacion de cuantizacion para produccion: las metricas de KL y acuerdo top-1 publicadas permiten comparar el compromiso precision/memoria antes de desplegar un modelo en produccion.
- Prototipado y pruebas de modelos de 7B en entornos de investigacion con presupuesto de VRAM ajustado, aprovechando el formato NVFP4 como caso de estudio de cuantizacion W4A16.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por el autor frente a BF16, sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,85 GB | 0,03596 | 0,05890 | 0,02305 | 0,03930 | 92,26% | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,4 | 10,4 |
| BF16, NVIDIA DGX Spark | - | 10,0 | 10,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 5,85 GB, por lo que la inferencia requiere ese espacio mas la cache KV para el contexto configurado. El autor comparte memoria con la CPU en una NVIDIA DGX Spark usando `--gpu-memory-utilization 0.8`.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor); GPUs con soporte NVFP4/ModelOpt en vLLM. No se detallan otras GPUs concretas en la informacion disponible.
- GPU de consumo: no disponible; no se confirma si cabe en RTX 4090 ni otras consumer GPUs.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (validado en vLLM 0.35.0rc1.dev1031). Para otros motores como llama.cpp u Ollama, la informacion disponible no confirma soporte de NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-NVFP4 | 7B | 32.768 tokens | NVFP4 (W4A16), 5,85 GB | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7B | 32.768 tokens (upstream) | BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B-Instruct | 7B | no disponible | no disponible | dependeria del autor | no disponible |

La comparativa con alternativas cuantizadas concretas no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento de terceros para contrastar.

## Limitaciones y advertencias

- Perdida de precision frente a BF16: los datos del autor muestran una perplejidad de 10,4 frente a 10,0 en WikiText-2 y un acuerdo top-1 del 92,26%, por lo que los resultados no son identicos al modelo en BF16.
- Requiere soporte NVFP4/ModelOpt en el stack de inferencia; fuera de vLLM con `--quantization modelopt_fp4` el soporte no esta confirmado.
- Riesgo de alucinacion: inherente al modelo base Qwen2.5-7B-Instruct; no se han publicado evaluaciones especificas tras la cuantizacion.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse los avisos (LICENSE y NOTICE del repositorio) y los terminos del modelo base.
- Revision de pesos: el 22-12-2026 se reemplazaron los shards; si se dispone de una descarga anterior, es necesario volver a descargarla, ya que las capas fusionadas por vLLM comparten ahora una escala.
- No hay datos publicados sobre sesgos conocidos especificos de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
