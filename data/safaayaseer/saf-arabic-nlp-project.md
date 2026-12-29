# SafaaYaseer/saf-arabic-nlp-project

## Resumen

SafaaYaseer/saf-arabic-nlp-project es un clasificador de sentimiento para resenas en arabe, desarrollado por el usuario SafaaYaseer y publicado en Hugging Face bajo el nombre interno "Arabic Sentiment Transformer". El modelo clasifica cada resena en tres categorias (negativa, mixta y positiva) y se implementa con la libreria Keras, no con un framework de inferencia habitual como Transformers, lo que implica un proceso de carga especifico.

Arquitectonicamente es un transformer pequeno entrenado desde cero: embeddings de palabra y posicion de 64 dimensiones, una capa de self-attention con cuatro cabezas, dos capas densas (128 y 64 neuronas) con conexiones residuales y normalizacion, y una cabeza de clasificacion softmax de tres clases. Segun la model card, la evaluacion sobre 14.993 resenas de test arroja una exactitud de 0,681 y un macro F1 de 0,678.

Su relevancia es acotada y muy especifica: se trata de un proyecto academico o de aprendizaje con solo 76 descargas y 1 like en el repositorio, util como referencia para tareas de NLP en arabe con pocos recursos, no como un sistema listo para produccion. Con una ventana de solo 120 tokens y una exactitud por debajo de lineas base clasicas (TF-IDF + LinearSVC alcanza 0,703), debe evaluarse con expectativas proporcionales a su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con self-attention (4 cabezas), embeddings de palabra y posicion de 64 dimensiones, dos capas densas (128 y 64), conexiones residuales y normalizacion |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 120 tokens (el modelo lee solo las primeras 120 palabras o simbolos) |
| Tipos de cuantizacion | No disponible (no se publican pesos en formatos cuantizables como GGUF) |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | Keras (`model.keras`), con `token_layer.py` requerido para cargar el modelo y `vocab.txt` para el vocabulario |

## Arquitectura y entrenamiento

Todas las palabras se proyectan a un vector de 64 numeros al que se suma un embedding de posicion. Encima se aplica una capa de self-attention con cuatro cabezas que permite a cada palabra atender al resto de la resena. A continuacion hay dos capas densas (128 y 64 neuronas) con conexiones residuales y normalizacion tras cada bloque, y la salida se obtiene promediando los vectores de palabras y aplicando un softmax sobre tres clases. Las etiquetas del modelo interno son "Negativa", "Mixta" y "Positiva".

El entrenamiento usa el optimizador Adam, perdida sparse categorical cross-entropy y parada temprana sobre la perdida de validacion. Los datos proceden de `akhooli/ar_reviews_100k_3` (99.999 resenas equilibradas), que tras un proceso de limpieza en diez pasos quedan en 99.947 ejemplos: se eliminan 4 filas sin palabras arabes, 18 filas con el mismo texto y etiquetas distintas y 30 duplicados tras el preprocesado. La division es 70/15/15 con la misma proporcion de clases, y el vocabulario de 20.000 palabras se construye solo con los datos de entrenamiento. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Clasificacion de sentimiento de resenas en arabe en tres clases: negativa, mixta y positiva.
- Generacion de probabilidades por clase mediante softmax (clasificacion multiclase).
- Preprocesado de texto arabe en diez pasos: eliminacion de enlaces, tashkeel, tatweel, unificacion de alif, ya, ta y hamza, gestion de repeticiones, numeros y tokenizacion.
- Procesamiento de secuencias de hasta 120 tokens.
- Capacidad de ser reentrenado o ajustado, con codigo de entrenamiento incluido (`train.py` y `notebook.ipynb`).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Monitorizacion de opiniones sobre hoteles y restaurantes: el modelo permite clasificar resenas arabe en positivo, negativo o mixto para alimentar cuadros de mando. Es adecuado por su salida de tres clases y su licencia MIT, aunque su exactitud (0,681) limita la fiabilidad en segmentos con ambiguedad.
- Analisis de comentarios de aplicaciones moviles en arabe: se puede integrar en un pipeline de ingesta que tokenice y preprocese los textos con las mismas diez reglas del notebook y aplique el modelo antes de agregar resultados por fechas.
- Investigacion de NLP en arabe con recursos limitados: sirve como base reproducible para comparar arquitecturas ligeras (transformer frente a BiLSTM o TF-IDF + LinearSVC) sobre el mismo dataset limpio publicado por el autor.
- Filtrado de resenas para revision humana: un clasificador con 0,681 de exactitud funciona como primera pasada que prioriza los textos negativos o mixtos para que un moderator los revise manualmente.
- Educacion y prototipado docente: su implementacion en Keras y el notebook paso a paso lo convierten en un ejemplo practico de self-attention aplicada a texto en clase de deep learning.
- Procesos de etiquetado semiautomatico: el modelo puede preetiquetar resenas nuevas en tres categorias, con revision posterior del anotador para corregir los errores de la clase mixta (F1 de 0,581).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados por Hugging Face) y en la model card:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Transformer con self-attention | 0,681 | 0,678 |
| Red simple (promedio de vectores de palabras) | 0,672 | 0,673 |

| Clase | F1 |
|---|---|
| Negative | 0,728 |
| Mixed | 0,581 |
| Positive | 0,725 |

Segun la model card, en la division anterior de los datos un BiLSTM alcanzo 0,679 de exactitud y un modelo TF-IDF + LinearSVC alcanzo 0,703. La evaluacion del modelo principal se realiza sobre 14.993 resenas de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamano del repositorio (0,1 GB, que incluye pesos, vocabulario y notebooks) y la arquitectura descrita, el modelo es muy ligero y cabe en entorno de CPU o GPU de consumo sin datos oficiales al respecto.
- GPU recomendadas: no disponibles. Funciona en CPU y en cualquier GPU con Keras/TensorFlow instalado.
- Cabe en GPU de consumo: si, aunque no se publica ningun requisito minimo; con embeddings de 64 dimensiones y dos capas densas el coste de inferencia es muy bajo.
- Opciones de despliegue: Keras/TensorFlow (formato nativo `model.keras`), Python con `requirements.txt`; el autor ofrece tambien una Space de Hugging Face y un Colab. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saf-arabic-nlp-project | No disponible | 120 tokens | Accuracy 0,681; Macro F1 0,678 | MIT | Keras en Hugging Face |
| Red simple (promedio de embeddings) | No disponible | No aplica | Accuracy 0,672; Macro F1 0,673 | — | Baseline en el mismo estudio |
| BiLSTM (division anterior) | No disponible | No disponible | Accuracy 0,679 | — | Baseline en el mismo estudio |
| TF-IDF + LinearSVC (division anterior) | No aplica | No disponible | Accuracy 0,703 | — | Baseline en el mismo estudio |

Las comparaciones entre baselines se realizaron sobre divisiones distintas de los datos, segun la propia model card, por lo que no son estrictamente equivalentes. No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La clase "mixta" es la mas debil (F1 de 0,581) porque combina elogios y criticas en el mismo texto; es esperable una tasa alta de errores en ese segmento.
- El modelo solo procesa las primeras 120 palabras o simbolos; resenas mas largas pierden informacion, lo que puede degradar la prediccion en textos extensos.
- La exactitud global (0,681) es inferior a una linea base clasica (TF-IDF + LinearSVC, 0,703), por lo que no es recomendable como unico componente en un sistema de produccion.
- Requiere replicar exactamente las diez reglas de preprocesado del notebook y usar el vocabulario de 20.000 palabras de `vocab.txt`; cualquier desviacion en la tokenizacion altera la salida.
- La carga del modelo exige importar `token_layer.py` antes de `keras.models.load_model`; no es compatible directamente con la API de `transformers` ni con servidores de inferencia estandar.
- Licencia MIT: permite uso comercial y modificacion con la conservacion del aviso de copyright y la atribucion.
- El modelo esta entrenado solo en arabe y con datos de resenas; su comportamiento fuera de ese dominio (noticias, redes sociales, formularios) no esta evaluado.
- Los resultados del model-index estan marcados como `verified: false`, es decir, son declarados por el autor y no verificados por Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SafaaYaseer/saf-arabic-nlp-project
- Demo (Space): https://huggingface.co/spaces/SafaaYaseer/Arabic-Sentiment-Analyzer
- Notebook en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/SafaaYaseer/saf-arabic-nlp-project/blob/main/notebook.ipynb
- Dataset limpio: https://huggingface.co/datasets/SafaaYaseer/arabic-reviews-clean
- Dataset original: https://huggingface.co/datasets/akhooli/ar_reviews_100k_3
