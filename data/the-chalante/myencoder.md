# the-chalante/myEncoder

## Resumen

myEncoder es un modelo de clasificación de tokens (token classification) desarrollado por el usuario the-chalante como trabajo de la asignatura de Procesamiento del Lenguaje Natural de la Universidad de Alicante (Práctica 2, Reto 2). Su función es detectar y clasificar eventos en textos en español según el esquema TimeML, una anotación estándar en extracción de eventos e información temporal. Parte del modelo base FacebookAI/xlm-roberta-large, un transformer encoder multilingüe de 558 millones de parámetros, y se ha ajustado (fine-tuning) sobre textos periodísticos del corpus TimeBank en español en formato TempEval-3.

El modelo resuelve una tarea concreta dentro del pipeline de extracción de información: identificar qué palabras del texto denotan eventos y asignarles una de las siete clases TimeML (OCCURRENCE, STATE, I_STATE, I_ACTION, REPORTING, ASPECTUAL, PERCEPTION). Se predice una etiqueta por palabra (segmentación con spaCy `es_core_news_lg`), colocada en la primera subpalabra del tokenizador. Es relevante como pieza de referencia para tareas de anotación semántica en español, aunque su alcance es académico y su entrenamiento se limita a 132 textos periodísticos anotados.

El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, con pesos en float16 de aproximadamente 1 GB y un tamaño total de repo de 2,3 GB. La licencia es MIT, lo que permite uso comercial y modificación, aunque las limitaciones del corpus y de la evaluación deben tenerse en cuenta antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación de tokens |
| Parametros totales | 558.849.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa large admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | pesos guardados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | español (entrenado y evaluado en español; el modelo base es multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, float16, ~1 GB) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa large (transformer encoder de 24 capas, 1024 dimensiones ocultas y 16 cabezas de atención, según la arquitectura estándar del modelo base) al que se le añade una cabeza de clasificación de tokens con 8 etiquetas: `O` (no evento) y las 7 clases TimeML (OCCURRENCE, STATE, I_STATE, I_ACTION, REPORTING, ASPECTUAL, PERCEPTION). No usa prefijos BIO; se predice una etiqueta por palabra, asignada a la primera subpalabra, y el resto de subpalabras se ignoran. La segmentación de palabras se realiza con spaCy `es_core_news_lg` y se pasa al tokenizador con `is_split_into_words=True`.

El ajuste se realizó sobre textos periodísticos del TimeBank en español en formato TempEval-3. De los 165 textos anotados, se usaron 132 para entrenamiento y 33 para validación, con un reparto fijo (orden por nombre de fichero, mezcla con `random.Random(42)`, los 33 primeros como validación). Los hiperparámetros fueron: 11 épocas, learning rate 2e-5, warmup del 10 %, weight decay 0.01, batch 16, label smoothing 0.1, precisión mixta fp16, semilla 42 y `Trainer` de Hugging Face. No se seleccionó checkpoint: el modelo final es el de la última época. Los pesos se guardaron en float16. No se documenta uso de RLHF, DPO ni otras técnicas de alineación, lo cual es esperable en un modelo de clasificación.

## Capacidades

- Detección de eventos en texto español: identifica palabras que denotan eventos y las clasifica en las 7 clases TimeML.
- Clasificación de tokens a nivel de palabra con etiqueta única por palabra (sin esquema BIO).
- Extracción de información temporal y semántica en textos periodísticos, orientada a pipelines de anotación TimeML.
- Generación de anotaciones XML con etiquetas `<EVENT eid="eN" class="...">` mediante el cuaderno de anotación del proyecto.
- Integración con el ecosistema Hugging Face `transformers` (`AutoModelForTokenClassification`, `AutoTokenizer`) y descarga anónima vía `huggingface_hub`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo encoder de clasificación, no generativo.
- Capacidad multilingüe limitada en la práctica: aunque el modelo base es multilingüe, el ajuste y la evaluación se han hecho solo en español.

## Casos de uso

- Anotación semántica de corpus periodísticos: el modelo etiqueta eventos en textos en español y genera XML compatible con TimeML, lo que permite acelerar la anotación manual de corpus de noticias y reducir el coste de anotadores humanos.
- Extracción de eventos para análisis de información temporal: en pipelines de procesamiento de noticias, permite identificar qué palabras denotan acciones, estados o reportes y alimentar módulos posteriores de resolución temporal o de relaciones entre eventos.
- Preanotación asistida para anotadores humanos: dado su F1 de detección de 0.947 y su F1 estricto de 0.788, puede usarse como primer paso en herramientas de anotación (p. ej. INCEpTION, brat) para que el anotador corrija en lugar de anotar desde cero.
- Investigación en PLN en español: sirve como baseline reproducible para tareas de extracción de eventos TimeML, con reparto de datos y semilla documentados en el repositorio.
- Docencia y prácticas de PLN: el modelo y su cuaderno de Colab permiten demostrar el flujo completo de fine-tuning de un encoder para clasificación de tokens, desde la segmentación con spaCy hasta la evaluación a nivel de evento.
- Filtrado y enriquecimiento de contenidos editoriales: en un CMS o agregador de noticias, el modelo puede etiquetar eventos para construir índices temáticos o para alimentar sistemas de búsqueda semántica sobre textos en español.
- Análisis de discurso y narrativa: la distinción entre REPORTING, PERCEPTION o ASPECTUAL permite estudiar cómo se construye la narración periodística (quién reporta, quién percibe, qué aspectos se marcan), aunque las clases minoritarias tienen poca fiabilidad.

## Benchmarks y rendimiento

Evaluación sobre los 33 textos de validación, a nivel de evento y con coincidencia exacta de palabra:

| Medida | Valor |
|---|---|
| Eventos en la solución / marcados | 1878 / 1884 |
| Detección: precisión / cobertura / F1 | 0.946 / 0.949 / 0.947 |
| Acierto de clase (entre eventos bien detectados) | 0.832 |
| F1 estricto (palabra y clase) | 0.788 |

Resultados por clase:

| Clase | En la solución | Marcados | Aciertos | F1 |
|---|---|---|---|---|
| OCCURRENCE | 590 | 604 | 484 | 0.811 |
| STATE | 643 | 593 | 467 | 0.756 |
| I_STATE | 318 | 329 | 255 | 0.788 |
| I_ACTION | 201 | 237 | 168 | 0.767 |
| REPORTING | 91 | 89 | 84 | 0.933 |
| ASPECTUAL | 24 | 21 | 16 | 0.711 |
| PERCEPTION | 11 | 11 | 8 | 0.727 |

Confusiones más frecuentes (clase correcta → lo que predice el modelo): STATE→O (61), STATE→OCCURRENCE (59), O→STATE (54), STATE→I_STATE (47), OCCURRENCE→STATE (45), O→OCCURRENCE (32), OCCURRENCE→I_ACTION (28), OCCURRENCE→O (25).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores son específicas de la tarea TimeML y del conjunto de validación del propio proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1–1,5 GB con pesos en float16 (558 M de parámetros × 2 bytes ≈ 1,1 GB) más overhead de activaciones y tokenizador; en float32 se acercaría a 2,2–2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM para inferencia en float16; para entrenamiento o fine-tuning se recomienda una GPU con 16 GB o más (p. ej. RTX 4090, A100, H100) por el batch 16 y la precisión mixta.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1660, RTX 3060, RTX 4060 o superiores para inferencia; el entrenamiento completo requiere más memoria.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` (opción documentada); al ser un encoder de clasificación no es directamente compatible con vLLM o llama.cpp en su flujo habitual, pero puede servirse con TGI, TorchServe, FastAPI o como pipeline de Hugging Face. Ollama no es una opción natural para este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card indica que "para ir rápido hace falta GPU".

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el propio modelo base FacebookAI/xlm-roberta-large (558 M de parámetros, licencia MIT, multilingüe) es el punto de partida; otros encoders de tamaño similar como BERT-base o RoBERTa-base tienen menos parámetros (110–125 M) y no están ajustados específicamente para eventos TimeML en español. No se dispone de métricas comparables publicadas para estos modelos en la misma tarea y conjunto de validación.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| the-chalante/myEncoder | 558 M | no disponible | Clasificación de eventos TimeML (es) | MIT | Hugging Face |
| FacebookAI/xlm-roberta-large | 558 M | 512 tokens (arquitectura) | Modelo base multilingüe | MIT | Hugging Face |
| BERT-base / RoBERTa-base | 110–125 M | 512 tokens | Modelo base, sin ajuste TimeML | MIT / varias | Hugging Face |

## Limitaciones y advertencias

- Los hiperparámetros se eligieron con validación cruzada sobre los 165 textos, que incluyen los 33 de validación; aunque el modelo no se entrenó con ellos, la cifra de validación puede ser algo optimista.
- La evaluación usa coincidencia exacta de palabra; TempEval-3 usa una coincidencia más laxa, por lo que las cifras no son directamente comparables con las publicadas en la literatura.
- Las clases poco frecuentes (ASPECTUAL con 24 ejemplos y PERCEPTION con 11) tienen muy pocos datos y su resultado es poco fiable.
- La clase es lo difícil: STATE, OCCURRENCE e I_STATE se confunden con frecuencia, y muchos sustantivos son dudosos incluso en la anotación manual.
- Los eventos de varias palabras se marcan palabra por palabra; en el corpus casi no hay, pero en otros textos pueden aparecer y el modelo no los agrupa.
- Entrenado solo con textos periodísticos; en otros géneros (literario, técnico, conversacional) puede rendir peor.
- No es un modelo generativo: no soporta tool calling, agentes, visión ni audio; cualquier uso fuera de la clasificación de tokens no está cubierto.
- La licencia MIT permite uso comercial, pero el modelo base XLM-RoBERTa y el corpus TimeBank pueden tener sus propias condiciones que conviene revisar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la detección de eventos, especialmente en textos con vocabulario o estructura distintos a los del corpus de entrenamiento.
- Para ir rápido hace falta GPU; en CPU la inferencia puede ser lenta para volúmenes grandes de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-chalante/myEncoder
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Corpus TimeBank en español / TempEval-3: no disponible en la información proporcionada
- Cuaderno de anotación del proyecto (`cuadernos/2_anotacion.ipynb`): no disponible como enlace directo en la información proporcionada
- spaCy `es_core_news_lg`: https://spacy.io/models/es#es_core_news_lg
