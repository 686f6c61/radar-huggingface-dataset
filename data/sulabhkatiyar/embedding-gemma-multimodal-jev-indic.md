# sulabhkatiyar/embedding-gemma-multimodal-jev-indic

## Resumen

EmbeddingGemma Multimodal JEV — Indic es un modelo de decisión tipada desarrollado por sulabhkatiyar, un fine-tune de `google/embeddinggemma-2` orientado a resolver tareas de clasificación y enrutamiento en un único paso hacia delante. En lugar de generar texto libre, el modelo recibe un estado (texto, JSON, imagen o clip de audio) junto con una o varias preguntas tipadas y devuelve una distribución de probabilidad sobre las opciones o niveles proporcionados en tiempo de petición. Esto lo convierte en una alternativa compacta a pipelines de clasificadores especializados: un solo modelo cubre enrutamiento, detección de intención, moderación, detección de PII, comprobaciones de inyección de prompt, relevancia, análisis de sentimiento, NLI, VQA y clasificación temática o de idioma en habla.

El modelo tiene aproximadamente 746 millones de parámetros en fp32 (3,0 GB de pesos), una ventana de contexto de 2.048 tokens por secuencia, admite una imagen por estado (hasta 280 tokens de imagen) y un clip de audio por estado (16 kHz mono float32, hasta 11,2 s). Su cobertura lingüística se centra en inglés y lenguas índicas: texto en inglés y lenguas índicas principales, preguntas sobre imagen en inglés y 11 lenguas índicas, y habla en 22 lenguas índicas.

Es relevante ahora porque demuestra que un backbone de embeddings multilingüe puede reconvertirse en un motor de decisión multimodal sin cabezas específicas por tarea, lo que simplifica el despliegue en producción (una sola inferencia, salida calibrada por opción) y abarata la adaptación a nuevos dominios, ya que las etiquetas se definen en la propia petición. La licencia es no estándar (`egjev-mixed-research`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de embeddings con torres de visión y audio) con cabezas de decisión tipadas |
| Parametros totales | 746.148.667 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por secuencia; las preguntas que no caben se reparten en pasadas adicionales |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; el autor indica fp32 por defecto, compatible con T4) |
| Idiomas soportados | Texto: inglés y lenguas índicas (hi, bn, ta, te, mr, gu, kn, ml, pa, or, as, ur, ne, sa, brx, doi, ks, kok, mai, mni, sat, sd). Imagen: preguntas en inglés y 11 lenguas índicas. Habla: 22 lenguas índicas |
| Licencia | `egjev-mixed-research` (licencia no estándar, categoría "other") |
| Formato de pesos | safetensors (repo de 3,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-2`, un backbone de embeddings multilingüe, y fine-tunea el cuerpo de texto junto con las cabezas de decisión; las imágenes y el audio se procesan a través de las torres de visión y audio del modelo base. La innovación principal es la formulación de "decisiones tipadas": el modelo no genera texto, sino que, dado un estado y una pregunta con opciones, produce una probabilidad por opción en una sola pasada. Se soportan tres tipos de pregunta: sí/no (`noul`), elección (`choice`) y puntuación ordinal (`score`), esta última devolviendo además el nivel esperado. Las opciones y los niveles se definen en tiempo de petición, de modo que no se requieren cabezas específicas por tarea.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación (no aplica, al no generar texto) ni mecanismos de atención alternativos. Los detalles de preprocesado son explícitos: imágenes como objetos PIL (una por estado, hasta 280 tokens de imagen) y audio a 16 kHz mono float32 (un clip por estado, hasta 11,2 s), con remuestreo indicado en la propia model card.

## Capacidades

- Clasificación zero-shot con opciones definidas en tiempo de petición, sin cabezas específicas por tarea.
- Preguntas de sí/no con probabilidad calibrada de "sí".
- Preguntas de elección entre una lista de opciones, devolviendo una probabilidad por opción en el orden dado.
- Preguntas de puntuación ordinal (por ejemplo, low / mid / high) con probabilidad por nivel y nivel esperado.
- Procesamiento de múltiples preguntas sobre un mismo estado en una sola pasada, con reparto automático en pasadas adicionales si no caben en contexto.
- Entrada multimodal: texto, JSON, una imagen (PIL) o un clip de audio corto.
- Cobertura multilingüe en texto (inglés y lenguas índicas), visión (inglés y 11 lenguas índicas) y habla (22 lenguas índicas).
- Aplicable a enrutamiento, detección de intención, moderación, detección de PII, comprobaciones de inyección de prompt, relevancia, sentimiento, NLI, VQA y clasificación temática o de idioma en habla.
- No soporta generación de texto, tool calling ni razonamiento multi-paso como tal; su salida es una distribución de probabilidad sobre opciones.

## Casos de uso

- Enrutamiento de tickets de soporte: se pasa el texto del ticket como estado y una pregunta `choice` con las colas disponibles (billing, shipping, other); el modelo devuelve la probabilidad por cola y se enruta por argmax, con umbral de confianza para escalado humano.
- Detección de intención en asistentes conversacionales: con preguntas `choice` sobre intenciones predefinidas, se evita entrenar un clasificador por dominio y se actualizan las etiquetas sin reentrenar.
- Moderación de contenido y detección de PII: preguntas `noul` del tipo "¿contiene datos personales?" o `choice` sobre categorías de toxicidad, aprovechando la calibración por opción para fijar umbrales.
- Comprobación de inyección de prompt: clasificar entradas de usuario como intento de inyección o no, integrable como filtro previo a un LLM generativo.
- VQA en lenguas índicas: dada una imagen y una pregunta en tamil, telugu u otra lengua soportada, devolver la probabilidad de cada respuesta candidata; útil para acceso a información visual en regiones con baja cobertura de modelos generativos.
- Clasificación temática y de idioma en habla: con clips de hasta 11,2 s a 16 kHz, identificar el tema o el idioma entre 22 lenguas índicas, por ejemplo para enrutar llamadas en centros de contacto.
- Análisis de sentimiento y NLI en texto multilingüe: preguntas `score` (negativo / neutro / positivo) o `choice` (implicación, contradicción, neutralidad) sobre pares de frases, sin necesidad de modelos por tarea.
- Filtrado de relevancia en búsqueda: puntuar pares consulta-documento con una pregunta `score` para reordenar resultados antes de un reranker más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 3,0 GB; el autor indica que fp32 es compatible con T4, por lo que se puede ejecutar en GPUs con al menos 16 GB de VRAM considerando activaciones y procesadores de imagen/audio.
- GPU recomendadas: T4 (soporte explícito en la model card), así como A100, H100, L4 o RTX 4090 por margen de memoria; no se especifican requisitos mínimos oficiales.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB) en fp32; en GPUs de 8-12 GB no hay datos oficiales y requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: el repositorio incluye código propio de inferencia (`code/` con `egjev.model_eg2.load_model` y `egjev.infer.Predictor`); requiere `torch>=2.10` y `transformers==5.20.2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Enfoque |
|---|---|---|---|---|---|
| EmbeddingGemma Multimodal JEV — Indic | 746 M | 2.048 tokens | Texto, imagen, audio | `egjev-mixed-research` | Decisiones tipadas zero-shot |
| google/embeddinggemma-2 (base) | no disponible | no disponible | Texto (y torres de visión/audio según la card) | no disponible | Embeddings |
| Clasificadores supervisados por tarea (p. ej. basados en XLM-R) | variable (cientos de M) | 512 tokens típicamente | Texto | variable | Clasificación con etiquetas fijas |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a parámetros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- Licencia no estándar (`egjev-mixed-research`): es imprescindible revisar los términos antes de cualquier uso comercial; la categoría "other" en Hugging Face no garantiza permisos de producción.
- El modelo no genera texto ni razona de forma multi-paso: solo devuelve probabilidades sobre opciones predefinidas; no es adecuado para tareas generativas.
- Ventana de contexto de 2.048 tokens por secuencia: estados largos o conjuntos de preguntas extensos requieren varias pasadas, lo que incrementa la latencia.
- Límites multimodales estrictos: una imagen por estado (máx. 280 tokens de imagen) y un clip de audio por estado (máx. 11,2 s a 16 kHz mono float32); fuera de estos límites no hay soporte documentado.
- Cobertura lingüística centrada en inglés y lenguas índicas; el rendimiento en otras lenguas no está documentado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento, por lo que conviene validar umbrales con datos propios.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni evaluaciones de robustez; la ausencia de benchmarks públicos dificulta la comparación objetiva.
- Dependencias de versión estrictas (`torch>=2.10`, `transformers==5.20.2`) que pueden complicar la integración en entornos existentes.
- El tokenizador y los procesadores de imagen/audio se descargan de `google/embeddinggemma-2` en el primer uso, lo que introduce una dependencia externa en tiempo de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/embedding-gemma-multimodal-jev-indic
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Imagen explicativa del flujo: https://huggingface.co/sulabhkatiyar/embedding-gemma-multimodal-jev-indic/resolve/main/assets/how_it_works.png
- A-OKVQA (dataset de las preguntas de ejemplo): https://allenai.org/project/a-okvqa/home
- Foto de ejemplo (Flickr, CC BY 2.0): https://www.flickr.com/photo.gne?id=2185708967
