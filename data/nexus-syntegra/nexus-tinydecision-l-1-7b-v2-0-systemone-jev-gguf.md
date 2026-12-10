# nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-GGUF

## Resumen

Nexus TinyDecision L 1.7B v2.0 SystemOne es un modelo de clasificación de texto derivado de LiquidAI/LFM3-1.7B y ajustado por nexus-syntegra para responder preguntas tipadas sobre un texto: preguntas de sí/no, elección entre hasta 255 opciones o puntuaciones de hasta 10 niveles. En lugar de generar texto que luego haya que parsear, el modelo devuelve directamente una probabilidad por cada opción en un único forward pass, lo que permite actuar sobre la confianza del modelo sin post-procesado. El repositorio publicado contiene únicamente cuantizaciones GGUF del modelo base, pensadas para su uso con llama.cpp.

El modelo tiene 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) y, según la model card, responde en una mediana de 27,6 ms en una única RTX 5090 con un pico de 5.113 MiB de memoria GPU. Su entrenamiento se centra en la pérdida en un token reservado de respuesta, sin enseñar al modelo a escribir texto, y combina datos sintéticos generados por código con etiquetas calculadas junto a datasets públicos etiquetados.

La relevancia actual del modelo está en su enfoque: clasificación calibrada y de baja latencia para tareas de decisión (intención, sentimiento, selección de herramienta) en lugar de generación conversacional. La licencia LFM Open License v1.0 permite uso comercial gratuito a empresas con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; tamaños en la sección de archivos GGUF del repo) |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros, y se ajusta para una tarea de clasificación con opciones tipadas. La innovación principal es que la pérdida de entrenamiento se calcula únicamente en las puntuaciones del modelo en un token reservado `<ans>` colocado tras la pregunta y restringido a las opciones de esa pregunta. El modelo nunca se entrena para escribir texto, de modo que toda su capacidad se concentra en la respuesta y en la calibración de su confianza. La arquitectura exacta de LFM3 (atención, capas, etc.) no se detalla en la información disponible.

El conjunto de entrenamiento tiene 135.709 elementos: 93.585 provienen de 15 familias de preguntas generadas por código propio, con la respuesta correcta calculada por el mismo código, y el resto de datasets públicos etiquetados (Super-NaturalInstructions con 134 tareas, MASSIVE, MultiDoGO, Cosmos QA y HealthVer). No se usó ningún modelo para generar etiquetas. Para robustez, una cuarta parte de los elementos se entrena con claves de opción renombradas, la mitad de las preguntas de elección se muestran con opciones rotadas y la mitad se plantean en el formato `read_twice` (estado y pregunta escritos dos veces) que es el formato de servicio. Una segunda pérdida mantiene la distribución de siguiente token del modelo original en chat ordinario, usando 8.366 completaciones escritas por el modelo base, para no sobrescribir el conocimiento previo. Los datos se seleccionaron con licencias permisivas (sin share-alike ni servicios vetados) y una auditoría con 0 violaciones; no se incluyen splits de train o test de Banking77, CLINC150, SST-5, IMDB ni AG News.

## Capacidades

- Clasificación de texto con preguntas tipadas: sí/no, elección entre hasta 255 opciones y puntuación con hasta 10 niveles.
- Respuesta en un único forward pass con una probabilidad por opción, sin generación de texto ni parseo posterior.
- Calibración de confianza: la probabilidad devuelta es una guía útil de la probabilidad de acierto (ECE de 6,92 puntos en CLINC150 y 14,04 en Banking77, frente a 62,63 y 58,43 del modelo original).
- Clasificación de intención (intent classification) y análisis de sentimiento, con resultados en CLINC150 (76,22%) y Banking77 (66,98%).
- Selección de herramienta (tool selection) y otras decisiones de software expresadas como pregunta con opciones.
- Robustez parcial a renombrado de claves de opción y a rotación del orden de las opciones (no completa; ver limitaciones).
- Capacidad de generación de texto conservada parcialmente mediante la pérdida de destilación sobre chat (ver tabla de generación libre en la model card, no incluida aquí).
- Idioma: inglés.
- No soporta tool calling en el sentido de invocar funciones; el modelo clasifica, no ejecuta acciones.

## Casos de uso

- Clasificación de intención en atención al cliente: dada una consulta entrante, el modelo devuelve una distribución de probabilidad sobre las intenciones predefinidas (por ejemplo, las de CLINC150) en una sola pasada, lo que permite enrutar el ticket al equipo adecuado y usar la confianza para derivar casos ambiguos a revisión humana.
- Análisis de sentimiento en reseñas o mensajes: con una pregunta de elección entre niveles de sentimiento (hasta 10 niveles), se obtiene una probabilidad por nivel en lugar de una etiqueta dura, útil para priorizar respuestas o detectar insatisfacción.
- Enrutado de herramientas en un agente: el modelo puede clasificar una petición del usuario sobre qué herramienta o API debe invocarse (hasta 255 opciones), actuando como primer paso determinista de un pipeline de agentes.
- Moderación y triaje de contenido: preguntas de sí/no calibradas (por ejemplo, "¿es spam?", "¿requiere revisión?") con umbral de confianza configurable para decidir el escalado.
- Extracción de decisiones en pipelines de CI/CD: clasificación de mensajes de error o de issues en categorías tipadas para automatizar el enrutado a equipos o la etiqueta de severidad, con latencia de decenas de milisegundos.
- Verificación de afirmaciones (fact checking) en flujos de datos: usar preguntas de sí/no sobre pares texto-afirmación con la probabilidad como señal de confianza, dejando la decisión final a un umbral o a un humano.
- Clasificación de documentos y formularios: preguntas tipadas sobre campos (tipo de documento, presencia de cláusulas, categoría) en un solo forward pass, sin necesidad de un LLM generativo.

## Benchmarks y rendimiento

Datos publicados en la model card (modelo frente al modelo original leído por su ruta de letra de respuesta):

| Benchmark | Nexus TinyDecision L 1.7B v2.0 | Modelo original |
|---|---|---|
| Decision Index 0.3 (suite pública) | 24,89 | 4,78 |
| Tablero de 4.200 ítems (6 áreas) | 36,36 | 13,87 |
| CLINC150 (exactitud) | 76,22% | 7,60% |
| Banking77 (exactitud) | 66,98% | 6,10% |
| ECE en CLINC150 (menor es mejor) | 6,92 | 62,63 |
| ECE en Banking77 (menor es mejor) | 14,04 | 58,43 |
| MMLU-Pro en formato de letra estándar | 1,16 puntos por debajo del original | referencia |
| MMLU-Pro por su propia lectura de respuesta | 0,2951 | 0,1834 |

Según la model card, supera al modelo original en 27 de 37 benchmarks del Decision Index, empata en 10 y no baja en ninguno. Para escala, el modelo más grande del mismo autor (Nexus SmallDecision 26B A4B) obtiene 53,54 en la misma suite. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos del modelo base: 3,46 GB; el repositorio GGUF ocupa 9,1 GB en total (incluye varias cuantizaciones).
- Inferencia en una RTX 5090: pico de 5.113 MiB de memoria GPU según la model card.
- Latencia: mediana de 27,6 ms por petición con un cliente a la vez; percentil 95 de 88,7 ms en RTX 5090.
- Cabe en GPUs de consumo con suficiente VRAM para la cuantización elegida; no se especifican requisitos por cuantización en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF) y el runtime independiente publicado por el autor; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Throughput con múltiples clientes: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus TinyDecision L 1.7B v2.0 | 1,73 B | no disponible | Clasificación calibrada con opciones tipadas | LFM Open License v1.0 | GGUF en HF |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7 B | no disponible | Generación de texto | LFM Open License v1.0 | HF |
| Nexus SmallDecision 26B A4B (mismo autor) | 26 B (MoE, 4 B activos) | no disponible | Clasificación calibrada | no disponible | HF |

La comparación con modelos de clasificación dedicados (por ejemplo, clasificadores BERT o DeBERTa afinados) no está disponible en la información proporcionada. El modelo base es la referencia directa y el modelo más grande del mismo autor sirve de escala en el Decision Index (53,54 frente a 24,89).

## Limitaciones y advertencias

- El modelo está entrenado y evaluado en inglés; no se reportan capacidades multilingües.
- La robustez a renombrado de claves y rotación de opciones es parcial: la propia model card indica que el modelo no lo consigue del todo y cuenta las respuestas que aún cambian.
- Las evaluaciones en CLINC150 y Banking77 usan ítems no vistos, pero el entrenamiento incluyó otros textos de intención y sentimiento, por lo que no prueban tipos de tarea desconocidos.
- La calibración es buena en términos relativos pero no perfecta (ECE de 6,92 y 14,04 puntos); los umbrales de confianza deben validarse en el dominio de producción.
- En MMLU-Pro con formato de letra estándar rinde 1,16 puntos por debajo del modelo original; su ventaja aparece solo a través de su propia lectura de respuesta.
- La generación de texto libre se conserva solo parcialmente; la model card remite a una tabla de generación libre con el coste de la destilación.
- Licencia LFM Open License v1.0: uso comercial gratuito solo para empresas con ingresos anuales inferiores a 10 millones de dólares; por encima se requiere licencia comercial.
- Riesgo de alucinación: aunque el modelo no genera texto, las probabilidades pueden ser erróneas o sobreconfiadas en dominios fuera de la distribución de entrenamiento.
- El repositorio contiene solo cuantizaciones GGUF; para precisión completa hay que acudir al modelo base en safetensors.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev
- Modelo original LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-GGUF/blob/main/LICENSE
- No se han encontrado en la búsqueda web enlaces adicionales relevantes (papers, blogs o demos) para este modelo.
