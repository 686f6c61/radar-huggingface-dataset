# nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-IMatrix-GGUF

## Resumen

Nexus TinyDecision L 1.7B v2.0 SystemOne Jev es un modelo de 1.728.801.600 parámetros desarrollado por nexus-syntegra, afinado a partir de LiquidAI/LFM3-1.7B con el pipeline de clasificación de texto y publicado bajo la licencia LFM Open License v1.0. En lugar de generar texto, el modelo lee un texto y una pregunta tipada sobre él y devuelve, en un único forward pass, una probabilidad para cada opción disponible: preguntas de sí/no, elección entre hasta 255 opciones o una puntuación con hasta 10 niveles. No escribe tokens de salida, de modo que no hay nada que parsear.

Esta versión distribuida en el repositorio es la cuantización GGUF con calibración IMatrix del modelo base `nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev`, orientada a ejecución con llama.cpp. El autor reporta una latencia mediana de 27,6 ms por petición (percentil 95 de 88,7 ms) en una RTX 5090 con un solo cliente, y un pico de 5.113 MiB de VRAM. Su relevancia radica en sustituir modelos de chat para decisiones discretas con un lector calibrado que expone su confianza directamente, lo que permite automatizar enrutado de intenciones, clasificación de sentimiento y selección de herramientas sin bucles de generación.

La cuantización IMatrix reduce el peso del modelo (los pesos en precisión original ocupan 3,46 GB) para su despliegue en entornos con memoria limitada, manteniendo el formato de lectura `read_twice` para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LiquidAI/LFM3-1.7B (LFM3), con cabeza de clasificación basada en el token reservado `<ans>` |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con calibración IMatrix (tamaños concretos en la sección de archivos del repo, no detallados en la información disponible) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de Liquid AI y se reentrena para una tarea única: leer texto y responder preguntas tipadas. La pérdida de entrenamiento se calcula exclusivamente en un token reservado, `<ans>`, colocado tras la pregunta y restringido a las opciones de esa pregunta; el modelo nunca se entrena para escribir texto libre, de modo que toda su capacidad se concentra en la distribución de probabilidad sobre las opciones y en su calibración. El entrenamiento utiliza 135.709 elementos: 93.585 generados por código propio en 15 familias de preguntas con la respuesta correcta calculada programáticamente, y el resto procedente de datasets públicos etiquetados (Super-NaturalInstructions con 134 tareas, MASSIVE, MultiDoGO, Cosmos QA y HealthVer). Ninguna etiqueta fue generada por un modelo.

Para mejorar la robustez, una cuarta parte de los elementos se entrena con claves de opción renombradas, la mitad de las preguntas de elección se presentan con opciones rotadas y la mitad se formulan en el formato `read_twice` (estado y pregunta repetidos), que es el formato de servicio. Además, una segunda pérdida mantiene la distribución de siguiente token en chat ordinario cercana a la del modelo original usando 8.366 completados generados por este, con el fin de evitar el olvido catastrófico. El autor declara una auditoría de licencias con 0 violaciones y que no se incluyen particiones de entrenamiento ni de test de Banking77, CLINC150, SST-5, IMDB ni AG News.

## Capacidades

- Clasificación de texto con salida probabilística directa en un único forward pass, sin generación de tokens.
- Preguntas de sí/no, elección entre hasta 255 opciones y puntuación con hasta 10 niveles.
- Clasificación de intención (intent classification) y análisis de sentimiento.
- Toma de decisiones tipada sobre texto (decision-making), con calibración de confianza (ECE).
- Lectura en formato `read_twice` para el que fue entrenado.
- Capacidad remanente de generación de texto en inglés, preservada mediante la pérdida de destilación del modelo original.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el modelo clasifica cada mensaje del usuario entre un conjunto cerrado de intenciones con una probabilidad por opción, lo que permite decidir el siguiente paso del flujo sin parsear texto generado.
- Moderación y triaje de reseñas: clasificación binaria o multinivel de sentimiento sobre reseñas de producto, con umbral de confianza configurable para derivar casos ambiguos a revisión humana.
- Selección de herramientas en pipelines de agentes: elección entre hasta 255 herramientas o acciones candidatas en función de la petición, usando la distribución de probabilidad como señal de confianza para decidir si ejecutar o pedir aclaración.
- Clasificación de tickets de soporte: asignación de categoría y prioridad sobre el texto del ticket en una sola pasada, con latencia mediana de 27,6 ms por petición en RTX 5090, adecuada para volúmenes altos.
- Filtrado previo en pipelines de RAG: evaluación de relevancia sí/no de un fragmento recuperado respecto a la consulta antes de pasarlo a un modelo generativo, reduciendo coste y latencia aguas abajo.
- Extracción de decisiones en formularios y encuestas: conversión de respuestas abiertas en categorías discretas o puntuaciones de 1 a 10 mediante preguntas tipadas definidas por el desarrollador.
- Verificación de hechos con Cosmos QA y HealthVer: el modelo fue entrenado con esos datasets y puede usarse para preguntas de sí/no o elección múltiple sobre afirmaciones médicas o de sentido común, aunque no se publican métricas específicas de esos conjuntos.

## Benchmarks y rendimiento

Datos reportados por el autor (modelo base y modelo afinado con su ruta de lectura propia; el original leído por su ruta de letras de respuesta):

| Benchmark | Nexus TinyDecision L 1.7B | Modelo original (LFM3-1.7B) | Notas |
|---|---|---|---|
| Decision Index 0.3 (suite pública) | 24,89 | 4,78 | Superior en 27 de 37 benchmarks, igual en 10, inferior en 0 |
| Board de 4.200 elementos (6 áreas) | 36,36 | 13,87 | Tareas públicas de decisión |
| MMLU-Pro (formato estándar de letras) | 1,16 puntos por debajo del original | — | Leído por su propia ruta de respuesta: 0,2951 frente a 0,1834 |
| CLINC150 (exactitud, test) | 76,22 % | 7,60 % | Held-out; el entrenamiento incluyó otras intenciones |
| Banking77 (exactitud, test) | 66,98 % | 6,10 % | Held-out |
| ECE CLINC150 (menor es mejor) | 6,92 puntos | 62,63 puntos | Calibración |
| ECE Banking77 (menor es mejor) | 14,04 puntos | 58,43 puntos | Calibración |

Como referencia de escala, el autor indica que su modelo Nexus SmallDecision 26B A4B obtiene 53,54 en la misma suite del Decision Index 0.3. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos en precisión original: 3,46 GB; esta versión GGUF IMatrix reduce el tamaño (tamaño total del repo: 6,4 GB, incluyendo todos los ficheros de cuantización).
- VRAM pico reportada por el autor al servir el modelo en una RTX 5090: 5.113 MiB.
- Latencia reportada en RTX 5090: mediana de 27,6 ms y percentil 95 de 88,7 ms por petición con un cliente.
- Con menos de 6 GB de VRAM cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, RTX 5090); en tarjetas de 8 GB es probable que quepa con cuantizaciones más bajas, aunque no se detallan los tamaños por nivel de cuantización en la información disponible.
- Despliegue mediante llama.cpp (formato GGUF) y runtimes compatibles con GGUF; el autor menciona también un runtime independiente publicado.
- No se detallan throughput ni latencias para otras GPUs distintas de la RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus TinyDecision L 1.7B v2.0 SystemOne Jev | 1,73B | No disponible | Clasificación tipada con probabilidades | LFM Open License v1.0 (uso comercial gratis < 10 M USD de ingresos anuales) | Hugging Face, GGUF IMatrix |
| Nexus SmallDecision 26B A4B | No disponible (MoE, 4B activos por nomenclatura) | No disponible | Clasificación tipada; 53,54 en Decision Index 0.3 | No indicada en la información | Publicado por el mismo autor |
| LiquidAI/LFM3-1.7B | 1,7B (modelo base) | No disponible | Modelo de lenguaje general | LFM Open License v1.0 | Hugging Face |
| Modelos de clasificación tipo encoder (p. ej. familia DeBERTa/RoBERTa) | Típicamente 100–900M | 512 tokens aprox. | Clasificación tradicional con etiquetas fijas | Variadas | Amplia disponibilidad; sin datos concretos en la búsqueda |

No se han encontrado en la búsqueda web resultados específicos de benchmarks de clasificación comparables a este modelo; la comparativa se limita a los datos del autor.

## Limitaciones y advertencias

- El modelo se entrenó con texto de intención y sentimiento en el mixture, por lo que las métricas de CLINC150 y Banking77 miden elementos held-out y no la generalización a tipos de tarea desconocidos.
- El propio autor reconoce que la robustez a claves y orden de opciones es incompleta: existen respuestas que cambian según la clave o posición de la opción.
- El afinado merma la capacidad de generación de texto libre del modelo original (el autor remite a la tabla Free generation para cuantificar el coste).
- Solo soporta inglés; no hay información sobre otros idiomas.
- La licencia LFM Open License v1.0 restringe el uso comercial gratuito a empresas con ingresos anuales inferiores a 10 millones de dólares; por encima hay que negociar con Liquid AI.
- Como cualquier clasificador, puede alucinar etiquetas de forma confinada a opciones no pertinentes; la calibración reportada (ECE de 6,92 a 14,04 puntos) no es perfecta y debe acompañarse de umbrales de decisión en producción.
- No se documenta la longitud máxima de contexto, lo que limita su uso en documentos largos sin medidas adicionales.
- No se detallan las cuantizaciones GGUF concretas ni sus tamaños en la información disponible; las métricas de latencia y VRAM se refieren al modelo en precisión original en RTX 5090.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev-IMatrix-GGUF
- Modelo base: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev
- Modelo original del que parte: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: recogida en el fichero LICENSE del repositorio (no se dispone de URL externa en la información proporcionada)
- Repositorio con cuantizaciones GGUF: el autor indica que las cuantizaciones GGUF están en dos repositorios separados, sin URLs detalladas en la información disponible
- Runtime independiente: mencionado por el autor, sin URL en la información disponible
- Búsqueda web: los resultados obtenidos (nexusmods.com, nexus.fr, Wikipedia) no guardan relación con este modelo y no se incluyen como referencias técnicas sólidas
