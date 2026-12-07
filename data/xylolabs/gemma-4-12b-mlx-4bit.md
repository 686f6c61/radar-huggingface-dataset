# Xylolabs/gemma-4-12B-MLX-4bit

## Resumen

Gemma 4 12B MLX 4-bit es una cuantización de 4 bits de los pesos de texto del modelo google/gemma-4-12B, convertida al formato MLX para su ejecución con la librería `mlx-lm` en hardware Apple Silicon. La publica el usuario Xylolabs y prescinde de las torres de visión y audio del modelo original, por lo que se trata de un artefacto estrictamente de generación de texto. El modelo base es un transformer denso de 11.907.350.272 parámetros (unos 11,9 mil millones) desarrollado por Google DeepMind dentro de la familia Gemma 4, que se distribuye bajo licencia Apache 2.0.

La relevancia de esta conversión radica en que reduce el peso en disco a 6,9 GB, lo que permite ejecutar un modelo de casi 12 mil millones de parámetros en equipos con memoria unificada modesta, como un Mac mini M4 de 16 GB, manteniendo una ventana de contexto operativa de 32K tokens según las indicaciones del autor. Frente a la versión de 8 bits del mismo autor (12,65 GB), la cuantización de 4 bits sacrifica aproximadamente seis puntos de coincidencia top-1 con los pesos BF16 (91,4 % frente a 97,5 %), un compromiso que el autor documenta con métricas de divergencia KL sobre WikiText-2.

El modelo base Gemma 4 12B forma parte de una familia multimodal con ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas, aunque esta conversión concreta no hereda las capacidades de audio ni de visión al haberse omitido esas torres. La ficha se centra, por tanto, en el artefacto cuantizado para MLX y en lo que la model card upstream declara sobre el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, modelo base `gemma4_unified`) |
| Parámetros totales | 11.907.350.272 (≈11,9 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens según la guía de hardware del autor; el modelo base declara hasta 256K |
| Tipos de cuantización | 4 bits (esta versión); existe también una variante de 8 bits del mismo autor y pesos GGUF en otro repositorio |
| Idiomas soportados | No disponible en esta conversión; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts según el tamaño (E2B, E4B, 12B, 26B A4B y 31B). La variante de 12B pertenece a la rama densa y, en su forma original, es multimodal de extremo a extremo sin codificadores separados: procesa texto, imagen, vídeo y audio de forma nativa, con soporte de audio en los modelos E2B, E4B y 12B. Esta conversión de Xylolabs elimina las torres de visión y audio y conserva únicamente los pesos de texto para `mlx-lm`.

La model card upstream menciona modos de razonamiento configurables (thinking modes) y una ventana de contexto de hasta 256K tokens, además de soporte multilingüe en más de 140 idiomas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantización se realizó con el pipeline de Xylolabs (referenciado como `tensix-bfp-gptq`) y se evaluó con `mlx-lm` comparando contra los pesos MLX BF16 del propio modelo, midiendo divergencia KL y coincidencia top-1 sobre WikiText-2 y un conjunto held-out.

## Capacidades

- Generación de texto en modo conversacional y de completado, con pesos de instrucción heredados del modelo base.
- Razonamiento con modos de pensamiento configurables (thinking modes), según la model card upstream.
- Generación de código y resolución de tareas de razonamiento, capacidades declaradas para toda la familia Gemma 4.
- Soporte multilingüe amplio en el modelo base (más de 140 idiomas), aunque no verificado en esta cuantización.
- Capacidades de visión y audio **no disponibles** en esta conversión: las torres correspondientes fueron omitidas.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Ejecución local en Apple Silicon mediante `mlx-lm` (versión recomendada 0.32.2).

## Casos de uso

- Asistente de texto local en portátiles Apple: un Mac mini M4 con 16 GB de memoria unificada puede cargar los 6,9 GB de pesos y mantener conversaciones multi-turno con contexto de hasta 32K tokens, sin conexión a la nube y con latencia adecuada para uso interactivo.
- Generación y revisión de código en el editor: al ejecutarse localmente con `mlx-lm`, permite autocompletado y explicación de fragmentos sin enviar el código a servicios externos, lo que resulta útil en entornos con requisitos de confidencialidad.
- Procesamiento por lotes de documentos en estaciones de trabajo Mac: la ventana de 32K tokens permite resumir informes largos o extraer información estructurada de contratos y actas en un único paso, con el throughput que ofrezca el chip M-series disponible.
- Prototipado de aplicaciones de razonamiento: los modos de pensamiento configurables del modelo base permiten experimentar con cadenas de razonamiento más largas en tareas de matemáticas o lógica antes de pasar a un despliegue en servidor.
- Traducción y redacción multilingüe: aunque no verificada en esta cuantización, la herencia de más de 140 idiomas del modelo base lo hace apto para borradores de traducción y localización en equipos pequeños.
- Educación y experimentación: al ser Apache 2.0 y caber en hardware de consumo, sirve para laboratorios docentes donde se quiere estudiar el efecto de la cuantización comparando esta versión de 4 bits con la de 8 bits del mismo autor.
- Generación de contenido asistida sin GPU dedicada: equipos Mac Studio con memoria unificada de 32 a 512 GB pueden ejecutar el modelo como servicio local para herramientas internas de redacción.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a las métricas de fidelidad de la cuantización frente a los pesos MLX BF16, medidas por el autor sobre WikiText-2 y un conjunto held-out:

| Variante | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 6,896 GB | 0,054240 | 91,422 % | 0,053412 | 91,608 % | 5/7 |
| Xylolabs MLX 8-bit | 12,652 GB | 0,004048 | 97,451 % | 0,003660 | 97,873 % | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 6,9 GB de pesos en 4 bits; con overhead de contexto y caché KV, el autor indica que funciona desde 16 GB de memoria unificada.
- Hardware validado por el autor: Mac mini M4 (16 y 24 GB), Mac Studio M5 Max con GPU de 32 y 40 núcleos (36, 48, 64 y 128 GB), Mac Studio M5 Ultra (96, 256 y 512 GB).
- GPU dedicadas (NVIDIA/AMD): no soportadas por este artefacto, que es específico de MLX para Apple Silicon.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere hardware Apple con memoria unificada.
- Despliegue: `mlx-lm` versión 0.32.2 o superior mediante `mlx_lm.generate`; para otros entornos existen pesos GGUF del mismo autor en `Xylolabs/gemma-4-12B-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-MLX-4bit | ≈11,9 B | 32K (operativo según autor) | 4 bits MLX | Apache 2.0 | Hugging Face, 103 descargas |
| Xylolabs gemma-4-12B-MLX-8bit | ≈11,9 B | 32K (operativo según autor) | 8 bits MLX | Apache 2.0 | Hugging Face |
| google/gemma-4-12B (original) | ≈11,9 B | Hasta 256K | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs gemma-4-12B-GGUF | ≈11,9 B | No disponible | GGUF | Apache 2.0 | Hugging Face |

Las tres alternativas comparten el mismo modelo base, por lo que la comparación relevante es de formato y precisión: la versión de 4 bits ofrece el menor tamaño (6,9 GB) a costa de una fidelidad top-1 del 91,4 % frente al BF16, mientras que la de 8 bits duplica el tamaño y alcanza el 97,5 %. No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una degradación medible: divergencia KL de 0,054 y coincidencia top-1 del 91,4 % respecto a BF16, inferior a la variante de 8 bits.
- Solo texto: las torres de visión y audio del modelo base fueron eliminadas, por lo que no puede procesar imágenes, vídeo ni audio.
- La ventana de contexto operativa indicada por el autor es de 32K tokens, muy inferior a los 256K del modelo base; no se documenta el motivo de esta limitación.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación multilingüe de esta conversión concreta.
- El soporte de tool calling y de flujos agénticos no está confirmado para esta variante.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo `NOTICE` del repositorio por las condiciones de conversión y atribución del autor.
- El artefacto depende de `mlx-lm` 0.32.2 y de hardware Apple Silicon; no es portable a GPU NVIDIA sin recurrir a los pesos GGUF.
- El modelo base declara modos de pensamiento configurables, pero esta conversión no documenta cómo se activan ni si se preservan tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Pesos GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
