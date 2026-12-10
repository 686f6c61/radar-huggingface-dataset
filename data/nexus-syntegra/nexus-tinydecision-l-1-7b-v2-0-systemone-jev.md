# nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev

## Resumen

Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev es un modelo de clasificación de texto desarrollado por nexus-syntegra, un fine-tune del modelo base LiquidAI/LFM3-1.7B. A diferencia de los modelos generativos convencionales, este modelo no escribe texto: lee un fragmento de texto junto con una pregunta tipada (sí/no, elección entre hasta 255 opciones, o puntuación con hasta 10 niveles) y devuelve una probabilidad calibrada para cada opción en un único forward pass. Está diseñado para tareas de toma de decisiones estructuradas como clasificación de intención, análisis de sentimiento o selección de herramientas.

El modelo tiene 1.728.801.536 parámetros (aproximadamente 1,7 mil millones) y se distribuye con pesos en safetensors (3,46 GB) y cuantizaciones GGUF en repositorios separados. Su entrenamiento se centró exclusivamente en la lectura de la respuesta en un token reservado `<ans>`, sin generar texto, lo que le permite ofrecer latencias muy bajas: una mediana de 27,6 ms por petición en una RTX 5090 con un solo cliente.

La relevancia de este modelo radica en su enfoque: sustituye el paradigma de "generar y parsear" por el de "leer y puntuar", proporcionando directamente distribuciones de probabilidad calibradas. Esto lo hace adecuado para pipelines de producción donde se necesita una decisión rápida, determinista en formato y con una medida de confianza utilizable. Su licencia LFM Open License v1.0 permite uso comercial gratuito para empresas con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de LiquidAI/LFM3-1.7B, etiquetado como lfm3 en transformers) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en dos repositorios separados; tamanos no especificados en la informacion proporcionada) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial gratuito para empresas con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parámetros, sobre el que se aplicó un fine-tune (posiblemente con LoRA, según los tags del repositorio) orientado a clasificación y toma de decisiones. La innovación principal es que la pérdida de entrenamiento se calcula únicamente en un token reservado `<ans>` colocado tras la pregunta y restringido a las opciones de esa pregunta. El modelo nunca se entrena para generar texto libre, por lo que toda su capacidad se concentra en producir puntuaciones y calibración de confianza.

El conjunto de entrenamiento contiene 135.709 elementos: 93.585 provienen de 15 familias de preguntas generadas por código propio (con respuestas calculadas automáticamente) y el resto de datasets públicos con etiquetas propias (Super-NaturalInstructions con 134 tareas, MASSIVE, MultiDoGO, Cosmos QA y HealthVer). Para mejorar la robustez, un cuarto de los elementos se entrena con claves de opción renombradas, la mitad de las preguntas de elección se presentan con opciones rotadas y la mitad se formula en el formato `read_twice` (estado y pregunta escritos dos veces). Además, una segunda pérdida mantiene la distribución de siguiente token en chat ordinario cercana a la del modelo original, usando 8.366 completaciones generadas por el propio modelo base, para preservar sus capacidades lingüísticas. Los datos están auditados con licencias permisivas y sin solapamiento con los conjuntos de test de Banking77, CLINC150, SST-5, IMDB ni AG News.

## Capacidades

- Clasificación de intención y sentimiento con probabilidades calibradas por opción.
- Preguntas de sí/no con probabilidad asociada.
- Elección entre hasta 255 opciones con distribución de probabilidad completa.
- Puntuación en hasta 10 niveles (scoring graduado).
- Respuesta en un único forward pass sin generación de texto, lo que elimina la necesidad de parseo.
- Calibración de confianza utilizable (ECE de 6,92 en CLINC150 y 14,04 en Banking77).
- Robustez parcial frente a renombrado de claves de opción y rotación de opciones.
- Capacidad de generación de texto preservada parcialmente mediante la pérdida de destilación del modelo base (no es su función principal).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo está orientado a decisiones de un solo paso.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Clasificación de intención en atención al cliente: el modelo recibe el mensaje del usuario y una lista de intenciones predefinidas (hasta 255) y devuelve la probabilidad de cada una, permitiendo enrutar la conversación al departamento adecuado sin parsear texto generado.
- Análisis de sentimiento en reseñas: se formula la pregunta con opciones como "positivo", "negativo", "neutro" o niveles de 1 a 10, y el modelo devuelve la distribución de probabilidad, útil para sistemas de monitorización de opiniones a gran escala.
- Selección de herramienta en pipelines de agentes: dado un mensaje de usuario y un catálogo de herramientas disponibles, el modelo puntúa cada herramienta como opción y el sistema elige la de mayor probabilidad, con la confianza como criterio de abstención.
- Moderación de contenido con umbral de confianza: preguntas de sí/no sobre si un texto cumple una política, usando la probabilidad calibrada para decidir si se requiere revisión humana.
- Enrutamiento de tickets de soporte: clasificación de tickets entrantes en categorías predefinidas con puntuaciones calibradas, integrándose en sistemas de ticketing para asignación automática.
- Extracción de etiquetas en datos estructurados: puntuación de campos categóricos (por ejemplo, tipo de producto o nivel de urgencia) en pipelines de procesamiento de datos, con la ventaja de la baja latencia (mediana de 27,6 ms) para procesamiento por lotes.
- Verificación de hipótesis en QA: preguntas de sí/no sobre si un pasaje respalda una afirmación, con probabilidad asociada para filtrar respuestas dudosas.

## Benchmarks y rendimiento

| Benchmark | Nexus-TinyDecision-L | Modelo base (LFM3-1.7B) |
|---|---|---|
| Decision Index 0.3 (suite pública) | 24,89 | 4,78 |
| Board de 4.200 elementos (6 áreas) | 36,36 | 13,87 |
| MMLU-Pro (preguntas formato carta estándar) | 1,16 puntos por debajo del original | referencia |
| MMLU-Pro (lectura propia de respuesta) | 0,2951 | 0,1834 |
| CLINC150 (exactitud) | 76,22% | 7,60% |
| Banking77 (exactitud) | 66,98% | 6,10% |
| CLINC150 (ECE, menor es mejor) | 6,92 | 62,63 |
| Banking77 (ECE, menor es mejor) | 14,04 | 58,43 |

El modelo supera al base en 27 de 37 benchmarks del Decision Index, empata en 10 y no queda por debajo en ninguno. La latencia medida es de 27,6 ms de mediana y 88,7 ms en el percentil 95 en una RTX 5090 con un solo cliente.

## Requisitos de hardware

- VRAM estimada para inferencia: 5.113 MiB de pico en una RTX 5090 con pesos en safetensors (3,46 GB de pesos).
- GPU recomendadas: RTX 5090 para el rendimiento medido; cualquier GPU con al menos 6 GB de VRAM debería poder alojar los pesos en precisión completa, aunque no se han publicado mediciones para otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 según la información proporcionada; para GPUs con menos VRAM se pueden usar las cuantizaciones GGUF (tamanos no especificados).
- Opciones de despliegue: transformers (librería indicada); el autor menciona un runtime independiente público. No se especifican vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: mediana de 27,6 ms y p95 de 88,7 ms por petición en RTX 5090 con un cliente; no se proporcionan datos de throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nexus-TinyDecision-L-1.7B-v2.0 | 1,73B | no disponible | 24,89 | LFM Open License v1.0 | Hugging Face (safetensors, GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | 4,78 | LFM Open License v1.0 | Hugging Face |
| Nexus SmallDecision 26B A4B | 26B (A4B, MoE) | no disponible | 53,54 | no disponible | Hugging Face (según el autor) |

No se dispone de datos de otros modelos comparables de clasificación calibrada en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se han evaluado capacidades en otros idiomas.
- Aunque entrenado para ser robusto, el propio autor indica que el modelo no alcanza plenamente la invariancia a renombrado de claves y rotación de opciones; la sección de consistencia del model card cuantifica respuestas que aún cambian.
- Las evaluaciones en CLINC150 y Banking77 usan elementos no vistos, pero el entrenamiento incluyó otros textos de intención y sentimiento, por lo que no miden la generalización a tipos de tarea completamente nuevos.
- El modelo no está diseñado para generación de texto libre; la pérdida de destilación preserva parcialmente esa capacidad, pero su uso principal es la clasificación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios alejados de la distribución de entrenamiento.
- Licencia LFM Open License v1.0: uso comercial gratuito solo para empresas con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere licencia comercial.
- No se especifica la longitud de contexto soportada, lo que limita la planificación para entradas largas.
- No se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Nexus-TinyDecision-L-1.7B-v2.0-SystemOne-Jev
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: incluida en el repositorio (archivo LICENSE)
