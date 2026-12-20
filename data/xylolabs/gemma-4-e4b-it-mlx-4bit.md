# Xylolabs/gemma-4-E4B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo multimodal `google/gemma-4-E4B-it` de Google, publicada por Xylolabs. El modelo original es un modelo de tipo image-text-to-text (entrada de imagen y texto, salida de texto) orientado a conversacion, y esta version empaqueta los pesos en safetensors compatibles con la libreria `mlx-lm` para su ejecucion en Apple Silicon.

La ficha tecnica del autor reporta un tamano de repositorio de 5,3 GB y una precision efectiva por debajo de 4,5 bits por peso (bpw), pensada para entornos con memoria limitada. La cuantizacion conserva una calidad alta segun las metricas del propio autor: KL de 0,041469 y top-1 del 91,37 % en WikiText-2, con 7/7 en una prueba de comprobacion de respuestas.

Es relevante porque permite ejecutar un modelo multimodal de la familia Gemma 4 con ventana de contexto de 32K en equipos Apple con memoria unificada, sin necesidad de GPU dedicada, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 multimodal, image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit (por debajo de 4,5 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/gemma-4-E4B-it` en la informacion proporcionada. La model card indica que el modelo es de tipo image-text-to-text y conversacional, lo que implica soporte de entrada multimodal (imagen y texto) con salida de texto.

Esta publicacion es una cuantizacion post-entrenamiento del modelo base, no un reentrenamiento. El autor reporta que los pesos se han cuantizado a 4 bits (por debajo de 4,5 bpw) y que los cambios respecto al modelo original se documentan en un fichero `NOTICE`. No se indican datos sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de entradas de imagen junto con texto (capacidad multimodal inferida del pipeline tag).
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- Ventana de contexto de 32K tokens segun la tabla de hardware del autor.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento ni soporte multilingue explicito.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto, lo que permite mantener historiales largos sin salir del equipo y sin conexion a servicios externos.
- Analisis de imagenes con descripcion en lenguaje natural: al ser un modelo image-text-to-text, puede recibir una imagen y un prompt de texto para generar descripciones, resumenes o respuestas sobre el contenido visual.
- Prototipado rapido en Apple Silicon: con `mlx-lm` instalado via pip, se puede lanzar el modelo con un solo comando (`mlx_lm.generate` o `mlx_lm.chat`) para validar ideas antes de pasar a infraestructura de produccion.
- Evaluacion de cuantizacion en pipelines de investigacion: los ficheros CSV de precision (`accuracy-by-size.csv`, `BENCHMARKS.md`) permiten comparar el impacto de la cuantizacion 4-bit frente a 8-bit y 3-bit en tareas de lenguaje.
- Procesamiento de documentos con imagenes en local: combinando entrada visual y contexto de 32K, es adecuado para tareas como extraccion de informacion de capturas o documentos escaneados en entornos con requisitos de privacidad.
- Despliegue en equipos con memoria unificada de 128 GB o superior: la model card indica explicitamente compatibilidad con Apple Silicon de 128, 256 y 512 GB de memoria unificada, lo que lo hace util para estaciones de trabajo de investigacion sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a una referencia BF16 (no son benchmarks de tareas como MMLU o HumanEval, sino metricas de divergencia y acuerdo de predicciones):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,282 | 0,041469 | 91,37 % | 0,026450 | 94,22 % | 0,034664 | 93,12 % | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007639 | 96,38 % | 0,004035 | 97,72 % | 0,007378 | 97,13 % | no disponible |
| Xylolabs MLX 3-bit | 3,715 | 0,290100 | 77,42 % | 0,225526 | 83,02 % | 0,255459 | 81,05 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos ocupa 5,282 GB en disco; la model card recomienda ejecutarlo en Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips de la serie M de Apple); no se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada; no se proporcionan datos para GPUs de consumo de otras plataformas.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`) sobre el framework MLX de `ml-explore`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad (top-1 WikiText-2) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs MLX 4-bit | 5,282 GB | 32K | 91,37 % | Apache 2.0 | Hugging Face (264 descargas) |
| Xylolabs MLX 8-bit | 7,930 GB | no disponible | 96,38 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 3-bit | 3,715 GB | no disponible | 77,42 % | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de cuantizacion del mismo autor publicadas en la informacion disponible. No se dispone de datos de modelos comparables de otros autores o de la version BF16 de referencia en esta ficha.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad medible: 91,37 % de top-1 frente al 96,38 % de la variante 8-bit en WikiText-2, y 0,041469 de KL frente a 0,007639.
- El autor etiqueta esta variante como "for memory-limited setups", lo que sugiere que no es la opcion de mayor fidelidad de la serie.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni idiomas soportados.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no es directamente portable a servidores con GPU NVIDIA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo base `google/gemma-4-E4B-it` y a un fichero `NOTICE` con los cambios realizados; conviene revisar ambos antes de uso en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano a partir de el.
- La model card no documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
