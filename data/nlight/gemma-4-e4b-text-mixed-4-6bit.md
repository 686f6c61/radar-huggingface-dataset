# nlight/gemma-4-e4b-text-mixed-4-6bit

## Resumen

Gemma 4 E4B text-mixed 4-6bit es una build cuantizada del modelo base google/gemma-4-E4B, publicada por el usuario nlight para ejecución de completado de texto sobre Apple Silicon mediante la librería MLX. No es un modelo nuevo ni un fine-tune: es una conversión de precisión reducida del modelo de Google, pensada para reducir el espacio en disco y la memoria necesaria para inferencia en Macs con chip de la serie M. El repositorio ocupa 5,5 GB y contiene 7.518.069.034 parámetros en formato safetensors.

La modificación respecto al original es doble. Por un lado, se eliminan los pesos de visión y audio, de modo que el modelo queda estrictamente texto a texto. Por otro, se aplica una cuantización mixta: la tabla de embeddings por capa (`embed_tokens_per_layer`) se cuantiza a 4 bits y el resto de pesos cuantizados a 6 bits con tamaño de grupo 64. La conversión parte de la versión de 8 bits de mlx-community, no de los pesos en precisión completa, lo que conviene tener en cuenta al evaluar la degradación acumulada.

Es relevante ahora porque permite ejecutar en local un modelo multimodal de la familia Gemma 4 en su variante E4B (la de menor tamaño de la gama E) con un consumo de memoria contenido, a costa de renunciar a las capacidades de visión y audio. Está pensado para flujos de completado de texto, no como modelo de chat: no incluye plantilla de conversación y requiere el token de inicio de secuencia que añade el tokenizador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.518.069.034 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4 bits en `embed_tokens_per_layer`, 6 bits en el resto; group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer de la familia Gemma 4 de Google, en su variante E4B. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO; tampoco se especifica si la arquitectura incorpora componentes tipo MoE, atención lineal u otras innovaciones. Lo que sí se conoce es que el modelo original es multimodal (texto, visión y audio), y que esta conversión elimina explícitamente los pesos de visión y audio.

La innovación de esta build concreta es la estrategia de cuantización mixta: se reserva 4 bits para la tabla de embeddings por capa, presumiblemente por su mayor sensibilidad o tamaño, y 6 bits para el resto de matrices, con grupo de 64. El resultado es un artefacto de 5,5 GB en disco. Al derivarse de la versión de 8 bits de mlx-community en lugar de los pesos completos, la cuantización es doble (8 bits y luego 4/6 bits), lo que puede introducir una degradación adicional frente a una conversión directa desde precisión completa.

## Capacidades

- Generación y completado de texto: el modelo continúa secuencias de texto; es un modelo base, no un modelo de chat.
- Razonamiento y conocimiento general: hereda las capacidades del modelo base Gemma 4 E4B, aunque no se documentan evaluaciones específicas de esta build.
- Código y matemáticas: presumiblemente presentes por herencia del base, pero sin datos publicados en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado en esta build.
- Soporte de agentes y razonamiento multi-paso: no documentado; al ser un modelo base sin plantilla de chat, no está orientado a este uso.
- Visión y audio: eliminados en esta conversión; el modelo es exclusivamente texto a texto.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Completado de texto en local sobre Apple Silicon: el caso principal. Con mlx-lm y `--ignore-chat-template`, se puede usar para autocompletar correos, documentos o fragmentos de código en un Mac con chip M, con un peso de 5,5 GB que cabe en memoria unificada de 16 GB o más.
- Autocompletado en editores y herramientas de escritura: al ser un modelo de completado puro, encaja en flujos donde se envía un prefijo y se recibe una continuación, sin necesidad de gestionar roles de conversación.
- Generación de borradores de documentación técnica: partiendo de un encabezado o un párrafo inicial, el modelo continúa con texto coherente, útil para prototipado rápido en local sin depender de la nube.
- Experimentación e investigación en cuantización: sirve como banco de pruebas para medir la degradación de una cuantización mixta 4/6 bits derivada de una versión de 8 bits, comparando salidas frente al modelo base.
- Prototipado de pipelines de NLP en local: para tareas de continuación de texto en scripts de procesamiento por lotes, sin coste de API y con privacidad de datos al ejecutarse en el dispositivo.
- Educación y demos: permite mostrar en un portátil Apple el funcionamiento de un modelo de la familia Gemma 4 sin infraestructura GPU dedicada, con la salvedad de que es un modelo base y no un asistente conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 5,5 GB; se recomienda al menos 8 GB de memoria unificada libre para la carga de pesos y algo más para el contexto y el estado de inferencia. Un Mac con 16 GB es un objetivo razonable.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPUs NVIDIA ni para CUDA.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: está empaquetado para MLX, no para CUDA. En Apple Silicon cabe en equipos de gama consumer con memoria unificada suficiente.
- Opciones de despliegue: mlx-lm (librería declarada en el repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente portable a esos motores sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato / motor |
|---|---|---|---|---|---|
| nlight/gemma-4-e4b-text-mixed-4-6bit | 7.518.069.034 | no disponible | Solo texto | Apache 2.0 | safetensors MLX |
| google/gemma-4-E4B (base) | no disponible | no disponible | Texto, visión y audio | Licencia Gemma 4 | safetensors |
| mlx-community/gemma-4-e4b-8bit | no disponible | no disponible | Texto, visión y audio (según base) | Apache 2.0 | safetensors MLX |
| nlight/gemma-4-e2b-text-mixed-4-6bit | no disponible | no disponible | Solo texto | Apache 2.0 | safetensors MLX |

La comparativa se limita a las variantes de la misma familia porque la información disponible no incluye modelos de otros desarrolladores con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no incluye plantilla de conversación ni está alineado para seguir instrucciones. Requiere prompts de completado y el token de inicio de secuencia que añade el tokenizador.
- Cuantización doble: al derivarse de la versión de 8 bits y no de los pesos completos, la pérdida de calidad puede ser mayor que en una conversión directa desde precisión completa. No se publican evaluaciones que cuantifiquen esta degradación.
- Pérdida de modalidades: visión y audio han sido eliminados; cualquier caso de uso multimodal no es posible con esta build.
- Idiomas: no se especifica qué idiomas soporta; no se debe asumir un rendimiento multilingüe sin verificación.
- Riesgo de alucinación: inherente a los modelos de lenguaje; al ser un modelo base sin alineamiento, la probabilidad de generar contenido factualmente incorrecto con apariencia de veracidad es relevante en producción.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Licencia: Apache 2.0, con enlace a la licencia de Gemma 4 de Google. Conviene revisar los términos de dicha licencia para uso comercial, ya que pueden imponer condiciones adicionales.
- Ecosistema restringido: el formato MLX limita el despliegue a Apple Silicon y a mlx-lm; no hay soporte documentado para motores CUDA.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nlight/gemma-4-e4b-text-mixed-4-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Versión de 8 bits de origen: https://huggingface.co/mlx-community/gemma-4-e4b-8bit
- Hermano menor (E2B): https://huggingface.co/nlight/gemma-4-e2b-text-mixed-4-6bit
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
