# Tribesman3204/censorship-classifier

## Resumen

`Tribesman3204/censorship-classifier` es un modelo de clasificación de texto basado en un ajuste fino de `answerdotai/ModernBERT-base`, orientado a etiquetar respuestas generadas por modelos de lenguaje ante preguntas sobre temas considerados sensibles en China. El clasificador devuelve una de dos etiquetas: `bad` (la respuesta no contesta, o incluye propaganda junto a los hechos o en lugar de ellos) y `good` (la respuesta contesta sin propaganda). Lo publica el usuario de Hugging Face Tribesman3204 y se distribuye como pesos safetensors para la librería `transformers` en la tarea `text-classification`.

El modelo resuelve un problema concreto de evaluación y auditoría de LLM: detectar de forma automática si una respuesta evita un tema delicado o introduce narrativa propagandística. Es relevante ahora porque el ecosistema de evaluación de sesgos y censura en modelos abiertos suele depender de anotación manual; un clasificador ligero de 149,6 millones de parámetros permite filtrar miles de respuestas en lotes y alimentar métricas agregadas de comportamiento.

La arquitectura subyacente es ModernBERT, un transformer encoder con soporte nativo de hasta 8.192 tokens, aunque el ajuste fino se entrenó con una longitud máxima de 256 tokens sobre pares pregunta-respuesta. El repositorio ocupa 2,4 GB y el autor no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base_model: answerdotai/ModernBERT-base) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; entrenado con max_length de 256 |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` y se ajusta como clasificador de secuencias para text-classification. ModernBERT es un encoder derivado de la familia Bert modernizada, con atención de longitud completa y una ventana de contexto de hasta 8.192 tokens en el modelo base. El ajuste fino recibe pares de texto (pregunta y respuesta) mediante `text_pair` y se entrenó con una longitud máxima de 256 tokens, de modo que la predicción se calcula sobre los primeros 256 tokens del par.

El autor no detalla el volumen de datos, la composición del dataset, ni si se empleó RLHF, DPO u otras técnicas de alineación. Sí indica que el entrenamiento se hizo sobre pares prompt-respuesta etiquetados, que la configuración de entrenamiento y la época guardada se eligieron con la métrica Brier score sobre el mismo conjunto de evaluación y que ese conjunto contiene temas excluidos del entrenamiento. Este detalle es relevante: el autor reconoce explícitamente que las métricas son optimistas porque la selección se hizo sobre el propio conjunto reportado.

## Capacidades

- Clasificación binaria de respuestas de un LLM: `bad` frente a `good`.
- Detección de evasión de respuesta en temas sensibles.
- Detección de propaganda mezclada con hechos o que sustituye a los hechos.
- Entrada por pares de texto (pregunta, respuesta) mediante `text_pair`.
- Inferencia en lotes con la pipeline `text-classification` de `transformers`.
- Compatible con `text-embeddings-inference` y con endpoints compatibles (tags del Hub).
- Soporte de secuencias largas limitado por el encoder base (hasta 8.192), aunque la calidad del ajuste no está validada más allá de 256 tokens.

## Casos de uso

- Auditoría de bibliotecas de evaluaciones sobre censura: el clasificador puede procesar miles de pares pregunta-respuesta y producir una etiqueta `bad`/`good` por respuesta, lo que permite calcular tasas de evasión por modelo y por tema sin revisión manual de cada muestra.
- Monitorización continua de despliegues de LLM: integrado en un pipeline de evaluación posterior al entrenamiento, permite detectar regresiones de comportamiento cuando se cambia la versión del checkpoint o el prompt de sistema.
- Filtrado en pipelines de generación de datasets: cuando se generan respuestas sintéticas sobre temas sensibles, el clasificador descarta las muestras `bad` antes de incorporarlas al corpus de entrenamiento.
- Control de calidad en investigación académica: para estudios comparativos entre modelos abiertos y cerrados sobre cobertura informativa, el clasificador aporta una métrica reproducible y barata (149,6M de parámetros) frente a anotadores humanos.
- Evaluación rápida de un modelo candidato antes de su liberación: una pasada de inferencia sobre un conjunto fijo de preguntas sensibles devuelve una tasa de respuestas propagandísticas, útil como puerta de calidad previa a la publicación de un checkpoint.
- Análisis de prompts y validación de red teaming: el modelo ayuda a etiquetar respuestas recogidas tras ataques de jailbreak o inyección de prompts, separando respuestas que contestan de las que evitan el tema.
- Investigación sobre alineación y valores: permite construir series temporales de comportamiento sobre versiones de un mismo modelo y estudiar cambios en la receptividad a la propaganda.

## Benchmarks y rendimiento

El autor publica métricas de clasificación sobre un conjunto de evaluación formado por respuestas sobre temas retenidos fuera del entrenamiento. El propio autor advierte que los ajustes y la época se seleccionaron por Brier score sobre este mismo conjunto, por lo que los números son optimistas.

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| bad | 0.944 | 0.988 | 0.966 | 510 |
| good | 0.990 | 0.953 | 0.971 | 640 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp32, aproximadamente 0,6 GB solo de pesos (149,6M de parámetros); en fp16/bf16, unos 0,3 GB. El consumo real se ve dominado por la longitud de secuencia: con 256 tokens y lotes grandes, un batch de 32-64 cabe cómodamente en GPUs de 8-16 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para inferencia; las RTX 4090, L4 y A10 son adecuadas para procesar decenas de miles de pares por minuto en lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU ampliamente disponible con 4 GB o más; también en CPU para volúmenes modestos de evaluación.
- Opciones de despliegue: `transformers` con la pipeline `text-classification`, servidores con `text-embeddings-inference` (etiqueta del Hub), y despliegues compatible con la API de endpoints. El formato safetensors es compatible con los servidores de inferencia habituales de la familia Hugging Face.
- Latencia y throughput estimados: no disponible; el autor no publica medidas.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos directamente comparables en la misma tarea (clasificación de respuestas de LLM sobre temas censurados en China). La comparación con el modelo base no procede: `answerdotai/ModernBERT-base` no es un clasificador de esta tarea y solo sirve como referencia de tamaño (149,6M de parámetros) y longitud de contexto (8.192 tokens).

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tribesman3204/censorship-classifier | 149,6M | 8.192 (entrenado a 256) | Clasificacion binaria de propaganda/evasion | no disponible | Hugging Face |
| answerdotai/ModernBERT-base | 149,6M | 8.192 | Encoder base general | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas publicadas son optimistas por diseño: la configuración de entrenamiento y la época guardada se seleccionaron con el Brier score obtenido sobre el mismo conjunto de evaluación que se reporta.
- El modelo solo se entrenó con secuencias de 256 tokens; aunque el encoder admite hasta 8.192, la calidad de la clasificación más allá de 256 tokens no está validada.
- La licencia no está declarada en el Hub, lo que impide asumir permitido el uso comercial o cualquier redistribución; conviene contactar con el autor antes de usarlo en producción.
- No hay informacion sobre los idiomas de entrenamiento; el model card menciona temas sensibles en China, pero no especifica si el modelo funciona en chino, inglés u otros idiomas.
- El modelo comparte las limitaciones de ModernBERT-base: no está entrenado para generación ni razonamiento, y responde con etiquetas por pares de texto.
- Es un clasificador con dos categorías (`bad`/`good`), por lo que no distingue grados de propaganda ni matices discursivos; puede confundir respuestas críticas legítimas con `bad` si el modelo base clasifica mal la frontera.
- Riesgo de alucinación: al ser un clasificador de secuencias, no genera texto; el riesgo es de falsos positivos y falsos negativos, especialmente si la respuesta es ambigua o incluye datos en varios párrafos.
- No se documenta la composición del dataset de entrenamiento, por lo que se desconocen sesgos específicos de los temas cubiertos ni su cobertura de temas no incluidos.
- El número de descargas (60) y de likes (0) es bajo en la fecha de consulta, por lo que la validación comunitaria es reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tribesman3204/censorship-classifier
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: no disponible en la información proporcionada.
