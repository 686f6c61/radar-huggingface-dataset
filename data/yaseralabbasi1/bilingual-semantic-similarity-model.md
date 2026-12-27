# yaseralabbasi1/bilingual-semantic-similarity-model

## Resumen

Qurb (قُرب) es un sistema hibrido bilingue arabe-ingles publicado por el desarrollador yaseralabbasi1 que combina un indice de similitud semantica precalculado con un clasificador neuronal multicapa. El proyecto se presenta como una herramienta para recuperar las palabras semanticamente mas cercanas a una consulta y para clasificar automaticamente vocabulario en categorias conceptuales en ambos idiomas.

El componente de recuperacion se apoya en vectores de palabras de 300 dimensiones generados con fastText y almacenados en formato KeyedVectors (``.kv`` y ``.vectors.npy``), con un indice de los 100 vecinos mas proximos por cada uno de los 5.000 terminos del vocabulario (2.500 en arabe y 2.500 en ingles). El componente de clasificacion es un perceptron multicapa implementado en Keras/TensorFlow que recibe esos vectores de 300 dimensiones y reparte la entrada entre cinco categorias semanticas por idioma.

La relevancia del proyecto es limitada pero concreta: no es un modelo generativo ni un LLM, sino un utilitario de procesamiento linguistico ligero (aproximadamente 0,1 GB de repositorio) que puede ejecutarse en el navegador mediante una interfaz web estatica. El autor reclama una precision de clasificacion de 0,8958 y un F1 macro de 0,3595, ademas de una precision media del 67,31% en la recuperacion del top-5 de palabras relacionadas. El desequilibrio entre exactitud y F1 macro sugiere un fuerte sesgo hacia las clases mayoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido: embeddings fastText de 300 dimensiones + MLP (Keras/TensorFlow) con capas densas de 128 y 64 unidades, Dropout 0,25 y Softmax de 5 clases |
| Parametros totales | No disponible (el repositorio ocupa aproximadamente 0,1 GB, principalmente vectores y datos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: el modelo opera a nivel de palabra, no de secuencia |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Keras nativo (``deep_semantic_classifier.keras``) y vectores fastText en KeyedVectors de gensim/NumPy (``.kv`` y ``.vectors.npy``) |

## Arquitectura y entrenamiento

El sistema se divide en dos modulos. El primero es un motor de similitud semantica que utiliza embeddings fastText de 300 dimensiones en dos versiones independientes (una para arabe y otra para ingles). A partir de esos vectores, el autor precalculo un indice con las 100 palabras mas proximas a cada termino del vocabulario de 5.000 entradas, de modo que la consulta se resuelve sin necesidad de calculo vectorial en tiempo de inferencia, lo que reduce la latencia a una simple consulta en memoria o en el cliente.

El segundo modulo es un clasificador MLP entrenado con Keras/TensorFlow. Toma el vector de embedding de 300 dimensiones de una palabra como unica entrada, lo pasa por dos capas densas de 128 y 64 neuronas con regularizacion Dropout del 25% y termina en una capa Softmax de cinco clases. Las etiquetas son especificas por idioma: en arabe, ``دولة / مدينة``, ``حيوان / كائن``, ``اسم علم``, ``مفهوم معرف`` y ``مفردة عامة``; en ingles, ``Country / City``, ``Animal / Entity``, ``Person Name``, ``Verb / Action`` y ``Concept / Noun``. No se documenta el numero de tokens, la composicion exacta del corpus, ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO, lo cual es coherente con la naturaleza discriminativa y no generativa del modelo.

El autor publica un valor de emisiones de CO2 de 0,001 (unidad no especificada en la model card) y reporta metricas de evaluacion en el archivo ``dataset/metrics.json`` junto con el vocabulario limpio y datos de frecuencias.

## Capacidades

- Recuperacion de vocabulario semanticamente relacionado: devuelve las 5, 15, 20, 30, 50 o 100 palabras mas proximas a un termino en arabe o ingles, segun el indice precalculado.
- Clasificacion de palabras en categorias semanticas: cinco clases por idioma, definidas de forma distinta para arabe e ingles.
- Extraccion de caracteristicas: vectores de 300 dimensiones recuperables desde los archivos ``.kv`` para tareas de similitud o clustering externas.
- Procesamiento bilingue independiente: no se describe alineamiento entre idiomas, solo dos conjuntos paralelos de vectores.
- Ejecucion en cliente: la interfaz web estatica en HTML5/CSS3/ES6 JavaScript permite consultar el indice sin servidor backend, con soporte de copiado al portapapeles y ocho temas visuales.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Normalizacion de vocabulario en pipelines de NLP arabe: clasificar listas de terminos en categorias como pais/ciudad, nombre propio o concepto permite filtrar entidades antes de procesos de tokenizacion o indexacion.
- Expansion de consultas en buscadores bilingues: para cada termino de una consulta se puede recuperar su lista de vecinos precalculados y usarla para ampliar la consulta, reduciendo la tasa de cero resultados en corpus pequenos.
- Etiquetado asistido de datos: un equipo que construye un lexico o un dataset puede pasar cada palabra por el MLP para obtener una etiqueta inicial y revisar manualmente solo las de baja confianza.
- Deteccion de palabras fuera de dominio: el clasificador puede usarse como filtro de primera pasada para separar entidades nombradas de vocabulario comun en formularios o textos cortos.
- Procesamiento en el navegador para privacidad: al ser una aplicacion estatica sin backend, permite clasificar o buscar similitudes de un listado de palabras sin enviar datos al servidor, util en entornos con restricciones de datos.
- Prototipado docente de NLP: su tamano reducido (0,1 GB), su licencia MIT y su stack (Keras, TensorFlow, fastText) lo hacen apropiado para ejercicios practicos sobre embeddings y clasificacion de texto.
- Desambiguacion rapida de terminos en formularios de entrada: recuperar los 5 vecinos mas cercanos ayuda a sugerir correcciones o sinonimos al usuario mientras escribe.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (clasificador MLP) | 0,8958 |
| F1-Score (macro) | 0,3595 |
| Precision media Top-5 (recuperacion semantica) | 67,31% |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones estandar como MMLU, HumanEval o GSM8K, que por otra parte no aplican a un modelo de este tipo. La brecha entre accuracy (0,8958) y F1 macro (0,3595) indica que la exactitud esta dominada por una o varias clases mayoritarias y que el rendimiento en clases minoritarias es bajo.

## Requisitos de hardware

- Inferencia en CPU: el clasificador MLP y la consulta al indice de vecinos precalculado no requieren GPU; el repositorio completo ocupa unos 0,1 GB.
- VRAM estimada: no aplica en sentido estricto; los vectores fastText de 5.000 palabras en 300 dimensiones ocupan del orden de unos pocos MB, y el MLP es muy pequeno.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna puede ejecutar el modelo.
- Cabe en GPU de consumo: si, aunque no es necesario.
- Opciones de despliegue: Keras/TensorFlow para el clasificador, gensim o loaders de KeyedVectors para los vectores, y la interfaz estatica del directorio ``space/`` servida desde cualquier hosting de archivos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: el autor indica respuestas instantaneas en el frontend gracias al precalculo de vecinos, pero no se publican cifras de latencia ni de throughput medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qurb (yaseralabbasi1/bilingual-semantic-similarity-model) | Indice fastText + MLP | No disponible | No aplica | MIT | Repositorio de 0,1 GB en Hugging Face |
| fastText (facebookresearch) | Embeddings de palabras | Vectores de 300d por palabra | No aplica | MIT | Ampliamente disponible |
| AraBERT / MARBERT | Modelo de lenguaje enmascarado para arabe | No disponible en esta informacion | No aplica (a nivel de token) | Licencias por confirmar | Disponibles en Hugging Face |
| LaBSE (sentence-transformers) | Embeddings de frases bilingues | No disponible en esta informacion | No aplica | Apache 2.0 | Disponible en Hugging Face |

No se han encontrado en la informacion proporcionada comparativas publicadas con modelos de la misma categoria. Las alternativas de la tabla son referencias genericas de la misma area y no incluyen datos de rendimiento del presente modelo frente a ellas.

## Limitaciones y advertencias

- Sesgo de clase: la diferencia entre accuracy (0,8958) y F1 macro (0,3595) indica que el clasificador falla sistematicamente en categorias minoritarias; conviene no usarlo sin revision humana en tareas de etiquetado sensible.
- Vocabulario muy reducido: solo 5.000 palabras (2.500 por idioma); cualquier termino fuera de esa lista no esta cubierto por el indice ni por los vectores publicados.
- Sin alineamiento entre idiomas: los vectores de arabe e ingles son independientes, por lo que no se puede asumir que palabras equivalentes en ambos idiomas queden cerca en el mismo espacio vectorial.
- Independencia de las metricas: la precision Top-5 del 67,31% se reporta como promedio y no se especifica el procedimiento de evaluacion, el tamano de la muestra ni el reparto train/test.
- No es un modelo generativo: no sirve para chat, generacion de texto, traduccion, respuesta a preguntas ni razonamiento.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, aunque el autor recomienda atribucion por la naturaleza academica del proyecto.
- Emisiones reportadas en la model card con unidad no especificada.
- Estado del repositorio: 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto reciente sin validacion externa.
