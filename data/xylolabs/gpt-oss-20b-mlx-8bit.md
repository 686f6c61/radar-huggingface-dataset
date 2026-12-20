# Xylolabs/gpt-oss-20b-MLX-8bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-8bit` es una cuantizacion a 8 bits del modelo `openai/gpt-oss-20b`, publicada por Xylolabs y empaquetada en el formato de MLX para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un transformer de 20.000 millones de parametros de OpenAI, orientado a generacion de texto y conversacion, con pesos originales en BF16 para la mayoria de las capas y expertos cuantizados en MXFP4.

El repositorio ocupa 12,1 GB y esta pensado para equipos con memoria unificada de Apple (128 GB, 256 GB o 512 GB en la tabla de recomendaciones del autor), ofreciendo una ventana de contexto de 32K segun la model card. La cuantizacion 8-bit se presenta como la variante de mayor fidelidad de la familia MLX de Xylolabs, con una divergencia KL de 0,050752 en WikiText-2 y un 86,03 % de coincidencia top-1 frente a los pesos de referencia.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo de 20B con calidad cercana al original, sin depender de GPUs NVIDIA ni de servicios en la nube, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 20.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (variante principal); la familia incluye 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo deriva de `openai/gpt-oss-20b`, un transformer de 20B parametros. La model card de esta cuantizacion no detalla la arquitectura interna del modelo base ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: los pesos de referencia tienen los expertos en MXFP4 y el resto de capas en BF16, y Xylolabs genera variantes MLX de 8, 6, 4 y 3 bits. La model card reporta metricas de fidelidad frente a los pesos originales: divergencia KL en WikiText-2, KL en chat, KL en held-out y porcentaje de coincidencia top-1, ademas de una comprobacion de respuestas ("Answer check") de 7/7. Para la variante 8-bit, los valores son 0,050752 (WikiText-2 KL, 86,03 % top-1), 0,070100 (Chat KL, 85,93 % top-1) y 0,051645 (Held-out KL, 88,58 % top-1).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a preguntas, segun la evaluacion de "Answer check" (7/7) reportada por el autor.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`.
- Compatibilidad con el ecosistema de cuantizacion de Xylolabs (variantes 8/6/4/3 bits para distintos presupuestos de memoria).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 20B en un Apple Silicon con 128 GB o mas de memoria unificada usando `mlx_lm.generate`, sin GPU dedicada ni conexion a la nube.
- Prototipado de asistentes conversacionales: aprovechar la ventana de 32K para mantener conversaciones largas con historial extenso en un entorno de desarrollo local.
- Evaluacion de calidad de cuantizacion: usar las metricas KL y top-1 publicadas para comparar el impacto de 8-bit frente a 6/4/3 bits antes de decidir el despliegue.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre textos de hasta 32K tokens en local, con la privacidad que implica no enviar datos a terceros.
- Investigacion reproducible: servir como referencia cuantizada de `openai/gpt-oss-20b` para experimentos que requieran pesos ligeros y licencia permisiva.
- Despliegue en entornos con memoria limitada: elegir la variante 4-bit o 3-bit de la misma familia cuando el presupuesto de memoria no permita los 12,1 GB de la 8-bit.

## Benchmarks y rendimiento

Metricas de fidelidad frente a los pesos originales (MXFP4 en expertos, BF16 en el resto), segun la model card:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: la model card recomienda Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para la variante 8-bit (12,1 GB de pesos), con contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada; no se mencionan GPUs NVIDIA en la documentacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-8bit | 20B (base) | 32K | MLX safetensors | Apache 2.0 | 12,1 GB, KL 0,050752 |
| Xylolabs/gpt-oss-20b-MLX-6bit | 20B (base) | no disponible | MLX safetensors | Apache 2.0 | 11,8 GB, KL 0,063642 |
| Xylolabs/gpt-oss-20b-MLX-4bit | 20B (base) | no disponible | MLX safetensors | Apache 2.0 | 11,5 GB, KL 0,090175 |
| Xylolabs/gpt-oss-20b-MLX-3bit | 20B (base) | no disponible | MLX safetensors | Apache 2.0 | 10,0 GB, KL 0,096789 |

No se dispone de datos de otros modelos comparables fuera de la familia Xylolabs en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion del modelo base.
- Los idiomas soportados no estan disponibles; no se puede confirmar el rendimiento multilingue.
- La cuantizacion introduce perdida de fidelidad medible: la 8-bit presenta KL de 0,050752 y top-1 del 86,03 % frente a los pesos originales, por lo que no es identica al modelo base.
- La licencia Apache 2.0 es permisiva, pero la model card remite a los archivos `LICENSE`, `USAGE_POLICY` y `NOTICE`, que deben revisarse antes de uso comercial.
- El despliegue esta limitado al ecosistema MLX/Apple Silicon; no hay soporte documentado para vLLM, llama.cpp u otros motores.
- La etiqueta del repositorio incluye `4-bit` ademas de la denominacion 8-bit del nombre, lo que puede generar confusion sobre la cuantizacion real de algunos tensores.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
