# RandomArx/populist-matched_mmbert-base

## Resumen

RandomArx/populist-matched_mmbert-base es un modelo de clasificación de texto (text-classification) especializado en la detección de populismo, desarrollado por el usuario RandomArx. Se trata de un fine-tuning del modelo base jhu-clsp/mmBERT-base, un encoder multilingüe de la familia BERT. El modelo resuelve una tarea binaria: clasificar un texto como populista (etiqueta 1) o no populista (etiqueta 0).

La característica metodológica distintiva es el "matched budget": cada conjunto de entrenamiento (tanto el multilingüe `all` como cada uno de los 25 idiomas individuales) contiene exactamente el mismo número de publicaciones positivas y negativas, empleando el mayor presupuesto que cada idioma puede aportar. El entrenamiento y la parada temprana usan solo las muestras emparejadas, mientras que la evaluación se realiza sobre el conjunto de test completo.

El repositorio no es un único modelo, sino una colección de fine-tunings organizados en subcarpetas con el patrón `<training set>_s<seed>/`, donde el conjunto de entrenamiento es `all` (25 idiomas) o un idioma concreto (p. ej. `english`), y la semilla va de 42 a 46. Cada subcarpeta contiene su propio README con la tasa de aprendizaje y detalles del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning de jhu-clsp/mmBERT-base |
| Parametros totales | no disponible (heredados del modelo base mmBERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 idiomas segun la model card (conjunto `all`); listado concreto no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer de tipo BERT, y se fine-tunea para clasificación de secuencias con dos etiquetas (0 = no populista, 1 = populista). La innovación metodológica es el emparejamiento de presupuesto (matched budget): para cada conjunto de entrenamiento se seleccionan exactamente el mismo número de ejemplos positivos y negativos, tomando el máximo que cada idioma puede ofrecer. Esto evita el desequilibrio de clases y permite comparaciones justas entre idiomas.

El entrenamiento se realiza mediante el cuaderno `05_matched_budget.ipynb`, con parada temprana sobre las muestras emparejadas y evaluación sobre el conjunto de test completo. Se generan cinco semillas (42-46) por cada conjunto de entrenamiento, lo que permite analizar la variabilidad del rendimiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a clasificación).

## Capacidades

- Clasificación binaria de texto: distingue entre contenido populista y no populista.
- Multilingüe: cubre 25 idiomas mediante el conjunto de entrenamiento `all`, además de modelos específicos por idioma.
- Robustez estadística: múltiples semillas (42-46) permiten evaluar la estabilidad del clasificador.
- Integración con transformers: carga directa mediante `AutoModelForSequenceClassification` y `AutoTokenizer` con el parámetro `subfolder`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de clasificación.

## Casos de uso

- Monitorización de discurso político en redes sociales: clasificar publicaciones en 25 idiomas para detectar retórica populista, usando el submodelo `all_s42` o el específico del idioma.
- Análisis comparado entre países: emplear los submodelos por idioma (p. ej. `english_s42`) para estudiar diferencias en la prevalencia de populismo con presupuestos de entrenamiento equilibrados.
- Investigación en ciencias políticas: generar variables dependientes binarias (populista/no populista) sobre corpus de textos para análisis cuantitativos.
- Moderación de contenido editorial: filtrar o etiquetar automáticamente artículos de opinión con carga populista en un pipeline de revisión humana.
- Estudios de robustez: usar las cinco semillas para estimar intervalos de confianza del rendimiento del clasificador en un dominio concreto.
- Enriquecimiento de datasets: anotar a escala grandes volúmenes de textos multilingües antes de un análisis cualitativo posterior.
- Evaluación de campañas: medir la evolución del tono populista en discursos o mensajes de campaña a lo largo del tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al derivar de un encoder BERT base, la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa de 1-2 GB en fp16 para el modelo, sin contar overhead).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia; A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (nativo), y potencialmente ONNX Runtime o TorchScript; vLLM y llama.cpp no están orientados a este tipo de encoder de clasificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/populist-matched_mmbert-base | no disponible (base mmBERT) | no disponible | Clasificación de populismo | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base (modelo base) | no disponible | no disponible | Encoder multilingüe general | no disponible | Hugging Face |
| BETO / BERT multilingüe (alternativas encoder) | ~110M (BERT-base) | 512 tokens (BERT estandar) | Clasificación de texto general | según variante | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; debe consultarse con el autor antes de emplearlo en producción.
- Idiomas: aunque se mencionan 25 idiomas, no se ofrece el listado concreto ni la cobertura real por idioma.
- Sesgos: al tratarse de un clasificador de populismo entrenado con presupuesto emparejado, puede heredar sesgos del dataset de anotación (definición de "populismo", sesgo de anotadores, dominio de los textos).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Limitaciones de contexto: longitud máxima de entrada no documentada; textos largos pueden requerir truncamiento.
- Sin información sobre el dataset de entrenamiento (fuente, tamaño, idiomas por clase), lo que dificulta evaluar la generalización.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- El modelo es una colección de subcarpetas; es necesario seleccionar explícitamente el subfolder (p. ej. `all_s42`) al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/populist-matched_mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
