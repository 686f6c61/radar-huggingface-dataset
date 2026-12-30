# Sp1der/MintQA-KG

## Resumen

MintQA-KG es un grafo de conocimiento derivado de Wikidata publicado junto al benchmark MINTQA, orientado a la evaluacion de modelos de lenguaje en tareas de question answering multi-hop sobre conocimiento nuevo y de cola larga. Lo desarrollan los autores del articulo homonimo (He, Hu, Long, Chen y Pan), presentado en ACL 2026, y el repositorio en Hugging Face lo mantiene el usuario Sp1der.

El recurso contiene 11.315.482 tripletas (11.314.273 distintas) con 5.716.368 entidades y 1.197 relaciones, extraidas de dos fuentes: tripletas de Wikipedia (2024-05-01) anotadas con REBEL y enlazadas a Wikidata con WikiMapper, y tripletas de dos versiones de Wikidata (2021-06-21 y 2024-06-05). El repositorio incluye ademas un fichero de etiquetas para 92.357.056 entidades de Wikidata.

Es relevante ahora porque actua como corpus de recuperacion completo para todo el benchmark MINTQA: cada tripleta de las cadenas de razonamiento de los subconjuntos MINTQA-POP y MINTQA-TI esta contenida en el grafo, lo que permite montar pipelines de RAG estructurado sobre conocimiento reciente y poco frecuente sin depender de la memoria parametrica de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de conocimiento (tripletas sujeto-relacion-objeto), no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Ingles (etiquetas de entidades y relaciones en ingles) |
| Licencia | CC BY 4.0 (los datos subyacentes de Wikidata son CC0 1.0) |
| Formato de pesos | Ficheros de texto plano delimitado por tabuladores (`.txt`) y JSON (`qid2label.json`, `relID2name_dict.json`); no contiene pesos en safetensors ni GGUF |

**Estadisticas del grafo**

| Metrica | Valor |
|---|---:|
| Tripletas | 11.315.482 (11.314.273 distintas) |
| Entidades | 5.716.368 |
| Relaciones | 1.197 |
| Entidades sin etiqueta | 195.070 (3,4 %) |
| Lineas con objeto sin etiqueta (bug conocido) | 114.650 (1,0 %) |

**Ficheros del repositorio**

| Fichero | Tamano | Contenido |
|---|---:|---|
| `mintqa_wikidata_w_name.txt` | 751 MB | Tripletas con nombres en ingles |
| `mintqa_wikidata_w_id.txt` | 255 MB | Las mismas tripletas con IDs de Wikidata, en el mismo orden de linea |
| `qid2label.json` | 6,55 GB | Etiquetas de 92.357.056 entidades de Wikidata |
| `relID2name_dict.json` | 424 KB | Nombres de 11.991 propiedades de Wikidata |

El tamano total del repositorio es de 7,6 GB.

## Arquitectura y entrenamiento

No se trata de un modelo neuronal, sino de una base de datos de tripletas. Cada linea de los ficheros `.txt` contiene tres campos separados por tabuladores: sujeto, relacion y objeto. El fichero con IDs y el fichero con nombres estan alineados linea a linea, de modo que la linea n corresponde a la misma tripleta en ambos. Todas las entidades objeto son elementos de Wikidata; no hay valores literales, y las fechas son a su vez elementos, mayoritariamente anos (por ejemplo, `1987` es `Q2429`).

La construccion del grafo combina dos procesos. Para MINTQA-POP se extrajeron tripletas de Wikipedia (volcado de 2024-05-01) con el extractor REBEL y se enlazaron a Wikidata (2024-04-22) mediante WikiMapper. Para MINTQA-TI se tomaron tripletas de dos versiones de Wikidata (2021-06-21 y 2024-06-05). Al abarcar varias versiones de Wikidata, el grafo puede contener hechos contradictorios entre si; la seccion 3 y el apendice E.2 del articulo describen el proceso de construccion y como se convirtio el grafo en un corpus de recuperacion. Las tripletas no llevan etiquetas de popularidad ni de antiguedad temporal: esas etiquetas se asignan por salto en el campo `type` del dataset de preguntas.

## Capacidades

- Sirve como fuente de recuperacion (retrieval) para question answering multi-hop sobre conocimiento nuevo y de cola larga.
- Recuperacion de tripletas exactas por entidad, relacion u objeto, con busqueda directa sobre los ficheros de texto o indexado propio.
- Mapping bidireccional entre IDs de Wikidata y etiquetas en ingles mediante `qid2label.json` y `relID2name_dict.json`.
- Soporte de RAG estructurado: las cadenas de razonamiento de MINTQA-POP y MINTQA-TI estan completamente cubiertas por el grafo.
- Desambiguacion mediante IDs de Wikidata cuando varias entidades comparten nombre.
- No incluye modelo de lenguaje, tokenizador, tool calling ni capacidades generativas propias; el razonamiento lo aporta el LLM que consuma el grafo.

## Casos de uso

- Evaluacion de benchmarks multi-hop: cargar las tripletas del grafo como corpus y ejecutar sobre el las variantes de recuperacion del benchmark MINTQA, comparando si un LLM acierta la cadena de saltos frente a una recuperacion no estructurada.
- Investigacion sobre conocimiento nuevo: analizar que hechos posteriores a la fecha de corte de un LLM estan presentes en el grafo (tripletas extraidas de Wikidata 2024-06-05) para medir la brecha entre memoria parametrica y conocimiento externo.
- Sistemas de RAG sobre entidades: construir un indice (por ejemplo, sobre `mintqa_wikidata_w_name.txt`) para resolver preguntas de dos o tres saltos del tipo "pais del autor de X" encadenando tripletas.
- Auditoria de conocimiento de cola larga: localizar entidades con pocas relaciones y medir la cobertura de un LLM sobre ellas frente a la del grafo.
- Analisis de conflictos temporales: comparar tripletas procedentes de Wikidata 2021-06-21 y 2024-06-05 para detectar hechos que cambiaron o se contradicen, util en tareas de razonamiento temporal.
- Limpieza y construccion de datasets: usar el fichero de IDs como fuente canonica y el de nombres como vista legible para generar conjuntos de entrenamiento o evaluacion derivados, resolviendo homonimos via QID.
- Enlazamiento de entidades en pipelines propios: consultar `qid2label.json` y `relID2name_dict.json` para normalizar entidades y propiedades de Wikidata en aplicaciones de extraccion de informacion.

## Benchmarks y rendimiento

El repositorio no incluye resultados de benchmarks del grafo en si. Los datos de evaluacion de los LLM sobre el benchmark MINTQA se publican en el articulo ACL 2026, no en la model card; no se han incluido cifras en la informacion disponible. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un corpus de ficheros de texto y JSON.
- Almacenamiento: repositorio completo de 7,6 GB; los dos `.txt` de tripletas suman unos 1,0 GB y son suficientes para la mayoria de usos.
- Memoria RAM: cargar `qid2label.json` (6,55 GB) en memoria exige del orden de 15-30 GB de RAM si se deserializa como diccionario Python; `relID2name_dict.json` (424 KB) es trivial.
- Consumer hardware: manipulable en un portatil con SSD y 8-16 GB de RAM si se descargan solo los `.txt` y se procesan en streaming linea a linea (el ejemplo de la model card usa `hf_hub_download` y lectura iterativa).
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI (no hay pesos); el grafo se sirve mediante indices propios, bases de datos de grafos o motores de busqueda sobre los ficheros.
- Latencia y throughput: no disponibles; dependen del esquema de indexacion elegido.

## Comparativa con modelos similares

| Recurso | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| MintQA-KG | Subgrafo de Wikidata | 11,3 M de tripletas, 5,7 M de entidades, 1.197 relaciones | CC BY 4.0 (datos Wikidata CC0 1.0) | Hugging Face (`Sp1der/MintQA-KG`) |
| Wikidata completo | Grafo abierto | Mas de 100 M de elementos (los dos ficheros de etiquetas aqui ya cubren 92,3 M de entidades) | CC0 1.0 | dumps oficiales de Wikidata |
| MINTQA (dataset de preguntas) | Benchmark de QA | Subconjuntos MINTQA-POP y MINTQA-TI (recuento no disponible) | CC BY 4.0 | Hugging Face (`probejie/MINTQA`) |

No se dispone en la informacion proporcionada de otros grafos comparables especificamente disenados para benchmarks multi-hop de conocimiento nuevo y de cola larga. La diferencia principal de MintQA-KG frente a Wikidata completo es su tamano reducido (11,3 M de tripletas) y su alineacion exacta con las cadenas de razonamiento de MINTQA, lo que lo hace mas manejable como corpus de recuperacion.

## Limitaciones y advertencias

- Los nombres de entidades no son unicos: entidades distintas comparten etiqueta. Para desambiguar hay que usar el fichero con IDs de Wikidata.
- 195.070 entidades (3,4 %) no tienen etiqueta; cuando son sujeto, el fichero de nombres muestra su QID en lugar del nombre.
- Bug conocido: en 114.650 lineas (1,0 %) el objeto no tiene etiqueta y el fichero de nombres muestra el ID del sujeto en su lugar. Hay que tomar el objeto de la misma linea del fichero de IDs. Las cadenas de razonamiento y respuestas de las preguntas MINTQA no se ven afectadas, pero algunas entradas del campo `facts` repiten estas lineas.
- Todos los objetos son elementos de Wikidata; no hay valores literales, y las fechas son elementos (mayoritariamente anos).
- El grafo mezcla dos versiones de Wikidata (2021-06-21 y 2024-06-05), por lo que puede contener hechos contradictorios entre si.
- Las tripletas no llevan etiquetas de popularidad ni de antiguedad; esas etiquetas estan en el campo `type` del dataset de preguntas.
- El grafo esta orientado al ingles: las etiquetas de entidades y relaciones son en ingles.
- Licencia: CC BY 4.0 exige atribucion a los autores de MINTQA y cita del articulo; los datos subyacentes de Wikidata son CC0 1.0. Para uso comercial es necesario cumplir la atribucion de CC BY 4.0 y las condiciones de Wikidata.
- No es un modelo: no genera texto ni responde preguntas por si mismo; requiere un LLM y un pipeline de recuperacion.
- Al ser una muestra de Wikidata, no cubre hechos no presentes en Wikipedia (2024-05-01) ni en las dos versiones de Wikidata empleadas; la cobertura de conocimiento nuevo posterior a 2024-06-05 es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Sp1der/MintQA-KG
- Dataset de preguntas MINTQA: https://huggingface.co/datasets/probejie/MINTQA
- Articulo en ACL Anthology: https://aclanthology.org/2026.acl-long.18/
- arXiv: https://arxiv.org/abs/2412.17032
- Repositorio GitHub: https://github.com/probe2/multi-hop
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Wikidata: https://www.wikidata.org/
- REBEL: https://github.com/Babelscape/rebel
- WikiMapper: https://github.com/jcklie/wikimapper
