# scienceverse/bibr-statement-tagger-v2

## Resumen

bibr Statement Tagger v2 es un clasificador de parrafos academicos desarrollado por scienceverse. Su funcion es identificar, dentro del texto de un articulo cientifico, parrafos que corresponden a siete tipos de declaraciones editoriales: conflicto de intereses (coi), financiacion (funding), etica (ethics), disponibilidad de datos (data_availability), contribuciones de autor (author_contributions), agradecimientos (acknowledgment) y material suplementario (supplementary). Resuelve un problema concreto de extraccion de metadatos: localizar de forma automatica estas secciones, que aparecen de forma heterogenea en la maquetacion de las editoriales y en distintos idiomas.

Tecnicamente se apoya en `jhu-clsp/mmBERT-small`, un encoder multilingue de la familia BERT, sobre el que se aplica cuantizacion INT8 por canal y se exporta a ONNX. El resultado es un artefacto de 143 MB (repo de 0,2 GB) que se ejecuta con `onnxruntime`, lo que lo hace apto para procesar grandes volumenes de articulos en pipelines de extraccion sin depender de GPU.

La version 2 sustituye al anterior clasificador basado en MiniLM y reporta una mejora sustancial en el benchmark interno `audit_gold_v2`: el macro-F1 pasa del 63,91% al 82,33% y la exactitud de conjunto exacto del 84,46% al 90,91%. Es relevante para proyectos de mineria de literatura cientifica y para repositorios que necesitan normalizar metadatos editoriales de forma masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT multilingue, base `jhu-clsp/mmBERT-small`), exportado a ONNX con cuantizacion INT8 por canal |
| Parametros totales | no disponible (modelo base `mmBERT-small`; el artefacto ONNX ocupa 143 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por canal (paridad con FP32, `max_diff = 1.26e-7`) |
| Idiomas soportados | no disponible de forma explicita; el entrenamiento incluye filas de 21 idiomas y la evaluacion reporta resultados en bloques no ingleses |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnxruntime`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre un encoder transformer de la familia BERT, concretamente `jhu-clsp/mmBERT-small`. La tarea es clasificacion a nivel de parrafo en siete etiquetas, y la salida se evalua como conjunto exacto, es decir, el conjunto de tipos de declaracion detectados en un bloque debe coincidir exactamente con el de referencia. El artefacto distribuido es una exportacion ONNX con cuantizacion INT8 por canal que mantiene paridad numerica con FP32 (diferencia maxima de 1,26e-7), lo que permite desplegarlo en CPU con bajo coste de memoria.

El entrenamiento se realizo sobre 4.346.710 filas de parrafos con licencias permisivas, procedentes de PMC JATS, once variantes de PDF de PMC v2, 118.357 filas no PMC de 21 idiomas provenientes de NCBI multilingual JATS, SciELO, XML de 610 editoriales, WileyML BES y etiquetas de consenso, con un sobremuestreo de 4x. La model card indica que no hay solapamiento con las exclusiones ni con el conjunto de auditoria `audit_gold_v2`, que se reserva para evaluacion. No se detalla en la informacion disponible si hubo RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Clasificacion de parrafos academicos en siete categorias de declaraciones editoriales: `coi`, `funding`, `ethics`, `data_availability`, `author_contributions`, `acknowledgment` y `supplementary`.
- Deteccion multi-etiqueta a nivel de bloque: un mismo bloque puede contener varias declaraciones y el modelo devuelve el conjunto exacto.
- Procesamiento multilingue: el corpus de entrenamiento incluye 21 idiomas y la evaluacion reporta exactitud de conjunto exacto del 91,36% en bloques no ingleses.
- Robustez frente a negativos dificiles: tasa de falsos positivos del 2,17% sobre 230 negativos dificiles, la mitad que la version anterior.
- Ejecucion en CPU mediante ONNX Runtime, con un artefacto de 143 MB.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni comportamiento agentico; es un modelo exclusivamente discriminativo.

## Casos de uso

- Normalizacion de metadatos editoriales en repositorios cientificos: procesar lotes de articulos en JATS o PDF convertido a texto y extraer de forma estructurada las declaraciones de financiacion, conflicto de intereses y disponibilidad de datos para poblar bases de datos de publicaciones.
- Cumplimiento editorial automatizado: verificar si un manuscrito incluye las declaraciones obligatorias (etica, financiacion, conflicto de intereses) antes de pasar a revision, marcando los bloques ausentes para el editor.
- Indexacion y busqueda facetada: enriquecer un indice de literatura con etiquetas de disponibilidad de datos y financiacion, permitiendo filtrar articulos por si depositan datos en repositorios o por agencia financiadora declarada.
- Extraccion de agradecimientos y contribuciones de autor: separar estos bloques del cuerpo del articulo para analisis bibliometricos o para alimentar sistemas CRediT.
- Procesamiento multilingue de literatura regional: aplicar el modelo a corpus en SciELO y otras fuentes no inglesas, donde la exactitud de conjunto exacto se mantiene por encima del 91%.
- Deteccion de material suplementario: localizar las referencias a supplementary material para enlazar los ficheros adjuntos con el articulo en un repositorio.
- Prefiltrado en pipelines de extraccion LLM: usar el clasificador como primera etapa barata en CPU para aislar los parrafos relevantes y reservar llamadas a modelos generativos solo para esos bloques.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre `audit_gold_v2` (341 bloques, 50 articulos), comparando la version 1 (MiniLM) con la version 2 (mmBERT-small INT8):

| Benchmark | v1 (MiniLM) | v2 INT8 (mmBERT-small) | Mejora |
|---|---:|---:|---:|
| Macro-F1 | 63,91% | 82,33% | +18,42 pp |
| Exactitud de conjunto exacto | 84,46% | 90,91% | +6,45 pp |
| Exactitud de conjunto exacto en no ingles (162 bloques) | 82,72% | 91,36% | +8,64 pp |
| Tasa de falsos positivos en negativos dificiles (230) | 4,35% | 2,17% | -2,18 pp |
| F1 `data_availability` | 37,5% | 80,0% | +42,5 pp |
| F1 `ethics` | 50,0% | 85,7% | +35,7 pp |
| F1 `funding` | 62,2% | 83,3% | +21,1 pp |

No se han publicado resultados en benchmarks estandar de NLP (MMLU, GLUE, etc.) en la informacion disponible; la evaluacion es especifica de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el artefacto ONNX INT8 de 143 MB se ejecuta en CPU con un consumo de memoria del orden de cientos de MB.
- GPU recomendadas: no necesarias; cualquier GPU compatible con ONNX Runtime puede acelerar el procesamiento por lotes, pero no se documentan requisitos.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (libreria declarada), con posibilidad de servir mediante un wrapper propio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bibr Statement Tagger v2 | no disponible (base mmBERT-small) | no disponible | Clasificacion de 7 tipos de declaraciones academicas | Apache 2.0 | Hugging Face, ONNX |
| bibr Statement Tagger v1 (MiniLM) | no disponible (base MiniLM) | no disponible | Misma tarea | no disponible | Version anterior del mismo autor |
| Clasificadores genericos de secciones cientificas | no disponible | no disponible | Segmentacion de secciones (intro, metodos, etc.) | variable | no disponible |

No se dispone de datos comparativos con alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark de evaluacion es interno y de tamano reducido (341 bloques de 50 articulos), por lo que las cifras pueden no generalizar a otros dominios o maquetaciones.
- El F1 en `data_availability` (80,0%) y `funding` (83,3%) sigue dejando margen de error; en produccion conviene revisar o marcar con umbral de confianza.
- No se documentan sesgos conocidos ni el comportamiento por idioma mas alla de la cifra agregada de bloques no ingleses.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos: el modelo puede etiquetar como declaracion un parrafo que no lo sea (2,17% en negativos dificiles).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de las fuentes de datos de entrenamiento si se redistribuye el modelo.
- No se especifica la longitud maxima de secuencia soportada; parrafos muy largos podrian truncarse.
- Es un modelo especializado: no debe usarse para tareas fuera de la clasificacion de declaraciones academicas.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-statement-tagger-v2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
