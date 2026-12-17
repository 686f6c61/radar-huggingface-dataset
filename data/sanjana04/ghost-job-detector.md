# sanjana04/ghost-job-detector

## Resumen

Ghost Job Detector es un clasificador multi-etiqueta de texto desarrollado por el usuario sanjana04, orientado a detectar ofertas de empleo fraudulentas o engañosas en el mercado laboral indio. El modelo se presenta como un fine-tuning de `google/muril-base-cased`, un transformer BERT multilingüe especializado en lenguas de la India, y clasifica cada publicación en cuatro categorías de riesgo: `scam` (estafa), `ghost` (vacante inexistente), `harvesting` (recolección de datos personales) e `inflated` (descripción inflada o contradictoria).

El modelo se entrenó sobre el dataset propio `sanjana04/ghostjobs-in` (7.892 ejemplos, 3 épocas) combinado con publicaciones fraudulentas reales de EMSCAD, en una GPU T4 gratuita de Kaggle durante 464 segundos. Su relevancia radica en abordar un problema muy concreto del mercado laboral indio: la proliferación de ofertas falsas que solicitan tasas de registro, datos de Aadhaar/PAN o que mantienen vacantes "evergreen" sin intención real de contratar.

El modelo tiene 237,5 millones de parámetros, soporta inglés e hindi (incluyendo texto Hinglish), y se distribuye bajo licencia Apache 2.0. Es importante señalar que, según la propia evaluación del autor, el transformer en solitario obtiene F1 de 0,000 en los conjuntos de prueba; el sistema "shipped" que se muestra en la demo combina la puntuación del transformer con reglas heurísticas de palabras clave, y es esa combinación la que alcanza resultados útiles (Macro F1 de 0,810 en test template-disjoint y 0,948 en gold set).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base: google/muril-base-cased) |
| Parametros totales | 237.559.300 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | Inglés (en), hindi (hi), Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, joblib (artefactos auxiliares) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/muril-base-cased`, un transformer encoder de tipo BERT diseñado para lenguas de la India (12 lenguas indias más inglés). La tarea es clasificación multi-etiqueta de texto: cada publicación recibe una puntuación independiente (activación sigmoide) para cada una de las cuatro etiquetas (`scam`, `ghost`, `harvesting`, `inflated`).

El entrenamiento se realizó sobre el dataset `sanjana04/ghostjobs-in` (7.892 ejemplos) más publicaciones fraudulentas reales de EMSCAD, durante 3 épocas en una GPU T4 de Kaggle (464 segundos). El dataset sintético se generó a partir de plantillas, y el split de test es "template-disjoint": las frases de bandera roja, descripciones de empresa y líneas de aplicación del test usan formulaciones nunca vistas en entrenamiento. El autor también construyó un gold set manual de 48 publicaciones independiente del generador. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, lo cual es coherente con una tarea de clasificación supervisada.

## Capacidades

- Clasificación multi-etiqueta de publicaciones de empleo en cuatro categorías de riesgo: `scam`, `ghost`, `harvesting` e `inflated`.
- Detección de solicitudes de dinero, pagos de registro, y derivación de contratación a WhatsApp/Telegram (etiqueta `scam`).
- Detección de vacantes "evergreen" o de talent-pool sin intención real de contratar (etiqueta `ghost`).
- Detección de recolección de datos sensibles como Aadhaar, PAN, datos bancarios o currículums (etiqueta `harvesting`).
- Detección de descripciones contradictorias o poco realistas, como "freshers welcome, 5+ years required" (etiqueta `inflated`).
- Soporte multilingüe para inglés, hindi y Hinglish.
- Integración con el pipeline `text-classification` de Hugging Face y compatible con Text Embeddings Inference y endpoints.
- La demo Gradio asociada cita las líneas exactas que motivan cada bandera roja.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Filtrado previo de ofertas en portales de empleo: el modelo puede clasificar automáticamente cada publicación entrante y marcar las que presentan señales de estafa o recolección de datos antes de que lleguen a los usuarios, reduciendo la exposición a fraudes.
- Moderación de bolsas de trabajo en plataformas indias: integrado en el pipeline de ingesta, permite priorizar revisiones humanas sobre las publicaciones con mayor puntuación en `scam` o `harvesting`.
- Protección del candidato en aplicaciones de búsqueda de empleo: al pegar una oferta o mensaje de reclutador, la app devuelve las etiquetas de riesgo y las líneas citadas como evidencia, ayudando al usuario a decidir si verificar la empresa.
- Análisis de corpus de ofertas para investigación: investigadores pueden clasificar grandes volúmenes de publicaciones (incluyendo Hinglish) para estudiar la prevalencia de ghost jobs y estafas en el mercado laboral indio.
- Sistemas de alerta para reclutadores y RRHH: detectar publicaciones de la competencia o de terceros que suplantan su marca y solicitan pagos o datos sensibles a candidatos.
- Integración en asistentes de búsqueda de empleo: como componente de un pipeline mayor que, antes de recomendar una oferta, consulta al clasificador y descarta o advierte sobre las que tienen banderas rojas.
- Detección de recolección de datos (harvesting) en campañas de captación: identificar mensajes que piden Aadhaar, PAN o datos bancarios bajo apariencia de proceso de selección.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan cuatro sistemas: reglas de palabras clave, regresión logística con TF-IDF, el transformer en solitario y el sistema combinado transformer+reglas ("shipped").

**Test template-disjoint**

| Sistema | Macro F1 | Any-flag F1 | Falsas alarmas en posts genuinos |
|---|---|---|---|
| keyword_rules | 0.850 | 0.895 | 0.4% |
| tfidf_logreg | 0.396 | 0.538 | 0.0% |
| transformer | 0.000 | 0.000 | 0.0% |
| transformer+rules (shipped) | 0.810 | 0.874 | 0.4% |

**Gold set (48 posts escritos a mano)**

| Sistema | Macro F1 | Any-flag F1 | Falsas alarmas en posts genuinos |
|---|---|---|---|
| keyword_rules | 0.946 | 0.954 | 0.0% |
| tfidf_logreg | 0.833 | 0.903 | 0.0% |
| transformer | 0.000 | 0.000 | 0.0% |
| transformer+rules (shipped) | 0.948 | 0.970 | 0.0% |

**EMSCAD (posts reales, solo scam)**

| Sistema | Scam F1 | Precision | Recall |
|---|---|---|---|
| keyword_rules | 0.218 | 0.677 | 0.130 |
| tfidf_logreg | 0.916 | 0.966 | 0.870 |
| transformer | 0.000 | 0.000 | 0.000 |
| transformer+rules (shipped) | 0.215 | 0.636 | 0.130 |

El dato crítico es que el transformer en solitario obtiene 0,000 en todos los conjuntos, lo que sugiere que el fine-tuning no generaliza fuera de las plantillas de entrenamiento. El rendimiento útil proviene de la combinación con reglas heurísticas. En EMSCAD, el sistema shipped obtiene un F1 de 0,215, muy por debajo de la regresión logística TF-IDF (0,916), lo que indica que el sistema combinado no está optimizado para publicaciones reales fuera del dominio sintético.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 para los 237,5 M de parámetros; alrededor de 0,5 GB en fp16; menos de 0,3 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU para volúmenes moderados.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: pipeline de `transformers`, Text Embeddings Inference (el modelo está marcado como compatible con endpoints), y exportación a ONNX o cuantización con `optimum` si se requiere.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo en una T4 duró 464 segundos para 3 épocas, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base `google/muril-base-cased` tiene 237,5 M de parámetros y está orientado a tareas de comprensión en lenguas indias, pero no es un clasificador de fraude laboral. La regresión logística TF-IDF y las reglas de palabras clave mencionadas en la evaluación del propio autor son alternativas dentro del mismo problema, con rendimientos descritos en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanjana04/ghost-job-detector | 237,5 M | No disponible | Clasificación multi-etiqueta de fraude laboral | Apache 2.0 | Hugging Face |
| google/muril-base-cased | 237,5 M | No disponible | Modelo base multilingüe (encoder) | Apache 2.0 | Hugging Face |
| keyword_rules (referencia del autor) | No aplica | No aplica | Clasificación por reglas | No disponible | No disponible |
| tfidf_logreg (referencia del autor) | No aplica | No aplica | Clasificación supervisada | No disponible | No disponible |

## Limitaciones y advertencias

- El transformer en solitario obtiene F1 de 0,000 en los conjuntos de evaluación; el rendimiento útil depende de reglas heurísticas añadidas, no del modelo por sí solo.
- Los datos sintéticos se generan a partir de plantillas; las publicaciones reales son más heterogéneas. El gold set escrito a mano es pequeño (48 publicaciones).
- Las reglas de bandera roja fueron escritas por el mismo autor que el gold set, por lo que las puntuaciones de las reglas en gold son optimistas.
- En publicaciones reales de EMSCAD, el sistema shipped obtiene un F1 de 0,215, muy inferior al de una regresión logística TF-IDF (0,916), lo que indica poca generalización a datos reales fuera del dominio sintético.
- Una bandera es un motivo para verificar, no una prueba de fraude; el autor recomienda comprobar siempre la empresa de forma independiente.
- El modelo está orientado al mercado laboral indio y a los idiomas inglés, hindi y Hinglish; su aplicabilidad a otros mercados o idiomas no está documentada.
- No se documentan sesgos específicos, pero al entrenarse sobre datos sintéticos y un conjunto pequeño de publicaciones reales, puede heredar sesgos de las plantillas y de EMSCAD.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la precisión en producción.
- El modelo no dispone de tool calling, agentes ni capacidades multimodales; es exclusivamente un clasificador de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanjana04/ghost-job-detector
- Modelo base: https://huggingface.co/google/muril-base-cased
- Dataset: https://huggingface.co/datasets/sanjana04/ghostjobs-in
- Demo Gradio: https://huggingface.co/spaces/sanjana04/ghost-job-detector
