# OneScience-Group/Saluki

## Resumen

Saluki es un modelo de aprendizaje profundo disenado para predecir la vida media del ARNm de mamiferos a partir de secuencias completas de ARNm. Lo desarrolla OneScience-Group y se distribuye con licencia Apache 2.0 en Hugging Face. El modelo aborda un problema biologico concreto: estimar la estabilidad relativa de transcritos de ARNm, una magnitud que influye en la regulacion postranscripcional y en el diseno de terapias basadas en ARNm. La implementacion publicada esta adaptada al ecosistema DTK/DCU de OneScience y utiliza TensorFlow como framework.

A diferencia de los modelos de lenguaje generativos, Saluki es un modelo de regresion supervisada: recibe una secuencia de ARNm de 12.288 posiciones con seis canales por posicion (nucleotidos, marco de lectura del primer codon y sitios de splicing) y devuelve una puntuacion escalar de estabilidad. Su arquitectura combina capas convolucionales unidimensionales con max-pooling para extraer caracteristicas locales y una GRU para agregar contexto de largo alcance, con dos cabezas de salida independientes que comparten el mismo cuerpo.

La relevancia actual del modelo radica en su aplicacion a la ingenieria de ARNm y al analisis de determinantes geneticos de la degradacion del ARNm en mamiferos. El modelo se publica junto con pesos preentrenados, datos oficiales en formato TFRecord y scripts de evaluacion, lo que facilita su reproduccion y su uso como base para analisis de mutagenesis in silico y de motivos de secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D con max-pooling + GRU + capa fully connected; dos cabezas de regresion independientes con cuerpo compartido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12.288 posiciones de secuencia (forma de entrada `(batch, 12288, 6)`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y metadatos; el modelo procesa secuencias de nucleotidos, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | HDF5 (`.h5`: `model0_best.h5`, `model1_best.h5`); datos en TFRecord (`.tfr`) |

## Arquitectura y entrenamiento

Saluki procesa secuencias de ARNm codificadas en seis canales por posicion. Los cuatro primeros canales representan los nucleotidos de la secuencia; el quinto marca el marco de lectura del primer codon dentro de la region codificante; el sexto marca los sitios de splicing. Esta codificacion conjunta permite al modelo aprender senales de estabilidad asociadas tanto a la composicion nucleotidica como a la estructura del transcrito.

El cuerpo del modelo aplica varias capas de convolucion unidimensional seguidas de max-pooling para extraer caracteristicas locales de la secuencia, y una GRU para agregar informacion contextual de largo alcance. La salida pasa por una capa totalmente conectada que produce una puntuacion escalar de vida media. La implementacion contiene dos variantes con la misma arquitectura y cabezas de salida independientes (`data0/model0` y `data1/model1`), entrenadas con perdida MSE, regularizacion L2 y optimizador Adam. La configuracion por defecto se encuentra en `conf/params.json`. El modelo esta implementado en TensorFlow y adaptado al entorno DTK/DCU de OneScience; no se detallan en la informacion disponible el volumen de tokens ni la composicion exacta del conjunto de entrenamiento, aunque los datos oficiales proceden del registro de Zenodo 6326409.

## Capacidades

- Prediccion de vida media relativa de ARNm de mamiferos a partir de secuencias completas.
- Codificacion conjunta de secuencia nucleotidica, marco de lectura del primer codon y sitios de splicing.
- Regresion escalar por muestra con dos cabezas de salida independientes segun la definicion de objetivo (`data0` y `data1`).
- Evaluacion sobre conjuntos de test oficiales en TFRecord con metricas MSE, correlacion de Pearson y R².
- Entrenamiento conjunto de las dos cabezas (dual-task training).
- Base para analisis de caracteristicas de secuencia: analisis de gradientes, mutagenesis in silico y analisis de motivos.
- Validacion de compatibilidad de TensorFlow en el entorno OneScience DTK/DCU.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Prediccion de estabilidad de candidatos terapeuticos de ARNm: dado un transcrito completo, el modelo devuelve una puntuacion de estabilidad relativa que permite priorizar disenos antes de validacion experimental, gracias a su capacidad de procesar secuencias de hasta 12.288 posiciones.
- Analisis de determinantes geneticos de la degradacion: el modelo sirve para estudiar que regiones de la secuencia (codones, sitios de splicing) contribuyen a la estabilidad, mediante mutagenesis in silico y analisis de gradientes sobre la entrada.
- Evaluacion reproducible en el conjunto de test oficial: los scripts incluidos (`scripts/predict.py`) calculan MSE, Pearson y R² sobre los TFRecord oficiales, lo que permite comparar variantes del modelo con una referencia comun.
- Filtrado en pipelines de diseno de ARNm: integrado como etapa de scoring dentro de un flujo que genere multiples variantes de secuencia y necesite descartar las menos estables antes de sintesis.
- Entrenamiento dual-task sobre dos definiciones de objetivo: el uso de dos cabezas independientes permite modelar la estabilidad bajo dos procesamientos de etiqueta distintos y comparar su comportamiento.
- Investigacion en biologia computacional: como modelo base para experimentos de interpretabilidad sobre secuencias de ARNm, aprovechando la separacion entre extraccion local (CNN) y agregacion global (GRU).
- Validacion de infraestructura DCU: el paquete sirve como caso de prueba para verificar que TensorFlow construye y ejecuta modelos en el entorno DTK/DCU de OneScience.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe las metricas de evaluacion empleadas (MSE, correlacion de Pearson y R²) y los scripts para calcularlas sobre los conjuntos de test oficiales, pero no incluye valores concretos.

## Requisitos de hardware

- Memoria de dispositivo recomendada: al menos 8 GB.
- Hardware recomendado: DCU en el entorno OneScience DTK; la adaptacion actual se ha validado en BW DCU.
- Soporta inferencia y entrenamiento en un solo dispositivo.
- Entorno de software: DTK 26.04 y paquete DTK TensorFlow 2.18.0; Python 3.11 con el entorno `onescience[bio-dcu]`.
- Opciones de despliegue: scripts de inferencia incluidos (`scripts/predict.py`) sobre TensorFlow; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saluki (OneScience-Group) | CNN 1D + GRU, regresion | Secuencia de ARNm de 12.288 posiciones, 6 canales | Puntuacion escalar de vida media | Apache 2.0 | Pesos `.h5` y datos TFRecord en Hugging Face |
| Modelos de prediccion de vida media de ARNm alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La puntuacion de salida es un objetivo de regresion aprendido segun el preprocesamiento oficial de las etiquetas; no debe interpretarse directamente como horas de vida media.
- El modelo se ha entrenado para ARNm de mamiferos; su aplicacion a otras especies o tipos de transcrito no esta validada en la informacion disponible.
- La evaluacion depende de los conjuntos de test oficiales en TFRecord; no se documentan resultados en dominios externos.
- No se detallan sesgos especificos ni tasas de error en la model card.
- El uso esta condicionado al entorno DTK/DCU y a versiones concretas de DTK y TensorFlow (DTK 26.04, TensorFlow 2.18.0), lo que puede limitar la portabilidad a otras plataformas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo no es generativo ni conversacional; no debe emplearse para tareas de lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/Saluki
- Paper: https://genomebiology.biomedcentral.com/articles/10.1186/s13059-022-02811-x
- Dataset oficial (Zenodo 6326409): https://zenodo.org/records/6326409
- Entorno OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
