# RandomArx/antielite-natural_mbert-uncased

## Resumen

`RandomArx/antielite-natural_mbert-uncased` es un conjunto de clasificadores de texto afinados a partir de `google-bert/bert-base-multilingual-uncased` para detectar discurso de anti-elitismo (`antielite`) en publicaciones de redes sociales. El modelo forma parte de una familia de experimentos de clasificación de populismo y se distribuye como un repositorio multi-run: cada subcarpeta `<training set>_s<seed>/` contiene un modelo independiente entrenado sobre un conjunto de entrenamiento distinto (todos los idiomas o uno solo) y con una semilla concreta (42-46).

La innovación metodológica declarada por el autor es el "matched-budget": todos los conjuntos de entrenamiento tienen el mismo número total de publicaciones, fijado por el idioma con menos publicaciones, y cada idioma conserva su proporción natural de ejemplos positivos. El entrenamiento y el early stopping usan solo las muestras emparejadas, mientras que la evaluación se realiza sobre el conjunto de test completo. Esto permite comparar de forma controlada el efecto del idioma de entrenamiento en el rendimiento multilingüe.

Se trata de un modelo de clasificación (no generativo), de tamaño base BERT multilingual (aproximadamente 178 millones de parámetros), pensado para investigación en ciencias sociales computacionales y análisis de discurso político. Su relevancia es metodológica: ofrece runs reproducibles con semillas múltiples para estudiar sesgos de idioma y presupuesto de datos en clasificación multilingüe de populismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingual, `google-bert/bert-base-multilingual-uncased`) |
| Parametros totales | no disponible (el modelo base BERT base multilingual tiene ~178 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos PyTorch estándar; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible en la model card; el modelo base es multilingüe (104 idiomas) y el entrenamiento cubre hasta 25 idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors / PyTorch (formato estándar de `transformers`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google-bert/bert-base-multilingual-uncased`, un encoder Transformer de tipo BERT con vocabulario multilingüe y tokenización en minúsculas. La cabeza de clasificación es `AutoModelForSequenceClassification` con dos etiquetas, donde la etiqueta 1 corresponde a `antielite`. No se documentan innovaciones arquitectónicas propias: el interés está en el protocolo de entrenamiento.

El entrenamiento sigue el esquema "matched-budget" descrito en el cuaderno `08_matched_budget_natural_anti-elite.ipynb`. Cada conjunto de entrenamiento se iguala en número total de publicaciones al del idioma con menos datos, y cada idioma mantiene su proporción natural de positivos. Se entrenan variantes con todos los idiomas (`all`) y con un único idioma (por ejemplo, `english`), cada una con semillas 42 a 46. El early stopping se calcula sobre las muestras emparejadas y la evaluación final se hace sobre el test completo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador de este tipo).

## Capacidades

- Clasificación binaria de texto: distingue publicaciones con discurso de anti-elitismo (etiqueta 1) frente a las que no lo tienen (etiqueta 0).
- Procesamiento multilingüe: el modelo base cubre 104 idiomas y el entrenamiento abarca hasta 25 idiomas según la model card.
- Análisis de discurso político y populismo en redes sociales.
- Inferencia por subcarpeta: permite seleccionar el run (idioma de entrenamiento y semilla) más adecuado para cada experimento.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador encoder puro.
- No dispone de modo "thinking", visión ni audio.

## Casos de uso

- Investigación en ciencias sociales computacionales: medir la prevalencia de retórica anti-elite en corpus multilingües de redes sociales usando el run `all_s42` como clasificador de referencia.
- Estudios de transferencia entre idiomas: comparar el rendimiento del run entrenado solo en inglés frente al run multilingüe para cuantificar la degradación por idioma.
- Análisis de robustez y reproducibilidad: usar las cinco semillas (42-46) para estimar la varianza del clasificador y reportar intervalos de confianza en publicaciones académicas.
- Monitorización de discurso político: etiquetar grandes volúmenes de publicaciones para detectar picos de retórica anti-elite durante ciclos electorales.
- Construcción de datasets etiquetados: preanotar corpus con el clasificador y revisar manualmente las predicciones de mayor confianza para acelerar el etiquetado.
- Auditoría de sesgos lingüísticos: comparar las tasas de positivos predichas por idioma para detectar desequilibrios introducidos por el presupuesto de datos emparejado.
- Filtrado de contenido en plataformas: como componente auxiliar en pipelines de moderación que requieran identificar discurso contra las élites, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB en fp32 para un modelo BERT base (~178 M de parámetros); menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4060 y superiores; también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (con `subfolder` para seleccionar el run), ONNX Runtime, TorchServe, o exportación a GGUF para llama.cpp si se convierte manualmente.
- Latencia y throughput: no disponibles en la información proporcionada; para un BERT base en GPU moderna se espera un throughput de cientos a miles de secuencias por segundo con lotes grandes, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/antielite-natural_mbert-uncased | ~178 M (base) | no disponible (base: 512) | Clasificación anti-elitismo | no disponible | Hugging Face |
| google-bert/bert-base-multilingual-uncased | ~178 M | 512 | Representaciones multilingües genéricas | Apache 2.0 | Hugging Face |
| xlm-roberta-base | ~278 M | 512 | Representaciones multilingües genéricas | MIT | Hugging Face |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | ~278 M | 512 | Análisis de sentimiento multilingüe en redes | MIT | Hugging Face |

La comparación con alternativas específicas de detección de populismo o anti-elitismo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa ni reportes de terceros.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en idiomas con pocos ejemplos de entrenamiento.
- El presupuesto emparejado reduce el número de ejemplos por idioma, lo que puede degradar el rendimiento en lenguas con muchos datos disponibles originalmente.
- Sesgos del corpus de redes sociales: el modelo puede reproducir sesgos de género, ideología o registro presentes en los datos de entrenamiento.
- Contexto limitado al del modelo base (512 tokens); publicaciones más largas se truncan.
- No se documentan los idiomas exactos cubiertos ni las métricas por idioma, lo que dificulta evaluar su idoneidad para una lengua concreta.
- Cada subcarpeta es un modelo independiente: es necesario seleccionar explícitamente el run (`subfolder`) y no se debe asumir un comportamiento único del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/antielite-natural_mbert-uncased
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-uncased
- Cuaderno de entrenamiento citado: `08_matched_budget_natural_anti-elite.ipynb` (no se proporciona URL en la información disponible)
- Paper, blog o demo: no disponible
