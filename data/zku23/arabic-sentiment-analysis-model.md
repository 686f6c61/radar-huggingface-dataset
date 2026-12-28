# zku23/Arabic-Sentiment-Analysis-model

## Resumen

Arabic-Sentiment-Analysis-model es un clasificador de sentimiento en arabe desarrollado por el usuario zku23 y publicado en Hugging Face. Convierte resenas de texto arabe en tres etiquetas: positivo, negativo y neutro. El modelo resuelve una tarea clasica de NLP (analisis de sentimiento) sobre un dominio concreto, resenas de aplicaciones y empresas, con vocabulario y ortografia del arabe dialectal.

Tecnicamente es una red neuronal recurrente poco convencional para los estandares actuales: una SimpleRNN apilada de dos capas (64 y 32 unidades) sobre una capa de embeddings congelada de 20.000 x 300 dimensiones derivada de FastText arabe (cc.ar.300). El total es de 6.026.563 parametros, de los cuales solo 26.563 son entrenables. La entrada se trunca o rellena a una longitud fija de 30 tokens.

Su relevancia es limitada pero practica: es un modelo ligero (unos 77 MB en formato Keras 3), con inferencia en CPU sin dependencias pesadas, que sirve como linea base para clasificacion de sentimiento en arabe y como ejemplo reproducible de pipeline completo (limpieza, tokenizacion, entrenamiento y evaluacion). No compite con LLMs modernos en capacidad general, pero si en coste y simplicidad de despliegue para una tarea acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimpleRNN apilada (2 capas) sobre Embedding congelado de FastText arabe |
| Parametros totales | 6.026.563 (26.563 entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 tokens (longitud fija de entrada) |
| Tipos de cuantizacion | no disponible (pesos Keras 3 en float; no se distribuye GGUF ni versiones cuantizadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | unknown (no especificada; sujeta a la licencia del dataset de origen) |
| Formato de pesos | Keras 3 (.keras), mas tokenizer.pkl y label_encoder.pkl |

## Arquitectura y entrenamiento

La red tiene cinco capas: una capa Embedding de 20.000 x 300 inicializada con FastText arabe cc.ar.300 congelada (6.000.000 parametros), una SimpleRNN de 64 unidades con `return_sequences=True` (23.360 parametros), un Dropout de 0,2, una SimpleRNN de 32 unidades (3.104 parametros) y una capa Dense de 3 unidades con softmax (99 parametros). Del total, apenas 26.563 parametros son entrenables, porque los embeddings permanecen fijos durante todo el entrenamiento. La cobertura de FastText sobre el vocabulario del modelo es del 25,2 %, de modo que tres cuartas partes de las palabras del diccionario reciben vectores que no aportan senal discriminativa.

El entrenamiento se realizo sobre una version procesada del dataset zku23/Arabic-Sentiment-Analysis, derivado a su vez de `fahdseddik/arabic-company-reviews` en Kaggle. El conjunto final tiene 37.095 resenas, tras eliminar vacios, duplicados y textos que quedaban vacios en la limpieza, repartidas en 29.676 de entrenamiento y 7.419 de test con division estratificada. La distribucion de clases es muy desequilibrada: 21.626 positivas (58,3 %), 13.618 negativas (36,7 %) y 1.851 neutras (5,0 %). Se entreno durante 7 epocas con parada temprana, recuperando los mejores pesos de la cuarta epoca. El preprocesado interno normaliza hamzas, elimina simbolos y colapsa repeticiones. No hay informacion de RLHF, DPO ni tecnicas de alineacion; tampoco se menciona decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: positivo (0), negativo (1) y neutro (2).
- Inferencia por lote (`predict_batch`) y por linea de comandos (`predict_cli.py`), incluido procesado desde stdin.
- Normalizacion y limpieza basica del texto arabe (unificacion de hamzas, eliminacion de simbolos, reduccion de repeticiones).
- Salida con probabilidades por clase ademas de la etiqueta final, lo que permite aplicar umbrales.
- Rechazo explicito de entradas no arabes o solo con simbolos, devolviendo `label=None`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.

## Casos de uso

- Analisis de resenas de aplicaciones moviles: agregar sentimiento sobre comentarios de usuarios arabe en Google Play o App Store para generar paneles de satisfaccion por version y por pais, con el coste minimo de ejecutar un modelo de 77 MB en CPU.
- Monitorizacion de reputacion de marca: procesar menciones en texto arabe de foros y redes y clasificar cada entrada en positivo, negativo o neutro para disparar alertas tempranas cuando crece la proporcion negativa.
- Enrutado de tickets de soporte: preclasificar quejas de clientes en arabe antes de asignarlas a un agente humano, usando la etiqueta negativa como senal de prioridad alta en la cola.
- Anotacion asistida para equipos de investigacion: emplear el modelo como preetiquetador sobre comentarios arabe y revisar manualmente, reduciendo el tiempo de anotacion en corpus propios.
- Linea base en experimentos de NLP: comparar modelos propios (transformers, BETO u otros) contra un baseline reproducible con su script de entrenamiento incluido (`alllec_fixed.py`).
- Filtrado de reseñas en plataformas de comercio: detectar opiniones negativas en comentarios arabe sobre productores o servicios para marcarlas en revision manual; el formato de salida con probabilidades facilita aplicar un umbral de confianza.
- Analisis de encuestas abiertas: clasificar respuestas de usuario en arabe de formularios o encuestas NPS, separando comentarios negativos de positivos en un paso previo al analisis cualitativo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud (test) | 77,58 % |
| Perdida (test) | 0,5613 |
| Tamano del conjunto de test | 7.419 resenas |
| Tamano del conjunto de entrenamiento | 29.676 resenas |
| Epocas | 7 con parada temprana (mejores pesos de la epoca 4) |
| Macro-F1 | no disponible (el autor recomienda calcularlo por el desequilibrio de clases) |

Ejemplos de prediccion reportados por el autor:

| Texto (original arabe) | Prediccion | Confianza |
|---|---|---|
| Resena positiva sobre aplicacion rapida y buen servicio | Positivo | 97,7 % |
| Resena negativa sobre programa con cortes y fallos | Negativo | 93,6 % |
| Resena neutra sobre aplicacion ni buena ni mala | Negativo | 83,9 % (incorrecto) |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparativas oficiales; solo la exactitud sobre el conjunto de test propio).

## Requisitos de hardware

- Inferencia en CPU: el modelo ocupa unos 77 MB en formato Keras 3, mas TensorFlow/NumPy como dependencias; funciona sin GPU en portatiles modestos.
- VRAM estimada en GPU: no disponible (el autor no publica cifras; por tamano, deberia reservar menos de 1 GB al cargar el grafo de TensorFlow).
- GPU recomendadas: cualquiera compatible con TensorFlow. El autor no hace recomendaciones especificas; por el tamano, GPU consumer como GTX 1660 o superiores son mas que suficientes.
- Compatibilidad con GPU consumer: total; el modelo cabe en cualquier GPU con soporte TensorFlow, e incluso en CPU.
- Opciones de despliegue: TensorFlow/Keras via `ArabicSentimentPredictor` (clase incluida), `predict_cli.py` para scripting y carga desde `huggingface_hub` con `snapshot_download`. No dispone de integracion con vLLM, llama.cpp, Ollama ni TGI, al no distribuirse en formatos GGUF ni safetensors.
- Latencia y throughput: no disponible (por la arquitectura SimpleRNN y el tamano del modelo, el coste por inferencia es bajo; no obstante, el autor no publica mediciones).

## Comparativa con modelos similares

No se han publicado comparativas oficiales. Se indica lo que puede deducirse de los datos disponibles y se marca lo no confirmado:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zku23/Arabic-Sentiment-Analysis-model | 6,03 M (26,6 K entrenables) | 30 tokens | arabe | unknown | Hugging Face (Keras) |
| Modelos de sentimiento arabe basados en transformers (p. ej. variantes de AraBERT o XLM-R) | no disponible en esta ficha | no disponible | arabe | variable | Hugging Face |
| Modelos comerciales de analisis de sentimiento arabe (p. ej. servicios cloud) | no disponible | no disponible | arabe | propietaria | APIs |

La principal diferencia practica es el tamano y el formato: este modelo es <= 80 MB y funciona en CPU, pero limita la entrada a 30 palabras y depende de embeddings FastText con cobertura del 25,2 %. Cualquier comparativa contra transformers requiere medir exactitud y macro-F1 sobre el mismo conjunto de test; en la informacion disponible no hay datos.

## Limitaciones y advertencias

- Clase neutra muy debil: solo el 5 % de los datos son neutros; el modelo tiende a clasificar textos neutros como negativos (el autor lo documenta con un ejemplo a 83,9 % de confianza).
- Exactitud de 77,58 % afectada por el desequilibrio de clases; el autor recomienda macro-F1 para evaluar y no lo publica. No hay garantia de rendimiento en produccion sin validacion propia.
- Longitud fija de 30 tokens: las resenas largas (5,1 % del dataset) se truncan y pueden perder la senal.
- Cobertura FastText del 25,2 %: palabras coloquiales y raras reciben vectores nulos congelados y no aportan senal.
- Variedad dialectal: el entrenamiento mezcla dialectos sin etiquetarlos; la generalizacion entre dialectos no esta garantizada.
- Solo acepta arabe: entradas en ingles o solo simbolos se rechazan con `label=None`.
- Licencia no especificada (`unknown`): el autor remite a la licencia del dataset de Kaggle de origen. Verificar antes de cualquier uso comercial, redistribucion o integracion en producto.
- Riesgo de alucinacion: no aplica generacion, pero si clasificacion erronea; las predicciones con confianza baja o moderada deben tratarse como sugerencias.
- Modelo de terceros con pocas descargas y sin proceso de revision: usar como linea base o prototipo, no como componente critico sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zku23/Arabic-Sentiment-Analysis-model
- Dataset asociado: https://huggingface.co/datasets/zku23/Arabic-Sentiment-Analysis
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/fahdseddik/arabic-company-reviews
- Vectores FastText arabe cc.ar.300: https://dl.fbaipublicfiles.com/fasttext/vectors-crawl/cc.ar.300.vec.gz
- Demo (Space): https://huggingface.co/spaces/zku23/zku-ai
