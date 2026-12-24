# Xylolabs/Qwen3-1.7B-NVFP4

## Resumen

Xylolabs/Qwen3-1.7B-NVFP4 es una version cuantizada en formato NVFP4 (4 bits con escalas FP8 y de bloque) del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs el 9 de diciembre de 2026 y actualizada el 23 de diciembre del mismo ano. El objetivo es reducir el peso en disco y la memoria de inferencia del modelo original manteniendo la fidelidad numerica respecto a la version BF16, de modo que pueda servirse en GPUs de centro de datos con soporte nativo de FP4, como la NVIDIA H200 o la DGX Spark.

La cuantizacion se ha realizado con OBS/GPTQ sobre grupos de 16 pesos, con pesos de 4 bits y activaciones en 16 bits (W4A16) cuando se sirve en vLLM con la bandera `modelopt_fp4`. El repo ocupa 2,0 GB y la carga util de pesos indicada en la model card es de 2,04 GB. Al estar basado en Qwen3-1.7B conserva las capacidades del modelo original (generacion de texto, razonamiento, codigo y tool calling) y la licencia Apache 2.0.

La relevancia de esta variante radica en que ofrece una alternativa de 4 bits con metricas de degradacion explicitas: la model card publica divergencia KL, acuerdo top-1 y perplejidad frente a BF16 sobre WikiText-2, ventanas de chat y un conjunto de validacion, lo que permite evaluar el coste de la cuantizacion antes de desplegarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde al contexto del Qwen3-1.7B original) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos de 4 bits, activaciones de 16 bits, escalas de bloque FP8, grupos de 16 pesos, OBS/GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-1.7B, un transformer decoder-only con atencion completa y las mejoras de la familia Qwen3 en atencion por consultas (QK-Norm), normalizacion RMSNorm y embeddings atados. Xylolabs no ha reentrenado el modelo: parte de la revision fijada `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` de Qwen/Qwen3-1.7B y aplica una cuantizacion post-entrenamiento.

La cuantizacion usa OBS (un metodo de optimizacion de redondeo por capas) combinado con GPTQ, en grupos de 16 pesos, y produce pesos NVFP4 con escalas de bloque en FP8. Los ficheros publicados en la actualizacion del 22 de diciembre de 2026 eliminan las escalas de activacion y comparten una unica escala en las capas que vLLM fusiona, de modo que el modelo se sirve con activaciones en 16 bits (W4A16) y solo los pesos estan redondeados a 4 bits. La model card informa de que, si se anade cuantizacion de activaciones a 4 bits, la perplejidad empeora de 24,5 y 17,7 a 25,9 y 18,9 en la DGX Spark.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas, heredada de Qwen3-1.7B.
- Razonamiento de un solo paso y en modo "pensamiento" mediante etiquetas think, segun la configuracion del Qwen3 original.
- Generacion de codigo y soporte de tool calling / function calling, heredados del modelo base.
- Capacidad para tareas de matematicas y razonamiento logico elementales de un modelo de 1,7 mil millones de parametros.
- Flujos agenticos y razonamiento multi-paso de alcance limitado por el tamano del modelo.
- Despliegue en vLLM con cuantizacion `modelopt_fp4`, con endpoints compatibles con la API de text-generation-inference.
- No dispone de vision ni audio: la model card no declara capacidades multimodales.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno (se han medido ventanas de chat de 512 tokens en la evaluacion de cuantizacion) con un coste de memoria muy reducido, lo que permite desplegar muchas instancias por GPU en un cluster de H200.
- Generacion de codigo asistida en editor: el soporte de tool calling y la licencia Apache 2.0 permiten integrarlo en extensiones o servidores de autocompletado sin restricciones de uso comercial, con una carga util de 2,04 GB por replica.
- Clasificacion y enrutado de consultas en pipelines de agentes: por su tamano y su baja latencia esperada, sirve como "router" que decide a que modelo mayor delegar una peticion, usando function calling para emitir la decision estructurada.
- Evaluacion y prototipado rapido de cuantizacion: la model card publica KL y perplejidad frente a BF16, lo que convierte este checkpoint en referencia para validar pipelines de cuantizacion NVFP4 antes de aplicarlos a modelos mayores.
- Inferencia en entornos edge o de laboratorio con GPU FP4: la version se ha probado en NVIDIA DGX Spark con perplejidad 24,5 en WikiText-2, por lo que es adecuada para demos locales y entornos con presupuesto de memoria reducido.
- Extraccion estructurada de informacion: tareas de resumen, respuesta a preguntas sobre documentos y generacion de JSON mediante prompts, con la ventaja de que el modelo ocupa poco y puede convivir con otros servicios en el mismo host.
- Servicio de chat en produccion con vLLM: el comando `vllm serve Xylolabs/Qwen3-1.7B-NVFP4 --quantization modelopt_fp4` arranca en vLLM 0.35.0 sobre una NVIDIA H200, lo que simplifica el despliegue en infraestructura ya existente.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16, pero no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

Metricas de divergencia respecto a BF16 (ventanas de 512 tokens):

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,04 GB | 0,06006 | 0,06523 | 0,07262 | 0,06597 | 89,61 % | 6/7 (BF16: 6/7) |

Perplejidad en vLLM (solo pesos redondeados):

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 24,5 | 17,8 |
| BF16, NVIDIA H200 | - | 24,3 | 17,3 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 24,5 | 17,7 |
| BF16, NVIDIA DGX Spark | - | 24,3 | 17,3 |
| Xylolabs NVFP4, NVIDIA DGX Spark (activaciones 4 bits) | pesos y activaciones | 25,9 | 18,9 |

Las ventanas evaluadas son 80 de WikiText-2, 39 de chat y 40 de validacion (held-out) de 512 tokens, con las escalas de peso que aplica vLLM.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,04 GB de pesos en NVFP4; con la cache KV y el margen de ejecucion de vLLM, el consumo real es mayor y no se especifica en la informacion disponible.
- GPUs validadas en la model card: NVIDIA H200 (vLLM 0.35.0) y NVIDIA DGX Spark.
- GPU de consumo: no se han publicado pruebas en GPUs consumer; el formato NVFP4 requiere soporte de FP4 en la GPU o emulacion, por lo que no es un formato pensado para RTX de generaciones anteriores.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado); la model card enlaza con la guia de Model Zoo de Xylolabs. No se mencionan llama.cpp, Ollama ni TGI, y el tag de la libreria indica transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Rendimiento |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-1.7B-NVFP4 | 1,7 mil millones | No disponible (el del Qwen3-1.7B base) | safetensors, NVFP4 W4A16, 2,04 GB | Apache 2.0 | Perplejidad 24,5 / 17,8 en H200; KL medio 0,06597 frente a BF16 |
| Qwen/Qwen3-1.7B (BF16) | 1,7 mil millones | No disponible en esta ficha | safetensors, BF16 | Apache 2.0 | Perplejidad 24,3 / 17,3 en H200 |
| Qwen3-1.7B GGUF cuantizado | 1,7 mil millones | No disponible en esta ficha | GGUF, 4 u 8 bits tipicos (LLM/llama.cpp) | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa con otras cuantizaciones (INT4, GGUF, FP8) no se puede completar con datos de la busqueda, porque la model card solo publica las cifras frente a BF16 del mismo modelo y la variante con activaciones en 4 bits en DGX Spark.

## Limitaciones y advertencias

- El formato NVFP4 esta orientado a GPUs NVIDIA con soporte de FP4; en GPU sin esa capacidad el modelo puede requerir emulacion o no arrancar en vLLM.
- Con activaciones tambien en 4 bits la degradacion es apreciable: la perplejidad sube de 24,5 a 25,9 en WikiText-2 y de 17,7 a 18,9 en held-out en la DGX Spark.
- Acuerdo top-1 del 89,61 % frente a BF16: aproximadamente uno de cada diez tokens puede diferir, lo que es relevante en tareas de precision (codigo, math, JSON estricto).
- Al ser un modelo de 1,7 mil millones de parametros hereda las limitaciones de razonamiento y el riesgo de alucinacion del Qwen3-1.7B original.
- Los idiomas soportados no se detallan en la informacion proporcionada; conviene verificar el comportamiento fuera del ingles antes de usarlo en produccion.
- La licencia Apache 2.0 proviene de la revision fijada del modelo upstream; la model card indica que los avisos incluidos acreditan al modelo original y a Xylolabs. Es necesario conservar esos avisos en la redistribucion.
- La cuantizacion fue publicada por un tercero (Xylolabs) y no por el equipo de Qwen; la model card fija la revision upstream `70d244cc86cc` para garantizar trazabilidad.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir el tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Model card upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-1.7b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs con assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del modelo: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4/blob/main/accuracy-by-size.csv
