# zku23/Arabic-Sentiment-Analysis-model

## Resumen

El modelo `zku23/Arabic-Sentiment-Analysis-model` es un clasificador de sentimiento para textos en arabe desarrollado por el usuario zku23. Convierte resenas y opiniones en una de tres categorias: positivo, negativo o neutro. Esta implementado en Keras como una red recurrente SimpleRNN de dos capas sobre una capa de embeddings congelada de FastText en arabe (cc.ar.300), con una longitud fija de entrada de 30 tokens y un vocabulario de 20.000 palabras.

El modelo se entrena sobre una version procesada del dataset `zku23/Arabic-Sentiment-Analysis`, derivado de resenas de empresas en arabe procedentes de Kaggle, con un total de 37.095 resenas y un reparto desbalanceado (58,3 % positivas, 36,7 % negativas y solo 5,0 % neutras). La parte entrenable es muy reducida (26.563 parametros) porque los 6 millones de parametros de la capa de embeddings permanecen congelados.

Su relevancia practica es acotada: se trata de un modelo pequeno, ligero (repo de 0,1 GB, archivo Keras de unos 77 MB) y de uso directo para tareas de analisis de sentimiento en arabe con baja latencia y sin necesidad de descargar vectores externos. La licencia no esta definida, lo que obliga a revisar el dataset de origen antes de utilizarlo en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimpleRNN apilada (2 capas) con capa de Embedding congelada de FastText y capa Dense softmax de 3 clases |
| Parametros totales | 6.026.563 (de los cuales 6.000.000 son embeddings congelados; 26.563 entrenables) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 30 tokens (longitud fija; los textos mas largos se truncan) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; solo el archivo Keras) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | no disponible (indicada como "unknown" en el repositorio; sujeta a la licencia del dataset original en Kaggle) |
| Formato de pesos | Keras 3 (`sentiment_model.keras`), acompanado de `tokenizer.pkl` y `label_encoder.pkl` |

## Arquitectura y entrenamiento

La red esta compuesta por una capa `Embedding` de 20.000 x 300 inicializada con vectores FastText `cc.ar.300` y congelada durante el entrenamiento, seguida de una `SimpleRNN` de 64 unidades con `return_sequences=True`, un `Dropout(0.2)`, una segunda `SimpleRNN` de 32 unidades y una capa `Dense` de 3 neuronas con activacion softmax. El tokenizador usa un vocabulario de las 20.000 palabras mas frecuentes de un total de 39.043 palabras unicas, con token `oov_token` para las restantes. El preprocesado interno normaliza hamzas, elimina simbolos y reduce repeticiones.

El entrenamiento se realizo sobre 29.676 resenas (80 % del dataset) y se evaluo sobre 7.419 resenas (20 %) con division estratificada. Se ejecutaron 7 epocas con parada temprana y se conservaron los mejores pesos de la cuarta epoca. El dataset final tiene 37.095 resenas tras eliminar nulos, duplicados y textos vacios tras la limpieza; procede del dataset de Kaggle `fahdseddik/arabic-company-reviews` y su distribucion es positiva 21.626, negativa 13.618 y neutra 1.851. Los vectores FastText cubren el 25,2 % del vocabulario, por lo que las palabras coloquiales o poco frecuentes reciben embeddings nulos.

## Capacidades

- Clasificacion de texto en arabe en tres clases: positivo (codigo 0), negativo (codigo 1) y neutro (codigo 2).
- Prediccion individual y por lotes mediante la clase `ArabicSentimentPredictor` incluida en el repositorio.
- Interfaz de linea de comandos (`predict_cli.py`) con entrada directa por argumentos o mediante tuberia (`stdin`).
- Preprocesado integrado del texto arabe (normalizacion de hamzas, eliminacion de simbolos, reduccion de repeticiones).
- Salida de probabilidades por clase, no solo la etiqueta predicha.
- Rechazo explicito de entradas no arabes o compuestas solo por simbolos, devolviendo `label=None`.
- No soporta tool calling, agentes, razonamiento multietapa, vision, audio ni modo de pensamiento.

## Casos de uso

- Analisis de resenas de aplicaciones moviles: recepcion de comentarios en arabe de usuarios finales y clasificacion automatica en positivo, negativo o neutro para generar informes de satisfaccion.
- Monitorizacion de reputacion de empresas: procesamiento por lotes de resenas de plataformas o encuestas para obtener la distribucion de sentimiento de un periodo.
- Triage de incidencias de atencion al cliente: etiquetado previo de mensajes entrantes en arabe para derivar a los departamentos correspondientes segun su polaridad.
- Cuadros de mando en tiempo casi real: la baja huella del modelo (77 MB y 26.563 parametros entrenables) permite ejecutarlo en CPU con latencia reducida junto a paneles de analitica.
- Investigacion academica sobre Procesamiento del Lenguaje Natural en arabe: servira como linea base de comparacion para modelos recurrentes ligeros con embeddings congelados.
- Filtrado previo de respuestas en foros o comentarios en arabe: identificacion de mensajes negativos para revisarlos manualmente antes de su publicacion.

## Benchmarks y rendimiento

El autor solo publica resultados de exactitud sobre el conjunto de prueba propio (7.419 resenas). No hay comparativas con otros modelos publicados.

| Metrica | Valor |
|---|---|
| Accuracy | 77,58 % |
| Loss | 0,5613 |
| Conjunto de entrenamiento | 29.676 resenas |
| Conjunto de prueba | 7.419 resenas |
| Epocas | 7 con parada temprana (mejores pesos en la cuarta) |

Ejemplos de predicciones reportadas por el autor:

| Texto | Prediccion | Confianza |
|---|---|---|
| Resena claramente positiva sobre la aplicacion | Positivo | 97,7 % |
| Resena claramente negativa sobre la aplicacion | Negativo | 93,6 % |
| Resena neutra ("regular, ni positiva ni negativa") | Negativo | 83,9 % (fallo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU es viable: el modelo entrena solo 26.563 parametros y carga un archivo Keras de unos 77 MB; puede ejecutarse con `tensorflow-cpu` y `numpy`.
- VRAM estimada: no disponible de forma explicita; en la practica el modelo cabe en 1 GB de memoria y puede ejecutarse incluso sin GPU.
- GPU recomendadas: no disponible; el autor no especifica requisitos de GPU y el modelo no esta optimizado para aceleracion por hardware.
- Cabe en GPU de consumo (cualquier RTX o integrada) y en CPU sin problema por su reducido tamano.
- Opciones de despliegue: TensorFlow/Keras directo mediante la clase `ArabicSentimentPredictor` y el script `predict_cli.py`. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zku23/Arabic-Sentiment-Analysis-model | 6,03 M (6 M congelados; 26.563 entrenables) | 30 tokens | Accuracy 77,58 % en test propio | no disponible | Keras 3 en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos directamente comparables con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La clase neutra, que solo representa el 5 % de los datos (1.851 ejemplos), presenta un rendimiento debil; los textos realmente neutros tienden a clasificarse como negativos, como muestra el propio ejemplo del autor.
- La exactitud de 77,58 % es una metrica simple afectada por el desbalance de clases; para una evaluacion justa convendria utilizar macro-F1, aunque el autor no la publica.
- La longitud de entrada fija de 30 tokens provoca el truncado del 5,1 % de los textos del dataset, con la perdida de informacion relevante que ello implica.
- La cobertura de vectores FastText del 25,2 % del vocabulario hace que las palabras coloquiales o poco frecuentes obtengan embeddings nulos y no contribuyan a la prediccion.
- El entrenamiento se realizo sobre dialectos arabes no documentados; la generalizacion entre dialectos no esta garantizada.
- El modelo no procesa texto en otros idiomas ni entradas compuestas solo por simbolos, que se rechazan con `label=None`.
- La licencia no esta definida ("unknown") y hereda restricciones del dataset original en Kaggle; no debe usarse en produccion comercial sin revisar y aclarar la licencia del dato de origen.
- No se informa de sesgos potenciales especificos, aunque el desbalance de clases y la distribucion del dataset determinan el comportamiento de la clase neutra.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/zku23/Arabic-Sentiment-Analysis-model
- Dataset de entrenamiento: https://huggingface.co/datasets/zku23/Arabic-Sentiment-Analysis
- Dataset original en Kaggle: https://www.kaggle.com/datasets/fahdseddik/arabic-company-reviews
- Vectores FastText `cc.ar.300`: https://dl.fbaipublicfiles.com/fasttext/vectors-crawl/cc.ar.300.vec.gz
