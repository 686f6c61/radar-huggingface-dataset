# Xylolabs/gemma-4-E2B-MLX-4bit

## Resumen

Gemma 4 E2B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicado con pesos abiertos bajo licencia Apache 2.0. Esta ficha concreta describe la conversión a formato MLX en cuantización de 4 bits realizada por Xylolabs, pensada para ejecución local en hardware Apple Silicon mediante la librería `mlx-lm`. La conversión conserva únicamente las torres de texto: las torres de visión y audio del modelo original han sido omitidas, por lo que esta variante es estrictamente text-to-text.

El modelo base E2B pertenece a la gama pequeña de Gemma 4, diseñada para ejecución en dispositivo (móviles, portátiles y equipos de sobremesa). Según la model card upstream, la familia Gemma 4 combina arquitecturas densas y Mixture-of-Experts, soporta hasta 256K tokens de contexto en los modelos medianos y 128K en los pequeños, mantiene soporte multilingüe en más de 140 idiomas e incorpora modos de razonamiento configurables junto con function calling nativo.

La relevancia de esta ficha radica en su empaquetado: reduce un modelo de 4.628.569.379 parámetros a un repositorio de 3,2 GB que cabe en un Mac mini con 8 GB de memoria unificada, manteniendo un 92,676% de acuerdo top-1 con los pesos BF16 originales según las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; variante densa o MoE no especificada para E2B en la informacion disponible) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la guia de hardware del autor); la model card upstream indica 128K para los modelos pequenos de la familia |
| Tipos de cuantizacion | 4-bit (esta ficha); 8-bit disponible en repositorio separado; GGUF disponible en repositorio separado |
| Idiomas soportados | no disponible en esta ficha; la familia Gemma 4 declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B es un transformer multimodal de Google DeepMind que procesa texto, imagen, vídeo y audio (el audio está soportado nativamente en E2B, E4B y 12B) y genera texto. La familia Gemma 4 se distribuye en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B) con variantes densas y MoE, e incorpora modos de pensamiento configurables, soporte nativo del rol `system` y function calling. La model card upstream menciona un informe técnico en arXiv (2607.02770), pero no detalla en el texto proporcionado el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Esta conversión concreta de Xylolabs aplica cuantización de 4 bits sobre los pesos MLX BF16 del modelo base y elimina las torres de visión y audio, dejando solo el stack de texto. El autor reporta métricas de fidelidad frente a BF16 medidas con `mlx-lm` sobre WikiText-2: divergencia KL de 0,027355 y 92,676% de acuerdo top-1 en el conjunto de evaluación principal, con 0,025299 de KL y 93,069% top-1 en el conjunto held-out. La comprobación de respuesta cualitativa es de 6/7 tanto en 4-bit como en 8-bit, lo que sugiere que la cuantización a 4 bits no degrada el comportamiento en esa prueba concreta respecto a 8 bits.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generación de código y soporte de function calling nativo según la model card upstream de Gemma 4.
- Capacidades agénticas y razonamiento multi-paso, según las mejoras declaradas por Google DeepMind para la familia.
- Soporte multilingüe (más de 140 idiomas en la familia; idiomas concretos de esta conversión no disponibles).
- Soporte nativo del rol `system` para conversaciones estructuradas.
- En esta variante MLX 4-bit: solo texto. No hay visión, vídeo ni audio, ya que las torres correspondientes fueron omitidas en la conversión.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx-lm` en un Mac mini M1 de 8 GB para tareas de generación de texto y respuesta a preguntas sin conexión, aprovechando que los pesos ocupan 3,2 GB y dejan margen para el contexto.
- Prototipado rápido de aplicaciones de texto en Apple Silicon: iterar sobre prompts y flujos conversacionales con un modelo de 4,6B parámetros cuantizado, sin necesidad de GPU dedicada ni de infraestructura en la nube.
- Procesamiento por lotes de documentos en local: con ventana de 32K tokens según la guía del autor, se pueden resumir o extraer información de documentos medianos en un portátil, manteniendo los datos en el dispositivo.
- Generación de código asistida en el editor: el modelo base declara mejoras en benchmarks de código y function calling; esta variante de texto puede integrarse en asistentes de autocompletado o revisión de parches ejecutados localmente.
- Agentes de un solo paso con herramientas: el soporte de function calling del modelo base permite construir flujos donde el modelo decide qué herramienta invocar, aunque en esta variante conviene validar el comportamiento tras la cuantización.
- Evaluación y comparación de cuantizaciones: útil como referencia para medir la pérdida de calidad de 4 bits frente a 8 bits y BF16 en un mismo hardware, usando las métricas KL y top-1 publicadas por el autor como línea base.
- Educación e investigación: reproducir experimentos de cuantización y despliegue en hardware de consumo con un modelo de licencia Apache 2.0 y pesos abiertos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16, medidas con `mlx-lm` sobre WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,918 GB | 0,002446 | 97,441% | 0,002459 | 97,902% | 6/7 |
| MLX 4-bit | 3,160 GB | 0,027355 | 92,676% | 0,025299 | 93,069% | 6/7 |

No se han publicado en la información disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para esta conversión ni para el modelo base E2B.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 3,2 GB para los pesos en 4 bits, más overhead del runtime MLX y de la caché KV; el autor indica que funciona en equipos con 8 GB de memoria unificada.
- Hardware recomendado por el autor: Mac mini M1 (8 GB), Mac mini M4 (16-24 GB), Mac Studio M5 Max (36-128 GB) y Mac Studio M5 Ultra (96-512 GB), todos con contexto de 32K.
- GPU dedicadas: no aplica de forma nativa; MLX está diseñado para Apple Silicon. Para NVIDIA habría que usar la variante GGUF del mismo autor con llama.cpp u otro runtime compatible.
- Cabe en GPU de consumo solo a través de la variante GGUF; esta ficha MLX no está pensada para CUDA.
- Despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate`; alternativas para otros formatos en los repositorios GGUF y 8-bit del mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-4bit | 4,63B | 32K (guia del autor) | MLX safetensors 4-bit | Apache 2.0 | Solo texto; conversión de Gemma 4 E2B |
| Xylolabs/gemma-4-E2B-MLX-8bit | 4,63B | 32K (guia del autor) | MLX safetensors 8-bit | Apache 2.0 | Mayor fidelidad (97,4% top-1), 4,9 GB |
| Xylolabs/gemma-4-E2B-GGUF | 4,63B | no disponible | GGUF | Apache 2.0 | Para llama.cpp y hardware no Apple |
| google/gemma-4-E2B (base) | 4,63B | 128K segun la familia | safetensors BF16 | Apache 2.0 | Multimodal completo (texto, imagen, audio) |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento de esta conversión con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Esta variante omite las torres de visión y audio: no puede procesar imágenes, vídeo ni audio, a diferencia del modelo base.
- La cuantización a 4 bits introduce una pérdida medible de fidelidad: el acuerdo top-1 cae del 97,441% (8 bits) al 92,676% (4 bits) en WikiText-2. Para tareas sensibles a la precisión conviene evaluar la variante de 8 bits o los pesos BF16.
- El contexto indicado en la guía de hardware del autor es de 32K, mientras que la model card upstream de la familia menciona 128K para los modelos pequeños; no está claro si la limitación es de la conversión o de la configuración recomendada. Verificar antes de desplegar con contextos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo o factualidad para esta conversión.
- Idiomas concretos soportados por esta conversión no disponibles; la familia declara más de 140, pero la cuantización puede degradar el rendimiento en idiomas de bajos recursos.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE del repositorio y los términos de uso de Gemma de Google antes de un despliegue comercial.
- El repositorio tiene muy pocas descargas (36) y ningún like en el momento de la consulta: es una conversión de terceros, no oficial de Google, y no ha pasado por una validación extensa de la comunidad.
- Dependencia de `mlx-lm==0.32.2`: versiones distintas de la librería pueden no cargar los pesos correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
