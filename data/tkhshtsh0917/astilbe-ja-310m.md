# tkhshtsh0917/astilbe-ja-310m

## Resumen
astilbe-ja-310m es un modelo de recuperacion de informacion en japones basado en representaciones multi-vectoriales (estilo ColBERT) que asigna un vector de 128 dimensiones por token y puntua la relevancia mediante late interaction (MaxSim). Lo desarrolla tkhshtsh0917 y se construye como fine-tuning del encoder ModernBERT cl-nagoya/ruri-v3-pt-310m (315 millones de parametros), al que anade una proyeccion lineal sin sesgo de 768 a 128 dimensiones. No es un modelo generativo: su proposito es la extraccion de caracteristicas (feature-extraction) para busqueda y ranking documental.

Su relevancia reside en que alcanza una media de nDCG@10 de 0.748 en las 11 tareas de recuperacion de JMTEB-lite con documentos leidos a 512 tokens, frente a 0.738 de la version densa ruri-v3-310m, 0.735 de mLateOn y 0.731 de Sazanami-ColBERT-310m. Ademas, entrenado a 512 tokens, mantiene el rendimiento en conjuntos de documentos largos leidos a 8.192 tokens (media de 0.901). Se carga directamente con `MultiVectorEncoder` de Sentence Transformers sin necesidad de `trust_remote_code`, y las filas de su dataset de fine-tuning no derivan de MS MARCO ni de datasets que prohiban uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con proyeccion lineal 768 a 128 sin sesgo; representaciones multi-vectoriales (ColBERT, late interaction) |
| Parametros totales | 314.611.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Consultas: 256 tokens. Documentos: 512 tokens por defecto, configurable hasta 8.192 mediante `model[0].document_length` |
| Tipos de cuantizacion | Vectores en float16 o int8; en indice PLAID con 4 bits por componente; tambien soporta reduccion del numero de vectores |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca sentence-transformers) |

## Arquitectura y entrenamiento
El modelo parte del encoder ModernBERT cl-nagoya/ruri-v3-pt-310m de 315 millones de parametros y le anade una proyeccion lineal de 768 a 128 dimensiones sin termino de sesgo. La salida es un vector unitario de 128 dimensiones por cada token del texto, incluidos los tokens del prompt y los especiales. La similitud se calcula con MaxSim: para cada token de la consulta se toma el mejor coseno contra los tokens del documento y se suman esos valores. Los prompts `検索クエリ: ` y `検索文書: ` estan registrados como `query` y `document` y los anaden automaticamente `encode_query` y `encode_document`.

El fine-tuning se realizo con Sentence Transformers 6.3.0, transformers 5.27.1 y PyTorch 2.15.0 sobre los datasets cl-nagoya/ruri-v3-dataset-ft, hpprc/mqa-ja y hotchpotch/JFWIR, sin filas derivadas de MS MARCO y provenientes de datasets cuyas model cards no prohiben uso comercial. La documentacion indica verificacion del codigo de entrenamiento frente a los scripts ejecutados, pero no se volvio a ejecutar completo en GPU. Las figuras publicadas corresponden a tres semillas de entrenamiento. Los pesos actuales corresponden a la version 0.2.0 y son incompatibles con los indices construidos con la version 0.1.0, que deben reconstruirse.

## Capacidades
- Recuperacion de informacion y ranking en japones mediante representaciones multi-vectoriales puntuadas por late interaction (MaxSim).
- Extraccion de caracteristicas por token (128 dimensiones, vectores unitarios) para generacion de embeddings de consultas y documentos.
- Manejo de documentos largos hasta 8.192 tokens sin reentrenar, pese a haberse entrenado a 512 tokens.
- Funcion de similitud `meanmaxsim` que divide el MaxSim entre el numero de tokens de la consulta, util para combinar con modelos dispersos.
- Integracion nativa con Sentence Transformers (`MultiVectorEncoder`) sin `trust_remote_code`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.
- Compresion de indices: cuantizacion int8 de vectores, reduccion del numero de vectores con `num_protected_tokens=4` e indices aproximados PLAID de 4 bits por componente.
- Combinacion documentada con el modelo disperso muscari-ja-310m-sae mediante `score = m + 0.1 x z`.
- No dispone de generacion de texto, tool calling, vision ni audio: es unicamente un encoder de recuperacion.

## Casos de uso
- Busqueda en preguntas frecuentes gubernamentales japonesas: el encoder gestiona consultas de hasta 256 tokens contra documentos de 512, aunque en JaGovFaqs obtiene 0.742 frente a 0.773 de ruri-v3-310m, por lo que conviene evaluarlo antes de migrar un sistema existente.
- Recuperacion en paginas web japonesas: con JaCWIR como tarea de mayor peso del margen frente a la alternativa densa, es adecuado para indices de sitios web en japones con consultas cortas.
- Busqueda en articulos academicos japoneses (titulos, abstracts e introducciones): los conjuntos del NLP Journal muestran resultados competitivos con documentos de 512 tokens.
- Indexacion de documentos largos: con `document_length = 8192` mantiene una media de 0.901 en los cinco conjuntos largos, lo que sirve para normativa, informes y libros sin troceado agresivo.
- Preguntas y respuestas sobre colecciones tipo MIRACL, Mr. TyDi, Jaqket o Mintaka, con la salvedad de que en Mintaka rinde peor (0.287 frente a 0.336 de ruri-v3-310m).
- Reduccion de costes de almacenamiento en produccion: usar int8 ocupa aproximadamente el 51% de los bytes de float16 manteniendo las medias, y un indice PLAID de 4 bits por componente conserva 0.749 a 512 tokens con cerca del 32% de los bytes.
- Hibridacion con busqueda lexica o dispersa: sumando un decimo del score normalizado de muscari-ja-310m-sae sube la media a 0.762 a 512 tokens, con la mitad de la mejora concentrada en MultiLongDoc.
- Re-ranking de segunda fase: sus vectores por token permiten puntuar candidatos recuperados por un buscador previo con MaxSim exacto.

## Benchmarks y rendimiento
Las cifras proceden de nDCG@10 medio sobre los conjuntos de prueba de JMTEB-lite. A 512 tokens, el modelo lee documentos de 512 tokens en 11 tareas de recuperacion (Jaqket, Mr. TyDi, MIRACL, Mintaka, JaGovFaqs, JaCWIR, cuatro conjuntos del NLP Journal y MultiLongDoc); a 8.192 tokens, lee cinco conjuntos largos (Jaqket, tres del NLP Journal y MultiLongDoc).

| Modelo | Media 11 tareas (512 tokens) | Media 5 conjuntos largos (8.192 tokens) |
|---|---|---|
| astilbe-ja-310m | 0.748 (0.743-0.751 en tres semillas) | 0.901 (0.891-0.901 en tres semillas) |
| ruri-v3-310m (denso) | 0.738 | no disponible |
| mLateOn | 0.735 | 0.895 |
| Sazanami-ColBERT-310m | 0.731 | no disponible |
| astilbe + muscari-ja-310m-sae (0.1 x z) | 0.762 | inferior a la media sin combinar |

Rendimiento por tarea y variante de astilbe:

| Tarea o configuracion | Resultado |
|---|---|
| JaGovFaqs (512 tokens) | 0.742 (ruri-v3-310m: 0.773) |
| Mintaka (512 tokens) | 0.287 (ruri-v3-310m: 0.336) |
| MultiLongDoc (512 tokens) | 0.300 (ruri-v3-310m: 0.359) |
| int8, ~51% de los bytes de float16 | mantiene las medias |
| Reduccion a la mitad de vectores (con prompt protegido) | -0.003 en 512 tokens, -0.002 en largos |
| Reduccion a un tercio de vectores (con prompt protegido) | -0.010 en 512 tokens, -0.004 en largos |
| Indice PLAID, 4 bits por componente | 0.749 a 512 tokens (exacto: 0.748), ~32% de bytes de float16 |

## Requisitos de hardware
- Modelo de 315 millones de parametros: los pesos en safetensors ocupan 2.5 GB de repositorio; la inferencia en float16 puede caber en GPUs consumer de 8 GB o mas, como RTX 3060 Ti, RTX 3070 o RTX 4060, junto con la biblioteca de Sentence Transformers.
- Para documentos de 8.192 tokens el coste de memoria de las activaciones crece con la longitud; no hay cifras publicadas de VRAM para ese modo.
- En CPU es viable con llama.cpp no aplica (es un encoder de Sentence Transformers); el despliegue directo es via sentence-transformers en Python o Text Embeddings Inference (el repo declara `text-embeddings-inference` y `endpoints_compatible`).
- vLLM, Ollama y TGI no aparecen documentados para este modelo en la informacion disponible.
- Latencia y throughput no disponibles.
- Para el indice: PLAID con 4 bits por componente permite operar con aproximados 32% de los bytes de float16; no se publican tiempos de consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio (512 tokens) | Licencia | Base |
|---|---|---|---|---|---|
| astilbe-ja-310m | 315M | Consulta 256 / documento 512 (hasta 8.192) | 0.748 | Apache 2.0 | ruri-v3-pt-310m |
| ruri-v3-310m (denso) | 310M | no disponible en la informacion | 0.738 | no disponible en la informacion | ruri-v3-pt-310m |
| mLateOn | no disponible | no disponible | 0.735 | no disponible en la informacion | no disponible |
| Sazanami-ColBERT-310m | 310M | no disponible | 0.731 | no disponible en la informacion | no disponible |

La comparativa de los benchmarks advierte que las diferencias con ruri-v3-310m dependen de JaCWIR y que los modelos se entrenaron con datos distintos, por lo que no es una comparacion controlada.

## Limitaciones y advertencias
- Idiomas: solo japones; no se declara soporte de otras lenguas.
- Rendimiento por debajo de la alternativa densa en JaGovFaqs (0.742 frente a 0.773), Mintaka (0.287 frente a 0.336) y MultiLongDoc a 512 tokens (0.300 frente a 0.359); el margen positivo depende de una unica tarea, JaCWIR.
- Incompatibilidad de vectores entre versiones 0.1.0 y 0.2.0: cualquier indice construido con 0.1.0 debe reconstruirse.
- La reduccion del numero de vectores solo funciona si se protegen los vectores del prompt (`num_protected_tokens=4`); de lo contrario se degrada la media.
- Combinar con muscari-ja-310m-sae ayuda a 512 tokens pero empeora la media en documentos leidos a 8.192 tokens.
- Licencia Apache 2.0: permite uso comercial, pero las garantias y responsabilidades se rigen por esa licencia; el autor no ha ejecutado de nuevo el entrenamiento completo tras la revision del codigo.
- No se han publicado datos de sesgo, de tasas de error en dominios fuera de JMTEB-lite ni de latencia; el uso en produccion requiere evaluacion propia en el corpus objetivo.
- El modelo es un encoder de recuperacion: no genera respuestas ni maneja instrucciones conversacionales, por lo que no sirve como modelo de chat ni como extractor generativo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m
- Repositorio de codigo de entrenamiento: https://github.com/tkhshtsh0917/astilbe
- Rama/etiqueta v1.0.0 del codigo: https://github.com/tkhshtsh0917/astilbe/tree/v1.0.0
- Documentacion reproducible v0.2.2: https://github.com/tkhshtsh0917/astilbe/blob/v0.2.2/docs/reproduce.md
- Changelog: https://github.com/tkhshtsh0917/astilbe/blob/v1.0.0/CHANGELOG.md
- Documentacion: https://tkhshtsh0917.github.io/astilbe/
- Pesos de version 0.1.0: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m/tree/v0.1.0
- Modelo disperso complementario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
