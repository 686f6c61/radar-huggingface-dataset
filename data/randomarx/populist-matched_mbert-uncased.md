# RandomArx/populist-matched_mbert-uncased

## Resumen

RandomArx/populist-matched_mbert-uncased es un clasificador binario de texto especializado en detectar discurso populista (`populist` frente a no populista). Se construye mediante fine-tuning del modelo multilingue google-bert/bert-base-multilingual-uncased, un transformer encoder de tipo BERT con 178 millones de parametros y cobertura de 104 idiomas en su preentrenamiento original. El autor es RandomArx, un perfil individual sin trayectoria institucional documentada en la informacion disponible.

La particularidad del modelo es su estrategia de "presupuesto equilibrado" (matched budget): cada conjunto de entrenamiento, tanto el multilingue `all` como cada uno de los 25 idiomas individuales, contiene exactamente el mismo numero de publicaciones positivas y negativas, tomando como tamano el maximo que cada idioma puede aportar. El entrenamiento y la parada temprana usan unicamente esas muestras equilibradas, mientras que la evaluacion se realiza sobre el conjunto de test completo sin remuestrear.

El repositorio no contiene un unico modelo, sino una coleccion de fine-tunes organizados en subcarpetas con el patron `<conjunto_de_entrenamiento>_s<semilla>/`, donde el conjunto es `all` o un idioma concreto y la semilla varia entre 42 y 46. Cada subcarpeta incluye su propio README con la tasa de aprendizaje y detalles del run. Es un modelo de investigacion, sin descargas ni likes en el momento de la consulta, orientado a experimentos de clasificacion politica multilingue mas que a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingue, google-bert/bert-base-multilingual-uncased) |
| Parametros totales | 178 millones (heredados de bert-base-multilingual-uncased) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT base) |
| Tipos de cuantizacion | no disponible en la model card; al ser un BERT base es compatible con cuantizacion dinamica de PyTorch y con formatos GGUF/ONNX generados por el usuario |
| Idiomas soportados | 25 idiomas en el entrenamiento segun la model card (lista no detallada); el modelo base cubre 104 idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors/PyTorch (formato estandar de transformers; no se especifica en la model card) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion de secuencias sobre bert-base-multilingual-uncased, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con un vocabulario multilingue compartido. La cabeza de clasificacion es la estandar de `AutoModelForSequenceClassification` con dos etiquetas, donde la etiqueta 1 corresponde a `populist`. El preentrenamiento original de BERT multilingue usa enmascaramiento de tokens (MLM) y prediccion de siguiente frase (NSP) sobre texto multilingue; la model card no aporta detalles adicionales sobre el corpus de preentrenamiento.

El entrenamiento del fine-tuning sigue el protocolo de "presupuesto equilibrado" descrito en el cuaderno `05_matched_budget.ipynb`: para cada uno de los 25 idiomas y para el conjunto agregado `all`, se selecciona un numero identico de ejemplos positivos y negativos, fijado por el maximo que el idioma con menos datos puede aportar. La parada temprana se calcula solo sobre las muestras equilibradas, pero la evaluacion final se hace sobre el conjunto de test completo, lo que evita el sesgo de evaluar sobre datos remuestreados. Se generan cinco semillas (42 a 46) por cada configuracion de entrenamiento, lo que permite medir la varianza entre ejecuciones. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un clasificador encoder.

## Capacidades

- Clasificacion binaria de texto: distingue discurso populista de no populista en publicaciones cortas y medias.
- Multilingue: entrenado sobre 25 idiomas, con el modelo base cubriendo 104; util para estudios comparados entre lenguas.
- Robustez por ensamblado de semillas: cinco semillas por configuracion permiten promediar predicciones y estimar incertidumbre.
- Evaluacion controlada: el protocolo de presupuesto equilibrado facilita comparaciones justas entre idiomas con distinta disponibilidad de datos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- No es un modelo generativo: solo devuelve logits de clasificacion.

## Casos de uso

- Monitorizacion de discurso politico en redes sociales: el modelo puede clasificar publicaciones de candidatos y partidos en varios idiomas para detectar retorica populista, aprovechando el entrenamiento multilingue y la ventana de 512 tokens.
- Investigacion academica comparada: los 25 idiomas y las cinco semillas por configuracion permiten estudios cross-lingue con control de varianza, algo poco habitual en clasificadores de un solo run.
- Moderacion de contenido editorial: como senal auxiliar para revisar columnas de opinion o comentarios, con la etiqueta 1 indicando posible populismo y revision humana posterior.
- Analisis de corpus historicos: clasificacion de discursos parlamentarios o prensa antigua una vez tokenizados, ya que BERT multilingue tolera texto sin normalizar y el limite de 512 tokens cubre parrafos completos.
- Construccion de datasets etiquetados: el modelo puede preetiquetar grandes volumenes de texto para revision manual, reduciendo el coste de anotacion en estudios de ciencias politicas.
- Deteccion de campanas coordinadas: combinado con metadatos de cuentas, la salida del clasificador ayuda a priorizar cuentas con alta densidad de mensajes populistas para analisis forense.
- Baseline en competiciones o benchmarks de NLP politico: al estar construido sobre un BERT base estandar, sirve como referencia reproducible frente a modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni comparaciones con otros clasificadores de populismo.

## Requisitos de hardware

- VRAM estimada: en fp32, aproximadamente 0,7 GB para los pesos (178 M parametros); en fp16, unos 0,35 GB. Con activaciones y batch pequeno, cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM, e incluso en CPU con throughput aceptable para clasificacion.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`, ONNX Runtime, TorchScript, o exportacion a GGUF para llama.cpp/Ollama (aunque estos ultimos estan mas orientados a generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada; en una RTX 4090 se puede esperar un throughput de miles de secuencias cortas por segundo, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/populist-matched_mbert-uncased | 178 M | 512 | Clasificacion de populismo, 25 idiomas | no disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-multilingual-uncased | 178 M | 512 | Modelo base multilingue (MLM/NSP) | Apache 2.0 | Hugging Face, ampliamente usado |
| xlm-roberta-base | 278 M | 512 | Modelo base multilingue (100 idiomas) | MIT | Hugging Face, muy usado |
| cardiffnlp/twitter-xlm-roberta-base | 278 M | 512 | Clasificacion de sentimiento multilingue en redes | MIT | Hugging Face |

La comparacion con modelos especificos de deteccion de populismo no esta disponible en la informacion proporcionada. Frente a los modelos base, la ventaja de este fine-tune es la tarea concreta y el protocolo de evaluacion controlado; la desventaja es la ausencia de licencia declarada y de metricas publicadas, lo que limita su adopcion en produccion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el modelo base es Apache 2.0, pero el fine-tune no declara terminos.
- Sin metricas publicadas: no hay F1, precision ni recall reportados, por lo que no se puede evaluar su calidad objetiva frente a alternativas.
- Definicion de "populismo" no operacionalizada en la model card: el constructo depende del dataset de origen, no descrito en detalle, lo que dificulta la reproducibilidad.
- Riesgo de sesgo linguistico: el presupuesto equilibrado iguala el numero de ejemplos por idioma, pero no corrige diferencias de dominio, registro ni calidad de anotacion entre lenguas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en textos ironicos o ambivalentes.
- Limite de 512 tokens: publicaciones o discursos mas largos deben truncarse o dividirse, con perdida de contexto.
- Cobertura de idiomas no detallada: se mencionan 25 idiomas pero no se listan, lo que impide saber si un idioma concreto esta cubierto.
- Modelo de investigacion con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento documentado.
- Fecha de creacion futura (2026-12-07) en los metadatos: inconsistencia que conviene verificar antes de citar el recurso.

## Enlaces

- Hugging Face: https://huggingface.co/RandomArx/populist-matched_mbert-uncased
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-uncased
- Cuaderno de entrenamiento citado: `05_matched_budget.ipynb` (no se proporciona URL en la model card)
