# Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-8bit es una cuantizacion en 8 bits de los pesos del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por Xylolabs en formato MLX para su uso con la libreria `mlx-lm` en hardware de Apple Silicon. El modelo original es un vision-language model de aproximadamente 4000 millones de parametros que recibe imagenes y texto y genera texto, por lo que la variante cuantizada hereda el pipeline `image-text-to-text` y la arquitectura `qwen3_vl`.

La relevancia de esta ficha radica en que ofrece los pesos BF16 originales comprimidos a 4.274 GB, lo que permite ejecutar un modelo multimodal de 4B en un Mac con 16 GB de memoria unificada manteniendo una ventana de contexto de 32K. El autor reporta una coincidencia Top-1 del 98,0 % con el modelo en BF16 y una divergencia KL media de 0,0026 sobre WikiText-2, chat y prosa reservada, cifras que sitúan esta cuantizacion muy cerca del modelo sin cuantizar.

La licencia es Apache 2.0, la misma que el modelo base, y el repositorio esta etiquetado con la libreria `mlx` y el formato `safetensors`. No se han publicado datos sobre idiomas soportados ni sobre composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (vision-language transformer, segun la etiqueta del repositorio) |
| Parametros totales | 4B (segun el nombre del modelo base Qwen3-VL-4B-Instruct; recuento no verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 32K en un Mac de 16 GB (segun la model card); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica tambien variantes MLX de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (4.274 GB; tamano del repo 4.3 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3-VL, etiquetada como `qwen3_vl` en el repositorio, y el pipeline es `image-text-to-text`, lo que indica un transformer multimodal que toma imagenes y texto como entrada y produce texto como salida. Esta ficha describe la variante cuantizada en 8 bits publicada por Xylolabs a partir de los pesos de Qwen/Qwen3-VL-4B-Instruct; no se dispone de informacion sobre la arquitectura interna detallada, el numero de capas, la dimension de las cabezas de atencion ni los detalles del entrenamiento del modelo base.

Respecto al proceso de cuantizacion, el autor publica una tabla comparativa de sus variantes MLX por numero de bits: 3 bits (2.061 GB), 4 bits (2.318 GB), 6 bits (3.437 GB) y 8 bits (4.274 GB). La variante de 8 bits se queda por debajo de 4.5 bpw, y el autor indica que las variantes de 3 y 4 bits se publican por debajo de ese umbral para ahorrar memoria. El metodo concreto de cuantizacion del autor no se detalla en la model card, aunque el repositorio de referencia apunta a `tensix-bfp-gptq`, y se remite a `BENCHMARKS.md` para metodo y comparativas con otros publicadores. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto condicionada por imagen y texto (`image-text-to-text`).
- Conversacion multimodal multi-turno, segun la etiqueta `conversational`.
- Inferencia optimizada para Apple Silicon mediante la libreria `mlx-lm`.
- Compatibilidad con una ventana de contexto de 32K en equipos Mac de 16 GB, segun el autor.
- Capacidades de codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de analisis de imagenes en Mac: el modelo recibe una imagen y una pregunta en texto y genera una respuesta descriptiva o extractiva, todo ejecutandose en local con 4.274 GB de pesos sobre memoria unificada de Apple Silicon.
- Prototipado de aplicaciones multimodal en portatiles con 16 GB de RAM: gracias a la cuantizacion en 8 bits y al soporte de `mlx-lm`, se puede validar un flujo image-text-to-text sin GPU dedicada.
- Extraccion de informacion de documentos escaneados o capturas: se envia la imagen del documento junto con una instruccion de extraccion y el modelo devuelve el texto o los campos solicitados.
- Clasificacion y etiquetado de imagenes con instrucciones en lenguaje natural: el modelo permite definir las categorias en el prompt en lugar de reentrenar un clasificador.
- Chat conversacional con contexto visual: con una ventana de 32K en 16 GB, se pueden mantener conversaciones multi-turno que referencien imagenes previas.
- Evaluacion comparativa de cuantizaciones: esta variante sirve como referencia de 8 bits para medir la degradacion de las variantes de 3, 4 y 6 bits del mismo autor usando las metricas de KL y Top-1 publicadas.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo en BF16 (no son benchmarks de capacidad tipo MMLU o HumanEval). La divergencia KL se mide sobre WikiText-2, chat y prosa reservada; Top-1 es la proporcion de tokens en los que la variante coincide con el modelo BF16.

| Variante | Tamano (GB) | KL media | KL WikiText-2 | KL chat | KL reservado | Top-1 media |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2.061 | 0.0929 | 0.1022 | 0.0957 | 0.0809 | 87.5 % |
| Xylolabs MLX 4-bit | 2.318 | 0.0561 | 0.0562 | 0.0548 | 0.0573 | 88.6 % |
| Xylolabs MLX 6-bit | 3.437 | 0.0030 | 0.0039 | 0.0025 | 0.0027 | 97.7 % |
| Xylolabs MLX 8-bit | 4.274 | 0.0026 | 0.0023 | 0.0017 | 0.0037 | 98.0 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 4.274 GB; el autor indica que caben en un Mac de 16 GB junto con una ventana de contexto de 32K.
- Hardware objetivo: Apple Silicon con `mlx-lm` (memoria unificada). No se proporcionan datos para GPU NVIDIA o AMD.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible para GPUs dedicadas; en Mac de 16 GB si es viable segun el autor.
- Despliegue: `mlx-lm` (instalacion con `pip install -U mlx-lm` y ejecucion con `mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano de pesos | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4B (no verificado) | 32K en Mac de 16 GB | MLX safetensors | Apache 2.0 | 4.274 GB | Top-1 98.0 % frente a BF16 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | 4B (no verificado) | no disponible | MLX safetensors | Apache 2.0 | 3.437 GB | Top-1 97.7 % frente a BF16 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B (no verificado) | no disponible | MLX safetensors | Apache 2.0 | 2.318 GB | Top-1 88.6 % frente a BF16 |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | BF16 (formato original) | Apache 2.0 | no disponible | referencia BF16 del autor |

No se dispone de datos de otros modelos comparables fuera de la familia del mismo autor y del modelo base.

## Limitaciones y advertencias

- La cuantizacion en 8 bits introduce una divergencia KL media de 0,0026 respecto al BF16; aunque es pequena, no es nula y puede acumularse en generaciones largas.
- Solo se ofrecen metricas de fidelidad de tokens y KL; no hay benchmarks de capacidad (razonamiento, vision, codigo) que permitan validar el rendimiento funcional.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable con vLLM, TGI ni llama.cpp segun la informacion disponible.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- No hay informacion sobre idiomas soportados, sesgos conocidos, riesgo de alucinacion ni limitaciones especificas de la tarea multimodal.
- El numero de descargas (386) y de likes (0) es bajo, por lo que el soporte de la comunidad y la validacion externa son limitados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct, ya que hereda sus obligaciones.
- El modelo esta etiquetado como `base_model:quantized`; cualquier cambio en el modelo base invalida estas metricas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit)
- [Modelo base: Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- [Variante MLX 6-bit](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit)
- [Variante MLX 3-bit](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit)
- [Guia de ejecucion del Model Zoo](https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-8bit/)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit/blob/main/BENCHMARKS.md)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
