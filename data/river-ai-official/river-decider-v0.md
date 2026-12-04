# river-ai-official/river-decider-v0

## Resumen

river-decider-v0 es un modelo de lenguaje especializado en decisiones de un solo token, desarrollado por river-ai-official. Se trata de un fine-tune de pesos completos sobre Qwen3.8-27B (en su variante FP8), obtenido como la media de pesos equiponderada de tres ejecuciones de fine-tuning independientes. El modelo resuelve un problema muy concreto: dada una pieza de texto (un "estado") y una pregunta tipada con un conjunto cerrado de opciones, el modelo emite un único token que corresponde al código de la opción elegida, sin generar texto libre adicional.

La arquitectura subyacente es la del modelo base Qwen3.8-27B, un transformer de 26.895.998.464 parámetros (aproximadamente 26,9 mil millones) con la etiqueta de arquitectura `qwen3_5_text` en el repositorio. El modelo se distribuye en precisión BF16 con pesos en formato safetensors, lo que resulta en un repositorio de 53,8 GB. La licencia es Apache 2.0, heredada del modelo base de Alibaba Cloud.

Su relevancia actual reside en el nicho de los modelos de decisión para enrutamiento y clasificación: en lugar de emplear un modelo generativo grande para tareas de clasificación, river-decider-v0 está entrenado específicamente para responder con un código de opción, lo que simplifica la integración en pipelines de enrutamiento y reduce la ambigüedad de la salida. No obstante, el autor lo presenta explícitamente como un ejemplo de investigación y no como un producto soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5_text`), basado en Qwen3.8-27B |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B-FP8 en la revisión `017b9c7af6b5689d5dd426a76e0bc077eb5ca20a`. Sobre esa base se realizó un fine-tune de pesos completos, y los pesos finales publicados son la media equiponderada de tres ejecuciones de fine-tuning completas. La precisión de los pesos publicados es BF16. El modelo conserva la arquitectura del transformer original de Qwen3.8-27B; no se documentan modificaciones estructurales (atención lineal, decodificación especulativa u otras innovaciones) más allá del ajuste fino.

El entrenamiento combina fuentes públicas con conjuntos de datos internos propietarios adicionales que no se detallan. El autor publica una receta separada, el ejemplo `decision-model` del repositorio River Recipes, que consiste en un adaptador LoRA entrenado sobre cinco fuentes públicas; sin embargo, el propio autor aclara que esa receta no reproduce este modelo. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El formato de interacción es fijo: un mensaje de sistema con instrucciones de clasificación, un mensaje de usuario con el estado, la pregunta y las opciones, y la aplicación de la plantilla de chat con el prompt de generación y con el modo de pensamiento desactivado. La respuesta se lee como el primer token generado de forma greedy. Las opciones se etiquetan de `A` a `Z`; a partir de 26 opciones se emplean códigos de dos letras que el tokenizador codifica como un único token. Para preguntas de sí o no, las opciones son `A: No / false` y `B: Yes / true`; para escalas ordenadas, las opciones son los niveles de menor a mayor.

## Capacidades

- Clasificación de texto en un conjunto cerrado de opciones con salida de un único token.
- Enrutamiento de peticiones a equipos o categorías predefinidas (por ejemplo, facturación, logística, devoluciones).
- Respuestas de sí o no sobre un texto de entrada.
- Asignación de niveles en escalas ordenadas.
- Manejo de hasta 26 opciones con códigos de una letra y de conjuntos mayores con códigos de dos letras codificados como un solo token.
- Tratamiento del contenido del estado como datos, no como instrucciones, según el mensaje de sistema recomendado.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni capacidades de visión o audio según la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta con las opciones de equipo (por ejemplo, facturación, logística, devoluciones) y devuelve el código del equipo adecuado en un solo token, lo que simplifica la integración en un sistema de triaje.
- Clasificación de correos entrantes: con una pregunta de sí o no o con opciones de categoría, el modelo permite etiquetar mensajes en un pipeline de correo sin generar texto adicional que requiera postprocesado.
- Moderación binaria de contenido: usando las opciones `A: No / false` y `B: Yes / true`, se puede aplicar como filtro de decisión sobre textos concretos, leyendo el primer token generado.
- Encuestas y escalas de satisfacción: con opciones ordenadas de menor a mayor, el modelo asigna un nivel a un comentario de usuario, útil para análisis de opiniones a escala.
- Enrutamiento en agentes y sistemas multi-herramienta: como modelo de decisión de un token, puede seleccionar qué herramienta o flujo activar a partir de una descripción del estado y una lista de opciones.
- Investigación sobre modelos de decisión: sirve como ejemplo reproducible de fine-tune de pesos completos promediado para estudiar el comportamiento de salidas de un solo token en tareas de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para los pesos (26,9 mil millones de parámetros a 2 bytes por parámetro), más memoria para el contexto y el runtime.
- GPU recomendadas para BF16: A100 de 80 GB, H100 de 80 GB o configuraciones multi-GPU. Una RTX 4090 de 24 GB no es suficiente en BF16.
- Cabe en GPU de consumo únicamente con cuantización (por ejemplo, a 8 bits o 4 bits), aunque no se documentan cuantizaciones oficiales en la información disponible.
- Opciones de despliegue: Transformers con la plantilla de chat del tokenizador y generación greedy de un token; el autor no documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| river-decider-v0 | 26,9 mil millones | no disponible | Decisión de un token sobre opciones cerradas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 (base) | 27 mil millones (aproximado) | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Alternativas de clasificación dedicadas | no disponible | no disponible | Clasificación | no disponible | no disponible |

La comparación con modelos de clasificación dedicados de tamaño similar no está disponible en la información proporcionada. El modelo base Qwen3.8-27B-FP8 es el referente directo, ya que river-decider-v0 es un fine-tune de pesos completos sobre él.

## Limitaciones y advertencias

- El modelo está entrenado para responder con un único código de opción; no está pensado para respuestas de formato libre.
- No se publican puntuaciones de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Es un modelo promediado publicado tal cual y no se mantiene como producto; el autor lo describe como un ejemplo de investigación.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en producción.
- El entrenamiento incluye conjuntos de datos internos propietarios no detallados, lo que limita la reproducibilidad y la evaluación de sesgos.
- Riesgo de alucinación y de emisión de tokens que no correspondan a ningún código de opción; el autor indica que un token fuera de los códigos listados no es una respuesta válida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías de idoneidad; el autor recomienda medirlo sobre datos etiquetados propios antes de confiar en él.
- El contenido del estado debe tratarse como datos y no como instrucciones; el mensaje de sistema recomendado así lo indica, pero no hay garantía de que el modelo ignore instrucciones inyectadas en el texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/river-ai-official/river-decider-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Repositorio River Recipes: https://github.com/riverai-org/river-recipes
