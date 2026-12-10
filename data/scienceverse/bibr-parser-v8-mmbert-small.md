# scienceverse/bibr-parser-v8-mmbert-small

## Resumen

bibr Reference Parser v8 es un modelo especializado en la extraccion de referencias bibliograficas a partir de texto cientifico. Lo desarrolla scienceverse y se distribuye como un artefacto ONNX de 257 MB listo para inferencia. No es un modelo generativo: es un etiquetador de secuencias (span parser) que asigna etiquetas BIO a cada token para delimitar campos como DOI, titulo, ano, volumen, paginas, contenedor y editorial.

La base es jhu-clsp/mmBERT-small, un encoder multilingue compacto, al que se anade una CRF lineal de cadena con feature gating. El modelo se ha entrenado sobre 1.603.096 referencias BIO verificadas con check_spans() y libres de fugas respecto al conjunto de evaluacion, incluyendo 376.894 referencias "dificiles" de nueva incorporacion (libros, capitulos, actas, datasets, preprints, e-locators, referencias NCBI en 15 idiomas y DOIs parenteticos de Elsevier y SICI de Wiley).

Su relevancia practica esta en la interoperabilidad: al ser ONNX con embeddings cuantizados a INT8 por filas, se puede ejecutar en CPU con onnxruntime sin dependencias de PyTorch, lo que facilita integrarlo en pipelines de extraccion documental. La model card reporta paridad 100/100 en etiquetas y campos frente a la version PyTorch, y una mejora de +5,12 puntos porcentuales en recall macro de campos respecto a la version v7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) + CRF lineal de cadena con feature gating |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Embeddings de token en INT8 por filas (row-wise); resto del grafo en el formato del ONNX distribuido |
| Idiomas soportados | Multilingue (referencias NCBI en 15 idiomas citadas en el entrenamiento); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime); tamano 257 MB, repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer multilingue (jhu-clsp/mmBERT-small) con una capa de decodificacion CRF lineal de cadena. La CRF impone coherencia estructural en la secuencia de etiquetas BIO, lo que evita transiciones invalidas entre campos. La innovacion tecnica declarada es el "feature gating" sobre la CRF y la cuantizacion row-wise de los embeddings de token a INT8, que reduce el peso del artefacto a 257 MB manteniendo, segun el autor, paridad total (100/100) de etiquetas y campos frente a la implementacion en PyTorch.

El entrenamiento se realizo sobre 1.603.096 referencias en formato BIO, verificadas con check_spans() y sin solapamiento con las exclusiones de evaluacion ni con audit_gold_v2. De ellas, 376.894 son referencias de cola dura anadidas en esta version: libros, capitulos, actas de congresos, datasets, preprints, e-locators, referencias NCBI en 15 idiomas, DOIs parenteticos de Elsevier, DOIs SICI de Wiley y XML de multiples editoriales. No se documentan fases de RLHF ni DPO, lo que es coherente con una tarea de etiquetado supervisado.

## Capacidades

- Extraccion de spans bibliograficos con etiquetas BIO sobre texto de referencias.
- Identificacion de campos: DOI, PUBLISHER, PAGES, CONTAINER, YEAR, TITLE y VOLUME (los campos evaluados en la model card).
- Procesamiento multilingue de referencias, con cobertura declarada de 15 idiomas en el subconjunto NCBI.
- Manejo de formatos editoriales especificos: DOIs parenteticos de Elsevier, DOIs SICI de Wiley y XML multi-editorial.
- Cobertura de tipologias documentales diversas: libros, capitulos, actas, datasets, preprints y e-locators.
- Inferencia en CPU mediante onnxruntime, sin requerir PyTorch en produccion.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de etiquetado.

## Casos de uso

- Normalizacion de bibliografias en repositorios cientificos: el parser recibe cada referencia en crudo y devuelve los spans de DOI, titulo, ano y contenedor, lo que permite convertir listas de citas heterogeneas en registros estructurados.
- Enriquecimiento de bases de datos bibliograficas: extraer DOIs y editoriales de referencias ya almacenadas para cruzarlas con Crossref u otras fuentes, aprovechando la mejora a 100% de recall en DOI reportada en la evaluacion.
- Verificacion de citas en procesos de revision editorial: detectar campos ausentes o mal formados (ano, paginas, volumen) antes de la publicacion, con la ventaja de ejecutarse en CPU dentro del propio flujo editorial.
- Procesamiento de literatura gris y preprints: el entrenamiento incluye preprints, datasets y e-locators, por lo que el modelo cubre referencias que los parsers orientados solo a revistas suelen fallar.
- Extraccion a escala en pipelines documentales: al ser ONNX de 257 MB y ejecutable con onnxruntime, se puede desplegar en contenedores ligeros o en lotes masivos sin GPU.
- Analisis bibliometrico: alimentar estudios de citacion con campos estructurados (contenedor, editorial, ano) extraidos de forma consistente en corpus multilingues.
- Digitalizacion de fondos con referencias en varios idiomas: el soporte declarado de 15 idiomas en el subconjunto NCBI lo hace adecuado para corpus no anglosajones.

## Benchmarks y rendimiento

Evaluacion sobre audit_gold_v2 (180 referencias dificiles multilingues, de libros y con DOI), comparando v7 con v8:

| Campo | v7 | v8 | Ganancia |
|---|---:|---:|---:|
| Recall macro de campos | 88,77% | 93,89% | +5,12 pp |
| DOI (56 refs) | 83,93% | 100,00% | +16,07 pp |
| PUBLISHER (30 refs) | 66,67% | 73,33% | +6,66 pp |
| PAGES (112 refs) | 86,61% | 92,86% | +6,25 pp |
| CONTAINER (112 refs) | 95,54% | 99,11% | +3,57 pp |
| YEAR (157 refs) | 95,54% | 98,09% | +2,55 pp |
| TITLE (140 refs) | 96,43% | 97,14% | +0,71 pp |
| VOLUME (90 refs) | 96,67% | 96,67% | 0,00 pp |

Verificacion de integridad del bundle: `python -m bibr_training.bundle check` devuelve `bundle: ok`; `python -m bibr_training.bundle scan` devuelve `0 hit(s)`; checksums registrados en checksums.json (release-checksums@1).

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto ONNX ocupa 257 MB y esta pensado para inferencia en CPU con onnxruntime.
- GPU recomendadas: no aplica; cualquier GPU compatible con onnxruntime puede usarse, pero no es necesaria.
- Cabe en cualquier equipo consumer: el modelo completo pesa 257 MB y el repositorio 0,3 GB.
- Despliegue: onnxruntime (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no encajan con un modelo de etiquetado de secuencias.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros parsers de referencias en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural:

| Modelo | Base | Tarea | Formato | Licencia |
|---|---|---|---|---|
| bibr-parser-v8-mmbert-small | mmBERT-small + CRF | Extraccion de spans bibliograficos | ONNX | Apache 2.0 |
| bibr-parser v7 (release anterior) | no disponible | Misma tarea | no disponible | no disponible |
| Modelos NER genericos (p. ej. variantes BERT) | BERT | NER general, no especifico de bibliografia | safetensors/ONNX | variable |

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto ni razona; solo etiqueta spans, por lo que no debe emplearse para tareas generativas.
- Sesgos: no documentados por el autor; el rendimiento es notablemente inferior en PUBLISHER (73,33%) que en el resto de campos, lo que sugiere dificultad especifica con editoriales.
- Alucinacion: al ser un etiquetador, el riesgo se traduce en spans mal delimitados o etiquetas incorrectas, no en texto inventado.
- Contexto e idiomas: la longitud maxima de contexto no se especifica; la cobertura linguistica solo se describe de forma parcial (15 idiomas en el subconjunto NCBI).
- Evaluacion limitada: el conjunto audit_gold_v2 tiene solo 180 referencias, por lo que las cifras tienen alta varianza; el 100% en DOI procede de 56 referencias.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los checksums y el bundle para garantizar integridad en produccion.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion externa.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-parser-v8-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
