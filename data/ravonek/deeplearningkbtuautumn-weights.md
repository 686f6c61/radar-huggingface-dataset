# ravonek/deeplearningkbtuautumn-weights

## Resumen

`ravonek/deeplearningkbtuautumn-weights` es un repositorio de pesos que contiene dos checkpoints de clasificación de texto entrenados para clasificar reseñas de clientes en kazajo y ruso. El autor, ravonek, los publica como artefactos del proyecto Autumn, un trabajo de la asignatura Deep Learning de KBTU (Universidad Nacional Técnica de Kazajistán). El modelo resuelve una tarea de clasificación multietiqueta en cuatro categorías: `positive`, `quality_problem`, `delivery_problem` y `wrong_item`.

Los dos checkpoints corresponden a enfoques distintos: un BiLSTM entrenado desde cero (EXP01, semilla 42, mejor época 6) y un DistilBERT multilingüe ajustado (EXP04, semilla 42, mejor época 5), ambos seleccionados por Macro-F1 en validación. El repositorio ocupa 0,5 GB y contiene state dictionaries de PyTorch junto con los ficheros de preprocesado; no se distribuye como modelo listo para usar con `pipeline` de Hugging Face, sino que requiere el script de inferencia del proyecto.

Su relevancia es limitada fuera del ámbito académico: no hay licencia declarada, no se han publicado benchmarks y el número de descargas y likes es cero. Resulta útil como referencia reproducible de un pipeline de clasificación de reseñas en lenguas de baja disponibilidad (kazajo y ruso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos checkpoints: BiLSTM from scratch y DistilBERT multilingüe ajustado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk), ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | state dictionaries de PyTorch (`.pt`/`.pth`) y ficheros de preprocesado; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa dos arquitecturas. EXP01 es una red recurrente bidireccional (BiLSTM) entrenada desde cero, lo que implica una inicialización aleatoria y un vocabulario construido específicamente para el corpus de reseñas. EXP04 parte de DistilBERT multilingüe y aplica un ajuste fino supervisado sobre la misma tarea de clasificación en cuatro clases.

El criterio de selección de checkpoint fue el Macro-F1 de validación, métrica adecuada para clases desbalanceadas como las de este problema. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de aumento de datos ni si hubo algún tipo de optimización adicional. Tampoco se especifica la longitud máxima de secuencia ni la estrategia de tokenización para el BiLSTM.

## Capacidades

- Clasificación de texto en cuatro etiquetas: `positive`, `quality_problem`, `delivery_problem` y `wrong_item`.
- Procesamiento de reseñas de clientes en kazajo y ruso.
- Selección de modelo por Macro-F1, lo que permite comparar el rendimiento de una arquitectura recurrente frente a una basada en transformer en el mismo corpus.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No hay soporte documentado de tool calling, function calling ni agentes.
- No hay modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Triaje de reseñas en comercio electrónico: el modelo puede etiquetar automáticamente opiniones de clientes en kazajo y ruso para separar quejas de producto, incidencias de envío, artículos erróneos y comentarios positivos, alimentando paneles de calidad con datos estructurados.
- Enrutado de tickets de atención al cliente: las etiquetas `quality_problem`, `delivery_problem` y `wrong_item` permiten dirigir cada reclamación al equipo correspondiente (logística, garantía o almacén) sin revisión manual previa.
- Monitorización de satisfacción en mercados de Asia Central: al cubrir kazajo y ruso, el modelo resulta aplicable a plataformas locales que no disponen de clasificadores específicos para estas lenguas.
- Detección temprana de incidencias logísticas: un aumento de la clase `delivery_problem` en un periodo concreto puede señalar un problema operativo con un transportista o una zona geográfica.
- Análisis de reputación de vendedores: agregar la proporción de `positive` frente a `quality_problem` por vendedor permite construir puntuaciones de calidad basadas en texto libre.
- Comparación de arquitecturas en investigación: los dos checkpoints (BiLSTM y DistilBERT) sirven como línea base reproducible para estudiar cuándo un transformer ajustado supera a una red recurrente en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que los checkpoints se seleccionaron por Macro-F1 en validación, sin reportar valores numéricos de esa métrica ni de otras como precisión, recall o F1 por clase.

## Requisitos de hardware

- El repositorio ocupa 0,5 GB, por lo que ambos checkpoints caben holgadamente en cualquier GPU de consumo actual.
- BiLSTM from scratch: el tamaño es reducido y puede ejecutarse en CPU; en GPU bastaría con una GTX 1060 o superior.
- DistilBERT multilingüe ajustado: el modelo base tiene del orden de 135 millones de parámetros, por lo que una RTX 3060 (12 GB) o una RTX 4090 son suficientes para inferencia en lote; también funciona en CPU con latencias mayores.
- Opciones de despliegue: al distribuirse como state dictionaries de PyTorch, el despliegue requiere el script de inferencia del proyecto. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ravonek/deeplearningkbtuautumn-weights | no disponible | no disponible | no disponible (selección por Macro-F1 sin cifras) | no disponible | Hugging Face, 0 descargas |
| DistilBERT multilingüe base (distilbert-base-multilingual-cased) | ~135 M | 512 tokens | benchmarks públicos en tareas multilingües | Apache 2.0 | Ampliamente disponible |
| XLM-RoBERTa base | ~278 M | 512 tokens | benchmarks públicos multilingües | MIT | Ampliamente disponible |

La comparación es limitada porque el repositorio no publica métricas. Frente a los modelos base, la ventaja de estos checkpoints es estar ajustados específicamente a la tarea de clasificación de reseñas en kazajo y ruso; su desventaja es la ausencia de licencia, de documentación de rendimiento y de formatos de despliegue estándar.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- No se han publicado métricas de rendimiento, lo que impide evaluar su calidad frente a alternativas.
- El modelo está entrenado para una tarea muy concreta (cuatro clases de reseñas) y no generaliza a otras tareas de clasificación.
- El dominio de entrenamiento se limita a reseñas de clientes en kazajo y ruso; el rendimiento fuera de ese dominio o en otras lenguas es desconocido.
- Al ser un artefacto académico con cero descargas, no hay evidencia de uso en producción ni de mantenimiento.
- El formato de pesos (state dictionaries de PyTorch) obliga a usar el script del proyecto, lo que añade fricción de integración.
- Riesgo de sesgo derivado del corpus de entrenamiento, que no se documenta; no se puede evaluar su comportamiento en subgrupos o dialectos.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de errores de clasificación en reseñas ambiguas o mixtas.

## Enlaces

- Hugging Face: https://huggingface.co/ravonek/deeplearningkbtuautumn-weights
- Repositorio del proyecto: https://github.com/ravonek/DeepLearningKBTUAutumn
