# Only-A7med/fake-tweets-detection

## Resumen

El repositorio `Only-A7med/fake-tweets-detection` no contiene un modelo de lenguaje generativo, sino un conjunto de artefactos de clasificacion binaria de tuits en ingles, etiquetados como reales (1) o falsos (0). Lo publica Only-A7med como material complementario del articulo "Fake Tweets Detection using Bi-LSTM with GloVe Embedding", presentado en ICCIKE 2025. Incluye dos aproximaciones: una linea base de TF-IDF con regresion logistica (formato joblib) y una red Bi-LSTM con embeddings GloVe de 100 dimensiones (formato Keras 3).

La relevancia del repositorio no reside en la arquitectura, sino en la metodologia de evaluacion. El autor publica dos conjuntos de artefactos bajo protocolos distintos: `paper`, que augmenta el dataset antes de dividir y por tanto presenta fuga de informacion entre entrenamiento y test, y `safe`, que divide primero y augmenta solo el lado de entrenamiento. Este segundo protocolo ofrece cifras honestas de generalizacion y es el que se sirve por defecto en la aplicacion Flask del proyecto.

El modelo trabaja exclusivamente con texto de tuits en ingles, tiene un contexto fijo de 64 tokens y un vocabulario de 50.000 entradas, del cual GloVe cubre aproximadamente la mitad (25.365 tokens en el protocolo `paper`, 25.209 en `safe`). El repositorio ocupa 0,2 GB y esta liberado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-LSTM (Keras 3) con capa TextVectorization integrada y embeddings GloVe 100-d; linea base TF-IDF + regresion logistica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud de secuencia fija) |
| Tipos de cuantizacion | no disponible (no se publican versiones cuantizadas; artefactos en joblib y Keras nativo) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn pipeline) y .keras (Keras 3) |

## Arquitectura y entrenamiento

La linea base es un pipeline de scikit-learn que combina vectorizacion TF-IDF con un clasificador de regresion logistica. El modelo principal es una red Bi-LSTM con 64 unidades LSTM, capa densa de 64 unidades, vocabulario de 50.000 tokens, longitud de secuencia 64 y batch size 128. La capa `TextVectorization` esta embebida en el modelo, de modo que consume cadenas de texto sin tokenizador externo. Los embeddings son GloVe 6B de 100 dimensiones (Stanford NLP), con una cobertura de 25.365 de 50.000 tokens en el protocolo `paper` y 25.209 en `safe`.

El entrenamiento se realizo exclusivamente en CPU (Intel Core i5-13500H, 12 nucleos, 15,6 GB de RAM, Windows 11, Python 3.11.9, TensorFlow 2.21.0, Keras 3.15.1, scikit-learn 1.9.0), con semilla 42 en todas las librerias. Tiempos: 32,1 s (paper) y 34,6 s (safe) para la regresion logistica; 19,5 min (paper) y 18,6 min (safe) para la Bi-LSTM. El dataset es TruthSeeker 2023 (Canadian Institute for Cybersecurity, University of New Brunswick), del que tras limpieza se conservaron 134.198 filas (68.930 reales, 65.268 falsas). No se menciona RLHF ni DPO; es entrenamiento supervisado clasico.

La innovacion metodologica destacable es la publicacion de dos protocolos: `paper` augmenta a 200.000 filas antes del split 80/20 (variantes de un mismo tuit pueden caer en ambos lados, con fuga), mientras que `safe` divide primero los tuits originales 80/20 y augmenta solo el entrenamiento hasta 160.000 filas, garantizando que ninguna fila de test aparezca en entrenamiento ni como variante.

## Capacidades

- Clasificacion binaria de texto: devuelve P(real) para un tuit en ingles, con umbral de decision 0,5.
- Deteccion de desinformacion en redes sociales: etiqueta contenido como real o falso segun patrones aprendidos del dataset TruthSeeker.
- Procesamiento de texto crudo: la Bi-LSTM integra su propia capa de vectorizacion, sin tokenizador separado.
- Inferencia en CPU: ambos artefactos funcionan sin GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Multilingue: no, solo ingles (el directorio `arabic/` esta reservado para una extension bilingue aun no publicada).

## Casos de uso

- Moderacion de contenido en plataformas de microblogging: el modelo clasifica tuits en tiempo real con inferencia en CPU y latencia baja, adecuado para prefiltrar grandes volumenes antes de revision humana.
- Verificacion periodistica asistida: un redactor puede pasar un tuit sospechoso al clasificador para obtener una probabilidad de falsedad como senal adicional, no como veredicto.
- Investigacion academica sobre desinformacion: el repositorio ofrece artefactos reproducibles con dos protocolos documentados, util para comparar metodologias de evaluacion y detectar fuga de datos.
- Docencia en NLP: la simplicidad del pipeline (TF-IDF + regresion logistica y Bi-LSTM + GloVe) lo hace apropiado para cursos introductorios de clasificacion de texto.
- Integracion en pipelines de monitorizacion de campanas: procesamiento por lotes de conjuntos de tuits para detectar patrones de contenido falso en periodos electorales o crisis.
- Prototipado rapido en Flask: el autor incluye una aplicacion Flask que sirve los artefactos `safe` por defecto, util como punto de partida para demos internas.
- Filtrado previo en sistemas de analisis de sentimiento: descartar tuits clasificados como falsos antes de agregar opiniones, reduciendo ruido en el analisis.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el conjunto de test retenido de cada protocolo:

| Protocolo | Modelo | Accuracy | Precision | Recall | F1 | n test |
|---|---|---|---|---|---|---|
| paper | TF-IDF + regresion logistica | 0,9721 | 0,9714 | 0,9746 | 0,9730 | 40.000 |
| paper | Bi-LSTM + GloVe | 0,9684 | 0,9751 | 0,9632 | 0,9691 | 40.000 |
| safe | TF-IDF + regresion logistica | 0,9774 | 0,9762 | 0,9799 | 0,9780 | 26.804 |
| safe | Bi-LSTM + GloVe | 0,9583 | 0,9287 | 0,9951 | 0,9608 | 26.804 |

Los autores originales del articulo reportan 98,1 % (regresion logistica) y 98,2 % (Bi-LSTM) sobre un split de 40.000 tuits; son sus cifras publicadas, no mediciones de estos artefactos. En el protocolo `safe`, la Bi-LSTM muestra un recall muy alto (0,9951) con precision mas baja (0,9287), es decir, tiende a clasificar como reales tuits que podrian ser falsos.

## Requisitos de hardware

- VRAM estimada: no aplica; ambos modelos se ejecutan en CPU sin GPU.
- GPU recomendadas: ninguna necesaria. El entrenamiento se hizo en CPU y la inferencia es igualmente viable en CPU.
- Cabe en cualquier equipo consumer: el entrenamiento completo se realizo en un Intel Core i5-13500H con 15,6 GB de RAM.
- Opciones de despliegue: carga directa con `joblib.load` (linea base) y `keras.saving.load_model` (Bi-LSTM) via `huggingface_hub`; el autor incluye una aplicacion Flask. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponibles como cifras medidas; el entrenamiento de la regresion logistica tarda unos 32-35 s y la Bi-LSTM unos 19 min en el hardware citado, lo que da una idea del orden de magnitud, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Only-A7med/fake-tweets-detection | Bi-LSTM + GloVe / TF-IDF + LR | no disponible | 64 tokens | MIT | Hugging Face, 104 descargas |
| Modelos de clasificacion de desinformacion comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada, por lo que no se puede establecer una comparativa con cifras verificables.

## Limitaciones y advertencias

- Solo ingles: no procesa texto en otros idiomas; el directorio `arabic/` esta reservado pero vacio.
- Contexto muy limitado: 64 tokens, insuficiente para hilos largos o articulos completos.
- Cobertura parcial de vocabulario: GloVe solo cubre aproximadamente la mitad del vocabulario de 50.000 tokens, lo que degrada el rendimiento en jerga, neologismos o abreviaturas no vistas.
- Riesgo de fuga en el protocolo `paper`: las cifras de ese protocolo no son una estimacion de generalizacion; para uso real deben usarse los artefactos `safe`.
- Desequilibrio precision-recall en la Bi-LSTM `safe`: recall de 0,9951 frente a precision de 0,9287, con tendencia a clasificar como reales tuits falsos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir falsos positivos y falsos negativos con alta confianza; no debe usarse como veredicto automatico sin revision humana.
- Sesgos del dataset: entrenado sobre TruthSeeker 2023, los sesgos de ese corpus (temas, periodo temporal, distribucion de fuentes) se transfieren al clasificador.
- Licencia MIT para el codigo y artefactos, pero el dataset subyacente (TruthSeeker) exige citar el articulo de Dadkhah et al. en cualquier uso o redistribucion; no tiene restriccion de uso comercial segun los terminos del Canadian Institute for Cybersecurity.
- El mirror de Kaggle del dataset no declara licencia propia; los terminos autoritativos son los del CIC.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas; usarlo fuera de la clasificacion binaria de tuits en ingles dara resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/Only-A7med/fake-tweets-detection
- Repositorio de codigo: https://github.com/Only-A7med/Fake-Tweets-Detection
- Articulo (DOI): https://doi.org/10.1109/ICCIKE67021.2025.11318261
- Dataset TruthSeeker (DOI): https://doi.org/10.1109/TCSS.2023.3322303
- Mirror del dataset en Kaggle: https://www.kaggle.com/datasets/sudishbasnet/truthseekertwitterdataset2023
- GloVe 6B (Stanford NLP): no disponible en la informacion proporcionada
