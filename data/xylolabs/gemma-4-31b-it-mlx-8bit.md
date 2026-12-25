# Xylolabs/gemma-4-31B-it-MLX-8bit

## Resumen

Xylolabs/gemma-4-31B-it-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo google/gemma-4-31B-it, el modelo multimodal de 31.000 millones de parametros desarrollado por Google DeepMind dentro de la familia Gemma 4. Xylolabs se encarga de la conversion de los pesos originales (en safetensors, orientados a GPU) al formato nativo de MLX, la libreria de aprendizaje automatico de Apple, para su ejecucion en chips Apple Silicon. La cuantizacion a 8 bits reduce el espacio en disco del checkpoint a 32,617 GB y permite ejecutar el modelo en equipos con memoria unificada de 64 GB o superior.

El modelo base resuelve tareas de generacion de texto, razonamiento con modo de pensamiento configurable y comprension de imagenes, con una ventana de contexto de hasta 256.000 tokens y soporte para mas de 140 idiomas. La relevancia de esta ficha concreta es practica: es la variante que mantiene una fidelidad muy alta respecto al modelo en BF16 (KL de divergencia de 0,003032 y 98,36 % de acuerdo top-1) con un checkpoint que cabe en un Mac Studio de gama alta.

Conviene senalar que la model card de Xylolabs describe estos pesos como "text-only MLX weights", mientras que la etiqueta de pipeline del repositorio es image-text-to-text y el modelo base es multimodal. Esa discrepancia no queda resuelta en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Gemma 4 31B, variante densa); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 31B (segun la denominacion del modelo base google/gemma-4-31B-it) |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | Hasta 256K tokens (segun model card upstream); 149K con 64 GB de memoria unificada y 256K con 96 GB o mas |
| Tipos de cuantizacion | 8 bits (este repositorio); el autor publica ademas variantes de 6, 4 y 3 bits |
| Idiomas soportados | Mas de 140, segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-lm 0.32.2 |
| Tamano del repositorio | 32,617 GB |
| Pipeline | image-text-to-text |
| Descargas / likes | 815 descargas, 1 like (a fecha de actualizacion del 24-12-2026) |

## Arquitectura y entrenamiento

El modelo base, gemma-4-31B-it, pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes densas y de mezcla de expertos (MoE) en cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. La version de 31B es la variante densa de mayor tamano. La familia incorpora procesamiento multimodal de texto, imagen (con relacion de aspecto y resolucion variables), video y audio (audio solo nativo en E2B, E4B y 12B). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

Lo especifico de este repositorio es el proceso de Xylolabs: conversion de los pesos de google/gemma-4-31B-it a MLX y cuantizacion a 8 bits. La evaluacion de fidelidad se realizo en una NVIDIA H200 con mlx-lm frente a BF16 sobre WikiText-2, conversacion y texto reservado. Los resultados de la propia model card son:

| Cuantizacion | Tamano | KL con plantilla de chat | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676 % |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % |

## Capacidades

- Generacion de texto conversacional en modo instruccion (variante -it).
- Razonamiento con modos de pensamiento configurables, segun la model card de Gemma 4.
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables (en el modelo base).
- Soporte de video y audio en el modelo base; la model card de Xylolabs describe estos pesos como solo texto, por lo que el soporte multimodal efectivo en esta cuantizacion no esta confirmado.
- Capacidades de programacion y agentes, con soporte nativo de function calling segun la model card de Gemma 4.
- Multilingue: mas de 140 idiomas.
- Compatibilidad con mlx-lm para generacion y chat interactivo.

## Casos de uso

- Asistente de programacion local en Mac: con function calling y modo de pensamiento, el modelo puede integrarse en un flujo de edicion de codigo asistida ejecutado integramente en un Mac Studio, sin enviar codigo a servicios externos.
- Analisis de documentacion tecnica extensa: la ventana de hasta 256K tokens permite cargar manuales, RFC o expedientes completos y hacer preguntas de seguimiento sobre ellos.
- Prototipado de agentes multi-paso: el soporte de function calling y razonamiento permite construir agentes que encadenan consultas a herramientas en entornos de desarrollo con memoria unificada de 96 GB o mas.
- Atencion al cliente multilingue: el soporte de mas de 140 idiomas y la conversacion multi-turno lo hacen adecuado para atender consultas en varios idiomas desde un unico despliegue local.
- Clasificacion y resumen de imagenes (si se confirma el soporte de vision en esta cuantizacion): archivado de capturas o escaneos con extraccion de texto y resumen.
- Evaluacion de investigacion reproducible: el checkpoint de 8 bits con 98,36 % de acuerdo top-1 frente a BF16 sirve como referencia de bajo coste para comparar tecnicas de prompting o fine-tuning sin acceso a GPU de centro de datos.
- Generacion de codigo en pipelines internos: desplegado via mlx-lm, puede generar pruebas unitarias o documentacion de APIs en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los unicos datos numericos publicados corresponden a la fidelidad de la cuantizacion, ya recogidos en la seccion de arquitectura y entrenamiento: KL de 0,003032 y acuerdo top-1 del 98,360 % frente a BF16, medidos en NVIDIA H200 con mlx-lm.

## Requisitos de hardware

- VRAM / memoria unificada: el checkpoint de 8 bits ocupa 32,617 GB; segun la tabla del autor, necesita 64 GB de memoria unificada para 149K de contexto y 96 GB o mas para el maximo de 256K (Mac Studio M5 Ultra, o M5 Max de 40 nucleos GPU con 128 GB).
- Alternativa de menor huella: la variante de 4 bits (17,974 GB) funciona en Mac Studio M5 Max con 36 GB (73K de contexto) y 48 GB (181K de contexto).
- GPU recomendadas: el despliegue objetivo es Apple Silicon (Mac Studio M5 Max y M5 Ultra). La evaluacion de fidelidad se hizo en NVIDIA H200, pero esa GPU no es el entorno de ejecucion previsto para los pesos MLX.
- Cabe en consumer GPU: no en el sentido habitual; el entorno objetivo son equipos Apple con memoria unificada de 64 GB o mas, no tarjetas graficas de consumo con VRAM discreta.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / nota |
|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-MLX-8bit | 31B | 256K | Apache 2.0 | MLX, 8 bits, 32,6 GB |
| Xylolabs/gemma-4-31B-it-MLX-4bit | 31B | hasta 256K (181K con 48 GB) | Apache 2.0 | MLX, 4 bits, 17,97 GB, top-1 92,1 % |
| google/gemma-4-31B-it | 31B | 256K | Apache 2.0 | Pesos originales BF16 en safetensors, referencia de calidad |
| google/gemma-4-26B-A4B | 26B (MoE) | 256K | Apache 2.0 | Variante MoE de la familia; rendimiento y huella no disponibles |

La comparativa principal es interna al propio autor: a igualdad de licencia y modelo base, la eleccion entre 4, 6, 8 y 3 bits es un compromiso entre memoria y fidelidad. No se dispone de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card de Xylolabs indica "text-only MLX weights" frente al modelo base multimodal y la etiqueta image-text-to-text; el soporte real de vision (y de audio/video) en esta cuantizacion debe verificarse antes de usarla en produccion.
- La cuantizacion introduce perdida de fidelidad: aunque el 8 bits es casi indistinguible de BF16 (98,36 % top-1), conviene validar tareas criticas propias antes de desplegar.
- Riesgo de alucinacion propio de los modelos de lenguaje de 31B; no se publican tasas de error en la informacion disponible.
- No se detallan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- El modelo base declara soporte de mas de 140 idiomas, pero el rendimiento relativo entre idiomas no esta documentado.
- El contexto maximo de 256K puede no ser alcanzable segun la memoria disponible (149K con 64 GB).
- Requiere mlx-lm 0.32.2 y hardware Apple Silicon; no es directamente ejecutable en CUDA sin reconversion.
- Licencia Apache 2.0: uso comercial permitido, pero revisar las condiciones de la model card de Google y el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Version del modelo base citada: https://huggingface.co/google/gemma-4-31B-it/blob/842da3794eaa0b77d5f08bae87a17459d91ff475/README.md
- Guia de despliegue del autor: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina del equipo autor en Google DeepMind: https://deepmind.google/models/gemma/
