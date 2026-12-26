# Xylolabs/Qwen3.5-27B-NVFP4

## Resumen

Qwen3.5-27B-NVFP4 es una version cuantizada en NVFP4 (4 bits, formato FP4 E2M1 con grupos de 16) del modelo multimodal Qwen/Qwen3.5-27B, publicada por Xylolabs. El modelo original lo desarrolla Qwen (Alibaba Cloud) y esta disenado para tareas de vision y lenguaje (pipeline image-text-to-text), con arquitectura transformer hiflida (64 capas de decodificador de texto con atencion lineal en parte de ellas) y pesos repartidos en 5 shards que suman 20,559 GB.

La cuantizacion se ha realizado con OBS/GPTQ sobre las 64 capas del decodificador de texto; los embeddings, `lm_head`, las normas de atencion lineal, `A_log`, el codificador visual (`model.visual.*`) y los pesos nativos MTP (`mtp.*`) se mantienen en BF16/FP32. El resultado es un checkpoint de 20,6 GB que empaqueta el modelo en aproximadamente 4 bits por peso en las capas lineales.

Es relevante para desarrolladores que quieran desplegar un modelo de 27B multimodales en hardware de memoria de video limitada o compartida (GPU consumer, DGX Spark, etc.) usando vLLM con el backend `modelopt_fp4`, con una degradacion medida de la divergencia KL frente a BF16 de 0,017 (W4A16) o 0,042 (W4A4) y una concordancia top-1 del 94,87 % o 91,72 %, respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion estandar + atencion lineal) con decodificador de texto de 64 capas y codificador visual |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, grupos de 16, FP4 E2M1) en capas lineales; embeddings, lm_head, normas, vision y MTP en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards, 20,559 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un modelo multimodal de imagen y texto: incorpora un codificador visual (`model.visual.*`) sobre un decodificador de texto de 64 capas que combina atencion estandar con atencion lineal, ademas de cabezas MTP nativas para decodificacion especulativa. Esta ficha cubre la version cuantizada, no la card oficial del modelo base, por lo que no se dispone de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada.

La cuantizacion se ha hecho con OBS/GPTQ (metodo de cuantizacion post-entrenamiento basado en optimizacion de una funcion objetivo con Hessian/GPTQ) y produce pesos NVFP4 en bloques de 16 elementos con formato FP4 E2M1. Los embeddings, `lm_head`, normas de atencion lineal, `A_log`, el bloque visual y el módulo MTP no se cuantizan. En vLLM se sirve con `--quantization modelopt_fp4`; el modo de ejecucion puede ser W4A16 (pesos cuantizados, activaciones en BF16) o W4A4 (activaciones tambien en FP4), segun se indica en los benchmarks. La revisión de 2026-12-23 sustituyo los pesos para que las capas que vLLM fusiona compartan una unica escala.

## Capacidades

- Generacion de texto y procesamiento de imagen-texto (entrada de imagenes y texto por el pipeline image-text-to-text).
- Razonamiento y conversacion multi-turno mediante plantilla conversacional (`qwen3.5`, `conversational`).
- Codigo y matematicas: no hay benchmark publicado en la informacion proporcionada; la card remite al modelo base Qwen3.5-27B.
- Tool calling y function calling: no se indica explicitamente en la informacion disponible.
- Soporte de agentes: la card incluye un "Quickstart with agents" pensado para agentes de codigo que ejecutan el modelo en vLLM.
- Idiomas: no disponible.
- Modo thinking y etiquetas think: no se menciona en la card.
- Decodificacion especulativa/MTP: se conservan los pesos MTP (`mtp.*`) en BF16/FP32, lo que permite usar MTP si el runtime lo soporta.
- Capacidad de vision mediante el codificador `model.visual.*` mantenido en BF16/FP32.
- Ejecucion servida en vLLM con backend ModelOpt FP4 (`modelopt_fp4`).

## Casos de uso

- Servicio de chat multimodal de bajo coste en VRAM: atender conversaciones con imagenes y texto usando un checkpoint de 20,56 GB servido en vLLM con `--gpu-memory-utilization`, apto para GPUs con memoria compartida con la CPU (DGX Spark) o para GPU dedicadas de menor tamano.
- Asistente conversacional de 32K de contexto: gestion de conversaciones multi-turno con documentos largos mediante la ventana de 32.768 tokens configurada en vLLM.
- Analisis de documentos con imagenes: extraccion y resumen de contenido en capturas, formularios o paginas escaneadas frente a preguntas del usuario, usando la entrada image-text-to-text.
- Pipelines de agentes automaticos: la card describe un flujo de inicializacion para agentes de codigo que sirven el modelo en vLLM, util para prototipos de agentes que llaman al endpoint compatible (`endpoints_compatible`).
- Prototipado en investigacion de cuantizacion: como referencia reproducible de NVFP4 sobre Qwen3.5-27B con metricas de divergencia KL y concordancia top-1 publicadas frente a BF16 para medir el impacto de la cuantizacion en vLLM.
- Despliegue de bajo coste en inferencia: para comparar perplejidad servida (10,1 WikiText-2, 12,6 held-out) frente a BF16 (9,8 y 12,3) y decidir si la perdida de precision cuadra con los requisitos de produccion.
- Evaluacion de calidad de decodificacion especulativa: los pesos MTP conservados en BF16 permiten probar MTP en vLLM frente a decodificacion normal sin reentrenar.

## Benchmarks y rendimiento

La card publica metricas de cuantizacion comparadas con la referencia BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, con las escalas que aplica vLLM.

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,56 GB | 0,01785 | 0,01374 | 0,01959 | 0,01706 | 94,87 % | 7/7 (BF16 7/7) |
| Xylolabs NVFP4 (W4A4) | 20,56 GB | 0,04375 | 0,03251 | 0,04888 | 0,04171 | 91,72 % | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, DGX Spark | pesos y activaciones | 10,1 | 12,6 |
| BF16, DGX Spark | - | 9,8 | 12,3 |

No hay resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 20,559 GB en safetensors; la card indica que el modelo se sirve en vLLM con `--max-model-len 32768 --gpu-memory-utilization 0.8` en una unica NVIDIA DGX Spark, donde la ultima opcion deja memoria a la CPU al compartir memoria. No se proporciona una estimacion separada de VRAM de inferencia por cuantizacion; los pesos NVFP4 ocupan unos 20,6 GB y hay que anadir el codificador visual, los pesos BF16/FP32 (embeddings, lm_head, normas, MTP) y la cache KV para 32.768 tokens.
- GPU recomendadas: NVIDIA DGX Spark (memoria unificada, probado con vLLM 0.35.0rc1.dev1031); GPUs con 24 GB o mas de memoria dedicada podrian no ser suficientes para 32K de contexto dado el tamano de pesos y la cache KV, aunque no hay datos publicados por el autor.
- Cabe en GPU consumer: no se confirma ni se descarta; con 20,6 GB solo de pesos, una RTX 4090 de 24 GB queda muy justa para contexto largo. No hay mediciones publicadas.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (backend ModelOpt FP4). El formato NVFP4 no es compatible con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican datos de latencia ni throughput; solo perplejidad comparada.
- Requiere GPU con soporte de FP4/ModelOpt y vLLM con la cuantizacion `modelopt_fp4`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-NVFP4 | 27B (base), 20,56 GB | Safetensors NVFP4 | 32.768 (config vLLM) | Apache 2.0 | Hugging Face, 276 descargas |
| Qwen/Qwen3.5-27B | 27B | Safetensors BF16 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-27B mencionadas en BENCHMARKS.md | 27B | No disponible (por tamano) | No disponible | Apache 2.0 | No detalladas aqui |

La card referencia otros niveles de cuantizacion y sus numeros en `BENCHMARKS.md` y `accuracy-by-size.csv`, pero no se especifican en la informacion proporcionada. No se identifican modelos comparables concretos de otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- Es una cuantizacion post-entrenamiento: la perdida frente a BF16 esta cuantificada (Mean KL 0,01706 en W4A16; 0,04171 en W4A4) y la perplejidad WikiText-2 sube de 9,8 a 10,1; la calidad en tareas de razonamiento o codigo no esta medida y puede degradarse mas.
- La variante W4A4 pierde mas precision (top-1 91,72 % vs 94,87 % en W4A16); elegir segun requisitos.
- Los pesos NVFP4 solo son utilizables con stacks compatibles (vLLM ModelOpt FP4); no hay GGUF ni soporte documentado en llama.cpp/Ollama.
- Los datos de idiomas no se publican: no se confirma el soporte multilingue en esta cuantizacion aunque el base lo tenga.
- Riesgo de alucinacion inherente al modelo generativo; no se publican evaluaciones de seguridad o sesgo en esta ficha.
- La revision de 2026-12-23 reemplazo los pesos: hay que descargar la version actualizada para que las capas fusionadas por vLLM compartan escala.
- Licencia Apache 2.0 con NOTICE: revisar el NOTICE por requisitos de atribucion en distribuciones.
- El tamano de parametros del recuento de Hugging Face no esta verificado; no inferir VRAM a partir de el.
- La modelo card ha sido cuantizada sobre el checkpoint upstream en la revision `81a287ca484a5e71148f5beb7f367bb5286d70f9`; cambios posteriores del base no estan incluidos.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.5-27B-NVFP4](https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4)
- [Modelo base: Qwen/Qwen3.5-27B](https://huggingface.co/Qwen/Qwen3.5-27B)
- [Guia de ejecucion en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/qwen3.5-27b-nvfp4/)
- [vllm-project/vllm](https://github.com/vllm-project/vllm)
- [Repositorio Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/accuracy-by-size.csv)
