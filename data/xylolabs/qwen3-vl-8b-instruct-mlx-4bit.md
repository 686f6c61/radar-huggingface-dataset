# Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct de Qwen (Alibaba). La desarrolla Xylolabs, un tercero que aplica calibracion Hessian OBS (Optimal Brain Surgeon) para reducir el peso del modelo a unos 4,7 GB, pensado para ejecutarse en Apple Silicon con el framework ml-explore/mlx-lm. El modelo original es un transformer multimodal de 8.000 millones de parametros con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto.

La relevancia de esta variante radica en que permite ejecutar un modelo de vision-lenguaje de 8B en equipos Apple con memoria unificada de 16 GB, con una longitud de contexto de 32K segun la tabla de hardware de la model card. El coste de la cuantizacion a 4 bits es medible: la divergencia KL media frente a la referencia BF16 es de 0,0244 en WikiText-2 con un 93,12 % de acuerdo top-1, frente al 0,0018 y 98,00 % de la variante 8-bit del mismo autor. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL, image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8B (segun el nombre del modelo base Qwen/Qwen3-VL-8B-Instruct); recuento sin verificar |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw), calibracion Hessian OBS; el autor publica tambien variantes 3-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); tamano del repo 4,7 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion: Xylolabs aplica una calibracion Hessian OBS a 4 bits sobre el checkpoint Qwen/Qwen3-VL-8B-Instruct (revision `0c351dd0`), con evaluacion de divergencia KL frente a la referencia BF16 en WikiText-2, chat y prosa reservada. La cuantizacion se situa por debajo de 4,5 bits por peso (bpw) y se recomienda para entornos con memoria limitada.

La innovacion tecnica destacable de esta ficha es, por tanto, la propia cuantizacion calibrada con informacion de segundo orden (Hessian OBS), que preserva mejor la distribucion de salida que una cuantizacion naive. El autor publica una escala completa de variantes (3, 4, 6 y 8 bits) con metricas comparables, lo que permite elegir el punto de equilibrio entre memoria y fidelidad.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Conversacion multi-turno (pipeline `conversational`).
- Capacidad de instrucciones (variante Instruct del modelo base).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3-VL, aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible (solo se confirma vision por el pipeline image-text-to-text).

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB de memoria unificada para describir imagenes, responder preguntas sobre capturas o extraer texto de documentos, con 32K de contexto.
- Procesamiento de documentos escaneados en local: extraer y resumir informacion de facturas, formularios o recibos sin enviar datos a la nube, aprovechando la cuantizacion 4-bit para caber en equipos consumer.
- Prototipado de aplicaciones de vision-lenguaje: los desarrolladores pueden validar pipelines image-text-to-text en Apple Silicon antes de desplegar en infraestructura GPU, gracias a la API de mlx-lm.
- Chat conversacional con imagenes en entornos con privacidad estricta: al ejecutarse completamente en local, es adecuado para casos donde no se permite subir imagenes a servicios externos.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y acuerdo top-1 para 3, 4, 6 y 8 bits, lo que permite usar esta variante como referencia en estudios de degradacion por cuantizacion.
- Integracion en herramientas de escritorio para macOS: al usar MLX y safetensors, puede embeberse en aplicaciones nativas de Apple Silicon que necesiten un modelo de vision-lenguaje ligero.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2, chat y prosa reservada), no benchmarks de tarea estandar como MMLU o HumanEval.

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4,717 | 0,024397 | 93,12 % | 0,023631 | 93,02 % | 0,019273 | 93,75 % | - |
| Xylolabs MLX 8-bit | 8,703 | 0,001815 | 98,00 % | 0,001494 | 98,39 % | 0,001720 | 98,16 % | - |
| Xylolabs MLX 6-bit | 7,086 | 0,002354 | 97,72 % | 0,002118 | 97,98 % | 0,001506 | 98,06 % | 7/7 |
| Xylolabs MLX 3-bit | 4,315 | 0,085923 | 88,31 % | 0,075547 | 88,67 % | 0,065867 | 88,39 % | 6/7 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repo pesa 4,7 GB; la model card indica que la variante 4-bit cabe en equipos Apple con 16 GB de memoria unificada y contexto de 32K.
- Hardware recomendado segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada, todos con contexto de 32K.
- GPU consumer: no aplica directamente, ya que el formato es MLX (Apple Silicon); no se proporcionan requisitos para GPU NVIDIA en la informacion disponible.
- Despliegue: ml-explore/mlx-lm (comando `mlx_lm.generate`); guia de ejecucion en modelzoo.xylolabs.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8B | 32K | MLX 4-bit (safetensors) | Apache 2.0 | KL 0,0244 / top-1 93,12 % (WikiText-2) |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8B | 32K | MLX 8-bit (safetensors) | Apache 2.0 | KL 0,0018 / top-1 98,00 % (WikiText-2) |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit | 8B | 32K | MLX 6-bit (safetensors) | Apache 2.0 | KL 0,0024 / top-1 97,72 % (WikiText-2) |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit | 8B | 32K | MLX 3-bit (safetensors) | Apache 2.0 | KL 0,0859 / top-1 88,31 % (WikiText-2) |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | No disponible | safetensors BF16 | Apache 2.0 | Referencia BF16 de las metricas KL |

La comparativa con modelos de otros autores de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 93,12 % de acuerdo top-1 en WikiText-2 frente al 98,00 % de la variante 8-bit; para tareas sensibles a la precision puede ser preferible 6 u 8 bits.
- El recuento de parametros de 8B proviene del nombre del modelo base y esta sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3-VL-8B-Instruct.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable en GPU NVIDIA sin conversion previa.
- Solo se documenta una ejecucion de ejemplo con `mlx_lm.generate`; no hay informacion sobre soporte en servidores de inferencia de produccion.
- La model card no detalla capacidades de tool calling, agentes ni multilingues, por lo que no deben asumirse en produccion sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
