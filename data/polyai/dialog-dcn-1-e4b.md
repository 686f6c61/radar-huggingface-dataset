# PolyAI/Dialog-DCN-1-E4B

## Resumen

Dialog-DCN-1-E4B es un modelo de decisión sobre audio desarrollado por PolyAI, presentado como parte de la familia Dialog-DCN-1. No es un modelo generativo al uso: responde preguntas de opción múltiple sobre audio (por ejemplo, una llamada telefónica) a partir del propio audio, y puede hacerlo tanto sobre grabaciones completas como de forma continua mientras una llamada en directo se transmite en streaming. Está afinado a partir de google/gemma-4-E4B-it, con 8.667.245.130 parámetros en pesos completos y un repositorio de 17,4 GB en formato safetensors para la librería transformers.

Su relevancia actual radica en el nicho de agentes de voz: en lugar de generar texto libre, el modelo puntúa opciones y devuelve la de mayor probabilidad, lo que permite construir clasificadores de decisión en tiempo real sobre conversaciones de voz con una interfaz de preguntas en lenguaje natural. La familia se publica en cuatro tamaños (1.7B, E4B, 7B y 30B-A3B) bajo licencia Apache 2.0, con variantes cuantizadas de 4 bits (GPTQ W4A16, grupo 32) recomendadas para vLLM en los tamaños 7B, 30B-A3B y E4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text y audio/speech derivado de google/gemma-4-E4B-it; el checkpoint declara capas con KV compartida, p. ej. capas 24 a 41) |
| Parametros totales | 8.667.245.130 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y 4 bits GPTQ W4A16 (group size 32); existe la variante PolyAI/Dialog-DCN-1-E4B-W4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo base multimodal de Google con entrada de imagen, texto y audio, y se presenta como un ajuste fino orientado a una tarea concreta: responder preguntas de opción múltiple sobre audio. La model card menciona que el checkpoint contiene pesos `k_proj`, `v_proj` y `k_norm` de las capas con KV compartida 24 a 41 que Transformers no utiliza pero que vLLM necesita para cargar el checkpoint; al cargar la versión bf16 en Transformers aparece un aviso de 54 pesos no usados que el autor indica que es seguro ignorar.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la formulación de la tarea como decisión por máxima probabilidad entre opciones y del soporte de streaming sobre llamadas en directo.

## Capacidades

- Clasificación y decisión sobre audio: responde preguntas de opción múltiple sobre una grabación o sobre un flujo de audio en directo, devolviendo la opción con mayor probabilidad.
- Procesamiento de audio y voz en streaming, orientado a llamadas telefónicas y conversaciones en tiempo real.
- Entrada multimodal image-text-to-text heredada del modelo base (etiqueta image-text-to-text en el Hub).
- Integración con pipeline de audio-classification en la librería transformers.
- Compatible con endpoints y con despliegue en vLLM, que el autor recomienda para los pesos de 4 bits.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Enrutamiento de llamadas en centros de contacto: el modelo puede recibir el audio de la llamada y responder preguntas de opción múltiple del tipo "¿qué departamento solicita el cliente?", usando la formulación de decisión por máxima probabilidad para elegir la etiqueta más probable.
- Detección de intención en tiempo real en agentes de voz: al soportar streaming, permite consultar el estado de la conversación mientras la llamada sigue en curso y activar acciones antes de que termine.
- Control de calidad y auditoría de conversaciones: sobre grabaciones almacenadas, se pueden formular preguntas cerradas sobre cumplimiento de guiones, tono o resolución del caso y obtener una etiqueta consistente.
- Moderación y clasificación de contenido en audio: preguntas de opción múltiple para categorizar fragmentos de audio según criterios definidos por el operador.
- Investigación en evaluación de modelos de audio: el modelo y el benchmark EARS-bench publicados por PolyAI permiten reproducir y comparar resultados en tareas de decisión sobre audio.
- Sistemas de accesibilidad y transcripción estructurada: extraer decisiones concretas (quién habla, qué se solicita, si se confirma un dato) de grabaciones sin necesidad de un pipeline generativo completo.
- Despliegue en entornos con GPU de gama media: la variante E4B con pesos de 4 bits está pensada para servir en vLLM con menor huella de memoria que los tamaños 7B y 30B-A3B.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión, mayor es mejor). La respuesta del modelo es la opción con mayor probabilidad; AudioDecisionBench se evalúa sobre sus 1.989 preguntas públicas y MMAU sobre su conjunto test-mini de 1.000 preguntas.

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-1.7B | 0.711 | 0.881 | 0.784 | 0.642 | 0.693 | 0.556 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

Overall es la media de los cinco benchmarks. En la información disponible no se incluyen resultados de benchmarks de modelos externos; la model card remite a la página del modelo para la comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el repositorio en bf16 ocupa 17,4 GB, por lo que la carga en bf16 requiere al menos esa cantidad de memoria más el margen de activaciones y caché; la variante W4A16 de 4 bits reduce sustancialmente ese requisito.
- GPU recomendadas: no disponibles en la información proporcionada. El autor recomienda vLLM para los pesos de 4 bits.
- Cabe en GPU de consumo: no confirmado en la documentación; la variante de 4 bits es la opción razonable para GPUs de consumo con memoria suficiente, pero no se especifican modelos concretos.
- Opciones de despliegue: transformers (carga en bf16 con el aviso de pesos no usados), vLLM (recomendado por el autor, necesario para cargar el checkpoint completo), servidor de streaming incluido en el repositorio de GitHub PolyAI-LDN/dialog-dcn-1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (media de 5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-E4B | 8.667.245.130 | no disponible | 0.669 | Apache 2.0 | Hugging Face (PolyAI/Dialog-DCN-1-E4B) |
| Dialog-DCN-1-1.7B | no disponible | no disponible | 0.711 | Apache 2.0 | Hugging Face (PolyAI/Dialog-DCN-1-1.7B) |
| Dialog-DCN-1-7B | no disponible | no disponible | 0.754 | Apache 2.0 | Hugging Face (PolyAI/Dialog-DCN-1-7B) |
| Dialog-DCN-1-30B-A3B | no disponible | no disponible | 0.786 | Apache 2.0 | Hugging Face (PolyAI/Dialog-DCN-1-30B-A3B) |

Dentro de la propia familia, el E4B es el modelo con menor puntuación global (0.669) pese a tener más parámetros totales que el 1.7B (0.711), lo que sugiere que el tamaño de parámetros no es el único factor determinante en esta tarea. No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para responder preguntas de opción múltiple sobre audio, no para generar texto libre; usarlo fuera de ese formato de decisión no está respaldado por la documentación.
- No se documentan sesgos conocidos, pero al derivar de un modelo base multimodal de gran tamaño es esperable heredar sesgos del modelo original; no hay evaluación específica publicada.
- Riesgo de alucinación: al tratarse de una decisión por máxima probabilidad entre opciones, el riesgo se traslada a elegir una opción incorrecta con alta confianza; no se reportan métricas de calibración.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el modelo base google/gemma-4-E4B-it también está bajo Apache 2.0 según la model card, y el fichero NOTICE identifica el modelo base y su licencia.
- Caveat de producción: al cargar la versión bf16 en Transformers se emite un aviso por 54 pesos no utilizados (k_proj, v_proj y k_norm de las capas con KV compartida 24 a 41); vLLM necesita esas copias para cargar el checkpoint, por lo que el aviso es seguro de ignorar según el autor.
- El repositorio ocupa 17,4 GB, lo que condiciona el almacenamiento y la memoria necesarios en bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Variante cuantizada: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B-W4A16
- Colección de todos los tamaños: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Código en GitHub: https://github.com/PolyAI-LDN/dialog-dcn-1
- Página del modelo: https://poly.ai/dialog-dcn-1
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
