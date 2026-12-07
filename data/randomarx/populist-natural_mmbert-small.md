# RandomArx/populist-natural_mmbert-small

## Resumen

RandomArx/populist-natural_mmbert-small es un clasificador de texto binario especializado en detectar discurso populista (`populist`), desarrollado por el usuario RandomArx. Se trata de un fine-tuning del modelo multilingüe jhu-clsp/mmBERT-small, un encoder de tipo BERT de tamano small orientado a lenguas europeas. El modelo resuelve una tarea concreta de clasificación de secuencias: etiquetar un texto como populista (etiqueta 1) o no populista (etiqueta 0).

La particularidad del entrenamiento es el diseño "matched-budget natural": todos los conjuntos de entrenamiento tienen el mismo número total de publicaciones (fijado por el idioma con menos publicaciones) y cada idioma conserva su proporción natural de ejemplos positivos, simulando un muestreo aleatorio de ese tamano en cada lengua. El repositorio agrupa múltiples modelos fine-tuneados, uno por combinación de conjunto de entrenamiento (los 25 idiomas o uno concreto) y semilla (42-46).

Es relevante para investigadores en ciencias sociales computacionales y análisis político multilingüe que necesiten un clasificador ligero, reproducible y con control de presupuesto de datos por idioma. No es un modelo generativo ni de propósito general: es un clasificador de secuencias con una única etiqueta de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), base jhu-clsp/mmBERT-small |
| Parametros totales | no disponible (mmBERT-small es un modelo de tamano small; cifra exacta no confirmada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 idiomas en el conjunto de entrenamiento (lista concreta no detallada); el base mmBERT-small es multilingüe |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-small para clasificación de secuencias (`AutoModelForSequenceClassification`). La arquitectura subyacente es un transformer encoder de tipo BERT en variante small, del proyecto mmBERT de JHU CLSP, disenado para cobertura multilingüe europea. La tarea es clasificación binaria: etiqueta 1 = populista, etiqueta 0 = no populista.

El entrenamiento sigue el esquema "matched-budget natural" descrito en el cuaderno `06_matched_budget_natural.ipynb`: cada conjunto de entrenamiento tiene el mismo número total de publicaciones, determinado por el idioma con menos publicaciones, y cada idioma mantiene su proporción natural de ejemplos positivos, como si se hubiera etiquetado una muestra aleatoria de ese tamano en esa lengua. El entrenamiento y el early stopping usan solo las muestras emparejadas, mientras que la evaluación se realiza sobre el conjunto de test completo. El repositorio contiene subcarpetas `<training set>_s<seed>/` (por ejemplo `all_s42`, o un idioma concreto como `english`) para las semillas 42 a 46, cada una con su propio README con la tasa de aprendizaje y detalles. No se especifica en la informacion disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificación binaria de texto en la categoría populista / no populista.
- Cobertura multilingüe: modelos entrenados sobre 25 idiomas (conjunto `all`) y variantes por idioma individual.
- Reproducibilidad mediante múltiples semillas (42-46) por configuración de entrenamiento.
- Compatible con la API de transformers (`AutoModelForSequenceClassification`, `AutoTokenizer`) y con endpoints compatibles.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- No dispone de modo de razonamiento ni capacidades especiales más allá de la clasificación.

## Casos de uso

- Análisis de discurso político en redes sociales: clasificar publicaciones de múltiples idiomas para medir la prevalencia de retórica populista, usando la variante `all` entrenada sobre los 25 idiomas.
- Estudios comparados entre países: emplear las variantes por idioma (por ejemplo `english`) para análisis monolingües con mayor control del presupuesto de datos.
- Monitorización de medios y parlamento: procesar corpus de discursos o artículos periodísticos y etiquetar fragmentos populistas para su revisión por analistas.
- Investigación académica reproducible: las cinco semillas permiten estimar la varianza del clasificador y reportar intervalos de confianza en publicaciones.
- Filtrado previo en pipelines de ciencia de datos: como primer paso ligero para reducir el volumen de documentos que requieren anotación humana.
- Evaluación de sesgo lingüístico: comparar el rendimiento entre idiomas con presupuesto de datos equiparado para estudiar cómo afecta la disponibilidad de datos por lengua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; por tratarse de un modelo de tamano small de tipo BERT, la inferencia cabe holgadamente en GPU de consumo (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion; un modelo de este tamano se ejecuta sin problemas en GPU consumer y también en CPU.
- Cabe en GPU consumer: previsiblemente sí, aunque no se confirma en la informacion.
- Opciones de despliegue: transformers (confirmado); vLLM, llama.cpp, Ollama o TGI no confirmados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoría (clasificadores de populismo) ni datos de rendimiento para contrastar.

## Limitaciones y advertencias

- La licencia no está indicada en la informacion, por lo que no se puede confirmar el uso comercial.
- No se detalla la lista exacta de los 25 idiomas ni el rendimiento por idioma.
- El diseño de presupuesto emparejado puede penalizar a idiomas con muchos datos disponibles, ya que se limita el número de ejemplos por lengua.
- Riesgo de sesgo derivado de la definición operativa de "populismo" del dataset de entrenamiento, que no se documenta en detalle.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni evidencias de uso en producción.
- No se especifica la longitud máxima de secuencia soportada, lo que puede afectar a textos largos.
- Fecha de creación futura (2026-12-07) en los metadatos, dato a verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/populist-natural_mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
