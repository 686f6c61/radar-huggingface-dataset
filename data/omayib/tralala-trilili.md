# omayib/tralala-trilili

## Resumen

Tralala-Trilili es un clasificador de texto que predice el nivel de popularidad de una letra de canción en indonesio a partir de su contenido textual. Lo desarrolla el usuario omayib y se distribuye bajo licencia MIT. El modelo no es una red neuronal ni un transformer: es un `Pipeline` de scikit-learn que combina vectorización TF-IDF con regresión logística, serializado con joblib. Su función es asignar a cada letra una de tres categorías (Kurang, Cukup, Sangat populer) junto con las probabilidades asociadas mediante `predict_proba`.

El problema que aborda es la estimación de viralidad musical a partir únicamente del texto de la letra, usando como señal de entrenamiento los datos históricos del chart diario de Spotify Indonesia publicados en kworb.net. Es relevante como ejemplo de enfoque ligero y reproducible: el modelo entero ocupa menos de 50 MB de RAM, se ejecuta solo en CPU y se reentrena y valida de forma automática mediante un pipeline diario con una puerta de validación que compara el candidato contra la versión en producción.

El conjunto de datos contiene 1.269 canciones únicas en indonesio (1.024 de entrenamiento y 245 de test dorado), con letras obtenidas de LRCLIB. El rendimiento es modesto: accuracy de 0,482 y macro-F1 de 0,442 en el conjunto de test, ligeramente por debajo del baseline de clase mayoritaria en accuracy (0,498) pero claramente superior en macro-F1 (0,222). No hay información sobre longitud de contexto ni sobre cuantización, ya que no aplica a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: TF-IDF (tf sublineal) + regresion logistica con `class_weight="balanced"` |
| Parametros totales | no disponible (modelo lineal disperso; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TF-IDF sobre el documento completo de la letra, sin ventana fija documentada) |
| Tipos de cuantizacion | no aplica (pesos serializados en joblib) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | joblib (`virality_model.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un `Pipeline` de scikit-learn con dos etapas: un vectorizador TF-IDF con frecuencia de término sublineal y un clasificador de regresión logística con ponderación de clases balanceada. El autor indica que este diseño se seleccionó tras comparar siete métodos, incluidos SVM con SMOTE y fine-tuning de IndoBERT, optando por el modelo con calidad equivalente pero que se mantiene ligero en CPU. El preprocesado de entrada se realiza con `src/text_utils.clean_lyrics`, que aplica minúsculas, elimina puntuación y retira marcadores de verso, estribillo y créditos.

El entrenamiento usa 1.024 canciones y la evaluación se hace sobre un conjunto de test dorado de 245 canciones, seleccionado de forma determinista mediante hash de (artista, título) para que nunca se use en el entrenamiento de ninguna versión. La etiqueta de popularidad se define como el total de streams dividido entre el número de días en el chart diario de Spotify Indonesia, discretizado por cuartiles con umbrales de 13.895 y 186.969 streams/día. No se documenta uso de RLHF ni de DPO, algo esperable en un modelo lineal. El linaje incluye el commit de código `5d100fabd04bc038d8f079528b17a94525791e72` y la revisión del dataset en Hugging Face `fe8acbe789e493a69fab04494890b63ac56cb902`, con fecha de entrenamiento 2026-12-12.

## Capacidades

- Clasificación de texto multietiqueta de tres clases (Kurang, Cukup, Sangat populer) sobre letras de canciones en indonesio.
- Salida de probabilidades por clase mediante `predict_proba`, con orden `[Kurang, Cukup, Sangat populer]`.
- Preprocesado de texto integrado para limpiar letras (minúsculas, sin puntuación, sin marcadores estructurales).
- Inferencia exclusiva en CPU con menos de 50 MB de RAM.
- Reentrenamiento y validación automatizados mediante pipeline diario con puerta de validación (tolerancia de -0,02 en F1 respecto a producción).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al indonesio; no se documenta soporte para otros idiomas.

## Casos de uso

- Clasificación por lotes de catálogos de letras: dado un conjunto de letras en indonesio ya limpiadas, el modelo devuelve la probabilidad de cada nivel de popularidad, útil para priorizar revisiones editoriales en plataformas musicales o sellos discográficos.
- Filtro previo en pipelines de recomendación: usar la probabilidad de "Sangat populer" como señal adicional de texto junto a metadatos de artista y promoción, sin coste de GPU y con latencia de milisegundos en CPU.
- Análisis exploratorio de tendencias líricas: procesar lotes de letras nuevas y comparar la distribución de probabilidades con la del conjunto histórico para detectar cambios en el estilo asociado a la popularidad.
- Prototipado rápido en entornos sin GPU: al ejecutarse con menos de 50 MB de RAM y solo CPU, sirve para validar hipótesis de producto en portátiles o contenedores pequeños antes de invertir en modelos mayores como IndoBERT.
- Componente de una aplicación Streamlit: el autor lo usa en la app Tralala-Trilili, de modo que puede integrarse como backend de clasificación en tiempo real para demostraciones o herramientas internas.
- Monitorización de deriva de datos: el pipeline diario reentrena y valida contra el test dorado, por lo que el modelo sirve como referencia para detectar cuándo la señal textual deja de correlacionar con la popularidad observada.
- Docencia y reproducción de experimentos: al ser un pipeline de scikit-learn con linaje documentado (commit y revisión de dataset), es adecuado para enseñar flujos de validación y comparación de modelos con presupuesto mínimo.

## Benchmarks y rendimiento

Resultados en el conjunto de test dorado (245 canciones) según la model card:

| Modelo | CV macro-F1 | Accuracy | Balanced acc | Macro-P | Macro-R | Macro-F1 |
|---|---|---|---|---|---|---|
| TF-IDF + LogReg (class_weight) | 0,468 | 0,482 | 0,440 | 0,447 | 0,440 | 0,442 |
| Baseline clase mayoritaria | — | 0,498 | 0,333 | 0,166 | 0,333 | 0,222 |

La puerta de validación registra `passed: true` con motivo "F1 +0,000 vs produccion (tolerancia -0,02)" y `n_test: 245`, con métricas idénticas entre candidato y producción (accuracy 0,4816, balanced accuracy 0,4403, precision 0,4471, recall 0,4403, F1 0,4417). No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU.
- RAM: menos de 50 MB según la model card.
- GPU recomendadas: no aplica; cualquier CPU sirve.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y contenedores pequeños.
- Opciones de despliegue: carga directa con `joblib.load` y `hf_hub_download` de `huggingface_hub`; integrable en servicios Python, Streamlit o funciones serverless.
- Latencia y throughput: no documentados de forma explícita; por la naturaleza del modelo (TF-IDF + regresión logística) se espera latencia de milisegundos por documento en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tralala-Trilili | TF-IDF + regresion logistica (sklearn) | no disponible (repo 0,1 GB) | no disponible | accuracy 0,482, macro-F1 0,442 en test propio | MIT | Hugging Face |
| IndoBERT (fine-tuning mencionado por el autor) | Transformer BERT en indonesio | no disponible en la informacion | no disponible | comparado en el benchmark interno del autor, sin cifras publicadas | no disponible en la informacion | Hugging Face |
| SVM + SMOTE (mencionado por el autor) | SVM clasico | no disponible | no aplica | comparado en el benchmark interno del autor, sin cifras publicadas | no disponible en la informacion | no disponible |

El autor indica que comparó siete métodos, incluidos SVM con SMOTE e IndoBERT, y eligió este por ofrecer calidad equivalente con menor coste computacional, pero no se detallan los resultados numéricos de esos competidores en la información disponible.

## Limitaciones y advertencias

- Rendimiento modesto: accuracy de 0,482 queda por debajo del baseline de clase mayoritaria (0,498); la mejora se concentra en macro-F1 y balanced accuracy.
- La señal de popularidad extraíble solo de la letra es moderada: artista, promoción, arreglos y tendencias en redes sociales influyen mucho y no están en el texto.
- Sesgo de supervivencia: los datos solo cubren canciones que entraron en el chart diario de Spotify Indonesia, de modo que el modelo no representa canciones que nunca llegaron a él.
- La precisión cae para artistas no presentes en los datos de entrenamiento.
- Solo soporta indonesio; no hay validación para otros idiomas ni para letras con mezcla de lenguas.
- No es un modelo generativo: no produce texto, no razona y no soporta herramientas ni agentes.
- Uso comercial permitido por la licencia MIT, pero el autor advierte que los resultados deben tomarse como indicación, no como certeza.
- El modelo se reentrena automáticamente; conviene fijar la revisión concreta del repositorio para reproducibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omayib/tralala-trilili
- Fuente de datos del chart diario de Spotify Indonesia: https://kworb.net/spotify/country/id_daily_totals.html
- Base de datos de letras LRCLIB: https://lrclib.net
- Paper de referencia (Lubis & Huda, 2025, JAIC): http://jurnal.polibatam.ac.id/index.php/JAIC
