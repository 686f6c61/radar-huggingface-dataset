# ShahriarAILab/dclab-gliner-tables-v1

## Resumen

DCLab GLiNER Tables v1 es un modelo de clasificación binaria sobre filas de tablas, entrenado mediante ajuste fino supervisado a partir de fastino/GLiNER2.5-Decide. Lo desarrolla ShahriarAILab (DCLab) y resuelve un problema muy concreto: predecir una etiqueta sí/no para cada fila de una tabla tabular a partir de un puñado de ejemplos etiquetados (entre 10 y 200), sin necesidad de ingeniería de características ni de entrenar un modelo desde cero.

El modelo se apoya en un backbone tipo DeBERTa-v3 de aproximadamente 435 millones de parámetros (el checkpoint publicado declara 486.444.053 parámetros en safetensors) y convierte cada fila en una frase corta en inglés, con bandas cualitativas para las variables numéricas (muy bajo, bajo, medio, alto, muy alto) calculadas respecto a la distribución de la propia tabla. Sobre esa representación textual se ajusta un adaptador LoRA específico de la tabla del usuario en pocos minutos.

Es relevante porque propone un enfoque de clasificación tabular few-shot basado en modelos de lenguaje ligeros, con licencia Apache 2.0 y despliegue sencillo, aunque el propio autor advierte que es una release de investigación y que todavía no supera a un random forest en sus pruebas. La ventana de contexto efectiva es la longitud de una fila serializada, no una ventana larga de documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3) con cabeza de clasificación, ajuste fino con LoRA sobre GLiNER2.5-Decide |
| Parametros totales | 486.444.053 (checkpoint safetensors); el modelo base se describe como 435 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada es una fila serializada como frase corta |
| Tipos de cuantizacion | no disponible (safetensors en fp32/fp16 según config; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo completo) y adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de fastino/GLiNER2.5-Decide, un clasificador de texto basado en DeBERTa-v3 de unos 435 millones de parámetros, y se ajusta mediante LoRA sobre 98.898 filas procedentes de 622 tablas públicas (OpenML, Kaggle y Hugging Face). Cada fila se serializa como una frase con el formato `columna: valor (banda); ...`, donde las variables numéricas se acompañan de una etiqueta cualitativa calculada con la función `fit_bands` sobre la distribución de la columna en la tabla. El objetivo de entrenamiento es una clasificación binaria sí/no condicionada por la pregunta de la tabla.

El flujo de uso tiene dos fases: una primera fase ya realizada por el autor (entrenamiento multi-tabla para que el modelo aprenda a leer filas en general) y una segunda fase obligatoria en la que el usuario entrena un pequeño adaptador LoRA (unos pocos millones de pesos) sobre entre 10 y 200 filas etiquetadas de su propia tabla. El repositorio incluye `table_text.py` con las funciones de serialización y los hiperparámetros de ajuste (`TUNING_SETTINGS`), así como `training_tables.csv` con las 622 tablas de entrenamiento y sus licencias. No se documentan detalles sobre RLHF, DPO ni decodificación especulativa; el modelo no es generativo, sino un clasificador.

## Capacidades

- Clasificación binaria de filas de tablas (sí/no, 1/0, true/false o cualquier par de valores) a partir de ejemplos etiquetados.
- Aprendizaje few-shot: funciona con entre 10 y 200 filas etiquetadas por tabla.
- Serialización automática de filas con bandas cualitativas para variables numéricas, lo que permite manejar rangos heterogéneos entre tablas.
- Soporte de columnas categóricas y numéricas mixtas dentro de la misma tabla.
- Adaptación por tabla mediante LoRA: el modelo base no se modifica, solo se entrena un adaptador ligero.
- Capacidad de comparación interna con un random forest entrenado sobre las mismas filas, integrada en el notebook de demostración.
- Entrada de datos en CSV, TSV, Excel (.xlsx), Parquet, JSON y JSON Lines a través del flujo de demostración.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Predicción de churn en tablas de clientes: se etiquetan 50 filas históricas con la columna de baja y el modelo puntúa el resto de la cartera, útil cuando no hay pipeline de features ni tiempo para entrenar un gradient boosting.
- Scoring de leads en CRM: con una columna de conversión histórica y unas decenas de ejemplos, el modelo asigna probabilidad de conversión al resto de contactos directamente desde el export de la herramienta.
- Triaje de tickets de soporte: clasificar filas de un registro de incidencias (prioridad alta/baja) a partir de columnas como texto del ticket, canal y antigüedad, sin construir un pipeline NLP ad hoc.
- Detección de fraude o anomalías en registros transaccionales: etiquetar manualmente unas pocas filas sospechosas y aplicar el modelo al resto de la tabla para priorizar la revisión humana.
- Enriquecimiento de catálogos de producto: marcar filas como "destacado" o "no destacado" a partir de atributos de precio, categoría y stock, con aprendizaje a partir de una muestra pequeña.
- Validación de datos en pipelines ETL: clasificar registros como válidos o inválidos según reglas implícitas aprendidas de ejemplos, como paso de control de calidad antes de cargar en el almacén.
- Investigación académica sobre clasificación tabular few-shot: el modelo sirve como baseline reproducible con licencia Apache 2.0 y pesos abiertos para comparar contra árboles de decisión y modelos tabulares neuronales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificación tabular few-shot con 50 filas etiquetadas | 55 tablas públicas no vistas (OpenML, Kaggle, Hugging Face), `dclab-55-tables` | ROC-AUC medio | 0,740 |
| Clasificación tabular few-shot con 50 filas etiquetadas | 55 tablas públicas no vistas (OpenML, Kaggle, Hugging Face), `dclab-55-tables` | PR-AUC medio | 0,606 |

El autor indica que un random forest obtiene una puntuación ligeramente superior en sus pruebas, aunque no se publican los valores concretos del random forest en la información disponible. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ronda los 486 M de parámetros; en fp32 ocupa aproximadamente 1,9 GB de pesos y en fp16 alrededor de 1 GB, más el adaptador LoRA (unos pocos millones de pesos) y el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente para inferencia y para el ajuste LoRA de pocas filas; una RTX 3060, RTX 4060 o superior resulta holgada. Para entrenamiento del adaptador con lotes mayores, una RTX 4090 o A100 acelera el proceso, aunque no es necesario.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU para inferencia con latencia aceptable en tablas de tamaño moderado.
- Opciones de despliegue: la librería `gliner2` con `peft` para cargar el adaptador; el notebook de Colab funciona en GPU gratuita. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es generativo.
- Latencia y throughput: no disponibles de forma oficial; el ajuste LoRA sobre 50 filas se describe como "unos minutos" en GPU de Colab, y la inferencia por fila es del orden de milisegundos en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCLab GLiNER Tables v1 | 486 M | no disponible (fila serializada) | Clasificación tabular few-shot con LoRA por tabla | Apache 2.0 | Hugging Face |
| fastino/GLiNER2.5-Decide (modelo base) | ~435 M | no disponible | Clasificador de texto zero/few-shot | no disponible en la información | Hugging Face |
| Random forest (scikit-learn) | no aplica | no aplica | Árboles de decisión sobre features tabulares | BSD | scikit-learn |
| XGBoost / LightGBM | no aplica | no aplica | Gradient boosting sobre features tabulares | Apache 2.0 / MIT | Repositorios oficiales |

El autor sitúa el random forest por encima de este modelo en su propia evaluación, lo que conviene tener en cuenta al elegir entre un enfoque clásico y este clasificador neuronal. No se dispone de comparativas publicadas frente a otros modelos tabulares neuronales en la información proporcionada.

## Limitaciones y advertencias

- El propio autor califica la release como de investigación y advierte que no supera a un random forest en sus pruebas.
- Requiere una fase obligatoria de ajuste LoRA por tabla; no funciona como clasificador zero-shot directo sobre una tabla nueva.
- Solo soporta inglés: la serialización de filas y el entrenamiento están en inglés, por lo que tablas con texto en otros idiomas pueden degradar el rendimiento.
- Está diseñado para clasificación binaria; para problemas multiclase hay que reformular la pregunta como "¿es la clase X?" y ejecutar el modelo varias veces.
- La calidad depende críticamente de la serialización de filas y del cálculo de bandas numéricas; tablas con distribuciones muy sesgadas o columnas de texto libre largo pueden verse penalizadas.
- Riesgo de sobreajuste con pocas filas etiquetadas (10-20) y de alucinación en el sentido de asignar probabilidades poco calibradas fuera de la distribución de entrenamiento.
- No hay datos publicados sobre sesgos demográficos ni sobre calibración de probabilidades; conviene validar en el dominio concreto antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de las 622 tablas de entrenamiento deben revisarse en `training_tables.csv` si se redistribuye el modelo.
- No soporta tool calling, agentes, visión ni generación de texto; no debe confundirse con un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShahriarAILab/dclab-gliner-tables-v1
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-Decide
- Paper GLiNER2 (arXiv:2507.18546): https://arxiv.org/abs/2507.18546
- Notebook de demostración en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/ShahriarAILab/dclab-gliner-tables-v1/blob/main/demo.ipynb
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
