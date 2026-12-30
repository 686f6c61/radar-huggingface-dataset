# shawqiyahia/ar_reviews_camel_tfidf_logreg

## Resumen

`shawqiyahia/ar_reviews_camel_tfidf_logreg` es un clasificador de sentimiento para resenas en arabe desarrollado por el usuario shawqiyahia. No es un modelo de lenguaje neuronal, sino un pipeline clasico de aprendizaje automatico supervisado que combina vectorizacion TF-IDF con regresion logistica. Se entrena sobre la coleccion Arabic 100K Reviews y utiliza CAMeL Tools para la normalizacion morfologica del arabe.

El proyecto resuelve la tarea de clasificar resenas arabes en categorias de sentimiento (el numero exacto de clases no disponible). Por su naturaleza ligera, este tipo de modelo sirve como referencia y linea base frente a clasificadores neuronales o LLM, y es util en entornos con recursos limitados o como componente de pipelines de analisis de opinion.

El repositorio incluye datos limpios en formato Parquet, el modelo entrenado en `joblib`, el codigo de preprocesamiento y un fichero de metricas. El autor indica que el proyecto tiene fines educativos en el marco de un curso de procesado de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico: TF-IDF + regresion logistica |
| Parametros totales | No disponible (vectorizador TF-IDF + clasificador lineal; el tamano del repo es 0,0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de palabras, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (no aplica a este tipo de modelo) |
| Idiomas soportados | Arabe (unico idioma para el que el pipeline fue disenado) |
| Licencia | no disponible |
| Formato de pesos | joblib (`ar_reviews_tfidf_logistic_regression.joblib`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos etapas: un vectorizador TF-IDF que transforma cada resena limpia en un vector disperso de n-gramas ponderados, seguido de un clasificador de regresion logistica entrenado sobre representaciones continuas. No emplea redes neuronales ni mecanismos de atencion.

El preprocesamiento documentado en la model card comprende: eliminacion de simbolos y numeros, eliminacion de diacriticos arabes, normalizacion de caracteres mediante CAMeL Tools, eliminacion de espacios redundantes, retirada de stopwords arabes conservando las palabras de negacion y aplicacion del Arabic Light Stemmer. El conjunto de entrenamiento es Arabic 100K Reviews. No se especifican datos sobre divididos de validacion o test, hiperparametros, numero de iteraciones ni el numero exacto de clases.

## Capacidades

- Clasificacion de sentimiento en resenas en arabe en categorias de polaridad (numero de clases no disponible).
- Analisis de opinion a nivel de documento o de fragmento corto, procesando resenas individuales ya limpiadas.
- Funcionamiento como linea base reproducible para comparar con modelos neuronales o basados en transformers.
- Inferencia en CPU con requisitos minimos de memoria.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision, audio ni razonamiento multi-paso.
- No admite input arbitrario sin pasar antes por el script `preprocess.py`; la calidad del resultado depende del preprocesamiento.

## Casos de uso

- Clasificacion de resenas de comercio electronico en arabe: procesar lotes de opiniones de productos y asignarles una etiqueta de sentimiento para agregar puntuaciones por articulo o tienda.
- Monitorizacion de marca en redes sociales: filtrar menciones y resenas arabes en tiempo real y separar positivas y negativas para escalar alertas al equipo de soporte.
- Triaje de tickets y encuestas de satisfaccion: priorizar quejas negativas en un conjunto de respuestas abiertas escritas en arabe antes de la revision humana.
- Analisis de opinion de bajo coste en entornos sin GPU: ejecutar el pipeline completo sobre CPU en servidores modestos donde no es viable desplegar un LLM.
- Linea base para investigacion academica: comparar frente a modelos neuronales o transformers multilingues para evaluar cuanto aporta el aumento de complejidad sobre TF-IDF + regresion logistica.
- Analisis de resenas de aplicaciones moviles: procesar comentarios en arabe de tiendas de aplicaciones y clasificar el sentimiento por aplicacion con un componente ligero integrable en un pipeline de ingest a diario.
- Filtrado previo a etiquetado humano: seleccionar candidatos negativos para animar el etiquetado activo de un conjunto de datos mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `metrics.json` con resultados de evaluacion, pero los valores numericos no se han incluido en la informacion proporcionada. No se inventan cifras.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un clasificador lineal sobre TF-IDF y funciona en CPU. Huella de memoria estimada en decenas de megabytes segun vocabulario TF-IDF, aunque no hay datos empiricos publicados.
- GPU: no requiere GPU. Cualquier CPU moderna es suficiente; el cuello de botella sera el preprocesamiento con CAMeL Tools.
- Tarjetas consumer: funciona en cualquier portatil sin necesidad de GPU dedicada.
- Despliegue: inferencia mediante Python y `joblib.load`; no dispone de servidores dedicados como vLLM, TGI u Ollama por no ser un modelo generativo. Puede exponerse mediante FastAPI, Flask o integrado en un worker de procesamiento por lotes.
- Latencia y throughput: no disponibles. Por la naturaleza del modelo se espera inferencia en milisegundos por documento en CPU, pero el dato no esta publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shawqiyahia/ar_reviews_camel_tfidf_logreg` | TF-IDF + regresion logistica | No disponible | No aplica | no disponible | Hugging Face |
| Modelos SVM lineales entrenados sobre Arabic 100K Reviews | Clasico | No disponible | No aplica | no disponible | No disponible |
| Transformers arabes como AraBERT (`aubmindlab/bert-base-arabertv2`) | Transformer basado en BERT | ~110M | 512 tokens habitualmente | Licencia de AUB MIND Lab | Hugging Face |
| LLM multilingues en 7B-9B | Transformer generativo | 7B-9B | 8K-128K | variable | Hugging Face |

La comparativa con benchmarks no disponible: no hay datos numericos del modelo en la informacion proporcionada para contrastar rendimiento real frente a AraBERT u otras alternativas.

## Limitaciones y advertencias

- Modelo de bolsa de palabras: no captura orden sintactico ni relaciones a larga distancia; puede fallar con niegas dobles o construcciones complejas pese a conservar las palabras de negacion.
- Dependencia critica de CAMeL Tools y del pipeline `preprocess.py`: cualquier cambio en la normalizacion o en el stemmer afecta a la calidad de la inferencia.
- Numero de clases y cardinalidad del etiquetado no documentados; antes de usar en produccion hay que inspeccionar `metrics.json` y el mapeo de etiquetas.
- Sesgos potenciales derivados del corpus Arabic 100K Reviews (dominio especifico, posible sobrerrepresentacion de determinados dialectos o categorias de producto); no hay evaluacion de sesgos publicada.
- No se conoce la licencia, por lo que no se puede garantizar el uso comercial sin contactar con el autor.
- Proyecto con menos de una descarga y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- Autor declara que tiene fines educativos; la calidad y validez del modelo deben verificarase antes de integrarlo en sistemas reales.
- No es un LLM y no genera texto; cualquier expectativa propia de un generativo (explicaciones, resumenes, extraccion) debe cubrirse con otro componente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shawqiyahia/ar_reviews_camel_tfidf_logreg
- Repositorio de CAMeL Tools (herramienta de normalizacion citada): https://github.com/CAMeL-Lab/camel_tools
- Dataset Arabic 100K Reviews citado en la model card: no disponible el enlace concreto en la informacion proporcionada
- Paper del dataset Arabic 100K Reviews: no disponible en la informacion proporcionada
- Demo o blog adicional: no disponible
