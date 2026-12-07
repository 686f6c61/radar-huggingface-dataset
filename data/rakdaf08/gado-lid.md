# rakdaf08/gado-lid

## Resumen

GADO-LID es la primera etapa del pipeline GADO (Guess language, translate, Detect Opinion), un sistema de tres fases orientado a lenguas regionales de Indonesia. Este repositorio contiene unicamente los pesos del clasificador de identificacion de idioma, desarrollado por rakdaf08 (Kefas Kurnia Jonathan) como proyecto final del curso IF5153 Advanced Natural Language Processing del Institut Teknologi Bandung. El modelo resuelve un problema concreto: determinar en que lengua regional indonesia esta escrita una frase y etiquetar por palabras las frases con mezcla de codigos (code-switching).

A diferencia de la mayoria de modelos publicados en Hugging Face, no se trata de una red neuronal transformer, sino de un clasico de machine learning implementado con scikit-learn: una combinacion de vectorizacion TF-IDF a nivel de caracteres con un clasificador lineal LinearSVC. El repositorio incluye tambien variantes baseline (Naive Bayes), un etiquetador lexico a nivel de token y modelos CRF para el etiquetado por palabras. El conjunto cubre doce idiomas: indonesio, javanes, sundanes, minangkabau, madures, batak toba, betawi, makassar, malayo ambones, bima, musi y rejang.

Su relevancia radica en el enfoque de eficiencia: con solo 0,1 GB de repositorio y una inferencia de coste minimo (sin paso forward de transformer), alcanza un 0,973 de accuracy y 0,964 de macro-F1 en el test de NusaWrites, practicamente a la par de un NusaBERT-base afinado (0,974 / 0,968). Para pipelines de bajo recurso o despliegues con restricciones de latencia y computo, esta relacion rendimiento-coste es el argumento principal del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF a nivel de caracteres + LinearSVC (scikit-learn); variantes Naive Bayes, CRF y lookup lexico |
| Parametros totales | no disponible (modelo lineal, no neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por frase, sin ventana fija declarada) |
| Tipos de cuantizacion | no aplica (pesos serializados con joblib, no cuantizables como red neuronal) |
| Idiomas soportados | ind, jav, sun, min, mad, bbc, bew, mak, abs, bhp, mui, rej (12 lenguas) |
| Licencia | Apache-2.0 |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El clasificador por defecto es un pipeline clasico de procesamiento de lenguaje natural: extraccion de caracteristicas mediante TF-IDF sobre n-gramas de caracteres y clasificacion con LinearSVC (support vector machine con kernel lineal). Esta eleccion evita el coste de un transformer y captura patrones morfologicos y ortograficos distintivos entre lenguas cercanas, que es precisamente donde los n-gramas de caracteres rinden bien. El repositorio incluye ademas un baseline de Naive Bayes con la misma vectorizacion, un etiquetador lexico a nivel de token (con variantes entrenadas solo con el lexico de NusaX y con lexico mas corpus), y tres modelos CRF para el etiquetado por palabras: uno entrenado con 150 frases anotadas a mano, otro con datos sinteticos de code-switching y otro con ambos.

Los datos de entrenamiento provienen de los corpus indonlp/nusawrites e indonlp/NusaX-senti. La evaluacion se realiza sobre el conjunto de test reservado de NusaWrites con clasificacion de 12 clases. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos mas alla de la generacion sintetica de code-switching para los CRF. Tampoco se indica el uso de RLHF ni DPO, algo esperable en un modelo de este tipo.

## Capacidades

- Identificacion de idioma a nivel de frase entre 12 lenguas de Indonesia (indonesio y lenguas regionales).
- Etiquetado a nivel de token para frases con mezcla de codigos (code-switching), asignando una lengua a cada palabra.
- Clasificacion de texto corto y largo, con precision que varia segun la longitud de la frase.
- Deteccion de lengua en textos provenientes de dominios similares al corpus de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Capacidades multilingues limitadas al conjunto de lenguas indonesias listado; no cubre otras familias linguisticas.

## Casos de uso

- Preprocesado en pipelines de traduccion automatica: el pipeline GADO completo usa esta etapa para decidir a que lengua traducir antes de aplicar el modelo de traduccion, de modo que se evita enviar texto javanes a un traductor de indonesio estandar.
- Moderacion y filtrado de contenido en plataformas indonesias: clasificar rapidamente el idioma de comentarios y publicaciones para enrutarlos al equipo o al modelo de moderacion adecuado, con un coste de inferencia minimo por frase.
- Analisis de opinion multilingue: la segunda y tercera etapa del pipeline GADO (detect opinion) dependen de esta identificacion previa para normalizar y analizar sentimiento en lenguas regionales, un caso habitual en el corpus NusaX-senti.
- Enrutamiento en sistemas de atencion al cliente: detectar si un mensaje entrante esta en indonesio o en una lengua regional permite dirigirlo a un agente humano o a una plantilla de respuesta adecuada.
- Etiquetado linguistico de corpus para investigacion: el modelo a nivel de token facilita anotar corpus con mezcla de codigos, tarea costosa manualmente y frecuente en linguistica de lenguas de bajo recurso.
- Despliegue en entornos con recursos limitados: al ser un modelo lineal de scikit-learn, puede ejecutarse en CPU en servidores modestos o incluso en dispositivos edge, sin GPU, lo que lo hace viable para proyectos academicos o de ONG con presupuesto reducido.
- Construccion de datasets de entrenamiento: usar el clasificador para preetiquetar grandes volumenes de texto antes de una revision humana, acelerando la creacion de corpus anotados para lenguas regionales.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado de NusaWrites, clasificacion de 12 clases:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Baseline mayoritario | 0,106 | 0,016 |
| TF-IDF de caracteres + Naive Bayes | 0,952 | 0,931 |
| fastText | 0,955 | 0,948 |
| **TF-IDF de caracteres + LinearSVC** (desplegado) | **0,973** | **0,964** |
| NusaBERT-base afinado | 0,974 | 0,968 |

La precision depende de la longitud de la frase: 0,90 en frases de menos de 5 tokens y 0,99 en frases de mas de 15 tokens. La precision tambien cae de forma considerable cuando el texto proviene de una fuente distinta al corpus de entrenamiento.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: no aplica, pero el modelo completo ocupa 0,1 GB en disco y puede cargarse en memoria RAM de cualquier equipo.
- Opciones de despliegue: scikit-learn con joblib directamente en Python, o a traves del codigo del repositorio GADO (src.task1_lid.predict). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo transformer.
- Latencia y throughput: no se publican cifras concretas; al ser un modelo lineal, la latencia por frase es del orden de microsegundos a milisegundos en CPU, muy inferior a un paso forward de transformer.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Accuracy (NusaWrites) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GADO-LID (LinearSVC) | TF-IDF + SVM lineal | 12 lenguas indonesias | 0,973 | Apache-2.0 | Hugging Face |
| GADO-LID (Naive Bayes) | TF-IDF + NB | 12 lenguas indonesias | 0,952 | Apache-2.0 | Hugging Face |
| fastText | Embeddings + clasificador lineal | 12 lenguas indonesias | 0,955 | MIT (libreria) | Codigo abierto |
| NusaBERT-base afinado | Transformer BERT | 12 lenguas indonesias | 0,974 | no disponible en la informacion | Requiere afinado propio |

## Limitaciones y advertencias

- Precision notablemente inferior en frases cortas (0,90 por debajo de 5 tokens) y en textos de dominios distintos al corpus de entrenamiento.
- No es un modelo generativo ni un transformer: no soporta tareas de generacion, razonamiento ni agentes; su uso esta acotado a clasificacion.
- Cobertura limitada a 12 lenguas indonesias; no identifica idiomas fuera de ese conjunto y puede asignar erróneamente una de las 12 clases a texto de otra lengua.
- Los datos de entrenamiento conservan sus propias licencias, que pueden imponer restricciones adicionales al uso comercial aunque los pesos sean Apache-2.0.
- El repositorio contiene solo los pesos; el codigo de inferencia, evaluacion y pipeline completo reside en el repositorio de GitHub, por lo que el uso requiere integrar ambas piezas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en textos ambiguos o con mezcla de codigos intensa.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de NusaWrites.
- Proyecto academico sin mantenimiento declarado ni historial de descargas o adopcion (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rakdaf08/gado-lid
- Repositorio del pipeline GADO: https://github.com/rakdaf08/GADO
- Tabla de datos y referencias del proyecto: https://github.com/rakdaf08/GADO#data-and-references
- Dataset NusaWrites: https://huggingface.co/datasets/indonlp/nusawrites
- Dataset NusaX-senti: https://huggingface.co/datasets/indonlp/NusaX-senti
