# saniaanwar/druglink-pubmedbert

## Resumen

DrugLink-PubMedBERT es un modelo de clasificación de texto derivado de la familia BERT, publicado en Hugging Face por el usuario saniaanwar bajo el identificador `saniaanwar/druglink-pubmedbert`. Por el nombre se infiere que se trata de un ajuste fino de PubMedBERT orientado a tareas de vinculación de fármacos (drug linking) en el dominio biomédico, aunque la model card no confirma explícitamente ni la tarea exacta ni el conjunto de datos de entrenamiento.

El modelo tiene 109.489.157 parámetros, lo que coincide con la arquitectura base de BERT-base (encoder transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención). El repositorio ocupa 0,4 GB y los pesos están en formato safetensors. Se distribuye a través de la librería transformers y es compatible con text-embeddings-inference y endpoints de Hugging Face.

La relevancia de esta ficha es limitada: el modelo no tiene descargas ni likes, la model card está generada automáticamente y no contiene información sustantiva sobre datos, entrenamiento, evaluación o licencia. Cualquier uso en producción requiere validación empírica previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (presumiblemente PubMedBERT-base) |
| Parametros totales | 109.489.157 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los modelos BERT-base suelen limitarse a 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible (PubMedBERT se entrena sobre literatura biomédica en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT con 109,5 millones de parámetros, coherente con la configuración BERT-base (12 capas, 768 de dimensión oculta, 12 cabezas de atención, vocabulario de aproximadamente 30.000 tokens). El prefijo "PubMedBERT" del nombre sugiere que el punto de partida es el modelo PubMedBERT de Microsoft, preentrenado desde cero sobre resúmenes y textos completos de PubMed, aunque esto no está confirmado en la información disponible.

No hay datos sobre el corpus de ajuste fino, el número de ejemplos, la composición del dataset, hiperparámetros, régimen de precisión ni si se aplicaron técnicas de regularización o destilación. La model card es la plantilla automática de Hugging Face y todos los campos relevantes aparecen como "[More Information Needed]". Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto: la pipeline declarada es `text-classification`, por lo que el modelo devuelve etiquetas y puntuaciones para una secuencia de entrada.
- Dominio biomédico: por el nombre y la base PubMedBERT, se espera que maneje terminología farmacológica y biomédica en inglés, aunque no está verificado.
- Vinculación de fármacos (drug linking): capacidad inferida del nombre del modelo, no documentada.
- Generación de texto: no soportada (es un encoder, no un modelo causal).
- Tool calling / function calling: no soportada.
- Razonamiento multi-paso o agentes: no soportado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Normalización de entidades farmacológicas en textos clínicos: dado un fragmento de historia clínica o resumen de PubMed, el modelo podría clasificar o etiquetar menciones de fármacos para mapearlas a un vocabulario controlado. Requiere validación previa porque la tarea exacta no está documentada.
- Extracción de relaciones fármaco-enfermedad en pipelines de farmacovigilancia: como clasificador dentro de un sistema mayor que detecte asociaciones en literatura científica.
- Enriquecimiento de bases de datos de ensayos clínicos: clasificación de resúmenes de ClinicalTrials.gov para etiquetar intervenciones farmacológicas.
- Filtrado de literatura en revisiones sistemáticas: clasificación binaria o multietiqueta de abstracts para priorizar candidatos relevantes.
- Análisis de informes de reacciones adversas: clasificación de notas de farmacovigilancia para su triaje automático.
- Preetiquetado en anotación humana: uso como modelo de sugerencia para acelerar el etiquetado de corpus biomédicos por anotadores expertos.
- Búsqueda semántica biomédica: extracción de embeddings de frase (CLS o mean pooling) para indexar documentos farmacológicos, aunque no está confirmado que el ajuste preserve calidad de representación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB (109,5 M parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4, T4, RTX 3090/4090 funcionan sin problema.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, e incluso iGPU con suficiente memoria compartida).
- Despliegue: transformers con pipeline `text-classification`, text-embeddings-inference (según los tags), endpoints de Hugging Face. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles. Para un BERT-base en GPU moderna se espera del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saniaanwar/druglink-pubmedbert | 109,5 M | no disponible | text-classification | no disponible | Hugging Face |
| microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext | 109,5 M | 512 tokens | encoder base (MLM) | MIT | Hugging Face |
| dmis-lab/biobert-base-cased-v1.1 | 108 M | 512 tokens | encoder base (MLM) | Apache 2.0 | Hugging Face |
| allenai/scibert_scivocab_uncased | 110 M | 512 tokens | encoder base (MLM) | Apache 2.0 | Hugging Face |

La comparación es aproximada: los tres modelos de referencia son encoders base sin ajuste para clasificación, mientras que DrugLink-PubMedBERT parece ser un ajuste fino. No hay datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto, lo que impide evaluar su calidad y adecuación.
- Licencia no especificada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir el riesgo legal.
- Sin descargas ni validación comunitaria: no hay evidencia de que el modelo funcione correctamente en la tarea que sugiere su nombre.
- Riesgo de alucinación y clasificación errónea: sin benchmarks publicados no se puede estimar la precisión, el recall ni la calibración de las probabilidades.
- Sesgos potenciales: si se ha ajustado sobre un subconjunto de PubMed, heredará los sesgos de la literatura biomédica publicada (infrarrepresentación de enfermedades raras, sesgo geográfico y de género en estudios clínicos).
- Limitación de idioma: probablemente entrenado solo en inglés, sin soporte documentado para castellano.
- Longitud de contexto: si sigue la configuración estándar de BERT, se limita a 512 tokens, insuficiente para documentos completos.
- Sin cuantizaciones publicadas: el despliegue en entornos con recursos muy limitados requiere conversión manual.
- Fecha de creación futura (2026-12-14): el timestamp del Hub es anómalo, lo que sugiere metadatos poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saniaanwar/druglink-pubmedbert
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales específicos de este modelo.
