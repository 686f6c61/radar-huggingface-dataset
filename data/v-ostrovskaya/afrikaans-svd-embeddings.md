# v-ostrovskaya/afrikaans-svd-embeddings

## Resumen

Los Afrikaans Static Word Embeddings de v-ostrovskaya son una coleccion de representaciones vectoriales estaticas (no contextuales) para el afrikaans, construidas mediante descomposicion en valores singulares (SVD) sobre matrices de coocurrencia PPMI, entropia y TF-IDF. El proyecto lo firma la autora v-ostrovskaya como release de investigacion candidato de diciembre de 2026 y su objetivo es doble: estudiar como el preprocesado del corpus, la construccion de matrices, el pesado y la dimensionalidad afectan a la calidad semantica, y preparar representaciones para investigacion sobre la geometria e dimensionalidad intrinseca del lenguaje.

El corpus parte de FineWeb-2 (subconjunto `afr_Latn`) con 227.202 documentos tras deduplicacion y unos 120,2 millones de tokens elegibles para el conteo final de contextos, dando un vocabulario final de 147.971 entradas. Cada palabra se representa con un vector que captura sus patrones de uso, por lo que el modelo sirve para similitud lexica, relaciones semanticas y analisis linguistico, no para generacion de texto ni tareas contextuales.

Es relevante ahora porque ofrece una alternativa reproducible y de bajo coste computacional a los embeddings contextuales para una lengua de bajos recursos como el afrikaans, con una rejilla experimental de 80 configuraciones PPMI y evaluacion contra los vectores fastText oficiales como referencia externa. No obstante, la licencia figura como desconocida y la propia autora advierte que la accesibilidad publica no establece permiso de redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos por SVD sobre matrices de coocurrencia (PPMI, entropia normalizada, TF-IDF) |
| Parametros totales | no disponible (no es un modelo neuronal con parametros entrenables; vocabulario de 147.971 entradas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (representaciones por palabra, no contextuales) |
| Tipos de cuantizacion | no disponible (exportacion en float32 NumPy) |
| Idiomas soportados | af (afrikaans) |
| Licencia | unknown (desconocida) |
| Formato de pesos | arrays NumPy float32, una fila por linea UTF-8 del vocabulario en el mismo orden |

## Arquitectura y entrenamiento

El modelo no es una red neuronal transformer sino un conjunto de embeddings estaticos obtenidos por factorizacion SVD de matrices de coocurrencia. El pipeline aplica deduplicacion de documentos, normalizacion Unicode y de apostrofos, tokenizacion, etiquetado POS y lematizacion con Stanza 1.15.0, normalizacion numerica, filtrado de vocabulario, diez mapeos dirigidos de lemas y codificaciones, y enmascarado de plantillas web recurrentes (los mapeos afectaron a 57.208 ocurrencias de tokens). Se compararon lemas y formas superficiales en un piloto de 5.000 documentos.

Los experimentos cubren pesado documental por conteo, LogTF, TF-IDF y LogEntropy; contextos de documento, segmentos de 100 tokens y contexto local de palabra; ventanas PPMI de 2, 5, 10 y 15; dimensiones de 5 a 1000; escalado espectral; centrado y All-but-the-Top; representaciones hibridas documento-contexto; y pesado por entropia normalizada adaptado de Gromov et al. (2024). La rejilla PPMI final contiene 80 configuraciones, de las cuales 16 superaron la referencia fastText emparejada tanto en MRR de sinonimos como en el de paises-capitales (resultado de desarrollo).

El inventario incluye cuatro familias: `ppmi_semantic_1000` (1000 dimensiones, U aproximada L2-normalizada, ventana 10), `ppmi_compact_400` (400 dimensiones, primeros 400 componentes de una descomposicion de rango 600, ventana 15), `document_entropy` (5, 10, 15, 50 y 200 dimensiones, U cruda sin normalizacion de filas) y `document_tfidf_200` (200 dimensiones, vectores de termino V·Sigma normalizados por fila, vocabulario de 150.000 palabras de una etapa de limpieza anterior).

## Capacidades

- Representacion vectorial estatica de palabras individuales del afrikaans (no contextual).
- Calculo de similitud lexica y busqueda de vecinos mas cercanos en el espacio de embeddings.
- Modelado de relaciones lexicas: sinonimos, antonimos, hiperonimos e hiponimos.
- Resolucion de analogias, incluida la tarea geografica pais-capital.
- Evaluacion de similitud entre frases mediante las representaciones disponibles.
- Analisis de estructura del lenguaje y geometria de representaciones (modelos de entropia de baja dimension).
- Baseline documental clasico con TF-IDF para comparaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Analisis de similitud lexica en afrikaans: usar `ppmi_semantic_1000` para recuperar vecinos mas cercanos de un lema y estudiar agrupaciones semanticas en corpus linguisticos o diccionarios.
- Investigacion en linguistica computacional: emplear los modelos de entropia de 5 a 50 dimensiones para estudiar la dimensionalidad intrinseca y la geometria del espacio semantico del afrikaans.
- Construccion de recursos lexicograficos: apoyar la identificacion de sinonimos y relaciones jerarquicas a partir de los vecinos del modelo PPMI, con validacion humana.
- Clasificacion y clustering de documentos: usar `document_tfidf_200` como baseline ligero para agrupar textos afrikaans por tematica sin infraestructura de GPU.
- Sistemas de recuperacion de informacion de bajo coste: indexar terminos con `ppmi_compact_400` para expansion de consultas en buscadores especializados en afrikaans.
- Investigacion de bajos recursos: servir de referencia estatica reproducible para comparar con embeddings contextuales en tareas de afrikaans, dado el reducido coste de almacenamiento (repo de 1,1 GB).
- Evaluacion de tecnicas de preprocesado: reutilizar la rejilla experimental y los scripts descritos en METHODS.md para medir el efecto del pesado y la dimensionalidad en otras lenguas.

## Benchmarks y rendimiento

La model card menciona evaluacion mediante analogias pais-capital (derivadas de Wikidata), relaciones lexicas de Kaikki, palabras de control emparejadas por frecuencia y diagnosticos de anisotropia y hubness, con un vocabulario candidato comun de 9 (dato truncado en la informacion disponible). Se indica que 16 de las 80 configuraciones PPMI superaron la referencia fastText en MRR de sinonimos y de paises-capitales, pero no se proporcionan las cifras numericas concretas.

| Benchmark | Resultado |
|---|---|
| Analogias pais-capital (MRR) | no disponible (16 configuraciones superan fastText, sin cifras) |
| Sinonimos (MRR) | no disponible (16 configuraciones superan fastText, sin cifras) |
| Antonimos, hiperonimos, hiponimos | no disponible |
| Similitud entre frases | no disponible |

## Requisitos de hardware

- Inferencia en CPU: los embeddings son arrays NumPy float32; no requieren GPU.
- VRAM estimada: 0 GB en GPU; el modelo de 1000 dimensiones con 147.971 entradas ocupa aproximadamente 592 MB en float32.
- GPU recomendadas: no aplica; cualquier GPU sirve solo para acelerar operaciones de similitud a gran escala.
- Cabe en cualquier equipo consumer: el repo completo son 1,1 GB.
- Opciones de despliegue: carga directa con NumPy, integracion en pipelines de Python (scikit-learn, gensim para operaciones de similitud), sin soporte nativo en vLLM, llama.cpp, Ollama ni TGI por no ser un modelo generativo.
- Latencia y throughput: no disponibles; dependen del hardware y del indice de similitud empleado.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Afrikaans Static Word Embeddings (v-ostrovskaya) | SVD estatico (PPMI/entropia/TF-IDF) | 5 a 1000 | 147.971 | unknown | Hugging Face |
| fastText afrikaans oficial | Embeddings estaticos (subword) | no disponible | no disponible | no disponible | Referencia externa citada |
| Embeddings contextuales multilingues | Transformer | variable | variable | variable | no disponible |

La model card cita los vectores fastText preentrenados oficiales de afrikaans como referencia externa de comparacion, pero no se detallan sus dimensiones ni su licencia en la informacion disponible.

## Limitaciones y advertencias

- Licencia desconocida: la autora advierte explicitamente que la accesibilidad publica no establece permiso de redistribucion ni reutilizacion; los derechos quedan pendientes de confirmacion por los titulares.
- Representaciones no contextuales: cada vector corresponde a una entrada de vocabulario, no a una palabra en contexto, por lo que no capturan polisemia ni uso situacional.
- Cobertura limitada a afrikaans; no hay capacidades multilingues.
- El corpus es parcial: los articulos de Wikipedia identificados por URL son solo el 3,43% de los documentos retenidos y no constituyen un volcado completo de Wikipedia.
- El baseline TF-IDF se entreno en una etapa de limpieza anterior con vocabulario de 150.000 palabras; su orden de filas no debe intercambiarse con el vocabulario final de 147.971.
- Los resultados que superan fastText son de desarrollo y no se acompanan de cifras publicadas verificables.
- Riesgo de sesgo derivado de la composicion del corpus FineWeb-2 y de las plantillas web enmascaradas.
- Estado de release candidato de investigacion: no apto como componente de produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/v-ostrovskaya/afrikaans-svd-embeddings
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Gromov et al. (2024), referencia del pesado por entropia: https://doi.org/10.1155/2024/8863360
- Wikidata: https://www.wikidata.org/
- Diccionario Kaikki de afrikaans: https://kaikki.org/dictionary/Afrikaans/index.html
