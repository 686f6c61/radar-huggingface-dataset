# samuli/sukkela-8M

## Resumen

sukkela-8M es un modelo de embeddings estaticos para busqueda semantica en finlandes, desarrollado por el usuario samuli (Samuli). Se distribuye en formato model2vec y consiste en una tabla de tokens de 32k x 256 dimensiones, con 8,192,000 parametros totales, lo que lo convierte en un modelo extremadamente ligero (33 MB en float32, 8 MB en int8). Su proposito es la recuperacion de informacion y la similitud semantica en finlandes, con soporte adicional para ingles y para emparejamiento cruzado ingles-finlandes.

A diferencia de los modelos transformer, su codificacion es una simple consulta a tabla seguida de un promedio, lo que permite ejecutarlo en CPU, movil o navegador con un rendimiento muy alto (7.200 documentos por segundo en 16 hilos de un Intel i9-9920X). Forma parte de la familia Sukkela ("sukkela" es finlandes coloquial para "rapido"), junto a sukkela-16M y sukkela-33M, y compite en velocidad con los modelos transformer de la familia naapuri.

Su relevancia actual radica en ofrecer una alternativa de muy bajo coste computacional para busqueda en finlandes, con una precision media de nDCG@10 de 0,648 en 13 conjuntos de evaluacion, muy por encima de BM25 en consultas parafraseadas y en recuperacion cruzada de idiomas, aunque por debajo de BM25 en coincidencia exacta de terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, tabla de tokens con promedio) |
| Parametros totales | 8.192.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 e int8 (subcarpeta `int8`) |
| Idiomas soportados | finlandes (fi), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato model2vec) |

## Arquitectura y entrenamiento

sukkela-8M es un modelo de embeddings estaticos en formato model2vec. Su arquitectura se reduce a una tabla de 32.000 tokens por 256 dimensiones (8M parametros). La codificacion de un texto consiste en una consulta a tabla y un promedio de los vectores resultantes, sin capas de atencion ni transformaciones dependientes del contexto. Por ello, no existe la noción de ventana de contexto: cada token se proyecta de forma independiente y el vector de la frase es el promedio de sus vectores de token.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de destilacion desde un transformer o tecnicas de RLHF/DPO) no estan disponibles en la informacion proporcionada. Se sabe que el modelo maneja finlandes e ingles, incluyendo emparejamiento cruzado entre ambos idiomas, y que se evalua en tareas de recuperacion sobre conjuntos como Belebele, WebFAQ, MIRACL, FSLDR y conjuntos propios del autor (sukkela-questions, finna-keywords). La model card indica que consultas y documentos se codifican de la misma forma, sin prefijos.

## Capacidades

- Generacion de embeddings estaticos para similitud semantica y recuperacion (pipeline `feature-extraction`).
- Recuperacion bilingue finlandes-ingles: emparejamiento en->fi y fi->en evaluado en Belebele.
- Busqueda semantica sobre documentos finlandeses, con buen comportamiento en consultas parafraseadas.
- Coincidencia de terminos exactos (nombres, titulos, terminos tecnicos) con menor rendimiento que BM25.
- Ejecucion en CPU, movil y navegador por su naturaleza de consulta a tabla.
- Compatibilidad con la libreria model2vec (`StaticModel`) y con Sentence Transformers.
- Cuantizacion int8 con la misma precision de busqueda (diferencia maxima de 0,005 nDCG@10) y un cuarto del tamano.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en sitios web finlandeses: indexar articulos, FAQ o documentacion y recuperar pasajes relevantes ante consultas formuladas con palabras distintas a las del texto, gracias a su rendimiento de 7.200 documentos por segundo en CPU.
- Busqueda bilingue en->fi y fi->en: permitir que un usuario consulte en ingles y recupere documentos en finlandes (nDCG@10 de 0,758 en Belebele en->fi) sin infraestructura GPU.
- Busqueda en aplicaciones moviles o en el navegador: al ser una tabla de 8 MB en int8, puede embeberse en un cliente y ejecutar la recuperacion localmente sin servidor.
- Filtrado y deduplicacion de documentos a gran escala: procesar millones de textos finlandeses en CPU para agrupar duplicados o detectar similitud tematica.
- Recomendacion de contenido o preguntas frecuentes: calcular similitud entre consultas de usuarios y un catalogo de respuestas predefinidas en un sistema de atencion al cliente.
- Recuperacion en pipelines RAG de bajo coste: usar sukkela-8M como primera etapa de recuperacion (retrieval) y reservar un modelo mas pesado para el re-ranking, aprovechando su velocidad.
- Clasificacion y clustering de textos finlandeses: generar embeddings para agrupar noticias, tickets o comentarios por tematica sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (nDCG@10, no verificados):

| Conjunto | Metrica | Valor |
|---|---|---|
| Belebele fi (question -> passage) | nDCG@10 | 0,852 |
| Belebele en->fi (English question -> Finnish passage) | nDCG@10 | 0,758 |
| Belebele fi->en (Finnish question -> English passage) | nDCG@10 | 0,761 |
| WebFAQ fi | nDCG@10 | 0,614 |
| MIRACL fi (corpus reducido) | nDCG@10 | 0,471 |
| FSLDR fi (dev queries, 10k distractores) | nDCG@10 | 0,388 |
| sukkela-questions (natural) | nDCG@10 | 0,775 |
| sukkela-questions (keywords) | nDCG@10 | 0,664 |
| finna-keywords | nDCG@10 | 0,181 |

Comparativa de la model card (media sobre 13 conjuntos de evaluacion y velocidad en CPU):

| Modelo | Tipo | Parametros | nDCG@10 medio | Documentos/s en CPU |
|---|---|---|---|---|
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 |
| sukkela-33M | estatico | 33M | 0,678 | 6.824 |
| sukkela-16M | estatico | 16M | 0,663 | 7.888 |
| sukkela-8M | estatico | 8M | 0,648 | 7.200 |

Comparativa frente a BM25 en escenarios concretos (nDCG@10, documentos completos):

| Situacion | Conjunto | BM25 | sukkela-33M | sukkela-8M |
|---|---|---|---|---|
| Consulta parafraseada | Turku paraphrase | 0,680 | 0,783 | 0,766 |
| Consulta parafraseada | Finlex lay questions | 0,362 | 0,441 | 0,384 |
| Consulta parafraseada | sukkela-questions, paraphrased | 0,592 | 0,535 | 0,497 |
| Consulta en otro idioma | Belebele en->fi | 0,242 | 0,799 | 0,758 |
| Consulta en otro idioma | Belebele fi->en | 0,291 | 0,810 | 0,761 |
| Pasajes cortos, preguntas ordinarias | Belebele | 0,869 | 0,884 | 0,852 |
| Pasajes cortos, preguntas ordinarias | WebFAQ | 0,620 | 0,632 | 0,614 |
| Pasajes cortos, preguntas ordinarias | MIRACL | 0,511 | 0,499 | 0,471 |
| Nombres, titulos, terminos exactos | sukkela-questions, keywords | 0,943 | 0,689 | 0,664 |
| Nombres, titulos, terminos exactos | finna-titles-int | 0,738 | 0,670 | 0,643 |
| Nombres, titulos, terminos exactos | fi-decisions-int | 0,837 | 0,658 | 0,630 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa 33 MB en float32 y 8 MB en int8.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en cualquier GPU consumer, aunque su uso en GPU no aporta ventajas frente a la CPU.
- Opciones de despliegue: libreria model2vec (`StaticModel.from_pretrained`), Sentence Transformers (`SentenceTransformer("samuli/sukkela-8M")`). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Rendimiento: 7.200 documentos por segundo en 16 hilos de un Intel i9-9920X, con textos finlandeses cortos (33 palabras de media) y lote de 32. La cuantizacion int8 mantiene la precision con una diferencia maxima de 0,005 nDCG@10.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | nDCG@10 medio | Velocidad (docs/s CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sukkela-8M | estatico | 8M | 0,648 | 7.200 | MIT | Hugging Face |
| sukkela-16M | estatico | 16M | 0,663 | 7.888 | No disponible | Hugging Face |
| sukkela-33M | estatico | 33M | 0,678 | 6.824 | No disponible | Hugging Face |
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 | No disponible | Hugging Face |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 | No disponible | Hugging Face |

La familia sukkela prioriza velocidad y tamano frente a la familia naapuri, que prioriza precision. Dentro de sukkela, sukkela-8M es el mas pequeno y el de menor precision media, pero con un rendimiento en CPU comparable al de sukkela-16M y sukkela-33M. La longitud de contexto no es aplicable a estos modelos estaticos.

## Limitaciones y advertencias

- Al ser un modelo estatico, no modela el orden de las palabras ni el contexto: el vector es un promedio de vectores de token, lo que limita la comprension de negaciones, sintaxis compleja y dependencias largas.
- Rendimiento bajo en coincidencia exacta de terminos (nombres, titulos, terminos tecnicos): en sukkela-questions (keywords) obtiene 0,664 frente a 0,943 de BM25, y en finna-keywords 0,181. Para estos casos conviene combinar con BM25.
- En MIRACL fi (0,471) y FSLDR fi (0,388) queda por debajo de BM25 (0,511) y con margen de mejora.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo `verified: false`).
- El soporte multilingue se limita a finlandes e ingles; no se ha evaluado en otros idiomas.
- No es un modelo generativo: no puede usarse para chat, resumen, traduccion ni generacion de codigo.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero se recomienda revisar los terminos de los datos de entrenamiento, que no estan documentados en la informacion disponible.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de recuperar pasajes irrelevantes en consultas ambiguas o muy cortas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-8M
- Repositorio model2vec: https://github.com/MinishLab/model2vec
- Modelo hermano sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- Modelo hermano sukkela-16M: https://huggingface.co/samuli/sukkela-16M
- Modelo transformer naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- Modelo transformer naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Sentence Transformers: https://www.sbert.net
