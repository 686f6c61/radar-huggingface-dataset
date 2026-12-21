# vivtrea/xlmr-large-uk-persuasion-detection-pl-translated

## Resumen

`vivtrea/xlmr-large-uk-persuasion-detection-pl-translated` es un modelo de clasificación de texto basado en `FacebookAI/xlm-roberta-large` (559,9 millones de parámetros) ajustado para la detección binaria de técnicas de persuasión en frases parlamentarias en ucraniano. El modelo responde a una pregunta concreta: si una oración contiene al menos una de las 25 técnicas de persuasión definidas en la taxonomía de la tarea compartida SlavicNLP 2025 (Subtask 1), adaptada al ucraniano.

Lo desarrollan Andrii Hovorov, Iryna Svyrydenko y Roman Pempus en el marco del proyecto de curso UCU NLP 2026 "Detecting and Classifying Persuasion Techniques in Ukrainian Parliamentary Texts". La particularidad metodológica es que se entrenó sobre 2.236 fragmentos parlamentarios polacos con etiquetas humanas (procedentes de `SlavicNLP/SlavicPersuasionTechniques`) traducidos automáticamente al ucraniano con el LLM Lapa (`lapa-llm/lapa-v0.1.3-instruct`, 4 bits, decodificación greedy), usando únicamente el texto ucraniano resultante.

Es relevante porque aborda un problema con escasez de datos anotados en ucraniano (detección de propaganda y persuasión en discurso parlamentario real) mediante transferencia desde polaco, y porque publica de forma transparente una degradación importante de rendimiento al pasar de texto traducido a discurso real de la Verkhovna Rada (F1 de 0,807 a 0,567), lo que lo convierte en un caso de estudio útil sobre los límites de la traducción automática como estrategia de aumento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, base `FacebookAI/xlm-roberta-large`) |
| Parametros totales | 559.892.482 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el entrenamiento se hizo en fp32) |
| Idiomas soportados | Ucraniano (`uk`) como idioma objetivo; el modelo base XLM-RoBERTa es multilingüe (100 idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 2,3 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación de secuencias sobre `xlm-roberta-large`, un encoder transformer con 559,9 millones de parámetros y vocabulario SentencePiece multilingüe. La cabeza de clasificación produce dos etiquetas: `0 = neutral` y `1 = persuasive`; las puntuaciones publicadas usan argmax con umbral 0,5 sobre P(persuasive).

Los datos de entrenamiento provienen de `data/PL/train.csv` del repositorio `SlavicNLP/SlavicPersuasionTechniques` (Piskorski et al., LREC 2026): 2.809 fragmentos parlamentarios polacos, mayoritariamente de una sola oración, de los cuales 1.496 contienen al menos una técnica. Se tomó una submuestra estratificada de 2.236 filas (`random_state=42`, tamaño idéntico para todas las fuentes de entrenamiento del proyecto), dividida 90/10 de forma estratificada en 2.012 filas de entrenamiento y 224 de validación. La etiqueta es 1 si el fragmento contiene cualquiera de las 25 técnicas de la taxonomía, y 0 en caso contrario.

Hiperparámetros: longitud máxima 256, learning rate 1,5e-5, batch size 8 con acumulación de gradiente 2, 4 épocas, selección de la mejor época por F1 de validación (época 2, F1 de validación 0,825). El entrenamiento se ejecutó en fp32 sobre una Kaggle T4; con fp16 el modelo large colapsó a una única clase en esta submuestra, un detalle técnico relevante para quien quiera reproducirlo.

## Capacidades

- Clasificación binaria de texto: determina si una oración contiene al menos una técnica de persuasión (`persuasive`) o no (`neutral`).
- Detección a nivel de oración sobre texto en ucraniano, orientada a discurso parlamentario y político.
- Funciona sobre texto traducido automáticamente desde polaco con calidad razonable (F1 0,807 en el conjunto de test polaco traducido).
- Integración directa con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference / endpoints compatibles (según los tags del Hub).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un clasificador encoder puro.
- Capacidad multilingüe potencial heredada del modelo base, pero no evaluada ni declarada por el autor más allá del ucraniano.

## Casos de uso

- Monitorización de debates parlamentarios: procesar transcripciones de la Verkhovna Rada oración a oración para marcar fragmentos con carga persuasiva y generar índices de intensidad retórica por sesión o por intervención. Adecuado por su velocidad de inferencia en encoder y su ventana de 256 tokens, suficiente para oraciones.
- Investigación en comunicación política: cuantificar la prevalencia de técnicas de persuasión en corpus ucranianos comparando periodos, partidos o ponentes, usando las probabilidades como señal continua en lugar de solo la etiqueta binaria.
- Filtrado previo en pipelines de análisis más finos: usar el modelo como primera etapa para seleccionar oraciones candidatas antes de aplicar un clasificador multi-etiqueta de las 25 técnicas concretas, reduciendo el coste computacional del segundo modelo.
- Detección de propaganda en medios y redes: aplicar el clasificador a titulares y comentarios en ucraniano para alertar de contenido con estrategias persuasivas, siempre con revisión humana dado el sesgo hacia recall del modelo.
- Anotación asistida (active learning): preetiquetar grandes volúmenes de texto ucraniano para que anotadores humanos corrijan solo los casos dudosos, aprovechando la alta recall (0,896 en test traducido) para no dejar pasar positivos.
- Evaluación de calidad de traducción automática: comparar las predicciones del modelo sobre el mismo texto original en polaco y su traducción al ucraniano para medir cuánto degrada la traducción la señal persuasiva, un uso metodológico derivado del diseño del propio modelo.
- Docencia y reproducibilidad: el proyecto incluye notebooks y un Space de demostración, por lo que sirve como ejemplo completo de fine-tuning de XLM-R en un entorno de recursos limitados (Kaggle T4).

## Benchmarks y rendimiento

Resultados publicados por el autor. Conjunto de test polaco (460 oraciones, 222 persuasivas, etiquetas humanas, traducidas al ucraniano con Lapa):

| Accuracy | Precision | Recall | F1 | Macro F1 |
|---|---|---|---|---|
| 0,794 | 0,734 | 0,896 | 0,807 | 0,792 |

Mismo modelo evaluado en los tres conjuntos de test del proyecto (`evaluation/evaluate_demo_models.ipynb`):

| Conjunto de test | Precision | Recall | F1 | Macro F1 |
|---|---|---|---|---|
| Test polaco traducido (460) | 0,734 | 0,896 | 0,807 | 0,792 |
| ParlaMint-UA gold, discurso real de la Verkhovna Rada, 2 anotadores con adjudicación (150) | 0,439 | 0,800 | 0,567 | 0,625 |
| Corpus de persuasión UA, documentos reservados (345) | 0,459 | 0,764 | 0,573 | 0,629 |

Validación durante el entrenamiento: F1 de 0,825 en la época 2 (224 filas). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB de pesos más overhead de activaciones; en fp16/bf16 bajaría a unos 1,2 GB, aunque el autor advierte que fp16 provocó colapso durante el entrenamiento (no necesariamente en inferencia).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; el propio autor entrenó en una Kaggle T4 (16 GB) en fp32.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para lotes pequeños, dado el tamaño del modelo.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles del Hub, y exportación a ONNX no documentada en la información disponible.
- Latencia y throughput: no disponibles. Al ser un encoder de 559 M de parámetros con secuencias de 256 tokens, el throughput esperado es alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay comparativas publicadas por el autor. Como referencia estructural, se comparan alternativas de la misma categoría (clasificación de persuasión en textos eslavos o clasificadores basados en XLM-R):

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`vivtrea/xlmr-large-uk-persuasion-detection-pl-translated`) | 559,9 M | 256 tokens | F1 0,807 en test polaco traducido; 0,567 en ParlaMint-UA real | No disponible | Hugging Face, 58 descargas |
| `FacebookAI/xlm-roberta-large` (modelo base) | 559,9 M | 512 tokens nativos | No es clasificador de persuasión; requiere fine-tuning | MIT (según el modelo base) | Hugging Face |
| Clasificadores del shared task SlavicNLP 2025 sobre polaco original | No disponible | Nivel de párrafo | F1 en torno a 0,90 en polaco (según cita del autor) | No disponible | Repositorio `SlavicNLP/SlavicPersuasionTechniques` |
| `vivtrea/parlamint-ua-persuasion` (dataset del mismo proyecto) | No aplica (dataset) | No aplica | No aplica | No disponible | Hugging Face Datasets |

La comparación con los sistemas del shared task no es directa: aquellos operan a nivel de párrafo sobre polaco original, mientras que este modelo opera a nivel de oración sobre texto traducido.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente sobre texto traducido: en discurso parlamentario ucraniano real el F1 cae a aproximadamente 0,57, frente a 0,807 en el test traducido. La brecha de dominio es el principal riesgo en producción.
- El modelo favorece la recall: predice "persuasive" para el 59 % de las oraciones del test polaco cuando las etiquetas gold marcan el 48 %, y con más frecuencia aún sobre texto ucraniano real. La precisión baja (0,439 en ParlaMint-UA) implica muchos falsos positivos.
- Funciona a nivel de oración y sin contexto: no puede resolver casos que dependen de oraciones anteriores o posteriores.
- Los resultados del shared task (F1 ~0,90 en polaco) son a nivel de párrafo y sobre polaco original, y no son comparables con los de este modelo.
- El acuerdo interanotador humano en ucraniano es moderado (kappa de Cohen 0,43 entre los dos anotadores del proyecto para detección), lo que limita el techo alcanzable por cualquier modelo en ese conjunto.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El colapso observado en fp16 durante el entrenamiento sugiere cautela al convertir los pesos a precisión reducida sin validar el comportamiento.
- Sesgos conocidos: no documentados explícitamente; cabe esperar los sesgos del corpus parlamentario polaco de origen y de la traducción automática con Lapa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/xlmr-large-uk-persuasion-detection-pl-translated
- Código del proyecto: https://github.com/vivtrea/2026_NLP_Course_Project_Detecting_Persuasion_UKRParlTexts (notebook `detection/detection_pl_translated_2236.ipynb`)
- Demo (Space, modelo A): https://huggingface.co/spaces/vivtrea/persuasion-detection-uk
- Dataset ParlaMint-UA persuasion: https://huggingface.co/datasets/vivtrea/parlamint-ua-persuasion
- Corpus Slavic Persuasion Techniques: https://github.com/SlavicNLP/SlavicPersuasionTechniques
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo de traducción Lapa: https://huggingface.co/lapa-llm/lapa-v0.1.3-instruct
- Referencia: Piskorski et al. (2026), "A Corpus of Persuasion Techniques in Slavic Languages", LREC 2026 (sin URL directa en la información disponible)
