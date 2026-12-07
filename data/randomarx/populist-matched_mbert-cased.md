# RandomArx/populist-matched_mbert-cased

## Resumen

RandomArx/populist-matched_mbert-cased es un clasificador de texto especializado en la detección de discurso populista, desarrollado por el usuario RandomArx. Se trata de un fine-tuning de google-bert/bert-base-multilingual-cased (mBERT), un transformer encoder de 177 millones de parámetros con cobertura multilingüe, adaptado mediante aprendizaje supervisado a una tarea binaria de clasificación: etiqueta 1 indica contenido populista y etiqueta 0 contenido no populista.

La característica distintiva del modelo es su estrategia de "presupuesto equilibrado" (matched budget): cada conjunto de entrenamiento, tanto el multilingüe con 25 idiomas como cada uno de los subconjuntos por idioma, contiene exactamente el mismo número de publicaciones positivas y negativas, tomando como referencia el mayor volumen que cada idioma puede aportar. El entrenamiento y la parada temprana emplean únicamente las muestras equilibradas, mientras que la evaluación se realiza sobre el conjunto de test completo. Esta decisión metodológica busca evitar el sesgo de clase y hacer comparables los resultados entre idiomas.

El repositorio contiene múltiples subcarpetas correspondientes a ejecuciones independientes: el conjunto multilingüe `all` y cada uno de los 25 idiomas, cada uno con semillas 42 a 46. Cada subcarpeta incluye su propio README con la tasa de aprendizaje y detalles de configuración. Es un modelo de investigación, sin descargas ni interacciones registradas en el momento de la consulta, orientado a experimentación académica sobre discurso político multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingüe) |
| Parametros totales | 177 millones (heredados de bert-base-multilingual-cased) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 idiomas de entrenamiento (según la model card); lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estándar de transformers; no confirmado explícitamente) |

## Arquitectura y entrenamiento

El modelo parte de google-bert/bert-base-multilingual-cased, un transformer encoder bidireccional de 12 capas, 768 dimensiones ocultas y 177 millones de parámetros, preentrenado con objetivos de masked language modeling y next sentence prediction sobre corpus multilingües. Sobre esta base se añade una cabeza de clasificación de secuencias para la tarea binaria de populismo, y se realiza un fine-tuning completo con el cuaderno `05_matched_budget.ipynb`.

El entrenamiento sigue el esquema de matched budget: para cada idioma y para el conjunto agregado `all`, se seleccionan exactamente el mismo número de ejemplos positivos y negativos, limitado por el idioma con menor disponibilidad. La parada temprana se calcula sobre estas muestras equilibradas, mientras que el test se mantiene completo para reflejar la distribución real. Se generan cinco semillas (42 a 46) por cada conjunto de entrenamiento, lo que permite estimar la variabilidad de los resultados. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador).

## Capacidades

- Clasificación binaria de texto: distingue contenido populista (etiqueta 1) de no populista (etiqueta 0).
- Procesamiento multilingüe: entrenado sobre 25 idiomas, con modelos específicos por idioma y un modelo agregado `all`.
- Manejo de textos de hasta 512 tokens, adecuado para publicaciones, tuits o párrafos de discurso político.
- Inferencia mediante transformers con AutoModelForSequenceClassification y AutoTokenizer, indicando la subcarpeta de la ejecución deseada.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Casos de uso

- Monitorización de discurso político en redes sociales: el modelo puede clasificar publicaciones de candidatos o cuentas políticas en varios idiomas, aprovechando los submodelos por idioma para adaptarse a cada contexto lingüístico y el modelo `all` para análisis agregados.
- Análisis comparado entre países: al disponer de un modelo por idioma entrenado con el mismo presupuesto equilibrado, permite comparar la prevalencia de retórica populista entre distintos países sin que las diferencias de tamaño de dataset introduzcan sesgos.
- Investigación académica en comunicación política: sirve como herramienta de etiquetado automático en estudios sobre populismo, con la ventaja de que las cinco semillas por configuración permiten estimar la robustez de las predicciones.
- Moderación de contenidos en plataformas: puede integrarse en pipelines de revisión para señalar contenido potencialmente populista y priorizar la revisión humana, aunque su naturaleza binaria requiere umbrales calibrados.
- Filtrado y enriquecimiento de corpus: útil para seleccionar subconjuntos de documentos populistas en grandes colecciones multilingües antes de un análisis cualitativo más profundo.
- Evaluación de medios de comunicación: clasificación de artículos o editoriales por presencia de marcos populistas, con el modelo por idioma correspondiente para cada publicación.
- Baseline en experimentos de NLP político: al estar entrenado con matched budget y múltiples semillas, constituye una referencia reproducible para comparar nuevos enfoques de detección de populismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 700 MB para los pesos (177 M de parámetros); en fp16 alrededor de 350 MB.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala.
- Opciones de despliegue: transformers (nativo), vLLM no aplica (no es generativo), TGI no aplica; puede servirse con FastAPI o TorchServe, y exportarse a ONNX para optimización.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/populist-matched_mbert-cased | 177 M | 512 | Clasificación de populismo (25 idiomas) | no disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-multilingual-cased | 177 M | 512 | Modelo base multilingüe (MLM) | Apache 2.0 | Ampliamente disponible |
| xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (MLM) | MIT | Ampliamente disponible |

No se dispone de información sobre otros clasificadores de populismo comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es un clasificador binario: no genera explicaciones ni texto, y su salida es una probabilidad que requiere calibración y umbrales definidos por el usuario.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; se recomienda contactar con el autor antes de cualquier despliegue en producción.
- No se detalla la composición del dataset de entrenamiento ni la definición operativa de "populismo" utilizada, lo que limita la interpretabilidad y la comparabilidad con otros estudios.
- Riesgo de sesgo derivado de los datos de entrenamiento y de la selección de ejemplos: el matched budget equilibra clases, pero no corrige posibles sesgos de anotación o de dominio.
- La ventana de contexto de 512 tokens limita el análisis a fragmentos cortos; documentos largos requieren truncamiento o segmentación.
- No hay información sobre el rendimiento en idiomas distintos de los 25 de entrenamiento ni sobre su comportamiento fuera de dominio.
- Al ser un modelo de investigación con 0 descargas, no existe evidencia comunitaria de su robustez en escenarios reales.
- Riesgo de alucinación no aplica (no es generativo), pero sí de falsos positivos y negativos en la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/populist-matched_mbert-cased
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
