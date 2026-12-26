# yaseralabbasi1/smart-sentiment-profanity-v6

## Resumen

Smart Sentiment & Profanity V6 es un clasificador binario/multiclase bilingue (arabe e ingles) desarrollado por el usuario yaseralabbasi1, orientado a dos tareas concretas: analisis de sentimiento y deteccion de lenguaje ofensivo o profano. El proyecto empaqueta dos modelos independientes en un mismo repositorio de 0,1 GB: una red neuronal BiLSTM entrenada con Keras/TensorFlow y un clasificador lineal de regresion logistica con caracteristicas TF-IDF sobre palabras y subcaracteres, serializado con joblib.

El modelo BiLSTM se estructura con una capa de embedding, SpatialDropout para regularizacion, una capa LSTM bidireccional y una capa densa con dropout que produce una clasificacion en cuatro categorias. El modelo lineal, por su parte, combina TF-IDF de palabras y de n-gramas de caracteres para capturar variantes ofuscadas de terminos ofensivos. La combinacion de ambos enfoques permite disponer de un clasificador neuronal mas expresivo y de un baseline rapido con respuesta inmediata.

Su relevancia es limitada pero practica: se trata de un proyecto pequeno (25 descargas y 1 like en el momento de la consulta) que resuelve un caso de uso concreto de moderacion de contenido en entornos arabigo e ingles, con un rendimiento modesto (73,36 % de precision para la BiLSTM y 76,52 % para la regresion logistica). No es un modelo generativo ni un LLM: es un clasificador de texto especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (Keras/TensorFlow) y regresion logistica con TF-IDF de palabras y caracteres (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (modelo de clasificacion, no generativo) |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Keras (.keras) y joblib (.joblib) |

## Arquitectura y entrenamiento

El componente principal es una red neuronal secuencial implementada en Keras/TensorFlow. La arquitectura descrita en la model card consta de una capa de embedding, seguida de una capa SpatialDropout para mitigar el sobreajuste, una capa LSTM bidireccional que captura el contexto de la frase tanto hacia delante como hacia atras, y una capa densa con dropout que clasifica la entrada en cuatro categorias. El segundo componente es un clasificador de regresion logistica de scikit-learn que extrae caracteristicas lexicas mediante TF-IDF combinando palabras y subsecuencias de caracteres, lo que le permite detectar insultos ofuscados o escritos con variantes ortograficas.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un clasificador de este tipo). El repositorio incluye el codigo de entrenamiento completo en `/code/colab_pipeline.py`, que cubre las fases de limpieza, extraccion de caracteristicas y entrenamiento.

## Capacidades

- Clasificacion de texto en cuatro categorias (no se detallan las etiquetas concretas en la informacion disponible).
- Analisis de sentimiento en arabe e ingles.
- Deteccion de lenguaje ofensivo, insultos o blasfemias, incluyendo variantes ofuscadas gracias a las caracteristicas de n-gramas de caracteres del modelo lineal.
- Clasificacion rapida mediante el modelo de regresion logistica con respuesta inmediata.
- Clasificacion neuronal con captura de contexto bidireccional mediante la BiLSTM.
- Soporte de dos rutas de inferencia (neuronal o lineal) para balancear precision y latencia.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling ni capacidades multimodales.

## Casos de uso

- Moderacion de comentarios en plataformas bilingues arabe-ingles: el clasificador lineal con TF-IDF de caracteres puede filtrar en tiempo real comentarios con insultos ofuscados antes de su publicacion.
- Analisis de sentimiento en redes sociales en arabe: la BiLSTM captura el contexto de frases cortas y conversacionales, util para monitorizar la percepcion de marca en mercados araboparlantes.
- Filtrado previo en pipelines de datos para entrenamiento de modelos: el clasificador puede etiquetar y descartar contenido toxico antes de alimentar un corpus mayor.
- Sistemas de atencion al cliente con deteccion de quejas o lenguaje hostil: el modelo puede marcar conversaciones que requieran escalado a un agente humano.
- Enrutamiento de tickets de soporte: clasificar la entrada como sentimiento negativo o positivo para asignar prioridad automaticamente.
- Investigacion academica en procesamiento de lenguaje natural arabe: como baseline reproducible con codigo de entrenamiento incluido para comparar con modelos mas grandes.
- Analisis de reseñas de productos en comercio electronico: deteccion simultanea de polaridad y de mensajes abusivos en un unico paso.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Metrica | BiLSTM | Regresion logistica |
|---|---|---|
| Precision (accuracy) de validacion | 73,36 % | 76,52 % |
| Macro-F1 | 0,7339 | no disponible |

No se han publicado resultados adicionales de benchmarks (MMLU, GLUE, etc.) en la informacion disponible. Los resultados indican que el modelo lineal supera ligeramente a la BiLSTM en precision sobre el conjunto de validacion, lo que sugiere que las caracteristicas TF-IDF de caracteres son especialmente efectivas para esta tarea.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que los pesos caben sobradamente en cualquier GPU de consumo.
- Inferencia en CPU: viable para el modelo de regresion logistica (joblib), con latencias de milisegundos.
- Inferencia en CPU para la BiLSTM: viable para lotes pequenos, con latencias mayores.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o superior (A100, H100) es mas que suficiente; no requiere VRAM significativa.
- Despliegue: el modelo Keras se carga con TensorFlow/Keras; el modelo lineal con joblib. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a clasificadores).
- Latencia y throughput estimados: no disponible. El modelo lineal se describe como de "respuesta inmediata" en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Smart Sentiment & Profanity V6 | BiLSTM + regresion logistica | no disponible | no aplica | 73,36 % / 76,52 % | no disponible | Hugging Face |
| Alternativas de la misma categoria | Clasificadores de sentimiento/t toxicidad arabe-ingles | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la busqueda realizada; no se han identificado alternativas especificas con datos verificables para comparar.

## Limitaciones y advertencias

- La precision del 73-76 % es modesta para tareas de moderacion en produccion, donde los falsos positivos y negativos tienen coste.
- No se publica la licencia, lo que impide determinar si el uso comercial esta permitido; se recomienda contactar con el autor antes de cualquier despliegue productivo.
- No se detallan las cuatro categorias de clasificacion ni el dataset utilizado, lo que dificulta evaluar su generalizacion fuera del dominio de entrenamiento.
- Solo cubre arabe e ingles; no soporta otros idiomas.
- Riesgo de sesgo y de alucinacion (en clasificadores, etiquetado erroneo) no cuantificado; no hay datos sobre sesgos conocidos.
- El modelo lineal puede ser especialmente sensible a la calidad del vocabulario TF-IDF aprendido, y la BiLSTM puede degradar su rendimiento con entradas muy largas (no se especifica longitud maxima de secuencia).
- El proyecto tiene muy poca traccion (25 descargas, 1 like) y no hay evidencia de mantenimiento o validacion externa.
- La model card esta redactada en arabe y no aporta informacion sobre el proceso de validacion ni sobre conjuntos de test independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaseralabbasi1/smart-sentiment-profanity-v6
- Archivos incluidos en el repositorio: `bilstm_classifier.keras`, `bundle.joblib`, `meta.json`, `/code/colab_pipeline.py`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
