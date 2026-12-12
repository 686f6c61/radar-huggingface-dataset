# saturngod/myanmar_spelling_checker

## Resumen

Myanmar Spelling Checker es un corrector ortografico para birmano (Myanmar Unicode) desarrollado por saturngod. No es un modelo neuronal ni un transformer: es un sistema hibrido determinista compuesto por un diccionario de frecuencias de silabas con busqueda de candidatos mediante SymSpell y un modelo de lenguaje de n-gramas de silabas de orden 5 implementado con KenLM. El sistema divide el texto en silabas, genera candidatos de correccion por distancia de edicion y selecciona la frase final mediante beam search combinando la puntuacion del modelo de lenguaje con un coste de edicion ponderado.

El modelo resuelve un problema concreto: la correccion de errores de palabra real en birmano, donde el error no es una palabra inexistente sino una silaba valida en el contexto equivocado (por ejemplo, confusiones entre `ှ`, `့`, `း`, `်`, `ျ`/`ြ` o `ိ`/`ီ`). Al puntuar frases completas con el modelo de n-gramas, puede desambiguar casos que un corrector basado solo en diccionario no detectaria.

Se distribuye en tres variantes: `final` (714 MB, maxima precision), `final_small` (46 MB, podado y cuantizado a 8 bits, orientado a aplicaciones) y `dev` (660 MB, solo para ajuste, no para produccion). El entrenamiento uso aproximadamente 32 millones de silabas extraidas de 26 libros y de Wikipedia en birmano. La licencia es MIT y el idioma soportado es exclusivamente birmano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido SymSpell (diccionario de frecuencias de silabas) + modelo de lenguaje KenLM de 5-gramas de silabas con beam search |
| Parametros totales | no disponible (no es un modelo neuronal; el tamano se mide en MB del modelo de n-gramas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto linea a linea; el modelo de 5-gramas considera ventanas de 5 silabas) |
| Tipos de cuantizacion | modelo `final_small` podado y cuantizado a 8 bits; `final` sin cuantizar |
| Idiomas soportados | birmano (codigo `my`), exclusivamente en Myanmar Unicode |
| Licencia | MIT |
| Formato de pesos | `lm.bin` (KenLM), `syllable_freq.txt` (diccionario SymSpell), `params.json` (ajustes del decodificador) |

## Arquitectura y entrenamiento

El sistema no emplea una red neuronal. La correccion se articula en dos etapas. Primero, un diccionario de frecuencias de silabas alimenta SymSpell, que genera candidatos de correccion con distancia de edicion 1 para silabas conocidas y distancia 2 para silabas desconocidas, incluyendo fusiones de pares de silabas. Las silabas con frecuencia inferior a 3 se descartan para filtrar erratas del corpus. Segundo, un modelo de lenguaje KenLM de 5-gramas sobre silabas puntua frases completas; un beam search selecciona la frase candidata con mejor puntuacion del modelo de lenguaje menos un coste de edicion ponderado, donde las confusiones tipicas del birmano reciben un coste menor.

El entrenamiento uso aproximadamente 32 millones de silabas de texto birmano procedente de 26 libros y de Wikipedia en birmano. El texto se segmento en silabas y se eliminaron archivos en codificacion Zawgyi, encabezados y lineas mayoritariamente en ingles. Los ajustes del decodificador (`params.json`) se obtuvieron mediante busqueda en rejilla sobre frases reservadas con erratas sinteticas y se validaron contra correcciones etiquetadas manualmente de errores reales de OCR.

## Capacidades

- Correccion ortografica de texto birmano en Myanmar Unicode, incluyendo errores de palabra real detectados por contexto.
- Deteccion y correccion de confusiones frecuentes de silabas (`ှ`, `့`, `း`, `်`, `ျ`/`ြ`, `ိ`/`ီ`).
- Generacion de candidatos por distancia de edicion y fusion de pares de silabas.
- Puntuacion de frases completas mediante modelo de lenguaje de 5-gramas de silabas.
- Proteccion de pares de silabas desconocidas repetidas (habitualmente nombres propios) para que no se "corrijan".
- Procesamiento de texto multilinea linea a linea y de capitulos o libros completos pasando el texto entero.
- Interfaz de linea de comandos (`corrector.py`) y API de Python (`Corrector`) con modo `return_changes` que devuelve la lista de pares erroneo/correcto.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso; no es un modelo generativo.

## Casos de uso

- Limpieza de corpus birmanos: antes de entrenar modelos de lenguaje o sistemas de traduccion en birmano, se puede pasar el texto completo por el corrector para normalizar erratas de OCR y de tecleo, usando la variante `final` por su mayor recall.
- Post-procesado de pipelines de OCR: el modelo se entreno y valido especificamente contra errores reales de OCR de un libro birmano, con una precision del 92,6 % y un recall del 95,3 % en la variante `final`, por lo que encaja como etapa de correccion tras el reconocimiento de caracteres.
- Integracion en editores de texto o teclados para birmano: la variante `final_small` (46 MB) es adecuada para aplicaciones de escritorio o moviles donde el espacio y la memoria son limitados, ofreciendo una precision del 94,0 % en el conjunto de errores OCR.
- Correccion por lotes en servidores: la interfaz de linea de comandos permite procesar archivos completos (`python corrector.py --model final < input.txt > output.txt`), util para normalizar bibliotecas digitales o archivos de Wikipedia.
- Revision editorial de manuscritos: al procesar el texto completo de un capitulo, el sistema protege nombres propios repetidos y devuelve la lista de cambios, lo que permite a un revisor humano aceptar o rechazar cada correccion.
- Sistemas de busqueda y recuperacion de informacion en birmano: normalizar las consultas y los documentos indexados reduce la perdida de coincidencias por erratas de tecleo en las silabas.
- Aplicaciones educativas de aprendizaje del birmano: el modo `return_changes` muestra al estudiante el par erroneo/correcto, util para ejercicios de dictado o de escritura.

## Benchmarks y rendimiento

Conjuntos de prueba sinteticos: 1300 frases reservadas por conjunto, aproximadamente el 60 % con 1 o 2 erratas sinteticas. La exactitud de frase mide la proporcion de frases de salida exactamente correctas.

| Modelo | Conjunto | Exactitud de frase | Sin corregir | Corregidas | Falsas alarmas |
|---|---|---|---|---|---|
| `dev` | libros | 0,815 | 0,392 | 71,4 % | 2,7 % |
| `dev` | Wikipedia | 0,828 | 0,415 | 73,4 % | 3,9 % |
| `final` | libros | 0,916* | 0,392 | 86,2 %* | 0,0 %* |
| `final` | Wikipedia | 0,909* | 0,415 | 84,6 %* | 0,2 %* |
| `final_small` | libros | 0,868* | 0,392 | 79,9 %* | 2,4 %* |
| `final_small` | Wikipedia | 0,861* | 0,415 | 78,0 %* | 2,6 %* |

*Los modelos `final` y `final_small` se entrenaron con todo el texto, incluidas estas frases de prueba, por lo que sus cifras son optimistas. Las cifras de `dev`, que nunca vio esas frases, son la estimacion honesta para texto nuevo.

Errores reales de OCR: 448 correcciones etiquetadas manualmente (406 correctas, 42 incorrectas) de un libro birmano digitalizado. Precision = proporcion de cambios del modelo que son correctos; recall = proporcion de las 406 correcciones correctas que el modelo realiza.

| Modelo | beta | Cambios mantenidos (correctos / incorrectos) | Precision | Recall |
|---|---|---|---|---|
| `dev` | 2,0 | 283 / 5 | 98,3 % | 69,7 % |
| `final` | 1,5 | 387 / 31 | 92,6 % | 95,3 % |
| `final_small` | 1,5 | 329 / 21 | 94,0 % | 81,0 % |

Las etiquetas se generaron sobre cambios propuestos por una version anterior del modelo, por lo que los errores que nunca sugirio no se contabilizan y el recall es relativo a esos cambios.

## Requisitos de hardware

- No requiere GPU: la inferencia es de CPU, basada en busqueda en diccionario y consultas a un modelo KenLM.
- Memoria RAM estimada: unos 714 MB para cargar `final`, unos 46 MB para `final_small` y unos 660 MB para `dev`, mas el espacio de trabajo del beam search.
- Cabe en cualquier equipo de consumo, incluidos portatiles modestos y dispositivos con poca memoria si se usa `final_small`.
- Dependencias: `huggingface_hub`, `symspellpy` y KenLM (instalable desde el repositorio de kpu/kenlm).
- Opciones de despliegue: script de Python (`corrector.py`), API de Python (`Corrector`) o linea de comandos para procesamiento por lotes. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo neuronal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saturngod/myanmar_spelling_checker | SymSpell + KenLM 5-gramas | no disponible (MB de modelo) | ventana de 5 silabas | MIT | Hugging Face |
| Correctores neuronales multilingues (p. ej. basados en mT5 o ByT5) | Transformer seq2seq | miles de millones | cientos de tokens | variable | Hugging Face |
| Correctores basados solo en diccionario (p. ej. Hunspell con diccionario birmano) | Reglas y diccionario | no aplica | no aplica | variable | amplia |

No se dispone de datos de benchmarks de modelos alternativos especificos para birmano en la informacion proporcionada, por lo que no es posible una comparacion numerica directa.

## Limitaciones y advertencias

- Los n-gramas de silabas no siempre distinguen errores de palabra real de nombres propios; aunque el sistema protege pares de silabas desconocidas repetidas, puede fallar con nombres poco frecuentes.
- El texto en pali queda fuera de dominio: las terminaciones pali pueden "corregirse" erroneamente.
- Los errores de los conjuntos de prueba son sinteticos, por lo que la exactitud sobre texto real sera inferior a la reportada; las cifras de `final` y `final_small` son ademas optimistas por fuga de datos de prueba.
- La entrada debe estar en Myanmar Unicode; el texto en Zawgyi no se procesa correctamente.
- El recall del conjunto de errores OCR es relativo a los cambios propuestos por una version anterior del modelo, no al total de errores del libro.
- No soporta otros idiomas ni mezcla de idiomas; las lineas mayoritariamente en ingles se excluyeron del entrenamiento.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantia sobre la exactitud de las correcciones en dominios no representados en el corpus (por ejemplo, texto tecnico o juridico).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/myanmar_spelling_checker
- KenLM (repositorio): https://github.com/kpu/kenlm
- SymSpell (biblioteca Python): https://github.com/mammothb/symspellpy
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados al modelo.
