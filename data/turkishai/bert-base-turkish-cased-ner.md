# turkishai/bert-base-turkish-cased-ner

## Resumen

`turkishai/bert-base-turkish-cased-ner` es una copia redistribuida del modelo de reconocimiento de entidades nombradas (NER) `akdeniz27/bert-base-turkish-cased-ner`, publicado bajo el espacio de Turkish AI. Se trata de un BERT base en version cased afinado para etiquetado de tokens en turco, capaz de delimitar personas (PER), organizaciones (ORG) y localizaciones (LOC) dentro de una frase. El autor de la copia conserva los pesos originales y solo aporta material divulgativo (tarjeta interactiva y ejemplos); la atribución y el trabajo de entrenamiento corresponden a akdeniz27.

El modelo parte de `dbmdz/bert-base-turkish-cased` y se ha ajustado sobre una version revisada del corpus NER turco difundido por Stefan Schweter en el repositorio `stefan-it/turkish-bert` (fichero `nerdata.txt`). Con 110.032.647 parametros y una ventana de 512 tokens, resuelve una tarea concreta y acotada: extraccion de entidades en texto turco para pipelines de procesamiento del lenguaje natural, con un especial interes en nombres multi-palabra (por ejemplo, nombres completos o razones sociales compuestas).

Su relevancia ahora es doble: por un lado, ofrece una linea base ligera y con licencia MIT para NER en turco, un idioma con menos recursos que el ingles; por otro, la publicacion incluye una tarjeta interactiva que invita a auditar fallos conocidos, como organizaciones multi-palabra en las que se detecta el inicio pero se omite el ultimo token. El modelo se distribuye en formatos PyTorch, ONNX y safetensors, con un tamano de repositorio de 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional, cased), cabeza de clasificacion de tokens |
| Parametros totales | 110.032.647 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length = 512` durante el ajuste fino) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors, PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin), ONNX |

Etiquetas del esquema BIO: `['O', 'B-PER', 'I-PER', 'B-ORG', 'I-ORG', 'B-LOC', 'I-LOC']`.

## Arquitectura y entrenamiento

Arquitectura BERT base estandar (encoder transformer de 12 capas, representacion oculta de 768 y mecanismo de atencion bidireccional completa) con casuistica de mayusculas preservada por el checkpoint base `dbmdz/bert-base-turkish-cased`. Sobre ese backbone se anade una cabeza de token classification con 7 etiquetas BIO y se realiza un ajuste fino supervisado de la tarea NER.

Los hiperparametros documentados del ajuste fino son: `batch_size = 8`, `max_length = 512`, `learning_rate = 2e-5`, `num_train_epochs = 3`, `weight_decay = 0.01`, `task = "ner"`. El conjunto de entrenamiento es la version revisada del dataset NER turco publicado en `stefan-it/turkish-bert` (`nerdata.txt`). No se documenta el numero total de tokens de entrenamiento, la composicion del corpus, ni la aplicacion de tecnicas de alineacion como RLHF o DPO; tampoco se describe decodificacion especulativa ni atencion lineal.

La model card de la copia senala de forma explicita una limitacion practica observada en ejemplos sinteticos: en organizaciones multi-palabra, el modelo puede detectar correctamente el token inicial y omitir el ultimo. No se aporta informacion sobre datos de entrenamiento adicionales ni sobre el proceso de evaluacion de robustez.

## Capacidades

- Etiquetado de entidades nombradas en turco con esquema BIO para tres tipos: persona (PER), organizacion (ORG) y localizacion (LOC).
- Reconocimiento de entidades multi-palabra mediante agregacion de subtokens (`aggregation_strategy` en la pipeline de token classification).
- Procesamiento de frases de hasta 512 tokens por pasada.
- Inferencia en modelo encoder bidireccional, adecuada para tareas discriminativas que requieren contexto a izquierda y derecha del token.
- Exportacion a ONNX, con soporte de ejecucion en runtimes alternativos a PyTorch.
- No soporta generacion de texto, tool calling, funcionamiento como agente, vision ni audio; es exclusivamente un modelo de clasificacion de tokens.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Extraccion de entidades en cadenas de busqueda o indexacion documental: dado un corpus de noticias en turco, el modelo marca personas, lugares y organizaciones para construir indices facetados que permitan filtrar por entidad sin revisar manualmente el texto.
- Enriquecimiento de bases de datos CRM: al ingerir correos o formularios en turco, se pueden extraer nombres de persona y organizaciones para normalizar registros y vincular contactos con cuentas. Funciona bien en entidades cortas y mayoritariamente bien en multi-palabra, con verificacion posterior recomendada en razones sociales.
- Preprocesado para anonimizacion parcial (seudonimizacion): localizar entidades PER antes de aplicar reemplazo por placeholders en textos que se van a exponer a revisores o a sistemas de terceros.
- Analisis de menciones en redes sociales y prensa turca: conteo de apariciones de personas y lugares en articulos, con resumenes agregados por entidad y por periodo.
- Alimentacion de pipelines RAG para recuperar por entidad: extraer PER/ORG/LOC como metadatos de cada fragmento y usarlos como filtro de recuperacion antes de pasar el contexto a un LLM generativo.
- Etiquetado asistido en proyectos de anotacion: preanotar corpus turcos con el modelo y pasar la salida a una interfaz de revision humana, reduciendo el coste de anotacion manual; util dado el esquema BIO sencillo y la licencia MIT.
- Moderacion y clasificacion de contenido: detectar menciones a personas concretas u organizaciones para desviar esos textos a revision humana, con umbral de confianza sobre la probabilidad de cada etiqueta.

## Benchmarks y rendimiento

Resultados de referencia reportados en la model card original:

| Metrica global | Valor |
|---|---|
| Accuracy | 0,9934 |
| F1 | 0,9593 |
| Precision | 0,9544 |
| Recall | 0,9643 |

Evaluacion sobre los conjuntos de test propuestos por Kucuk, Kucuk y Arici (2016), "Türkçe Varlık İsmi Tanıma için bir Veri Kümesi":

| Test set | Acc. | Precision | Recall | F1 |
|---|---|---|---|---|
| 20010000 | 0,9946 | 0,9871 | 0,9463 | 0,9662 |
| 20020000 | 0,9928 | 0,9134 | 0,9206 | 0,9170 |
| 20030000 | 0,9942 | 0,9814 | 0,9186 | 0,9489 |
| 20040000 | 0,9943 | 0,9660 | 0,9522 | 0,9590 |
| 20050000 | 0,9971 | 0,9539 | 0,9932 | 0,9732 |
| 20060000 | 0,9993 | 0,9942 | 0,9942 | 0,9942 |
| 20070000 | 0,9970 | 0,9806 | 0,9439 | 0,9619 |
| 20080000 | 0,9988 | 0,9821 | 0,9649 | 0,9735 |
| 20090000 | 0,9977 | 0,9891 | 0,9479 | 0,9681 |
| 20100000 | 0,9961 | 0,9684 | 0,9293 | 0,9485 |
| Overall | 0,9961 | 0,9720 | 0,9516 | 0,9617 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la naturaleza del modelo (clasificacion de tokens) no hace aplicables esas metricas generativas.

## Requisitos de hardware

- Inferencia en precision completa (fp32): alrededor de 0,44 GB solo de pesos (110 millones de parametros x 4 bytes), con picos adicionales por activaciones segun el lote y la longitud de secuencia; con longitud 512 y lotes pequenos el consumo total se mantiene por debajo de 2 GB de VRAM.
- En fp16/bf16 los pesos bajan a unos 0,22 GB; el modelo cabe con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no requiere aceleradores de datacenter; funciona en GTX 1660, RTX 3060, RTX 4090 o superiores, y tambien en CPU con latencias aceptables para lotes pequenos.
- Cabe en GPU consumer de gama baja (4-6 GB de VRAM) incluso en fp32 con lotes moderados.
- Opciones de despliegue: Transformers con pipeline `ner`, `text-classification`/token classification; exportacion ONNX Runtime; servidores de inferencia tipo TGI o vLLM si se requiere batching de alto rendimiento (no documentados en la model card para este checkpoint). No se ofrece variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano (BERT base), en GPU consumer se esperan decenas de milisegundos por frase de 128-256 tokens, pero es una estimacion no verificada por documentacion del autor.
- Tamano del repositorio: 1,3 GB, que incluye los distintos formatos de pesos (PyTorch, safetensors, ONNX) y no solo un unico artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| turkishai/bert-base-turkish-cased-ner (este) | 110 M | 512 | turco | MIT | Copia de akdeniz27 con material divulgativo |
| akdeniz27/bert-base-turkish-cased-ner | 110 M | 512 | turco | MIT | Fuente original de los pesos; referencia para atri-bucion |
| dbmdz/bert-base-turkish-cased | 110 M | 512 | turco | no disponible en la informacion | Backbone base, sin cabeza NER |
| stefan-it/turkish-bert (familia) | no disponible | no disponible | turco | no disponible | Repositorio con dataset y modelos NER turcos de referencia |

La comparativa con alternativas concretas de NER turco (por ejemplo modelos basados en XLM-R o mDeBERTa) no esta disponible en la informacion proporcionada; no se dispone de sus parametros, contexto ni resultados para una comparacion fiable.

## Limitaciones y advertencias

- El modelo reconoce unicamente tres tipos de entidad (PER, ORG, LOC); no cubre MISC, fechas, cantidades, eventos ni otros tipos frecuentes en NER.
- Fallo documentado por el propio autor de la copia: en organizaciones multi-palabra, especialmente en ejemplos sinteticos, puede marcar correctamente el primer token y omitir el ultimo, produciendo entidades truncadas. Conviene validar en el dominio propio y no asumir delimitacion exacta en razones sociales compuestas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero hay riesgo de falsos positivos al marcar sustantivos comunes como entidades, especialmente en textos informales, con mayusculas atipicas o sin puntuacion.
- Sensibilidad a la casuistica y a la tokenizacion del turco (sufijos aglutinantes): las etiquetas BIO sobre subtokens pueden fragmentar nombres largos si la agregacion (`aggregation_strategy`) no se configura correctamente.
- Entrenado y evaluado sobre un corpus NER turco de dominio periodistico/general; el rendimiento en textos tecnicos, legales o con jerga puede degradarse sin evidencia publicada en ese dominio.
- Licencia MIT: permite uso comercial y modificaciones, pero no incluye garantia; es responsabilidad del integrador la evaluacion en produccion.
- La copia `turkishai/...` conserva los pesos originales y anade material divulgativo; para citas y trazabilidad tecnica debe referenciarse el modelo original `akdeniz27/bert-base-turkish-cased-ner`.
- La informacion de cuantizacion, latencia y throughput no esta documentada; cualquier cifra de rendimiento en produccion debe medirse.
- El modelo no genera texto ni admite instrucciones: no es apto como sustituto de un LLM en tareas abiertas.

## Enlaces

- Modelo en Hugging Face (copia de Turkish AI): https://huggingface.co/turkishai/bert-base-turkish-cased-ner
- Modelo original: https://huggingface.co/akdeniz27/bert-base-turkish-cased-ner
- Version concreta de los pesos originales: https://huggingface.co/akdeniz27/bert-base-turkish-cased-ner/tree/99995f7d2be4b3a28c74f0d36ee97f8c04ee0571
- Backbone base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset de entrenamiento (nerdata.txt): https://github.com/stefan-it/turkish-bert/files/4558187/nerdata.txt
- Dataset sintetico propuesto para pruebas: https://huggingface.co/datasets/GoktugD/turkish-ner-synthetic-1m
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/bert-base-turkish-cased-ner.html
- Articulo relacionado (seleccion de tests): https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Catalogo de modelos Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Paper del dataset de evaluacion (Kucuk, Kucuk, Arici, 2016): https://ieeexplore.ieee.org/document/7495744
- Documentacion de pipelines de token classification: https://huggingface.co/transformers/_modules/transformers/pipelines/token_classification.html
- Licencia MIT: https://opensource.org/license/mit
