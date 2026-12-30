# Xylolabs/Spark-X2.6-4B-MLX-4bit

## Resumen

Spark-X2.6-4B-MLX-4bit es la cuantizacion en 4 bits con formato MLX del modelo Spark-X2.6-4B (XHToken/Spark-X2.6-4B, revision `3460bfa8`), publicada por Xylolabs el 3 de diciembre de 2026. Se trata de un modelo de generacion de texto de 4.000 millones de parametros, disenado para ejecutarse en Apple Silicon mediante la libreria `mlx` y `ml-explore/mlx-lm`. El repositorio ocupa 2,40 GB, frente a los 4,37 GB de la variante de 8 bits del mismo autor.

La relevancia inmediata es de despliegue: la cuantizacion mixta 4/6/8 bits permite cargar el modelo en Mac con 16 GB de memoria unificada, manteniendo una ventana de contexto de 32K tokens segun la tabla de hardware del autor. La ficha publica 412 descargas y 0 likes, con licencia Apache 2.0.

La informacion disponible es limitada: no se documentan el numero exacto de parametros, la arquitectura interna, el dataset de entrenamiento ni el idioma de los datos. Los unicos datos numericos de calidad son las metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `spark2_5`; requiere `custom_code`) |
| Parametros totales | No disponible (tamano de 4B segun el nombre; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K tokens (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con cuantizacion mixta 4/6/8 bits, afin g=64, normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base no esta documentada en la informacion disponible. La model card unicamente indica que el modelo es una cuantizacion MLX de 4 bits de `XHToken/Spark-X2.6-4B`, que requiere cargar codigo personalizado (`custom_code`) y que esta etiquetado con la familia `spark2_5`. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable es el esquema de cuantizacion: el autor denomina al metodo "MLX 4-bit OBS", con precision mixta 4/6/8 bits en grupos de 64 elementos y normas, escalas y sesgos mantenidos en BF16. Frente a la referencia en BF16, sobre WikiText-2 logra una divergencia KL media de 0,12565 y un 84,17 % de acuerdo en el token top-1; sobre prosa reservada, 0,06127 de KL y 87,44 % de acuerdo top-1. La variante de 8 bits del mismo autor reduce la KL a 0,00892 (96,30 % top-1) en WikiText-2 y a 0,00275 (97,61 % top-1) en el conjunto reservado.

## Capacidades

- Generacion de texto y conversacion multiturno: la libreria y el pipeline indican `text-generation` con `conversational`.
- Ventana de contexto de 32K tokens en todas las configuraciones de hardware listadas por el autor.
- Ejecucion nativa en Apple Silicon a traves de MLX y `mlx-lm`.
- Compatible con codigo personalizado: el repositorio incluye `custom_code`, por lo que requiere confiar en la implementacion del modelo.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponible, el autor no declara idiomas.
- Vision, audio y modo de razonamiento explicito: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo carga en 2,40 GB y mantiene 32K tokens de contexto, lo que permite conversaciones largas sin salir del equipo y sin enviar datos a un servidor.
- Prototipado y evaluacion de modelos de 4B en portatiles: con `mlx-lm` y una linea de comandos (`mlx_lm.generate`) se puede probar el modelo en un MacBook Air de 16 GB sin GPUs dedicadas.
- Aplicaciones de escritorio privadas en macOS: integrable en apps nativas con MLX para clasificacion, redaccion y resumenes de documentos que no deben salir del dispositivo.
- Generacion de texto en pipelines de investigación: como referencia cuantizada para medir el impacto de la cuantizacion en tareas de generacion, usando las metricas KL y top-1 del autor como linea base.
- Procesamiento de documentos de hasta 32K tokens: resumenes o extraccion sobre articulos, informes o contratos que quepan en la ventana de contexto documentada.
- Servicio de chat de bajo coste en Mac mini o Mac Studio: el autor lista configuraciones de 16 GB a 256 GB de memoria unificada, lo que permite desplegar en equipos de escritorio sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son las de fidelidad de cuantizacion frente a la referencia en BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8 bits, g=64, BF16 normas) | 2,40 GB | 0,12565 | 84,17 % | 0,06127 | 87,44 % |
| Xylolabs MLX 8-bit | 4,37 GB | 0,00892 | 96,30 % | 0,00275 | 97,61 % |

## Requisitos de hardware

- VRAM / memoria: 2,40 GB de pesos en memoria unificada; en la tabla del autor se recomienda un Mac con al menos 16 GB de memoria unificada para uso con 32K de contexto.
- GPU recomendadas: Apple Silicon, segun las configuraciones listadas por el autor (MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra).
- Cabe en GPU de consumo: si, en equipos Apple con GPU integrada; no se proporcionan datos para GPU NVIDIA o AMD.
- Configuraciones soportadas: 16 GB, 24 GB, 36 GB, 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada, todas con contexto de 32K segun el autor.
- Opciones de despliegue: `mlx-lm` (repositorio `ml-explore/mlx-lm`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Spark-X2.6-4B-MLX-4bit (Xylolabs) | No disponible (4B nominal) | 32K | 2,40 GB | KL 0,12565 / 84,17 % top-1 en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Spark-X2.6-4B-MLX-8bit (Xylolabs) | No disponible (4B nominal) | 32K | 4,37 GB | KL 0,00892 / 96,30 % top-1 en WikiText-2 | Apache 2.0 | Hugging Face (MLX) |
| Spark-X2.6-4B (XHToken, referencia BF16) | No disponible (4B nominal) | No disponible | No disponible | Referencia de las metricas KL | No disponible | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits degrada la fidelidad: 84,17 % de acuerdo top-1 en WikiText-2 frente a 96,30 % de la variante de 8 bits; para tareas sensibles a precision conviene usar la version de 8 bits.
- El modelo requiere `custom_code`, lo que implica ejecutar codigo del autor al cargarlo; solo debe hacerse confiando en el repositorio.
- No se documentan idiomas soportados ni composicion del dataset, por lo que no se puede garantizar rendimiento en castellano.
- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas), sesgos conocidos ni tasas de alucinacion.
- El alcance de uso se limita a Apple Silicon via MLX: no hay soporte documentado para CUDA, GGUF ni otros runtimes.
- La licencia Apache 2.0 permite uso comercial, pero no cubre las responsabilidades derivadas de la calidad de la cuantizacion ni de la falta de documentacion del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre "4B".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
