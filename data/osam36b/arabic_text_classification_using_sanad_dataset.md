# osam36b/Arabic_Text_Classification_Using_SANAD_Dataset

## Resumen

El modelo `osam36b/Arabic_Text_Classification_Using_SANAD_Dataset` es un clasificador de texto en arabe basado en una red neuronal recurrente (RNN) implementada con Keras y TensorFlow. Lo desarrolla el usuario de Hugging Face osam36b y su proposito es asignar textos y quejas en arabe a una de siete categorias tematicas: cultura, economia, medicina, politica, religion, deportes y tecnologia. El modelo se ha entrenado sobre el dataset SANAD (haithemhermessi/sanad-dataset), una coleccion de noticias arabes etiquetadas por tematica.

A diferencia de los grandes modelos generativos, se trata de un modelo discriminativo pequeno y especializado, empaquetado en formato nativo de Keras (`.keras`) junto con su tokenizer y el mapeo de clases. Su relevancia practica esta en servir como componente ligero de enrutamiento o etiquetado tematico en pipelines de procesamiento de lenguaje natural en arabe, con un coste computacional bajo y una licencia permisiva (MIT).

El repositorio incluye ademas una interfaz Gradio (`app.py`) y un `requirements.txt` para ejecutar la clasificacion de forma interactiva en local. No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto ni los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN (red neuronal recurrente) sobre Keras/TensorFlow |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo Keras) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | `.keras` (formato nativo de Keras) con tokenizer y mapeo de clases incluidos en `exported_model/` |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de un modelo de red neuronal recurrente (RNN) para clasificacion de texto, sin especificar la celda concreta (LSTM, GRU o RNN simple), el numero de capas, las dimensiones de los embeddings ni la estrategia de tokenizacion. El entrenamiento se realizo sobre el dataset SANAD, un corpus de noticias arabes organizado en siete categorias tematicas (cultura, economia, medicina, politica, religion, deportes y tecnologia).

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de regularizacion, aumento de datos o ajuste fino posterior. Tampoco se mencionan innovaciones tecnicas como atencion o decodificacion especulativa, lo cual es coherente con un clasificador recurrente clasico. El repositorio ocupa 0,2 GB, lo que sugiere un modelo de tamano moderado con pesos y artefactos auxiliares.

## Capacidades

- Clasificacion de texto arabe en siete categorias fijas: cultura, economia, medicina, politica, religion, deportes y tecnologia.
- Etiquetado de quejas y textos de opinion en funcion de su tematica.
- Procesamiento de texto en arabe exclusivamente (monolingue).
- Inferencia ligera mediante TensorFlow/Keras, apta para entornos con pocos recursos.
- Interfaz interactiva lista para usar mediante Gradio (`app.py`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo de agentes ni mantiene conversaciones multi-turno.

## Casos de uso

- Enrutamiento tematico de noticias: dado un titular o cuerpo de noticia en arabe, el modelo lo asigna a una de las siete categorias para alimentar un CMS o un sistema de recomendacion de contenidos.
- Triaje de quejas de clientes: en un centro de atencion en arabe, clasificar automaticamente las reclamaciones por area (economia, medicina, tecnologia, etc.) para dirigirlas al departamento correspondiente.
- Moderacion y organizacion de foros: etiquetar grandes volumenes de mensajes de una comunidad arabe por tematica para facilitar la busqueda y el filtrado.
- Analisis de opinion sectorial: agregar textos por categoria para estudiar la distribucion tematica de menciones en redes o prensa.
- Preprocesamiento en pipelines de NLP: usar el clasificador como primer paso antes de modelos generativos o de resumen, reduciendo el dominio de entrada.
- Prototipado rapido con Gradio: desplegar una demo interactiva en local para validar la utilidad del etiquetado antes de invertir en un modelo mayor.
- Filtrado de datasets: clasificar corpus arabes no etiquetados para construir subconjuntos tematicos de entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,2 GB) y la naturaleza de un clasificador RNN, se espera que quepa holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Opciones de despliegue: TensorFlow/Keras nativo, servidor Gradio incluido (`app.py`), y exportacion a TensorFlow Serving o TFLite si se requiere optimizacion.
- Latencia y throughput: no disponibles; al ser un modelo recurrente pequeno, se espera baja latencia por muestra, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osam36b/Arabic_Text_Classification_Using_SANAD_Dataset | RNN Keras | no disponible | no disponible | MIT | Hugging Face |
| Modelos BERT arabes (p. ej. aubmindlab/bert-base-arabertv2) | Transformer encoder | ~110M (base) | 512 tokens | MIT/Apache segun variante | Hugging Face |
| MARBERT | Transformer encoder | ~163M | 512 tokens | MIT | Hugging Face |
| Clasificadores lineales (TF-IDF + SVM/LogReg) | No neuronal | no aplica | no aplica | variable | Librerias clasicas |

Los transformers arabes como AraBERT o MARBERT suelen ofrecer mejor rendimiento en clasificacion gracias a su preentrenamiento masivo, a costa de mayor tamano y requisitos de hardware. Este modelo RNN es mas ligero y sencillo de desplegar, pero no se dispone de metricas para comparar su precision de forma objetiva.

## Limitaciones y advertencias

- Solo admite texto en arabe; no procesa otros idiomas.
- El conjunto de clases es fijo (siete categorias); no admite etiquetas personalizadas sin reentrenamiento.
- No se han publicado metricas de evaluacion (exactitud, F1), por lo que su calidad real es desconocida.
- Riesgo de sesgo derivado del dataset SANAD: la distribucion tematica de las noticias de entrenamiento puede no reflejar dominios como quejas de clientes o mensajes informales.
- Posible degradacion con texto dialectal, coloquial o muy corto, ya que el corpus de entrenamiento son noticias formales.
- No es un modelo generativo: no puede explicar sus decisiones ni generar texto.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se documentan limitaciones de contexto ni tecnicas de manejo de entradas largas; textos extensos podrian truncarse sin aviso.
- El repositorio incluye codigo de aplicacion (`app.py`) que debe revisarse antes de desplegarlo en un entorno de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osam36b/Arabic_Text_Classification_Using_SANAD_Dataset
- Dataset SANAD: https://huggingface.co/datasets/haithemhermessi/sanad-dataset
