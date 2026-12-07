# staticat/gemma-4-E4B-it-qat-4bit-table2

## Resumen

Gemma 4 E4B es un modelo de lenguaje de Google DeepMind, aquí distribuido en una build comunitaria de staticat para MLX, el framework de inferencia para Apple Silicon. Esta variante parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized` y aplica una cuantización adicional a 4 bits con mlx-lm 0.32.2, además de reducir la tabla de embeddings por capa a 2 bits. El resultado es un paquete de 3,53 GB que ocupa unos 5,2 GB de memoria en ejecución, pensado para Macs con chip de Apple.

La particularidad de esta build es que elimina las partes de imagen y audio del modelo original, por lo que queda como un modelo exclusivamente de texto. Está orientada a un caso de uso concreto: la aplicación Staticat Studio Pro, que busca momentos relevantes en transcripciones de pódcasts. El autor no tiene relación con Google.

Con 7.463.013.418 parámetros reales en safetensors, la ficha se publica bajo licencia Apache 2.0 y se apoya en la librería MLX. La información disponible sobre arquitectura, datos de entrenamiento y evaluaciones es escasa: el autor remite a la página de Google para esos detalles, y no se han publicado resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B de Google DeepMind; no se detalla en la información proporcionada) |
| Parámetros totales | 7.463.013.418 |
| Parámetros activos | no disponible (no se confirma que sea MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (grupos de 64, mlx-lm 0.32.2); tabla de embeddings por capa a 2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de su nombre, Gemma 4 E4B. Lo que sí se documenta es el proceso de cuantización aplicado por staticat: los pesos se cuantizan a 4 bits con mlx-lm 0.32.2 en grupos de 64, y la tabla de embeddings por capa (`embed_tokens_per_layer`), que contiene unos 2.800 millones de pesos y solo se usa para búsquedas, se rebaja a 2 bits. Las partes de imagen y audio del modelo original se eliminan por completo, dejando una variante solo de texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card remite a la página de Google para esa información. Tampoco se documentan innovaciones técnicas del modelo base en el material disponible. La build incluye una alternativa con tabla de embeddings a 3 bits, publicada como `staticat/gemma-4-E4B-it-qat-4bit-table3`, con una descarga de 3,88 GB.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es text-generation y conversational, con uso previsto en tareas de comprensión y redacción sobre transcripciones.
- Procesamiento de texto largo: según el autor, el modelo se probó con transcripciones de pódcasts, lo que sugiere manejo de documentos extensos, aunque la longitud de contexto no está especificada.
- Búsqueda de momentos relevantes en transcripciones: caso de uso principal declarado por el autor para Staticat Studio Pro.
- Generación de títulos y resúmenes: el ejemplo de la model card pide escribir un título para un episodio.
- Sin capacidades multimodales: las partes de imagen y audio han sido eliminadas en esta build.
- Soporte de tool calling, agentes, razonamiento multi-paso y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Indexación de pódcasts: el modelo se usa para localizar fragmentos relevantes dentro de transcripciones de episodios, aprovechando su capacidad de procesar texto conversacional extenso y devolver pasajes concretos.
- Generación de títulos y descripciones: a partir de la transcripción de un episodio, el modelo produce títulos y metadatos para catálogos de audio, como muestra el ejemplo de la model card.
- Resumen de reuniones y entrevistas: al estar orientado a texto conversacional, encaja en la síntesis de transcripciones de reuniones o entrevistas en local, sin enviar datos a la nube.
- Procesamiento de texto en local en Mac: desarrolladores que necesitan un modelo de 7.400 millones de parámetros ejecutable en Apple Silicon con unos 5,2 GB de memoria, por ejemplo para anonimizar o clasificar documentos sensibles.
- Prototipado de asistentes conversacionales: con mlx-lm se puede levantar un servidor de generación de texto para probar flujos de chat multi-turno en un portátil Mac antes de pasar a producción.
- Etiquetado y clasificación de contenido editorial: el modelo puede asignar categorías o temas a fragmentos de transcripción en pipelines de curación de contenido, dado su tamaño reducido y su despliegue local.
- Herramientas de accesibilidad: generación de resúmenes y títulos para contenido de audio, útil en aplicaciones que convierten pódcasts en texto navegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 5,2 GB en ejecución según el autor, con una descarga de 3,53 GB.
- Hardware objetivo: Macs con Apple Silicon (MLX), ya que la build usa la librería mlx y el formato de pesos MLX.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para esta build; al ser MLX, no está pensada para CUDA.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en la memoria unificada de Macs con Apple Silicon; no se documenta compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staticat/gemma-4-E4B-it-qat-4bit-table2 | 7.463.013.418 | no disponible | 4 bits + tabla 2 bits | Apache 2.0 | Hugging Face, MLX |
| staticat/gemma-4-E4B-it-qat-4bit-table3 | no disponible | no disponible | 4 bits + tabla 3 bits | Apache 2.0 | Hugging Face, MLX (3,88 GB) |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | q4_0 sin cuantizar (modelo base) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: las capacidades de imagen y audio del modelo original han sido eliminadas, por lo que no sirve para tareas multimodales.
- Específica de Apple Silicon: al usar MLX, no es desplegable directamente en entornos CUDA sin conversión previa.
- Cuantización agresiva: la tabla de embeddings a 2 bits puede degradar la calidad frente a la build de 3 bits o al modelo sin cuantizar; el autor no publica evaluaciones comparativas.
- Sin datos de evaluación: no hay benchmarks ni comparaciones de calidad en la información disponible, lo que dificulta validar su rendimiento en producción.
- Idiomas no declarados: no se especifica qué lenguas soporta, un riesgo si se necesita castellano u otros idiomas distintos del inglés.
- Autor no afiliado a Google: la build es comunitaria y no cuenta con el respaldo oficial de Google DeepMind.
- Licencia: Apache 2.0 según la model card, con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de la licencia de Gemma antes de un uso comercial.
- Riesgo de alucinación: no se documenta ningún mecanismo específico de mitigación en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staticat/gemma-4-E4B-it-qat-4bit-table2
- Build con tabla de 3 bits: https://huggingface.co/staticat/gemma-4-E4B-it-qat-4bit-table3
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Staticat Studio Pro: https://staticat.fm
