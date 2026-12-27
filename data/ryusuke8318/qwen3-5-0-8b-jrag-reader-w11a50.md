# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-w11a50

## Resumen

Qwen3.5-0.8B-JRAG-Reader-w11a50 es un modelo de lectura extractiva para tareas de generación aumentada por recuperación (RAG) sobre artículos de la Wikipedia en japonés, publicado por el usuario ryusuke8318. Se construye a partir de Qwen/Qwen3.5-0.8B (873.438.784 parámetros de pesos completos según los metadatos del Hub) mediante aprendizaje adicional con LoRA y una fusión posterior de pesos por interpolación lineal elemento a elemento (WiSE-FT) entre dos versiones entrenadas (r6 y r11), sin entrenamiento adicional tras la fusión.

El modelo resuelve un problema muy concreto: dado un prompt de respuesta y el contexto recuperado de un conjunto de fragmentos, debe producir un JSON con la respuesta y el identificador del fragmento (chunk_id) que la respalda. Su relevancia radica en que está especializado en japonés y en un formato de salida estricto (answer_prompt del notebook de envío), lo que lo hace directamente utilizable como lector en pipelines RAG de Wikipedia japonesa sin necesidad de post-procesado complejo.

Es un modelo muy pequeño (menos de mil millones de parámetros), con licencia Apache 2.0 e idioma declarado únicamente japonés. No hay información pública sobre longitud de contexto ni cuantizaciones oficiales en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles específicos no disponibles) |
| Parametros totales | 873.438.784 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | Japonés (ja); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen/Qwen3.5-0.8B, sobre el que se aplicó ajuste fino con LoRA y posterior integración de los pesos adaptados. La versión final se obtiene con WiSE-FT: fusión por interpolación lineal elemento a elemento (al 50 % cada una) de dos modelos previamente entrenados, r6 y r11, sin nuevo entrenamiento sobre la mezcla.

Los datos de entrenamiento de r6 combinan JSQuAD train y JEMHopQA train (ambos CC BY-SA 4.0) con 7.048 preguntas de dos etapas construidas mecánicamente a partir de JSQuAD, JaQuAD y auto-wiki-qa, concatenando las preguntas con el título del artículo. r11 añade a ese conjunto 3.090 preguntas seriales de dos etapas con negativos extraídos de otros fragmentos del mismo artículo. Ninguno de los dos conjuntos incluye preguntas ni fragmentos de evidencia del conjunto de evaluación propio. La conversión de los datos fue mecánica (filtrado y reformateo), sin revisión manual de contenidos.

El formato de entrada coincide con el `answer_prompt` del notebook de envío, y la salida esperada es un JSON con las claves `answer` y `chunk_id`. Las fuentes de datos y sus licencias se documentan explícitamente en la model card (JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa, todas CC BY-SA 4.0 o 3.0).

## Capacidades

- Generación de texto condicionada a contexto recuperado, con salida estructurada en JSON (`answer`, `chunk_id`).
- Respuesta extractiva sobre fragmentos de Wikipedia en japonés.
- Preguntas de dos etapas (razonamiento multi-paso sobre el contexto recuperado), según los datos de entrenamiento.
- Selección del fragmento de evidencia (identificación de `chunk_id` correcto) entre los fragmentos proporcionados.
- Capacidad multilingüe limitada: solo japonés declarado.
- No se indica soporte de tool calling, function calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Respuesta a preguntas sobre Wikipedia japonesa en producción: el modelo recibe el contexto de los fragmentos recuperados y devuelve la respuesta con el `chunk_id` de respaldo en JSON, lo que permite trazar la evidencia y filtrar respuestas sin fuente.
- Evaluación de sistemas de recuperación: sirve como lector controlado para medir la calidad del pipeline de retrieval, ya que separa explícitamente la respuesta de la fuente seleccionada.
- Benchmarks locales de RAG japonés: su formato de salida coincide con el `answer_prompt` del notebook de envío, por lo que se puede integrar directamente en scripts de evaluación sin adaptaciones.
- Sistemas de verificación de hechos en japonés: al devolver el `chunk_id`, permite contrastar cada respuesta con el fragmento original en aplicaciones de fact-checking.
- Asistentes de búsqueda documental interna: con corpus en japonés estructurados en fragmentos, el modelo puede resolver consultas de dos etapas (primera pregunta que orienta a un artículo, segunda que extrae la respuesta).
- Despliegue en entornos con recursos muy limitados: al tener menos de mil millones de parámetros y licencia Apache 2.0, es viable en GPU de gama media o incluso en CPU para cargas por lotes de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 873 millones de parámetros y pesos en fp16 el peso ronda los 1,7 GB (coherente con el tamaño de repositorio de 1,8 GB), más overhead de contexto y activaciones. En cuantización de 4 bits podría situarse por debajo de 1 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cualquier GPU consumer reciente (por ejemplo, una RTX 3060 de 12 GB o superior) debería poder cargarlo en fp16; no hay datos de rendimiento en A100, H100 u otras.
- Cabe en GPU consumer: sí, previsiblemente, con los márgenes indicados arriba; no hay confirmación del autor.
- Opciones de despliegue: al ser safetensors con pipeline text-generation, es compatible en principio con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no haber versiones GGUF publicadas no se garantiza su uso en llama.cpp/Ollama sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-w11a50 | 873,4 M | no disponible | ja | Apache 2.0 | Hugging Face, 279 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Alternativas especializadas en RAG japonés | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con el modelo base es directa: mismo tamaño (873 M parámetros), misma licencia (Apache 2.0), pero este derivado está especializado en lectura RAG japonesa y produce salida JSON con `chunk_id`, algo que el base no garantiza. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (lectores RAG en japonés de tamaño similar).

## Limitaciones y advertencias

- Sesgos conocidos: no hay análisis publicado en la model card; los datos de entrenamiento provienen de Wikipedia japonesa y datasets académicos (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa), por lo que heredarán los sesgos de esas fuentes.
- Riesgo de alucinación: el modelo está entrenado para devolver respuesta y `chunk_id`, pero la model card no documenta métricas de fidelidad ni de alucinación; conviene validar la salida en producción.
- Limitaciones de idioma: solo japonés declarado; el rendimiento en otros idiomas, incluido el español, no está respaldado por datos.
- Contexto: la longitud máxima de contexto no se documenta en la información disponible, lo que impide dimensionar el tamaño máximo de los fragmentos recuperados.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen licencias CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede arrastrar obligaciones de atribución y compartición si se redistribuye el modelo o se publican derivados en ciertos contextos; conviene revisar el cumplimiento legal antes de uso comercial.
- Advertencia de producción: el modelo se distribuye sin cuantizaciones oficiales y sin configuraciones de despliegue validadas para servicios de alto rendimiento (vLLM, TGI u otros).
- El autor declara 0 "likes" y 279 descargas, por lo que la validación comunitaria es muy limitada; trata el modelo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-w11a50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
