# turkishai/Kizagan-E4B-Turkish-Reasoning-Model

## Resumen

Kizagan-E4B-Turkish-Reasoning-Model es un ajuste fino (SFT) en turco del modelo base google/gemma-4-E4B-it, publicado por el usuario turkishai el 24 de diciembre de 2026 y actualizado el 27 de diciembre. El objetivo del modelo es reforzar las capacidades de razonamiento y de matemáticas en turco, aprovechando la morfología aglutinante del idioma, la armonía vocálica y las convenciones ortográficas del turco. La model card indica que el ajuste se realizó sobre un conjunto de instrucciones en turco de 540.000 filas y aproximadamente 2.000 millones de tokens, con una taxonomía multidimensional de 8 dominios, 7 familias de habilidades, más de 25 subhabilidades y 9 personas.

El propietario del repositorio declara explícitamente que esta copia conserva los pesos del modelo original AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model, y que los ejemplos e imágenes fueron elaborados por Turkish AI; la procedencia real de los pesos es, por tanto, el repositorio de AlicanKiraz0. El modelo está pensado para diálogo instruccional en turco y para tareas de matemática de primaria o secundaria con enunciados en lenguaje natural, un escenario donde los modelos multilingües generalistas suelen degradarse.

La relevancia inmediata radica en que se publica bajo licencia Apache 2.0 con etiquetas de compatibilidad con endpoints, lo que reduce las fricciones legales para uso comercial, y en que el ajuste reporta una mejora de 2,76 puntos de exactitud en MMLU en turco y de 21,88 puntos en GSM8K en turco respecto al modelo base. No obstante, los metadatos de pesos completos del Hub indican 7.996.156.490 parámetros, frente a los 4.000 millones efectivos que la model card atribuye a la arquitectura Gemma 4 E4B, por lo que conviene verificar el tamaño real antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en google/gemma-4-E4B-it; la model card cita arquitectura PLE (Per-Layer Embeddings) |
| Parametros totales | 7.996.156.490 parámetros según los metadatos de pesos del Hub |
| Parametros activos | 4.000 millones efectivos según la model card (8B en bruto / 4B efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Distribución en GGUF (llama.cpp, LM Studio, Ollama) y MLX; el repositorio principal no detalla esquemas de cuantización adicionales |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 16,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo de Google DeepMind que la model card describe como una arquitectura de 8.000 millones de parámetros brutos y 4.000 millones efectivos mediante PLE (Per-Layer Embeddings). Sobre esta base se aplica un ajuste fino supervisado (SFT) en turco con aproximadamente 2.000 millones de tokens de instrucciones repartidos en 540.000 filas. El corpus se organiza en una taxonomía multidimensional de 8 dominios, 7 familias de habilidades, más de 25 subhabilidades y 9 personas, y se diseñó teniendo en cuenta la morfología aglutinante, la armonía vocálica y las convenciones de puntuación y ortografía del turco, cubriendo tanto diálogo cotidiano como escenarios corporativos, técnicos y académicos.

La model card no documenta detalles de la composición del dataset, ni si se aplicaron fases de RLHF o DPO tras el SFT, ni el número de épocas o la tasa de aprendizaje. Tampoco se especifican técnicas de inferencia como decodificación especulativa o atención lineal. La evidencia de mejora se centra en dos benchmarks en turco, MMLU-TR y GSM8K-TR, evaluados con protocolo estricto sin llamadas a herramientas externas. El repositorio incluye la etiqueta image-text-to-text y hereda la modalidad del modelo base, pero la model card no describe tareas de visión ni resultados asociados.

## Capacidades

- Generación de texto conversacional en turco con formato instruccional.
- Razonamiento matemático con enunciados en lenguaje natural, verificado sobre GSM8K-TR con protocolo estricto sin llamadas a herramientas externas.
- Razonamiento de sentido común y conocimiento general en turco, evaluado con MMLU-TR.
- Comprensión de la gramática y la ortografía del turco: morfología aglutinante, armonía vocálica y puntuación.
- Adaptación a distintas personas y registros (9 personas definidas en la taxonomía de entrenamiento), del diálogo informal al tono académico o corporativo.
- Capacidad multimodática de imagen a texto heredada de la etiqueta image-text-to-text del modelo base; no se ofrece evidencia de evaluación en la model card.
- Compatibilidad con el ecosistema transformers y con endpoints estándar del Hub.
- No se declara soporte explícito de tool calling ni de modo de razonamiento con etiquetas think.

## Casos de uso

- Tutor de matemáticas en turco: el modelo resuelve problemas verbales con solución en pasos, un caso validado por la mejora reportada en GSM8K-TR, y puede desplegarse en una aplicación educativa para alumnos de primaria y secundaria.
- Asistente de atención al cliente en turco: el modelo genera respuestas consistentes en registros formales e informales, aprovechando los 9 perfiles de persona presentes en el entrenamiento, y se integra en backends basados en transformers.
- Generación de resúmenes y contenido en turco para portales y boletines: el ajuste prioriza la ortografía y la puntuación nativas, lo que reduce el coste de revisión editorial frente a modelos genéricos.
- Evaluación automática de enunciados en turco: el modelo puede servir como referencia en bancos de pruebas internos de matemáticas y comprensión lectora, comparando sus respuestas con las de modelos base.
- Despliegue local en Apple Silicon mediante MLX: la distribución oficial en MLX permite ejecutar el modelo en portátiles Mac para prototipado sin GPU dedicada.
- Servicios en contenedor con Ollama o LM Studio vía GGUF: permite añadir un asistente en turco a herramientas internas sin infraestructura de GPU dedicada, aprovechando la licencia Apache 2.0.
- Aplicaciones educativas y de accesibilidad en turco: por ejemplo, conversión de comunicados en texto a explicaciones simplificadas dirigidas a lectores con menor dominio del idioma.
- Procesamiento de formularios con imagen: la etiqueta image-text-to-text sugiere capacidad de imagen a texto heredada del modelo base, útil para extraer información de documentos, siempre que se valide el rendimiento real.

## Benchmarks y rendimiento

La model card publica dos benchmarks en turco comparados con google/gemma-4-E4B-it bajo el mismo hardware y protocolo.

Türkçe MMLU (conjunto malhajar/mmlu_tr-v0.2):

| Metrica | google/gemma-4-E4B-it | Kizagan-E4B | Diferencia |
|---|---|---|---|
| Exactitud (%) | 30,42 | 33,18 | +2,76 |
| Respuestas correctas | 4.114 | 4.486 | +372 |

Turkish GSM8K (protocolo estricto, sin llamadas a herramientas externas):

| Receta | google/gemma-4-E4B-it | Kizagan-E4B | Diferencia |
|---|---|---|---|
| Estricta | no disponible | no disponible | +21,88 |

La model card afirma una mejora de 21,88 puntos en GSM8K en turco respecto al modelo base, pero la tabla quedó incompleta en la información disponible, por lo que no se pueden citar los valores absolutos de cada modelo. No se han publicado resultados de benchmarks adicionales (HumanEval, MT-Bench, TruthfulQA, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como orientación basada en el tamaño del checkpoint (16,0 GB en safetensors, 7,996 mil millones de parámetros según el Hub), una carga en bf16 requiere aproximadamente 16 GB de VRAM más memoria para el contexto; en cuantización de 8 bits se situaría alrededor de 8-9 GB y en 4 bits alrededor de 5-6 GB. Estos cálculos son estimaciones técnicas y no datos publicados por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, GPU de 16 GB o más (RTX 4080/4090, A10G, L4) serían candidatas para cuantizaciones de 8 bits o menos; GPU de 24 GB o más (RTX 3090/4090, A5000, L40S, A100 40/80 GB, H100) para pesos sin cuantizar.
- Compatibilidad con GPU de consumo: previsiblemente sí en cuantizaciones GGUF de 4 y 8 bits; el autor publica distribuciones GGUF y MLX, pero no indica requisitos mínimos de memoria.
- Opciones de despliegue: transformers, GGUF mediante llama.cpp, LM Studio y Ollama, y MLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kizagan-E4B-Turkish-Reasoning-Model (turkishai) | ~8.000 millones totales, 4.000 millones efectivos | no disponible | MMLU-TR 33,18; GSM8K-TR +21,88 frente al base | Apache 2.0 | Hugging Face, GGUF, MLX |
| google/gemma-4-E4B-it (modelo base) | ~8.000 millones totales, 4.000 millones efectivos | no disponible | MMLU-TR 30,42; GSM8K-TR valor de referencia no publicado | Licencia de Gemma 4 según el modelo original, no detallada | Hugging Face |
| AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model (original) | idénticos pesos según la model card | no disponible | idénticos pesos según la model card | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos de razonamiento ajustados en turco para completar la comparativa. Los dos modelos comparados con Kizagan-E4B comparten pesos con este repositorio, por lo que las diferencias reales de rendimiento frente a alternativas independientes no están documentadas en la información disponible.

## Limitaciones y advertencias

- Los benchmarks publicados son únicos y con conjunto limitado: MMLU-TR con 4.486 respuestas correctas y GSM8K-TR sin valores absolutos visibles; no hay evaluaciones independientes ni en otros idiomas.
- El modelo solo declara idioma turco (tr), por lo que su comportamiento en castellano u otras lenguas no está validado y el modelo base puede degradarse.
- No se documenta longitud de contexto soportada, lo que impide planificar tareas de contexto largo sin pruebas previas.
- Existe una discrepancia en el tamaño: los metadatos del Hub declaran 7.996.156.490 parámetros mientras la model card cita 4.000 millones efectivos; hay que verificar el peso real antes de dimensionar la infraestructura.
- La procedencia: la model card indica que los pesos son idénticos a AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model y que la autoría del ejemplo y las imágenes corresponde a Turkish AI. Para citas académicas debe referenciarse el repositorio original.
- Riesgo de alucinación no cuantificado: el modelo no está entrenado con RLHF explícito según la documentación y no se ofrecen métricas de fidelidad factual.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base google/gemma-4-E4B-it, pues la licencia del derivado no anula las condiciones del modelo original.
- La etiqueta image-text-to-text no va acompañada de resultados de evaluación de visión; cualquier uso multimodal se considerará experimental hasta validación.
- El perfil del repositorio es reciente (creado el 24 de diciembre de 2026, actualizado el 27 de diciembre) y con 65 descargas y 0 iguales al valor de likes, por lo que hay poca validación de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/Kizagan-E4B-Turkish-Reasoning-Model
- Modelo original de pesos: https://huggingface.co/AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model
- Versión de referencia del original: https://huggingface.co/AlicanKiraz0/Kizagan-E4B-Turkish-Reasoning-Model/tree/cd4faaf3957c1e68772cdfac7a462b477688fec9
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset MMLU-TR: https://huggingface.co/datasets/malhajar/mmlu_tr-v0.2
- Tarjeta de prueba interactiva: https://turkishai-blog.static.hf.space/kartlar/kizagan-e4b-turkish-reasoning-model.html
- Sección de prueba de la tarjeta: https://turkishai-blog.static.hf.space/kartlar/kizagan-e4b-turkish-reasoning-model.html#dene
- Artículo relacionado sobre selección de pruebas en turco: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Índice de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
