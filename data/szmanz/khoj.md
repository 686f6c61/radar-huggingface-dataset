# szmanz/khoj

## Resumen

Khoj es una copia empaquetada en GGUF de Google EmbeddingGemma 300M, un modelo de embeddings de frases (sentence-similarity) orientado a recuperación aumentada (RAG). Lo publica el usuario szmanz como componente de búsqueda de una aplicación de estudio offline para los libros de texto de secundaria de Bangladés (clase 9-10, NCTB), en bengalí e inglés. No es un modelo nuevo ni ha sido reentrenado: el autor lo declara explícitamente como el mismo archivo `embeddinggemma-300M-Q8_0.gguf` de ggml-org, renombrado para que la aplicación descargue exactamente la versión con la que se construyó la búsqueda.

El modelo transforma texto en vectores de 768 dimensiones que representan su significado y no genera texto ni mantiene conversaciones. En la aplicación se combina la búsqueda semántica por similitud de embeddings con una búsqueda por palabras clave, y se entregan los cuatro pasajes más relevantes a un modelo generador (Jonaki / Prodip) que redacta la respuesta.

Su relevancia es de tipo práctico: con 307 millones de parámetros en cuantización 8 bits y un GGUF de aproximadamente 0,33 GB, permite una búsqueda semántica bilingüe en un móvil sin conexión, un escenario donde las alternativas de mayor tamaño no caben en hardware de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de embeddings (no disponible el detalle de capas/cabezas en la ficha) |
| Parametros totales | 307.581.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (archivo GGUF Q8, 333.590.944 bytes) |
| Idiomas soportados | bengalí (bn), inglés (en) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (`embeddinggemma-300m-q8.gguf`) |
| Dimension de embedding | 768 |
| Modelo base | google/embeddinggemma-300M |
| Relacion con el base | cuantizado (sin entrenamiento adicional) |
| Prefijos requeridos | Consulta: `task: search result \| query: `; pasaje: `title: none \| text: ` |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible información específica sobre la arquitectura interna (número de capas, cabezas de atención, tipo de pooling) ni sobre el entrenamiento de EmbeddingGemma 300M. La ficha del autor indica que no se ha realizado ningún entrenamiento ni modificación sobre el modelo base: se trata únicamente de una cuantización Q8 (GGUF) de google/embeddinggemma-300M, byte a byte idéntica al archivo `embeddinggemma-300M-Q8_0.gguf` del repositorio ggml-org/embeddinggemma-300M-GGUF, publicada con otro nombre.

Lo más destacable técnicamente es el uso de prefijos de tarea propios del modelo: las consultas deben ir precedidas de `task: search result | query: ` y los pasajes de `title: none | text: `. Estos prefijos condicionan la representación y son imprescindibles para obtener una recuperación correcta; omitirlos degrada la similitud entre consulta y documento. El modelo está pensado para extracción de características y similitud semántica, no para generación.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para similitud semántica y recuperación.
- Búsqueda semántica bilingüe en bengalí e inglés, con prefijos diferenciados para consulta y pasaje.
- Integración en pipelines de RAG: combinación con búsqueda por palabras clave y ranking de pasajes (en la app, se seleccionan los cuatro mejores).
- Extracción de características compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No genera texto ni mantiene conversaciones: no realiza tool calling, ni razonamiento multi-paso, ni visión, ni audio.
- Soporte específico para despliegue en formato GGUF mediante runtimes compatibles con GGML.

## Casos de uso

- Búsqueda de material de estudio offline en el móvil: la aplicación compara el embedding de la pregunta del estudiante con los embeddings de todos los pasajes de los libros de texto precalculados y devuelve los cuatro fragmentos más relevantes, todo en el dispositivo y sin conexión.
- Asistente RAG para libros de texto NCTB de clase 9-10: el modelo de embeddings actúa como primera etapa del pipeline y alimenta a los modelos generadores Jonaki y Prodip, que redactan la respuesta a partir de los pasajes recuperados.
- Búsqueda semántica híbrida en bengalí e inglés: combinando la similitud de embeddings con una búsqueda por palabras clave se cubren consultas formuladas en inglés sobre contenido en bengalí y viceversa, algo habitual en el currículo de Bangladés.
- Indexación de base documental en dispositivos con recursos limitados: con 0,33 GB en Q8_0, el modelo cabe en un teléfono y permite generar los embeddings de los pasajes en el propio dispositivo o empaquetarlos con la aplicación.
- Recuperación de preguntas frecuentes o apuntes en aplicaciones educativas locales: el mismo pipeline sirve para FAQs, glosarios y materiales propios del docente, simplemente recalculando los embeddings de los pasajes.
- Clasificación por similitud de fragmentos: el vector de 768 dimensiones permite agrupar pasajes por temática o detectar duplicados y fragmentos casi idénticos sin reentrenar ningún modelo.
- Despliegue reproducible de un índice de búsqueda congelado: al conservar el archivo bajo un nombre fijo y no reemplazarlo nunca, la aplicación garantiza que el índice construido con esta versión sigue siendo recuperable en el futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo aporta una medida propia del sistema completo: sobre 88 preguntas de estudiantes, el pasaje que contiene la respuesta apareció entre los cuatro mejores resultados en 79 de ellas (89,8 %), incluyendo la búsqueda por palabras clave en ese cálculo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,33 GB para el archivo Q8_0 en memoria, más el overhead del runtime; con una cuantización menor (no incluida en este repositorio) cabría en menos de 0,2 GB.
- GPU recomendadas: no requiere GPU de datacenter; funciona en CPU. En entornos de servidor se puede servir con A100, H100, L4 o similares sin problema, ya que el modelo es muy pequeño.
- GPU consumer: cabe con holgura en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.), si bien lo habitual es ejecutarlo en CPU, incluido en teléfonos.
- Opciones de despliegue: llama.cpp, librerías basadas en GGML (llama-cpp-python y similares) y runtimes que acepten GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se detalla cuáles.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Longitud de contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| szmanz/khoj | 307.581.696 | no disponible | bn, en | Gemma Terms of Use | GGUF Q8_0 | Copia byte a byte de EmbeddingGemma 300M Q8_0 |
| google/embeddinggemma-300M | aproximadamente 300 M (no confirmado en la ficha) | no disponible | no disponible | Gemma Terms of Use | safetensors (base, no confirmado en la ficha) | Modelo base original |
| ggml-org/embeddinggemma-300M-GGUF | 307.581.696 | no disponible | no disponible | Gemma Terms of Use | GGUF | Repositorio de procedencia del archivo |

No se dispone en la información proporcionada de datos de rendimiento de alternativas de la misma categoría (por ejemplo, modelos de embeddings multilingües ligeros) para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No es un modelo generativo: no redacta respuestas, no conversa y no soporta tool calling. Solo produce embeddings.
- Requiere aplicar los prefijos exactos (`task: search result | query: ` para preguntas y `title: none | text: ` para pasajes); su uso incorrecto empeora la recuperación.
- El soporte de idiomas es exclusivamente bengalí e inglés; otros idiomas no están cubiertos por la ficha.
- Riesgo de recuperación imperfecta: según la propia medida del autor, en 9 de 88 preguntas el pasaje correcto no apareció entre los cuatro mejores, lo que puede derivar en respuestas erróneas del modelo generador.
- No hay datos publicados sobre sesgos, tasa de alucinación (no aplica en sentido estricto al no generar texto) ni robustez ante consultas adversarias.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a dichos términos y a la Gemma Prohibited Use Policy; hay que revisar las cláusulas antes de un despliegue comercial.
- El autor no garantiza actualizaciones del archivo: los ficheros no se reemplazan y cualquier nueva versión se publica con otro nombre.
- Solo se ha publicado la cuantización Q8_0; si se necesita una cuantización menor hay que acudir al repositorio de ggml-org.
- Repositorio sin descargas ni "likes" en el momento de la consulta, y creado y actualizado el mismo día; no existe historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/szmanz/khoj
- Modelo base: https://huggingface.co/google/embeddinggemma-300M
- Repositorio GGUF de procedencia: https://huggingface.co/ggml-org/embeddinggemma-300M-GGUF
- Modelo generador de la app (Jonaki): https://huggingface.co/szmanz/jonaki
- Modelo generador de la app (Prodip): https://huggingface.co/szmanz/prodip
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
