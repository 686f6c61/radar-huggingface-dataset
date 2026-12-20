# Xylolabs/gemma-4-E4B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-8bit` es una cuantizacion a 8 bits en formato MLX del modelo multimodal `google/gemma-4-E4B-it`, publicada por Xylolabs. El modelo base es un modelo de la familia Gemma 4 de Google con capacidad de entrada imagen-texto y salida de texto (pipeline `image-text-to-text`), orientado a conversacion e instrucciones. La cuantizacion esta pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm` sobre el framework MLX.

La relevancia de esta publicacion radica en que ofrece los pesos del modelo original en un formato optimizado para hardware Apple con memoria unificada, reduciendo el espacio en disco a 7,93 GB (frente a una referencia BF16) con una perdida de calidad medida y documentada: 96,38 % de acuerdo top-1 en WikiText-2 y 97,72 % en el conjunto de chat, con divergencia KL de 0,007639 y 0,004035 respectivamente. El autor publica ademas variantes de 4 y 3 bits para entornos con menos memoria.

El repositorio tiene un tamano de 8,0 GB, 266 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. La model card indica que los cambios respecto al original se documentan en un fichero `NOTICE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4; arquitectura concreta no especificada en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de recomendacion por hardware de la model card) |
| Tipos de cuantizacion | 8-bit (esta variante); el autor publica tambien 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base `google/gemma-4-E4B-it` ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: el autor ha generado pesos MLX a 8 bits a partir del modelo original, con una referencia BF16 para medir la degradacion. Los resultados de fidelidad se reportan mediante divergencia KL y acuerdo top-1 sobre tres conjuntos: WikiText-2, un conjunto de chat y un conjunto held-out.

La model card incluye una tabla comparativa entre las cuantizaciones 8-bit, 4-bit y 3-bit del mismo autor, con tamano en GB, KL y top-1 para cada conjunto. Para la variante de 8 bits, la comprobacion de respuestas ("Answer check") aparece como "-", mientras que las variantes de 4 y 3 bits reportan 7/7. El autor indica que el modelo se ejecuta con `mlx-lm` sobre MLX y recomienda esta variante de 8 bits para equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada, con una ventana de contexto de 32K.

## Capacidades

- Generacion de texto conversacional e instrucciones (etiqueta `conversational`).
- Entrada multimodal imagen-texto: el pipeline es `image-text-to-text`, por lo que acepta imagenes junto con texto y produce texto.
- Razonamiento y respuesta a prompts en formato chat, ejecutable con `mlx_lm.chat`.
- Ejecucion en Apple Silicon mediante MLX y `mlx-lm`, con comandos de generacion y chat documentados.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni otros idiomas distintos de los del modelo base.

## Casos de uso

- Asistente conversacional local en Mac: usar `mlx_lm.chat --model Xylolabs/gemma-4-E4B-it-MLX-8bit` para mantener conversaciones multi-turno en un equipo Apple Silicon con 128 GB o mas de memoria unificada, aprovechando la ventana de 32K y el formato 8-bit que cabe en 7,9 GB.
- Analisis de imagenes con descripcion textual: al ser un modelo `image-text-to-text`, se puede emplear para generar descripciones, resumenes o respuestas sobre imagenes en flujos locales sin depender de la nube.
- Prototipado de aplicaciones multimodales en desarrollo: integrar el modelo via `mlx-lm` en scripts de Python para validar pipelines de vision-lenguaje antes de pasar a un despliegue en servidor.
- Evaluacion de calidad de cuantizacion: usar las metricas publicadas (KL 0,007639 en WikiText-2, top-1 96,38 %) para decidir entre esta variante de 8 bits y las de 4 o 3 bits segun las restricciones de memoria del equipo.
- Generacion de texto offline en entornos con requisitos de privacidad: ejecutar el modelo en local en Apple Silicon evita enviar datos a servicios externos, con la licencia Apache 2.0 permitiendo uso comercial.
- Investigacion y benchmarking de modelos cuantizados: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para reproducir comparativas de fidelidad frente a la referencia BF16.
- Despliegue en estaciones de trabajo con memoria unificada grande: la model card recomienda esta variante para equipos de 128 GB, 256 GB y 512 GB, lo que permite servir el modelo con contexto de 32K en un solo equipo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38 % | 0,004035 | 97,72 % | 0,007378 | 97,13 % | - |
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37 % | 0,026450 | 94,22 % | 0,034664 | 93,12 % | 7/7 |
| Xylolabs MLX 3-bit | 3,715 | 0,290100 | 77,42 % | 0,225526 | 83,02 % | 0,255459 | 81,05 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 7,93 GB de pesos en 8 bits; la model card recomienda ejecutarlo en Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (unica plataforma documentada; el formato MLX esta orientado a chips Apple).
- Cabe en GPU de consumo: no se documenta soporte para GPU NVIDIA o AMD en la informacion disponible; el despliegue indicado es exclusivamente Apple Silicon con MLX.
- Opciones de despliegue: `mlx-lm` sobre MLX (`mlx_lm.generate` y `mlx_lm.chat`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativas de menor memoria del mismo autor: 4-bit (5,282 GB) y 3-bit (3,715 GB).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad (top-1 WikiText-2) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs/gemma-4-E4B-it-MLX-8bit | 7,930 GB | 32K | 96,38 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/gemma-4-E4B-it-MLX-4bit | 5,282 GB | no disponible | 91,37 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/gemma-4-E4B-it-MLX-3bit | 3,715 GB | no disponible | 77,42 % | Apache 2.0 | Hugging Face (MLX) |
| google/gemma-4-E4B-it | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion medible frente a BF16 (KL 0,007639 en WikiText-2, top-1 96,38 %); aunque es pequena, no es identica al modelo original.
- Las variantes de 4 y 3 bits del mismo autor muestran perdidas mucho mayores (top-1 91,37 % y 77,42 % en WikiText-2), por lo que no deben considerarse equivalentes a esta de 8 bits.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano del modelo a partir del tamano de pesos.
- No se documentan los idiomas soportados ni sesgos conocidos en la informacion disponible.
- El despliegue documentado es exclusivamente para Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni otros backends.
- La licencia es Apache 2.0, igual que el modelo base; el autor indica que los cambios respecto al original se listan en `NOTICE`, que conviene revisar antes de uso comercial.
- No hay datos de latencia, throughput ni requisitos de memoria en tiempo de ejecucion mas alla del tamano de los pesos y la recomendacion de memoria unificada.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al tratarse de un modelo de lenguaje generativo, aplican las precauciones habituales en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
