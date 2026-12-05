# timmyboy26/embeddinggemma-300m

## Resumen

EmbeddingGemma-300M es un modelo de embeddings de texto desarrollado originalmente por Google y distribuido en formato LiteRT (antes TensorFlow Lite) por la comunidad litert-community. La versión aquí documentada, publicada por el usuario timmyboy26, es una copia sin modificaciones de ficheros seleccionados del repositorio `litert-community/embeddinggemma-300m` (revisión `29888fcee3216acadc7e844906e5fe0d79a61875`), alojada para su uso dentro de la aplicación LLM Hub.

El modelo resuelve la tarea de generar representaciones vectoriales densas de texto (text embeddings), útiles para búsqueda semántica, recuperación aumentada por generación (RAG), clustering, clasificación y similitud entre frases. Con 300 millones de parámetros, está pensado para ejecutarse en entornos con recursos limitados, incluidos dispositivos móviles y de borde, gracias a su empaquetado en formato TFLite.

La relevancia de esta ficha reside en que no se trata de un modelo nuevo ni de un fine-tune: es una redistribución binaria para una aplicación concreta. La model card es mínima y remite íntegramente a los términos de uso de Gemma de Google. No se aportan detalles de arquitectura, datos de entrenamiento ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings; empaquetado en formato TFLite) |
| Parametros totales | 300M (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el formato TFLite suele implicar pesos cuantizados, pero no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | TFLite (según los tags del repositorio) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. Por el nombre y el origen (familia Gemma de Google), se trata presumiblemente de un transformer encoder adaptado a la generación de embeddings, pero este dato no está confirmado en la model card. El repositorio es una copia de ficheros de `litert-community/embeddinggemma-300m` sin modificaciones, por lo que el entrenamiento, la composición del dataset, el número de tokens y cualquier fase de ajuste (RLHF, DPO u otras) corresponden al modelo original de Google, cuyos detalles no se incluyen aquí.

La única innovación técnica constatable es el empaquetado en formato LiteRT/TFLite, orientado a inferencia eficiente en dispositivos con recursos limitados. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Búsqueda semántica y vectorial sobre corpus de documentos.
- Soporte para pipelines de RAG (recuperación aumentada por generación) como componente de indexación y consulta.
- Clustering y deduplicación de textos mediante distancias vectoriales.
- Clasificación y filtrado por similitud (por ejemplo, moderación o enrutamiento semántico).
- Ejecución en dispositivos de borde y móviles gracias al formato TFLite.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponible; no se documentan.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: el modelo puede empaquetarse en una app Android o iOS mediante LiteRT para indexar y consultar contenido local sin conexión, aprovechando su tamaño reducido (300M parámetros) y el formato TFLite.
- RAG en el borde: integrado en un asistente local, permite recuperar fragmentos relevantes de una base documental antes de pasarlos a un LLM generador, reduciendo la dependencia de servicios en la nube.
- Deduplicación de contenidos: calcular embeddings de artículos o mensajes y agrupar por similitud coseno para eliminar duplicados en pipelines de ingestión de datos.
- Enrutamiento semántico de consultas: clasificar peticiones de usuario hacia distintos flujos o modelos según su embedding, útil en sistemas de atención al cliente con múltiples intenciones.
- Moderación y filtrado: comparar embeddings de textos entrantes contra un conjunto de referencia de contenido prohibido para señalar candidatos a revisión.
- Búsqueda interna en herramientas de desarrollo: indexar documentación técnica y código para ofrecer búsqueda por significado dentro de IDE o portales internos.
- Clasificación de tickets de soporte: agrupar incidencias por temática usando similitud vectorial sin necesidad de entrenar un clasificador supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 300M parámetros y pesos en TFLite (probablemente cuantizados), la huella esperada es del orden de cientos de MB, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. El formato TFLite está orientado a CPU, GPU móvil y aceleradores de borde (NNAPI, GPU delegate) más que a GPUs de servidor.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: LiteRT / TensorFlow Lite (formato nativo del repositorio); otras opciones como vLLM, llama.cpp, Ollama o TGI no están soportadas por el formato TFLite y no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| embeddinggemma-300m (este repo) | 300M | no disponible | TFLite | Gemma Terms of Use | Copia para LLM Hub |
| litert-community/embeddinggemma-300m | 300M | no disponible | TFLite | Gemma Terms of Use | Repositorio original del que se copia |
| Otros modelos de embeddings de la familia Gemma | no disponible | no disponible | no disponible | Gemma Terms of Use | No se dispone de datos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas como modelos de embeddings de otras familias; los datos de benchmarks no están publicados en la documentación disponible.

## Limitaciones y advertencias

- La model card es mínima: no documenta arquitectura, idiomas, contexto ni rendimiento, lo que dificulta evaluar su idoneidad sin pruebas propias.
- Es una copia sin modificaciones de otro repositorio; la responsabilidad de mantenimiento y actualización recae en el repositorio original de litert-community.
- El uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy de Google; es imprescindible revisarlos antes de un uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de embeddings, el riesgo de alucinación se traslada al sistema que consuma los vectores.
- El formato TFLite limita las opciones de despliegue en servidor; no es directamente compatible con stacks habituales como vLLM o TGI.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- El número de descargas (230) y la ausencia de likes sugieren una adopción muy limitada; conviene validar la integridad de los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timmyboy26/embeddinggemma-300m
- Repositorio original: https://huggingface.co/litert-community/embeddinggemma-300m
- Aplicación LLM Hub: https://github.com/timmyy123/LLM-Hub
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
