# VictorYeste/openness-conservation-deberta-baseline

## Resumen

Openness-conservation-deberta-baseline es un clasificador multi-etiqueta de valores humanos desarrollado por VictorYeste (en colaboración con Paolo Rosso) que detecta los valores de orden superior "Openness to Change" y "Conservation" del continuo de Schwartz en oraciones individuales en inglés. Se construye a partir de microsoft/deberta-base mediante fine-tuning y se presenta como la línea base textual de los artículos arXiv:2601.14172 y arXiv:2602.00913, centrados en la medición de valores humanos en texto, reglas de decisión, sesgo y comparaciones entre grupos.

El modelo resuelve un problema concreto de la investigación en NLP moral: reducir los 19 valores refinados de Schwartz a dos etiquetas binarias de orden superior, colapsando las variantes "attained" y "constrained" en una única etiqueta por valor. Emite una probabilidad independiente por cada uno de los dos valores, de modo que ambas pueden activarse simultáneamente. Con 138,6 millones de parámetros y un repositorio de 0,6 GB, es un modelo compacto pensado como punto de partida reproducible para experimentos académicos, no como un sistema listo para producción.

Su relevancia actual radica en que proporciona una referencia pública y con licencia permisiva (Apache 2.0) para tareas de detección de valores en discurso político y noticias, un ámbito donde escasean las líneas base auditables. No obstante, su alcance es deliberadamente limitado: solo inglés, solo dos etiquetas de salida y sin auditoría de seguridad para decisiones de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-base con cabeza de clasificación personalizada (`EnhancedDebertaForSequenceClassification`) |
| Parametros totales | 138.603.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de DeBERTa-base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con código personalizado, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-base, un encoder transformer con atención desacoplada, y añade una cabeza de clasificación multi-etiqueta personalizada denominada `EnhancedDebertaForSequenceClassification`, que según la model card incorpora entradas de features adicionales. La salida son dos logits (uno por valor de orden superior) sobre los que se aplica sigmoid para obtener probabilidades independientes en [0,1]; no se usa softmax porque las etiquetas no son mutuamente excluyentes.

El entrenamiento se realizó sobre la porción en inglés traducida automáticamente del corpus ValueEval'24 / ValuesML, compuesto por artículos de noticias y manifiestos políticos con la oración como unidad de análisis. Las etiquetas originales de 19 valores refinados de Schwartz se colapsaron en dos etiquetas binarias: "Openness to Change" agrupa Self-direction (thought y action), Stimulation y Hedonism; "Conservation" agrupa Face, Security (personal y societal), Tradition, Conformity (rules e interpersonal) y Humility, en ambos casos fusionando las variantes attained y constrained. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no aplican a un encoder de clasificación.

## Capacidades

- Clasificación multi-etiqueta de valores humanos de orden superior ("Openness to Change" y "Conservation") a nivel de oración.
- Detección de lenguaje moral y valores en texto periodístico y político en inglés.
- Salida de probabilidades calibrables por umbral (global o por etiqueta) para ajustar precisión y recall.
- Manejo de desbalance de clases, según declara el autor como parte del diseño experimental.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.
- Uso previsto exclusivamente como línea base de investigación.

## Casos de uso

- Investigación en teoría de valores de Schwartz aplicada a NLP: el modelo sirve como referencia reproducible para comparar nuevas arquitecturas o estrategias de entrenamiento en la detección de valores de orden superior, gracias a su licencia Apache 2.0 y a su naturaleza de baseline explícita.
- Análisis de discurso político: clasificar oraciones de manifiestos y comparecencias para medir la presencia relativa de marcos de apertura al cambio frente a conservación, con umbral ajustable según el equilibrio precisión/recall deseado.
- Monitorización de medios de comunicación: procesar titulares y párrafos de noticias en inglés para etiquetar el encuadre valorativo y agregar estadísticas por medio, sección o período temporal.
- Estudios de sesgo y comparaciones entre grupos: al ser la línea base de un artículo sobre reglas de decisión y sesgo, permite replicar análisis de disparidad entre subconjuntos del corpus (por ejemplo, por orientación editorial).
- Etiquetado asistido para construcción de datasets: preanotar oraciones con probabilidades y revisar manualmente solo los casos cercanos al umbral, reduciendo el coste de anotación en nuevos corpus de valores.
- Docencia y experimentación: modelo pequeño (138,6 M de parámetros) que cabe en GPU de consumo y permite a estudiantes reproducir un pipeline completo de clasificación multi-etiqueta con código personalizado.
- Componente en pipelines de análisis textual: integrado como etapa previa que filtra o enriquece oraciones antes de un análisis cualitativo o de un modelo generativo posterior.

## Benchmarks y rendimiento

El model-index de la model card declara una lista de resultados vacía (`"results": []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6-1,5 GB en fp32 para los 138,6 M de parámetros, más el overhead del runtime; en fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 quedan sobredimensionadas para este modelo y solo se justifican para procesar lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers con `AutoModelForSequenceClassification(..., trust_remote_code=True)`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el código personalizado complica su uso con `pipeline("text-classification")` estándar. Para servir en producción haría falta envolver el modelo en un servicio propio (por ejemplo, FastAPI) o exportarlo a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VictorYeste/openness-conservation-deberta-baseline | 138,6 M | no disponible | Clasificación multi-etiqueta de 2 valores de orden superior | Apache 2.0 | Hugging Face |
| microsoft/deberta-base | ~139 M | 512 tokens (modelo base estándar) | Encoder general, sin cabeza de valores | MIT | Hugging Face |
| Otros detectores de valores del corpus ValuesML | no disponible | no disponible | Detección de valores de Schwartz | no disponible | no disponible en la información consultada |

La comparación con alternativas específicas de detección de valores no está disponible en la información proporcionada; el modelo base DeBERTa se incluye únicamente como referencia arquitectónica.

## Limitaciones y advertencias

- Entrenado sobre una porción traducida automáticamente al inglés del corpus original, lo que puede introducir artefactos de traducción en las etiquetas y en el texto.
- Solo cubre dos valores de orden superior; no detecta los 19 valores refinados de forma individual.
- El colapso de las variantes "attained" y "constrained" en una sola etiqueta binaria elimina matices relevantes para algunos análisis.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación; el umbral debe calibrarse en un conjunto de validación propio.
- Sesgos potenciales derivados del dominio del corpus (noticias y manifiestos políticos), que puede no representar otros géneros textuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara explícitamente que el modelo no fue entrenado ni auditado para decisiones de seguridad crítica o de alto riesgo.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del repositorio y añade superficie de riesgo en entornos de producción.
- No se documentan la longitud de contexto efectiva ni el número de tokens de entrenamiento, lo que dificulta estimar su comportamiento en oraciones muy largas.
- Sin métricas publicadas en la model card, no es posible verificar su rendimiento sin replicar los experimentos de los artículos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VictorYeste/openness-conservation-deberta-baseline
- Modelo base: https://huggingface.co/microsoft/deberta-base
- Artículo arXiv:2601.14172: https://arxiv.org/abs/2601.14172
- Artículo arXiv:2602.00913: https://arxiv.org/abs/2602.00913
- DOI del modelo: https://doi.org/10.57967/hf/8487
