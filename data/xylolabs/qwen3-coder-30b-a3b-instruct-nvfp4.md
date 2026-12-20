# Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicada por Xylolabs en formato safetensors de NVIDIA ModelOpt. La cuantizacion se aplica con esquema *weight-only* sobre los expertos enrutados del MoE, manteniendo en BF16/FP32 la atencion, los routers, los embeddings, las normalizaciones y la `lm_head`. El resultado reduce el peso de 61,067 GB en BF16 a 18,094 GB repartidos en cuatro shards, lo que facilita su despliegue en GPU NVIDIA Hopper y Blackwell.

El modelo base es un transformer MoE con 30B parametros totales y 3B parametros activos por token, orientado a generacion de codigo, razonamiento multi-paso y uso como agente con tool calling. Esta variante cuantizada conserva la licencia Apache 2.0 del modelo original y esta pensada para servirse con vLLM usando el backend `modelopt`, por lo que interesa a equipos que necesitan reducir huella de memoria y coste de inferencia sin salir del ecosistema NVIDIA.

La relevancia actual radica en que NVFP4 es un formato nativo de las GPU Blackwell (y soportado en Hopper via emulacion/kernels especificos), y esta es una de las pocas cuantizaciones publicadas especificamente para Qwen3-Coder-30B-A3B que reporta metricas de degradacion (KL divergence y Top-1 agreement) frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16), grupo 16 en expertos MoE; atencion, routers, embeddings, norms y lm_head en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_moe del Qwen3-Coder-30B-A3B-Instruct: un transformer con mezcla de expertos (MoE) en el que solo una fraccion de los parametros (3B de 30B) se activa por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad del modelo. La cuantizacion NVFP4 de Xylolabs es *weight-only*: los pesos de los expertos enrutados se almacenan en FP4 con bloques de grupo 16, mientras que las capas sensibles a precision (atencion, routers, embeddings, normalizaciones y `lm_head`) permanecen en BF16/FP32. Las activaciones no se cuantizan (de ahi W4A16), lo que simplifica el pipeline de despliegue y evita kernels de activacion FP4.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF/DPO) ni sobre el procedimiento exacto de calibracion de la cuantizacion. La model card indica que la evaluacion de precision se realizo en NVIDIA H200 con PyTorch BF16 como referencia, midiendo KL divergence y Top-1 agreement sobre WikiText-2, chat y texto held-out.

## Capacidades

- Generacion de texto y codigo (el modelo base es Qwen3-Coder, especializado en tareas de programacion).
- Razonamiento multi-paso y modo agente, heredado del modelo base Qwen3-Coder.
- Tool calling / function calling, segun las capacidades del modelo base Qwen3-Coder-Instruct.
- Conversacion multi-turno (tag `conversational`).
- Capacidades multilingues: no detalladas en la informacion proporcionada; dependen del modelo base.
- No se mencionan capacidades de vision, audio ni modo thinking explicito en la model card de esta variante cuantizada.

## Casos de uso

- Asistente de programacion en IDE o CLI: el modelo puede autocompletar y generar codigo en distintos lenguajes gracias a su especializacion Qwen3-Coder; la cuantizacion NVFP4 reduce el peso a 18 GB, lo que permite servirlo en una sola GPU Hopper/Blackwell y atender a varios desarrolladores concurrentemente.
- Agente autonomo de resolucion de tareas de codigo: el soporte de tool calling y razonamiento multi-paso del modelo base permite encadenar llamadas a funciones (leer ficheros, ejecutar tests, consultar APIs) en pipelines de CI/CD; la cuantizacion mantiene el Top-1 agreement en 94,10% frente a BF16, lo que limita la deriva en decisiones de agente.
- Generacion de codigo en produccion con vLLM: sirviendo con `vllm serve ... --quantization modelopt` se obtiene un endpoint compatible con la API de OpenAI, adecuado para integrar en backends de asistentes de codigo con throughput alto y coste de VRAM reducido.
- Revision y refactorizacion de codigo a gran escala: con 30B parametros totales y 3B activos, el modelo puede procesar ficheros y repositorios completos en tareas de analisis estatico asistido, manteniendo latencia baja gracias al MoE.
- Chat tecnico multi-turno para soporte a desarrolladores: el tag `conversational` y el entrenamiento instruct del modelo base permiten gestionar conversaciones tecnicas con contexto acumulado; la cuantizacion no altera la ventana de contexto del modelo base.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con KL divergence y Top-1 agreement por tamano de cuantizacion, lo que lo convierte en un caso de uso para investigadores que comparan esquemas de cuantizacion sobre un mismo modelo base.
- Despliegue en entornos con VRAM limitada: al ocupar 18,094 GB en lugar de 61,067 GB en BF16, el modelo cabe en GPU consumer de gama alta (por ejemplo RTX 4090 de 24 GB) siempre que el runtime soporte NVFP4, y en GPU de datacenter Hopper/Blackwell con margen para KV cache.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16 en NVIDIA H200 (PyTorch BF16). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Quant | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33-item |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 18,094 | 0,024198 | 0,031244 | 0,028085 | 0,027843 | 94,10% | 32/33 |

Los valores KL son divergencias de Kullback-Leibler medias frente al modelo BF16 (menor es mejor); Top-1 agreement indica el porcentaje de tokens cuya prediccion top-1 coincide con la referencia BF16; la columna 33-item refleja aciertos sobre un conjunto de 33 preguntas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso cuantizado ocupa 18,094 GB; sumando KV cache y overhead del runtime, se recomienda al menos 24 GB de VRAM para contextos moderados y 40-80 GB para contextos largos o alto batch.
- GPU recomendadas: NVIDIA H200 (usada para la evaluacion de precision), H100, B100/B200 (Blackwell, con soporte nativo NVFP4); la model card indica servir con vLLM en Blackwell o Hopper.
- GPU consumer: cabe en RTX 4090 (24 GB) en teoria por tamano de pesos, pero el soporte de NVFP4 en consumidor depende del runtime y de kernels especificos; no confirmado en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization modelopt` (recomendado por el autor); no se mencionan llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 | 30B totales / 3B activos | no disponible | NVFP4 W4A16 (18,094 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (base) | 30B totales / 3B activos | no disponible | BF16 (61,067 GB) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-Coder-30B-A3B (GPTQ, AWQ, GGUF) | 30B totales / 3B activos | no disponible | 4-8 bits | Apache 2.0 | Hugging Face (no referenciadas en la informacion) |

La comparativa directa es con el modelo base en BF16: la variante NVFP4 reduce el peso un 70,4% (de 61,067 GB a 18,094 GB) con un Mean KL de 0,027843 y un Top-1 agreement del 94,10%. No se dispone en la informacion proporcionada de comparativas con otras cuantizaciones del mismo modelo ni con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible frente a BF16 (Mean KL 0,027843, Top-1 agreement 94,10%, 32/33 en el conjunto de 33 items); en tareas sensibles a precision exacta conviene validar frente al modelo base.
- El soporte de NVFP4 esta ligado a GPU NVIDIA Hopper/Blackwell y a runtimes con kernels especificos (vLLM con backend `modelopt`); no es portable a hardware no NVIDIA ni a runtimes sin soporte FP4.
- El recuento de parametros (30B totales, 3B activos) proviene de la nomenclatura del modelo base y no ha sido verificado en esta ficha.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni datos de entrenamiento en la informacion proporcionada; estos aspectos deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE`, `NOTICE` y `MANIFEST` del repositorio por si hay atribuciones adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de alucinacion para esta variante cuantizada.
- El modelo esta orientado a codigo; su rendimiento en tareas generales de texto puede ser inferior al de modelos generalistas del mismo tamano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
