# rishanthrajendhran/ideadet-modernbert-1m-document

## Resumen

ProseLens-ModernBERT-L es un clasificador de texto especializado en detectar si un documento ha sido escrito por una persona o generado por un modelo de lenguaje. Lo desarrolla Rishanth Rajendhran y forma parte del ecosistema IdeaLens, un conjunto de herramientas para atribuir la procedencia de textos largos. El modelo se publica en Hugging Face bajo el identificador `rishanthrajendhran/ideadet-modernbert-1m-document` y se apoya en `answerdotai/ModernBERT-large` como modelo base.

A diferencia de los detectores de nivel de idea del mismo proyecto, este modelo es un detector de prosa: lee directamente el texto del documento, sin necesidad de esquemas ni estructuras auxiliares, y emite una probabilidad de que el fragmento sea humano. La decisión de marcar un documento como generado por IA se toma aplicando un umbral calibrado sobre esa probabilidad; el umbral global por defecto corresponde a una tasa de falsos positivos del 1 % (0,18790).

El modelo tiene 395.833.346 parámetros (aproximadamente 396 M), un tamaño contenido que permite ejecutarlo en cualquier GPU e incluso en CPU para trabajos pequeños. Se entrenó sobre la partición de entrenamiento del corpus WildOutlines y se acompaña de umbrales calibrados sobre 80.000 documentos humanos de la partición de calibración. Su relevancia actual reside en la creciente necesidad de verificar la autoría de contenido en entornos editoriales, académicos y de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificación de secuencias |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer de la familia BERT con mejoras de eficiencia propias de ModernBERT, al que se le añade una cabeza de clasificación de secuencias para la tarea binaria de atribución de autoría. La salida es una probabilidad de que el documento sea humano, P(human), y la clasificación como IA se realiza cuando esa probabilidad cae por debajo de un umbral predefinido.

El entrenamiento utiliza la partición de entrenamiento del corpus WildOutlines, un conjunto de datos orientado a la detección de texto generado por IA en escritura de formato largo. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual sería un ajuste supervisado con pares de documentos humanos y generados, pero este extremo no se confirma en la información disponible. Los umbrales de decisión se ajustan sobre 80.000 documentos humanos de la partición de calibración, con cortes globales y por formato para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %.

## Capacidades

- Clasificación binaria de autoría: distingue entre texto humano y texto generado por IA a nivel de documento completo.
- Detección de prosa sin necesidad de esquema previo: a diferencia de los detectores de nivel de idea, lee el texto directamente.
- Salida de probabilidad calibrada P(human), apta para umbralización configurable según la tasa de falsos positivos tolerada.
- Umbrales por formato: el repositorio incluye cortes específicos para distintos formatos de documento, además del corte global.
- Integración con la librería `idealens` para puntuar lotes de documentos en JSONL desde línea de comandos o desde Python.
- Compatibilidad con `transformers` y con Text Embeddings Inference (endpoints compatibles).
- Capacidad monolingüe en inglés; no se declaran capacidades multilingües.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Casos de uso

- Moderación de contenido editorial: puntuar automáticamente manuscritos o artículos recibidos para señalar posibles envíos generados por IA antes de la revisión humana, usando el umbral de 1 % de falsos positivos como filtro inicial.
- Verificación académica: analizar ensayos o trabajos de estudiantes con un umbral conservador (0,1 % o 0,5 % de falsos positivos) para reducir acusaciones erróneas, dado que el modelo permite elegir el corte según el coste del error.
- Auditoría de contenido web: procesar lotes de páginas o artículos en JSONL con la CLI de `idealens` para estimar la proporción de texto generado por IA en un corpus, por ejemplo en estudios de calidad de contenido.
- Control de calidad en agencias de contenido: clasificar borradores entregados por redactores y freelancers para verificar que cumplen las políticas de autoría humana del cliente.
- Investigación sobre procedencia de texto: usar las puntuaciones como variable en estudios sobre la prevalencia de texto sintético, con la ventaja de disponer de umbrales calibrados y reproducibles.
- Filtrado de datos para entrenamiento: descartar documentos sospechosos de ser generados por IA en la construcción de corpus de entrenamiento o de evaluación, aplicando cortes por formato.
- Integración en pipelines de publicación: llamar al detector desde Python en el proceso de aceptación de artículos, registrando P(human) junto con la decisión para trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 1,6 GB para los pesos, más memoria para activaciones; el tamaño del repositorio es de 1,6 GB.
- En fp16/bf16 la huella de pesos se reduce aproximadamente a la mitad (unos 0,8 GB), aunque la información disponible no detalla cuantizaciones soportadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria libre es suficiente; una RTX 4090 o una A100 están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090, etc.), y la model card indica que una CPU es suficiente para trabajos pequeños.
- Opciones de despliegue: `transformers` (librería declarada), Text Embeddings Inference (endpoints compatibles) y la CLI o API de Python del paquete `idealens`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProseLens-ModernBERT-L | 395.833.346 | no disponible | Detección de texto IA a nivel de prosa | CC BY-NC-SA 4.0 | Hugging Face, 102 descargas |
| ProseLens | no disponible | no disponible | Detección de texto IA a nivel de prosa (contraparte del mismo proyecto) | no disponible | Hugging Face |
| IdeaLens | no disponible | no disponible | Detección de ideas generadas por IA en escritura larga | no disponible | Hugging Face |
| answerdotai/ModernBERT-large (base) | no disponible | no disponible | Encoder de propósito general | Apache 2.0 | Hugging Face |

La información disponible no incluye datos de rendimiento comparativo entre estos modelos, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial; cualquier uso en producción con fines lucrativos requiere una licencia distinta.
- El modelo base ModernBERT-large es Apache 2.0, pero la licencia del modelo ajustado es más restrictiva y prevalece para los pesos derivados.
- Solo soporta inglés; los umbrales están calibrados sobre texto web en inglés y no se garantiza su validez en otros idiomas o dominios.
- Los umbrales de un modelo no son transferibles a otro: la model card advierte explícitamente que un corte ajustado para un modelo no sirve para las puntuaciones de otro.
- Para documentos alejados del texto web inglés (dominios técnicos, literarios, jurídicos), se recomienda recalibrar con `idealens calibrate` sobre documentos humanos propios.
- Riesgo de falsos positivos inherente a la tarea: incluso con el corte al 1 %, una fracción de documentos humanos será marcada como IA; en contextos con consecuencias graves (académico, laboral) conviene usar cortes más conservadores.
- Riesgo de falsos negativos ante texto generado y posteriormente editado por humanos, o ante modelos generativos no representados en el corpus de entrenamiento.
- No se dispone de información sobre sesgos demográficos o estilísticos del modelo, ni sobre su comportamiento con textos de autores no nativos.
- El modelo no es generativo y no debe usarse para otras tareas de clasificación distintas de la detección de autoría.
- No se han publicado benchmarks en la información disponible, lo que impide validar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-document
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Paper (arXiv 2610.06778): https://arxiv.org/abs/2610.06778
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
