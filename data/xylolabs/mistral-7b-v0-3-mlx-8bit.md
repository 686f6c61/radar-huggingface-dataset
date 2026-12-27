# Xylolabs/Mistral-7B-v0.3-MLX-8bit

## Resumen

Mistral-7B-v0.3-MLX-8bit es una version cuantizada a 8 bits del modelo base Mistral-7B-v0.3, publicada por Xylolabs en formato MLX para su uso con la libreria `mlx-lm` en hardware de Apple (chips Apple Silicon). El modelo original, desarrollado por Mistral AI, es un transformer decoder-only de aproximadamente 7.000 millones de parametros, por lo que esta ficha describe una variante de inferencia optimizada para memoria en lugar de un modelo nuevo.

La relevancia de esta publicacion radica en la cuantizacion: segun la model card, los pesos de 8 bits presentan una divergencia KL media un 41 % inferior a la de los pesos de 6 bits del mismo proyecto. El repositorio ocupa 7,7 GB y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-v0.3) con cuantizacion MLX de 8 bits |
| Parametros totales | No disponible de forma verificada (alcance del recuento del Hub sin verificar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32K tokens) |
| Tipos de cuantizacion | 8 bits (existen variantes del mismo proyecto en 3, 4 y 6 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

El checkpoint deriva directamente de `mistralai/Mistral-7B-v0.3` (relacion `quantized`), un transformer decoder-only con atencion por ventana deslizante y atencion agrupada (GQA) en el modelo base. La modificacion introducida por Xylolabs es unicamente de cuantizacion: los pesos se almacenan a 8 bits por parametro en el formato nativo de MLX, de modo que la inferencia se ejecuta con `mlx-lm` sobre GPU integrada de Apple Silicon mediante Metal.

No se dispone de informacion sobre el metodo exacto de cuantizacion, los datos de calibracion empleados ni sobre el entrenamiento original del modelo base en la informacion proporcionada. La model card reporta unicamente la evaluacion de la cuantizacion: divergencia KL y acuerdo Top-1 frente a BF16 sobre tres conjuntos de texto (WikiText-2, chat y texto reservado).

## Capacidades

- Generacion de texto autoregresiva mediante `mlx_lm.generate`.
- Inferencia local en hardware Apple Silicon con memoria unificada, sin necesidad de GPU dedicada.
- Cuantizacion de 8 bits con perdida muy reducida frente a BF16: KL de 0,0005 en WikiText-2 y acuerdo Top-1 del 98,7 %.
- Ejecucion en entornos con menos memoria gracias a la familia de pesos 3, 4 y 6 bits del mismo proyecto.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Inferencia local en Mac: ejecutar generacion de texto sobre un MacBook o Mac mini con memoria unificada usando `mlx-lm`, aprovechando el backend Metal de MLX y el formato de pesos nativo.
- Prototipado de aplicaciones de texto en portatiles Apple: validar prompts y flujos de generacion en local antes de desplegar en servidores, con un checkpoint de 7,7 GB que cabe en configuraciones de 16 GB de memoria unificada.
- Comparativa de cuantizaciones: usar este checkpoint junto a las variantes 3, 4 y 6 bits del mismo autor para medir el compromiso entre tamano en disco y calidad (KL / Top-1) en un texto de evaluacion propio.
- Generacion de texto en pipelines offline: tareas por lotes de resumen, redaccion o clasificacion sobre conjuntos de datos sin enviar contenido a servicios externos, con licencia Apache 2.0.
- Ejecucion de agentes de codigo locales: la model card incluye un prompt pensado para que un agente instale y ejecute el modelo con `mlx-lm`, lo que facilita entornos de desarrollo reproducibles.
- Base para ajuste fino o evaluacion academica: al ser una cuantizacion de un modelo base ampliamente estudiado, sirve para reproducir experimentos en entornos sin GPU NVIDIA.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion frente a BF16 (divergencia KL, menor es mejor; acuerdo Top-1, mayor es mejor):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,528 | 0,0576 | 89,6 % | 0,0449 | 90,9 % | 0,0401 | 90,6 % |
| Xylolabs MLX 4-bit | 4,203 | 0,0176 | 93,2 % | 0,0129 | 94,8 % | 0,0162 | 93,1 % |
| Xylolabs MLX 6-bit | 6,070 | 0,0011 | 98,3 % | 0,0008 | 98,8 % | 0,0009 | 98,4 % |
| **Xylolabs MLX 8-bit** | 7,701 | 0,0005 | 98,7 % | 0,0005 | 99,1 % | 0,0007 | 98,9 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se publican datos de latencia o throughput.

## Requisitos de hardware

- Memoria: el repositorio ocupa 7,7 GB, por lo que los pesos en disco y en memoria rondan esa cifra; se recomienda un equipo con al menos 16 GB de memoria unificada para dejar margen a la cache KV y al sistema.
- GPU recomendadas: GPU integrada de Apple Silicon (series M) mediante Metal; no es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en consumer: si, en Mac con Apple Silicon de 16 GB o mas. En GPUs NVIDIA consumer no se puede cargar directamente este checkpoint; seria necesario usar el modelo base en otro formato.
- Despliegue: `mlx-lm` (`pip install mlx-lm`, comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-v0.3 MLX 8-bit (esta ficha) | No verificado | 7,701 GB | MLX safetensors | Apache 2.0 | KL 0,0005 en WikiText-2; Top-1 98,7 % |
| Xylolabs Mistral-7B-v0.3 MLX 6-bit | No verificado | 6,070 GB | MLX safetensors | Apache 2.0 | KL 0,0011 en WikiText-2; 21 % mas pequeno |
| Xylolabs Mistral-7B-v0.3 MLX 4-bit | No verificado | 4,203 GB | MLX safetensors | Apache 2.0 | KL 0,0176 en WikiText-2; pensado para memoria limitada |
| Xylolabs Mistral-7B-v0.3 MLX 3-bit | No verificado | 3,528 GB | MLX safetensors | Apache 2.0 | KL 0,0576 en WikiText-2; mayor perdida de calidad |

## Limitaciones y advertencias

- Sesgos: no hay documentacion especifica en la informacion proporcionada; al derivar de un modelo de lenguaje general, cabe esperar los sesgos tipicos de este tipo de modelos.
- Alucinacion: no se aportan evaluaciones de fidelidad factual; el modelo base genera texto sin mecanismo de verificacion.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas no estan disponibles en la ficha del Hub, por lo que deben verificarse antes de usarla en produccion.
- Restriccion de plataforma: el formato MLX esta pensado para Apple Silicon; no se puede desplegar directamente en GPUs NVIDIA ni en servidores x86 sin GPU Apple.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo NOTICE, que lista los cambios realizados sobre el modelo base.
- Recuento de parametros: el Hub marca el alcance del recuento como no verificado; no deben inferirse tamanos de pesos o requisitos de memoria a partir de ese dato.
- Fecha de creacion: el repositorio es reciente (diciembre de 2026) y tiene pocas descargas y likes, por lo que no existe validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-8bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de evaluacion: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit/blob/main/BENCHMARKS.md
