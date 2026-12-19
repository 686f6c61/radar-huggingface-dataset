# Xylolabs/Nanbeige4.3-3B-MLX-3bit

## Resumen

Nanbeige4.3-3B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de 3.000 millones de parametros orientado a generacion de texto y conversacion, con licencia Apache 2.0.

La cuantizacion se ha realizado mediante OBS (Optimal Brain Surgeries) de dos bucles conjuntos, un metodo que busca minimizar la perdida de calidad respecto al modelo original en BF16. Segun las mediciones del autor sobre WikiText-2, chat y texto retenido, esta version de 3 bits ocupa 2,36 GB y mantiene una concordancia top-1 de entre el 78,40 % y el 83,90 % respecto a BF16, con una KL media de 0,251986.

Es relevante porque permite ejecutar un modelo de 3B en equipos con memoria unificada limitada (Mac con 8 GB o menos) a cambio de una degradacion medible pero acotada, y porque el autor publica variantes en GGUF, NVFP4 y MLX de 4, 6 y 8 bits que permiten elegir el compromiso tamano-calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; el modelo base es Nanbeige4.3-3B) |
| Parametros totales | 3B (segun el nombre del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX, cuantizacion OBS de 2 bucles); el autor ofrece tambien 4, 6 y 8 bits en MLX, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), tamano del repo 2,4 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una version cuantizada, no a un entrenamiento nuevo. El modelo base es Nanbeige4.3-3B, un transformer de 3.000 millones de parametros del que no se dispone en esta informacion de detalles sobre numero de capas, dimensiones, datos de entrenamiento, tokens vistos ni si se aplico RLHF o DPO. La model card remite a la ficha original del modelo base para esa informacion.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: conversion a MLX y cuantizacion a 3 bits mediante OBS (Optimal Brain Surgeries) con dos bucles conjuntos, que ajusta los pesos cuantizados para compensar el error de redondeo. Las mediciones se realizaron en una NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`) comparando contra BF16 en tres conjuntos: WikiText-2, chat y texto retenido. Los resultados muestran KL de 0,299767 en WikiText-2, 0,166858 en chat y 0,289334 en texto retenido, con concordancia top-1 de 78,58 %, 83,90 % y 78,40 % respectivamente. En la evaluacion de respuestas ("Answers") obtiene 24/33 + 6/7, frente a 26/33 + 6/7 de la version de 4 bits y 25/33 + 6/7 de la de 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Plantilla de chat aplicable mediante `tokenizer.apply_chat_template`.
- Ejecucion en Apple Silicon a traves de `mlx-lm` con `trust_remote_code=True`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con `mlx-lm` en un MacBook con memoria unificada de 8 GB para probar flujos conversacionales sin depender de la nube, gracias a los 2,36 GB de pesos en 3 bits.
- Asistente de chat offline: integrar el modelo en una aplicacion de escritorio para macOS que responda consultas generales sin conexion, usando la plantilla de chat incluida.
- Evaluacion de compromisos de cuantizacion: comparar esta version de 3 bits con las variantes de 4, 6 y 8 bits del mismo autor para decidir que build desplegar segun la memoria disponible y la tolerancia a la perdida de calidad (KL media de 0,251986 frente a 0,005864 en 8 bits).
- Generacion de texto por lotes en local: procesar resumenes o clasificaciones de documentos en un equipo Apple Silicon aprovechando el backend MLX, con la advertencia de que la concordancia top-1 baja al 78,40 % en texto retenido.
- Base para fine-tuning ligero o experimentos de investigacion: al ser Apache 2.0 y estar disponible en safetensors, se puede usar como punto de partida en estudios sobre cuantizacion extrema en modelos de 3B.
- Despliegue en entornos con restricciones de memoria: usar la variante GGUF del mismo autor en llama.cpp u Ollama cuando el destino no sea Apple Silicon, manteniendo la misma familia de cuantizacion.

## Benchmarks y rendimiento

Datos de la model card (medidos en NVIDIA H200 con MLX CUDA, `mlx 0.32.5`, frente a BF16):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 | 25/33 + 6/7 |
| Xylolabs MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 | 24/33 + 5/7 |
| Xylolabs MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 | 26/33 + 6/7 |
| Xylolabs MLX 3-bit | 2,36 GB | 0,299767 | 78,58 % | 0,166858 | 83,90 % | 0,289334 | 78,40 % | 0,251986 | 24/33 + 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 2,36 GB de pesos en 3 bits; con overhead de ejecucion y cache KV, el consumo real sera mayor (no se publica cifra exacta).
- GPU recomendadas: el backend es MLX, orientado a Apple Silicon (chips de la serie M). Las mediciones del autor se hicieron en NVIDIA H200 con MLX CUDA, pero el caso de uso principal es hardware Apple.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada de 8 GB o superior; en GPUs NVIDIA consumer no es el formato nativo (habria que usar la variante GGUF o NVFP4 del mismo autor).
- Opciones de despliegue: `mlx-lm` (libreria declarada); el autor ofrece variantes GGUF para llama.cpp/Ollama y NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-MLX-3bit | 3B | no disponible | MLX safetensors, 3 bits | Apache 2.0 | Hugging Face, 138 descargas |
| Xylolabs/Nanbeige4.3-3B-MLX-4bit | 3B | no disponible | MLX safetensors, 4 bits | Apache 2.0 | Hugging Face (mismo autor) |
| Xylolabs/Nanbeige4.3-3B-GGUF | 3B | no disponible | GGUF | Apache 2.0 | Hugging Face (mismo autor) |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad de forma apreciable: la concordancia top-1 cae al 78,40 % en texto retenido y la KL media es de 0,251986, mas de 40 veces la de la version de 8 bits.
- La evaluacion "Answers" baja a 24/33 + 6/7 frente a 26/33 + 6/7 de la version de 4 bits, por lo que la de 4 bits rinde mejor en esa prueba con solo 0,13 GB mas de peso.
- El formato es MLX, por lo que no se ejecuta directamente en GPUs NVIDIA ni en CPU con llama.cpp; para esos entornos hay que usar las variantes GGUF o NVFP4.
- Requiere `trust_remote_code=True` al cargar con `mlx-lm`, lo que implica ejecutar codigo personalizado del repositorio.
- No hay informacion disponible sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; conviene consultar la ficha del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; revisar LICENSE y NOTICE del repositorio.
- El recuento de parametros de 3B proviene del nombre del modelo base y no esta verificado en la ficha; no se debe inferir VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
