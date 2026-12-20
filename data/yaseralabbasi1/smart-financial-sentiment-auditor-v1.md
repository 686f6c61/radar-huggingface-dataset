# yaseralabbasi1/smart-financial-sentiment-auditor-v1

## Resumen

`yaseralabbasi1/smart-financial-sentiment-auditor-v1` es un sistema compuesto publicado por el usuario yaseralabbasi1 que combina un clasificador de sentimiento basado en BiLSTM con un modelo de regresion Ridge para auditar texto financiero y social. El BiLSTM clasifica entradas en cuatro categorias (`positive`, `neutral`, `negative`, `profane_toxic`) en arabe e ingles, mientras que el regresor Ridge predice el nivel de "reportes" (بلاغات) asociado a cada entrada. Una capa de mapeo contable/operativa traduce esas predicciones en una categoria contable y un nivel de severidad.

El modelo no es un transformer generativo, sino una pieza de deep learning clasica (Keras + joblib) orientada a una tarea muy concreta: auditar contenido financiero y detectar lenguaje toxico o profano en arabe e ingles. Su relevancia practica esta en ese nicho especifico, no en capacidades generales de lenguaje, ya que no genera texto ni razona de forma abierta.

El repo pesa 0.0 GB, no tiene descargas ni likes, y la informacion publica disponible es muy limitada (solo tags y una model card en arabe). No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (clasificador) + Ridge (regresor) + capa de mapeo contable/operativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe, ingles |
| Licencia | no disponible |
| Formato de pesos | Keras (modelo BiLSTM) y joblib (regresor Ridge) |

## Arquitectura y entrenamiento

El componente principal es una red BiLSTM implementada en Keras, disenada para clasificacion de texto en cuatro clases: `positive`, `neutral`, `negative` y `profane_toxic`. El segundo componente es un modelo de regresion Ridge (implementado con joblib) que predice el nivel de reportes. Segun la model card, el pipeline de entrenamiento incluyo recopilacion y limpieza de fuentes externas combinadas con un banco financiero/social, normalizacion de texto en arabe e ingles, eliminacion de conflictos y duplicados, y balanceo de clases. Antes del entrenamiento del regresor se aplico la regla IQR para tratar valores atipicos en los reportes, seguida de una transformacion logaritmica.

La model card menciona que se calcularon `Accuracy`, `Macro-F1`, `MAE` y `R2`, y que se guardaron graficas en `plots/`, pero no se publican los valores numericos en la informacion disponible. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de ajuste fino como RLHF o DPO (no aplicables a esta arquitectura). Tampoco se detalla la dimension de los embeddings, el numero de capas o unidades del BiLSTM, ni la longitud maxima de secuencia.

## Capacidades

- Clasificacion de sentimiento en cuatro categorias (`positive`, `neutral`, `negative`, `profane_toxic`) sobre texto financiero y social.
- Deteccion de lenguaje profano o toxico (`profane_toxic`) como clase propia del clasificador.
- Regresion sobre "nivel de reportes" (بلاغات) mediante un modelo Ridge independiente.
- Mapeo de las predicciones a una categoria contable y un nivel de severidad mediante una capa de logica contable/operativa.
- Soporte bilingue: arabe e ingles.
- No dispone de generacion de texto, razonamiento abierto, tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento extendido (no disponible).

## Casos de uso

- Moderacion de comentarios financieros en arabe e ingles: el BiLSTM clasifica cada mensaje en una de las cuatro clases y marca como `profane_toxic` los que contienen lenguaje ofensivo, lo que permite filtrar o escalar contenido en foros y canales de atencion al cliente.
- Triaje de reportes o quejas en entidades financieras: el regresor Ridge predice el nivel de reportes asociado a una entrada, y la capa contable lo traduce en severidad, lo que ayuda a priorizar la cola de incidencias.
- Clasificacion de sentimiento en encuestas y feedback de clientes bilingues: el modelo procesa respuestas en arabe e ingles y las agrupa en positivas, neutras o negativas para informes de satisfaccion.
- Deteccion de abuso en canales de soporte: la clase `profane_toxic` permite activar alertas automaticas cuando un usuario emplea lenguaje ofensivo en una conversacion con un agente.
- Analisis de riesgo reputacional en redes sociales financieras: el pipeline clasifica menciones y asigna severidad combinando sentimiento y nivel de reportes, lo que sirve para monitorizar crisis incipientes.
- Etiquetado previo para revision humana: el sistema actua como primera pasada sobre grandes volumenes de texto financiero, y solo los casos con severidad alta se derivan a un auditor humano, reduciendo el coste de revision manual.
- Enriquecimiento de datasets financieros: las salidas del clasificador y del regresor pueden usarse como caracteristicas adicionales en modelos posteriores de scoring o deteccion de fraude.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se calcularon `Accuracy`, `Macro-F1`, `MAE` y `R2` durante el entrenamiento, pero no se incluyen los valores numericos ni comparaciones con lineas base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un BiLSTM en Keras y un Ridge en joblib, el consumo es bajo en comparacion con transformers, pero no se publican cifras.
- GPU recomendadas: no disponible. Un BiLSTM de este tipo suele ejecutarse en CPU sin problemas; no se especifica si el autor uso GPU para entrenamiento o inferencia.
- Compatibilidad con GPU consumer: probable en CPU y en cualquier GPU consumer, dado que no es un modelo de gran tamano, pero no hay datos confirmados en la informacion disponible.
- Opciones de despliegue: Keras/TensorFlow para el BiLSTM y joblib/scikit-learn para el Ridge. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan modelos comparables de la misma categoria (clasificadores BiLSTM financieros bilingues arabe/ingles con deteccion de toxicidad y regresion de severidad). Los modelos de sentimiento financiero mas conocidos (por ejemplo, FinBERT y variantes) no aparecen mencionados en la model card y no se dispone de datos para una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion publicada; al entrenarse sobre un banco financiero/social propio, el sesgo dependera de la composicion de ese dataset, que no se detalla.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, ya que el modelo no genera lenguaje; el riesgo equivalente es de falsos positivos y falsos negativos en la clasificacion y de predicciones erroneas en la regresion.
- Limitaciones de contexto o idioma: solo soporta arabe e ingles; no se especifica la longitud maxima de secuencia del BiLSTM, lo que puede limitar entradas largas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, y la informacion publica es muy escasa; no se publican metricas numericas, ni el tamano del modelo, ni la composicion del dataset. La capa de mapeo contable/operativa no esta documentada en detalle, lo que dificulta auditarla. El repositorio pesa 0.0 GB, por lo que no se puede verificar que los pesos esten efectivamente subidos.
- Fecha de creacion: 2026-12-20, segun los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaseralabbasi1/smart-financial-sentiment-auditor-v1
- Dataset referenciado en la model card: `datasets/yaseralabbasi1/smart-financial-sentiment-auditor-v1` (no se proporciona URL directa)
- Space referenciado en la model card: `spaces/yaseralabbasi1/smart-financial-sentiment-auditor-v1` (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
