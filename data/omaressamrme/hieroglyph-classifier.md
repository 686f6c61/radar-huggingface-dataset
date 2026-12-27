# omaressamrme/hieroglyph-classifier

## Resumen

Hieroglyph classifier es un modelo de clasificacion de imagenes basado en una red neuronal convolucional (CNN) en Keras/TensorFlow que identifica signos jeroglificos egipcios a partir de su codigo Gardiner. Lo desarrolla omaressamrme y esta disenado para recibir un recorte ya segmentado de un signo individual (50x75 px, trazos oscuros sobre fondo claro) y devolver una distribucion de probabilidad sobre 59 clases correspondientes a otros tantos signos del catalogo Gardiner.

El modelo se entreno con 3.674 recortes de glifos anotados manualmente procedentes de los Textos de las Piramides de Unas, extraidos del GlyphDataset de Franken y van Gemert (ACM Multimedia 2013), cubriendo los 59 signos con al menos diez ejemplos. Con 2,1 millones de parametros y una arquitectura CNN sencilla, alcanza un 96,9 % de precision top-1 y un 99,7 % de precision top-5 sobre el conjunto de test estratificado (735 glifos), lo que lo hace relevante como herramienta ligera de asistencia a la transcripcion epigrafica y como caso de estudio de clasificacion en dominio especializado con pocos datos.

Es un modelo de clasificacion pura: no detecta signos en fotografias de muros ni traduce texto jeroglifico. Su interes practico esta en pipelines de digitalizacion de inscripciones donde un paso previo de segmentacion aisla cada signo y el modelo propone codigos Gardiner candidatos para revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (3 bloques de 2 convoluciones 3x3 con BatchNorm, max-pooling y dropout; capa Flatten, densa de 256 unidades con BatchNorm y dropout 0,5, softmax de 59 clases) |
| Parametros totales | 2,1 millones |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes de 50x75 px en escala de grises) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision); etiquetas de salida en codigos Gardiner |
| Licencia | MIT |
| Formato de pesos | Keras (`model.keras`), libreria keras / TensorFlow |

## Arquitectura y entrenamiento

La red consta de tres bloques convolucionales con 32, 64 y 128 filtros respectivamente; cada bloque aplica dos convoluciones 3x3 con BatchNorm, seguido de max-pooling y dropout. Tras el ultimo bloque, una capa Flatten alimenta una capa densa de 256 unidades con BatchNorm y dropout de 0,5, y finalmente una capa softmax de 59 clases. El total es de 2,1 millones de parametros.

El entrenamiento se realizo con el optimizador Adam a tasa 1e-3, `ReduceLROnPlateau`, tamano de lote 32, pesos de clase amortiguados con raiz cuadrada para compensar el desequilibrio entre signos, y aumento de datos ligero de traslacion y zoom con relleno blanco. Se aplico parada temprana sobre la precision de validacion con paciencia 20; el mejor modelo se obtuvo en la epoca 34 de un total de 54, con un tiempo de entrenamiento de 14 minutos en CPU. El script exacto es `train_v2.py` del repositorio, y las metricas completas estan en `metrics.json` y la carpeta `results/`.

## Capacidades

- Clasificacion de imagenes de glifos jeroglificos individuales en 59 clases de codigos Gardiner.
- Salida de probabilidades por clase (softmax), lo que permite umbralizar la confianza y rechazar predicciones ambiguas.
- Precisión top-5 del 99,7 %, util para ofrecer una lista corta de candidatos a revision humana.
- Funcionamiento en CPU: el entrenamiento completo se hizo en 14 minutos, por lo que la inferencia es muy ligera.
- No soporta deteccion de signos en imagenes completas de muros, ni segmentacion, ni traduccion de texto, ni tool calling, ni agentes, ni capacidades multilingues.

## Casos de uso

- Asistencia a la transcripcion epigrafica: tras segmentar un muro en signos individuales, el modelo propone el codigo Gardiner de cada recorte y el egiptologo valida o corrige, acelerando el proceso de catalogacion.
- Digitalizacion de archivos arqueologicos: para lotes de fotografias ya recortadas de inscripciones, clasificar automaticamente los signos y generar metadatos estructurados (codigos Gardiner) indexables en bases de datos.
- Control de calidad en datasets academicos: comprobar anotaciones existentes comparando la etiqueta humana con la prediccion del modelo en recortes normalizados; las discrepancias senalan posibles errores de etiquetado.
- Educacion y divulgacion: integrado en una aplicacion web o demo (el autor publica un Space) que, dado un recorte de un signo, muestra los cinco codigos mas probables y su confianza.
- Preprocesamiento para traduccion automatica: servir como primer eslabon de una cadena que convierte imagenes de inscripciones en secuencias de codigos Gardiner, entrada de un sistema posterior de transliteracion o traduccion.
- Investigacion en clasificacion con pocos datos: el modelo y su script de entrenamiento sirven como linea base reproducible para experimentos de clasificacion en dominios especializados con clases desequilibradas, con licencia MIT y pesos abiertos.
- Filtrado con umbral de confianza: usando la puerta de confianza indicada por el autor (>= 0,95), el modelo responde al 90 % de los glifos con un 99,5 % de precision, lo que permite automatizar la mayoria de las clasificaciones y derivar solo los casos dudosos a revision manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Top-1 accuracy | 0,9687 | Test estratificado (20 %, 735 glifos) |
| Top-5 accuracy | 0,9973 | Test estratificado (20 %, 735 glifos) |
| Macro F1 | 0,9388 | Test estratificado (20 %, 735 glifos) |
| Puerta de confianza >= 0,95 | Responde al 90 % de los glifos con 99,5 % de precision | Test estratificado |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 2,1 millones de parametros en float32 los pesos ocupan unos 8 MB y los picos de memoria son minimos.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente para inferencia interactiva. En GPU, cualquier modelo consumer (GTX 10xx en adelante, RTX 20xx/30xx/40xx) funciona sin limitaciones.
- Cabe en cualquier GPU consumer y tambien en CPU; el autor entreno el modelo completo en CPU en 14 minutos.
- Opciones de despliegue: carga directa con TensorFlow/Keras (`tf.keras.models.load_model`), exportacion a TensorFlow SavedModel o TFLite para movil, y servicio mediante TensorFlow Serving o un Space de Hugging Face. No hay conversiones GGUF publicadas.
- Latencia y throughput estimados: no disponibles; dado el tamano de la red y la resolucion de entrada (50x75 px), la inferencia por imagen es del orden de milisegundos en CPU en un sistema convencional, pero no se han aportado mediciones.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia del contexto, el propio autor cita el trabajo previo de Franken y van Gemert (ACM Multimedia 2013) sobre reconocimiento de jeroglificos mediante recuperacion de imagenes como texto, pero no se aportan cifras comparativas que permitan construir una tabla con datos verificables.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| omaressamrme/hieroglyph-classifier | 2,1 M | Imagen 50x75 px, 1 canal | MIT | Pesos Keras en Hugging Face | Top-1 0,969; top-5 0,997; macro F1 0,939 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un solo monumento, un solo estilo de grabado y una sola iluminacion: el modelo se entreno exclusivamente con glifos de los Textos de las Piramides de Unas, por lo que la generalizacion a otras epocas, soportes o condiciones de fotografado no esta garantizada.
- Signos raros: todos los signos con F1 inferior a 0,8 tienen menos de 30 glifos de entrenamiento; los errores se concentran en las clases minoritarias.
- Cobertura parcial: el dataset contiene 172 codigos y el modelo solo cubre 59; 113 codigos tienen demasiados pocos ejemplos para ser cubiertos.
- Requiere entrada preprocesada: el modelo no detecta signos en una fotografia de muro; debe recibir un recorte aislado, en escala de grises, redimensionado a 50x75 px y normalizado a valores en [0, 1].
- No traduce: la salida es un codigo Gardiner, no una traduccion ni una transliteracion del texto.
- Riesgo de alucinacion en clasificacion: la capa softmax siempre asigna una clase entre las 59, aunque el recorte no sea un jeroglifico o corresponda a un codigo no cubierto; se recomienda usar la puerta de confianza (>= 0,95) y revision humana para el 10 % de glifos dudosos.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el dataset GlyphDataset de Franken y van Gemert tambien se distribuye con licencia MIT segun la model card.
- Metricas no verificadas: los resultados del model-index no estan verificados por un tercero y proceden del propio autor.
- Contexto de uso en produccion: no se han publicado estudios de deriva ni evaluaciones fuera de dominio; para despliegues reales conviene validar con una muestra anotada del monumento objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/omaressamrme/hieroglyph-classifier
- Repositorio GitHub: https://github.com/engomaressam/hieroglyph-classifier
- Demo (Space): https://huggingface.co/spaces/omaressamrme/demos
- Notebook de Kaggle: https://www.kaggle.com/code/engomaressam/hieroglyph-classifier-97-on-59-gardiner-signs
- Articulo tecnico: https://dev.to/eng_omaressam_7cb0e2a9c/teaching-a-cnn-to-read-hieroglyphs-969-on-59-signs-and-why-my-first-model-failed-3a2n
- Portafolio del autor: https://omaressam.web.app/#projects
- Dataset de referencia: M. Franken y J. C. van Gemert, "Automatic Egyptian Hieroglyph Recognition by Retrieving Images as Texts", ACM Multimedia 2013 (GlyphDataset, licencia MIT)
