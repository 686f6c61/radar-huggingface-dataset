# risorc/risorc-Bilge-embedding-1B-OpenVINO

## Resumen

risorc-Bilge-embedding-1B-OpenVINO es una cuantización no oficial del modelo de embeddings de texto BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. Se trata de un modelo de 1.270 millones de parámetros que convierte textos en vectores densos de 2048 dimensiones, pensado para tareas de búsqueda semántica, recuperación aumentada por generación (RAG), similitud de frases, clasificación y agrupamiento. No genera texto: su única salida es una representación vectorial normalizada.

La versión publicada por el usuario risorc convierte los pesos originales al formato OpenVINO IR y los cuantiza con NNCF en tres variantes (fp16, int8 e int4), con el objetivo de permitir inferencia eficiente en CPU sin GPU. El repositorio incluye cada variante como un grafo único que engloba el transformer con atención bidireccional, el mean pooling y la normalización L2, de modo que la salida ya es un embedding listo para calcular similitud coseno.

El modelo base es un transformer de 16 capas de estilo Llama con atención bidireccional y una ventana máxima de 8192 tokens. Soporta turco e inglés, y su relevancia actual radica en que ofrece una alternativa de embeddings de alta dimensionalidad ejecutable íntegramente en CPU con pérdidas de calidad mínimas (una caída media de 0,06 puntos en int8 y 0,14 en int4 sobre 11 tareas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas estilo Llama con atención bidireccional, mean pooling y normalización L2 |
| Parametros totales | 1.270 millones (1,27 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens máximo de entrada (mediciones realizadas hasta 512 tokens) |
| Tipos de cuantizacion | fp16, int8 (NNCF INT8_ASYM), int4 (NNCF INT4_SYM, ratio 0.8, grupo 64, data-free) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`); no es carpeta Optimum-Intel |
| Dimension de embedding | 2048 |
| Tamano del repositorio | 4,7 GB (fp16: 2,54 GB; int8: 1,27 GB; int4: 0,92 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con arquitectura de estilo Llama, pero ejecutado con atención bidireccional: cada token atiende a todos los demás del texto, en lugar de la atención causal típica de los modelos generativos. Sobre la salida del transformer se aplica mean pooling sobre todos los tokens (incluido el token inicial `<|begin_of_text|>`) y después una normalización L2, de modo que la similitud coseno entre embeddings es directamente comparable.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card del modelo original y no se incluyen en esta ficha. La innovación técnica de esta versión concreta es la conversión a OpenVINO IR y la cuantización con NNCF: cada variante se empaqueta como un único grafo que integra transformer, pooling y normalización, lo que simplifica el despliegue y elimina pasos de postprocesado en el cliente.

## Capacidades

- Generación de embeddings de texto de 2048 dimensiones para similitud coseno.
- Búsqueda semántica y recuperación de pasajes (retrieval) para pipelines RAG.
- Similitud de frases y pares de textos (STS, NLI, pair classification).
- Clasificación de texto mediante embeddings (sentiment analysis, intent classification).
- Agrupamiento (clustering) de documentos o pasajes.
- Soporte bilingüe turco-inglés, incluida la recuperación cruzada entre ambos idiomas.
- Instrucciones de tarea para consultas de retrieval: las queries llevan un prefijo de instrucción y los documentos se embeben como texto plano.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Búsqueda semántica en corpus turcos: indexar pasajes de Wikipedia o documentación interna y recuperar los más relevantes ante una consulta, usando el prefijo `Yönerge: ... Sorgu: ` en las queries y texto plano en los documentos.
- RAG sobre documentación técnica: generar embeddings de fragmentos de manuales y recuperar contexto para un LLM generativo, con la ventaja de que la variante int8 ocupa solo 1,27 GB y cabe en servidores sin GPU.
- Clasificación de tickets de soporte: embeber el texto de cada ticket y entrenar un clasificador ligero (regresión logística o kNN) sobre los vectores de 2048 dimensiones para asignar categorías.
- Deduplicación y agrupamiento de noticias: calcular similitud coseno entre embeddings de artículos para detectar duplicados o agrupar temas, aprovechando la ventana de 8192 tokens para textos largos.
- Detección de similitud entre idiomas: comparar consultas en turco con documentos en inglés gracias al entrenamiento bilingüe, útil en bases de conocimiento multilingües.
- Filtrado de contenido en pipelines de moderación: embeber mensajes y comparar contra un conjunto de referencia de ejemplos etiquetados para decidir si requieren revisión.
- Búsqueda en dispositivos sin GPU: desplegar la variante int4 (0,92 GB) en portátiles o servidores CPU para búsqueda local de documentación, con latencias del orden de 0,8 segundos por texto de 63 tokens en una CPU EPYC cargada.

## Benchmarks y rendimiento

Resultados de calidad de la cuantización frente a la referencia float32, medidos sobre 11 tareas:

| Variante | Tamano (GB) | cos mean | cos p1 | cos min | top-1 | top-10 | Retrieval | STS | PairClf | Clf | Clust | Media (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 2,54 | 1 | 1 | 1 | 100 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| BF16 original | 2,54 | 0,99997 | 0,99995 | 0,9997 | 99,0 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 (+0,11) |
| fp16 | 2,54 | 1,00000 | 1,00000 | 1,0000 | 100,0 | 100,0 | n/a | n/a | n/a | n/a | n/a | n/a |
| int8 | 1,27 | 0,99984 | 0,99973 | 0,9997 | 97,5 | 98,6 | 79,49 | 74,51 | 81,94 | 75,38 | 54,08 | 75,00 (-0,06) |
| int4 | 0,92 | 0,98704 | 0,97920 | 0,9736 | 86,1 | 88,7 | 79,36 | 74,18 | 81,64 | 75,21 | 55,21 | 74,92 (-0,14) |

Resultados por tarea:

| Variante | TurHistQuad | XQuAD-tr | Belebele-tr | STS22-tr | STS17 en-tr | XNLI-tr | MassiveIntent | MassiveScenario | MovieSent | ProductSent | SIB200 clust |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 50,18 | 94,80 | 93,43 | 67,78 | 81,30 | 81,93 | 70,78 | 74,68 | 85,64 | 70,56 | 54,57 |
| BF16 original | 50,23 | 94,84 | 93,40 | 67,78 | 81,25 | 81,91 | 70,81 | 74,65 | 85,64 | 70,62 | 55,73 |
| int8 | 50,22 | 94,80 | 93,44 | 67,78 | 81,24 | 81,94 | 70,74 | 74,62 | 85,66 | 70,50 | 54,08 |
| int4 | 50,03 | 94,75 | 93,31 | 67,37 | 80,98 | 81,64 | 70,57 | 74,45 | 85,36 | 70,45 | 55,21 |

Rendimiento en CPU (AMD EPYC 7C13, 32 hilos, máquina cargada, por lo que son cotas inferiores):

| Variante | Textos/s | Tokens/s | Latencia por texto (63 tokens) |
|---|---:|---:|---:|
| fp16 | 0,8 | 77 | 1111,9 ms |
| int8 | 0,9 | 86 | 829,2 ms |
| int4 | 1,0 | 97 | 788,0 ms |

## Requisitos de hardware

- VRAM: no aplica; las variantes están diseñadas para inferencia en CPU. El consumo de memoria es aproximadamente el tamaño del archivo más 1-2 GB adicionales (no medido).
- GPU: no se documenta soporte GPU para estas variantes OpenVINO; están pensadas para CPU.
- CPU: cualquier procesador x86-64 moderno; las mediciones se hicieron con 32 hilos de un AMD EPYC 7C13. Cabe en portátiles y servidores sin GPU.
- Despliegue: OpenVINO Runtime (`ov.Core().compile_model`) cargando directamente los archivos `openvino_model.xml` / `.bin`; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: entre 0,8 y 1,0 textos por segundo y 77-97 tokens por segundo según variante, en una máquina cargada; se espera un rendimiento superior en una CPU ociosa.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Idiomas | Licencia | Formato |
|---|---:|---:|---:|---|---|---|
| risorc-Bilge-embedding-1B-OpenVINO | 1,27 B | 2048 | 8192 | tr, en | bilge-community-1.0 | OpenVINO IR |
| BILGEM-AI/Bilge-embedding-1B (original) | 1,27 B | 2048 | 8192 | tr, en | bilge-community-1.0 | safetensors |
| Alternativas multilingues de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no incluye comparaciones con otros modelos de embeddings, por lo que no se pueden aportar cifras de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Cuantización no oficial: el repositorio no está creado, probado, respaldado ni soportado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- No se realizó entrenamiento ni fine-tuning; solo conversión de formato y cuantización de los pesos originales.
- La variante int4 reduce la similitud coseno media a 0,987 y el top-1 al 86,1 %, lo que puede degradar la precisión en tareas de recuperación exigentes.
- El modelo no genera texto; cualquier expectativa de generación, razonamiento o tool calling es incorrecta.
- Soporte limitado a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Las mediciones de velocidad se realizaron en una máquina muy cargada, por lo que las cifras son cotas inferiores y no representan el rendimiento en un sistema ocioso.
- La licencia bilge-community-1.0 impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- Como todo modelo de embeddings, puede heredar sesgos presentes en los datos de entrenamiento originales; no se documentan evaluaciones de sesgo.
- El uso correcto requiere aplicar el prefijo de instrucción en las queries de retrieval y texto plano en los documentos; ignorar esta convención degrada la calidad de la recuperación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-OpenVINO
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
