# tkhshtsh0917/ruri-v3-pt-310m-sae-65k

## Resumen

ruri-v3-pt-310m-sae-65k es un autoencoder disperso (sparse autoencoder, SAE) de tipo Top-K entrenado sobre los estados ocultos finales del codificador cl-nagoya/ruri-v3-pt-310m, un modelo de recuperacion densa en japones de 310 millones de parametros. Lo desarrolla el usuario tkhshtsh0917 y se publica con la libreria muscari. El SAE cuenta con 65.536 latentes y activa 16 por token, y se entreno sobre aproximadamente mil millones de tokens de consultas y documentos en japones.

El objetivo del modelo no es la generacion de texto, sino servir como cabeza dispersa (sparse head) sobre un codificador denso para tareas de recuperacion de informacion (retrieval). Se publica fundamentalmente para que la comunidad pueda reproducir una comparacion concreta: un recuperador denso frente a cabezas dispersas construidas sobre el mismo codificador. Es, por tanto, una pieza de investigacion para interpretabilidad y recuperacion dispersa aprendida, no un modelo conversacional.

Su relevancia radica en que permite estudiar la representacion interna de un codificador japones mediante caracteristicas dispersas interpretables, y en que ofrece un punto de comparacion reproducible con una metodologia documentada (muscari) y un conjunto de evaluacion definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder Top-K sobre estados ocultos de un transformer encoder |
| Parametros totales | no disponible (SAE con 65.536 latentes; encoder base de 310M) |
| Parametros activos | no aplica (no es MoE; 16 latentes activos por token) |
| Longitud de contexto | 1.024 tokens (textos truncados en el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | muscari export, version 1 (sae.safetensors, sae_config.json) |

## Arquitectura y entrenamiento

El modelo es un autoencoder disperso de tipo Top-K que opera sobre la ultima capa oculta del codificador ruri-v3-pt-310m, de 768 dimensiones. El SAE proyecta esas activaciones a un espacio de 65.536 latentes y mantiene activos exactamente k = 16 por token. El codificador lee cada texto tras su prefijo correspondiente ("検索クエリ: " para consultas y "検索文書: " para documentos), y el SAE solo procesa los tokens de contenido, no los del prefijo; los textos se truncan a 1.024 tokens.

El entrenamiento se realizo con la herramienta muscari (comando train-sae, trainer topk) sobre 999.997.440 tokens, extraidos de las filas de entrenamiento de siete subconjuntos del dataset cl-nagoya/ruri-v3-dataset-ft (352.914 filas antes del filtrado, con la columna anc como consultas y pos/neg como documentos). Se excluyeron las filas cuya pregunta coincidia con alguna de JQaRA tras normalizacion NFKC, y no se incluyo datos derivados de MS MARCO ni subconjuntos de uso exclusivamente no comercial. Se reservo un 5% de las filas para evaluacion. La configuracion incluyo 65.536 latentes, k = 16, batch de 8.192 tokens, learning rate 5e-4, warmup del 5%, aux-k 256 con coeficiente auxiliar 0,03125 y umbral de latentes muertas tras 10 millones de tokens. El encoder se ejecuto con autocast en bfloat16 y el SAE en float32 sobre una unica NVIDIA RTX 4090 durante 6,3 horas (unas 44.000 tokens por segundo).

## Capacidades

- Extraccion de caracteristicas dispersas interpretables a partir de los estados ocultos del codificador ruri-v3-pt-310m.
- Codificacion de consultas y documentos en japones en vectores dispersos de 65.536 dimensiones con 16 activos por token.
- Uso como cabeza de recuperacion dispersa sobre un Sentence Transformers SparseEncoder (con el SAE congelado).
- Ranking de documentos por relevancia mediante BM25 sobre la suma de activaciones de cada texto.
- Reconstruccion de las activaciones del codificador (funcion decode del SAE).
- Analisis de interpretabilidad: identificacion de latentes activos y latentes muertos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling; no es un modelo generativo.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Recuperacion de informacion en japones: el modelo permite construir un recuperador disperso sobre el codificador ruri-v3-pt-310m, codificando consultas y documentos en vectores dispersos y ordenando candidatos por similitud, adecuado para buscadores de dominio japones.
- Investigacion en interpretabilidad: analizar que latentes se activan ante determinados tokens japoneses permite estudiar la representacion interna del codificador y detectar caracteristicas semanticas o morfologicas.
- Reproduccion de comparaciones denso frente a disperso: sirve como brazo SAE de un estudio controlado sobre el mismo encoder, con la configuracion de entrenamiento y evaluacion documentada.
- Busqueda hibrida en corpus japoneses: combinar la senal dispersa del SAE con el ranking denso del codificador para mejorar el recall en dominios especializados.
- Filtrado y deduplicacion semantica de documentos: las representaciones dispersas permiten comparar documentos japoneses de forma eficiente en memoria al almacenar solo los pesos activos.
- Analisis de corpus de preguntas y respuestas: entrenado sobre subconjuntos tipo QA (jsquad, jaquad, auto-wiki-qa-nemotron), es util para estudiar la representacion de preguntas y respuestas en japones.
- Prototipado de sistemas de recuperacion en entornos con recursos limitados: el SAE ocupa 0,4 GB y puede ejecutarse en una GPU de consumo.

## Benchmarks y rendimiento

Los resultados son mediciones del propio proyecto con muscari (eval-sae, probe-sae y eval-retriever).

Reconstruccion sobre 2 millones de tokens cada uno:

| Textos | SAE | FVU | Latentes nunca activos |
|---|---|---:|---:|
| 5% reservado del corpus | este SAE | 0,2776 | 2,2% |
| | SAE de modernbert-ja-310m | 0,1526 | 0,05% |
| JaGovFaqs-22k, fuera del corpus | este SAE | 0,4462 | 28,0% |
| | SAE de modernbert-ja-310m | 0,2253 | 6,6% |

Recuperacion sin entrenamiento de retrieval, sobre 200 consultas de prueba de JQaRA: BM25 sobre la suma de activaciones alcanza nDCG@10 de 0,638, frente a 0,607 del ranking denso del propio codificador (diferencia +0,031, error estandar 0,012).

Como cabeza congelada, con el encoder entrenado 2.000 pasos sobre subconjuntos de retrieval sin jqara, sobre 800 consultas de prueba de JQaRA (100 candidatos cada una), semillas 42, 43 y 44: los resultados completos de nDCG@10 y de nDCG@10 con vectores limitados a 64/256 pesos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB; el SAE en float32 y el encoder de 310M en bfloat16 caben holgadamente en una GPU de consumo.
- GPU recomendadas: se entreno en una unica NVIDIA RTX 4090; cualquier GPU con al menos 8-16 GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: si, incluidas RTX 4090, RTX 3090 y tarjetas de gama media con VRAM suficiente para el encoder.
- Opciones de despliegue: libreria muscari (pip install "muscari[retrieval]"), con EncoderActivationSource, load_sae y build_sparse_encoder; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el entrenamiento proceso unas 44.000 tokens por segundo en una RTX 4090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Latentes / parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruri-v3-pt-310m-sae-65k | SAE Top-K sobre encoder japones | 65.536 latentes, k=16 | 1.024 tokens | Apache 2.0 | Hugging Face |
| modernbert-ja-310m-sae-65k | SAE Top-K sobre encoder japones | 65.536 latentes, k=16 | no disponible | no disponible | Hugging Face |
| cl-nagoya/ruri-v3-pt-310m | Encoder denso (modelo base) | 310M parametros | no disponible | no disponible | Hugging Face |

El SAE de modernbert-ja-310m, con el mismo tamano, mismo k y mismo numero de tokens, reconstruye mejor su propio encoder (FVU 0,1526 frente a 0,2776 en el conjunto reservado). No se dispone de datos de benchmarks comparativos adicionales mas alla de los recogidos en la evaluacion del propio proyecto.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni razona; solo transforma activaciones en representaciones dispersas.
- Reconstruye su encoder peor que el SAE equivalente de modernbert-ja-310m, con el mismo tamano y configuracion.
- Un 28,0% de latentes nunca se activan sobre textos fuera del corpus (JaGovFaqs-22k), lo que indica baja generalizacion fuera de la distribucion de entrenamiento.
- Entrenado exclusivamente en japones; no cubre otros idiomas.
- Contexto limitado a 1.024 tokens por texto.
- La cabeza esta pensada para ser entrenada: los resultados de retrieval citados provienen de modelos cuyo encoder se entreno con el SAE congelado, no del SAE en crudo.
- Licencia Apache 2.0 permite uso comercial, pero los datos de origen tienen licencias variadas (CC BY-SA 4.0, CC BY-SA 3.0, CC BY 3.0, Apache 2.0 y reutilizacion libre) que conviene revisar.
- Se excluyeron datos derivados de MS MARCO y subconjuntos de uso no comercial; el modelo no debe usarse para evaluar sobre JQaRA como si fuera un conjunto ciego, ya que se filtro explicitamente para evitar fuga.
- Riesgo de sesgos heredados del corpus de entrenamiento (QA japones de Wikipedia, MIRACL, Mr. TyDi, entre otros).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset de evaluacion JQaRA: https://huggingface.co/datasets/hotchpotch/JQaRA
- Dataset JaGovFaqs-22k: https://huggingface.co/datasets/matsuxr/JaGovFaqs-22k
- Repositorio muscari: https://github.com/tkhshtsh0917/muscari
- Documentacion de muscari (mediciones densas): https://tkhshtsh0917.github.io/muscari/measurements/dense/
- SAE comparable de modernbert-ja-310m: https://huggingface.co/tkhshtsh0917/modernbert-ja-310m-sae-65k
