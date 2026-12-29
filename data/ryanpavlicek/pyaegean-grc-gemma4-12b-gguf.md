# ryanpavlicek/pyaegean-grc-gemma4-12b-gguf

## Resumen

pyaegean-grc-gemma4-12b-gguf es un ajuste fino de google/gemma-4-12B-it, desarrollado por Ryan Pavlicek (ryanpavlicek), especializado en la traducción filológica de griego antiguo a inglés. Se enmarca en el proyecto pyaegean (disponible en GitHub) y cubre nueve dominios del griego: papiros documentales e inscripciones, épica arcaica, teatro ático clásico, historia y prosa, filosofía y oratoria, prosa técnica y médica, patrística, Septuaginta y koine del Nuevo Testamento. El autor lo distribuye en formato GGUF, por lo que está pensado para inferencia local con llama.cpp.

El modelo tiene 11.938.807.856 parámetros (aproximadamente 12.000 millones) y su mayor aportación es una tarea muy específica y difícil: tratar de mantener a la vez la fidelidad literal del texto griego y una salida inglesa legible. El repositorio añade un vocabulario BPE específico de 8.192 tokens para griego politónico (total de 270.336 tokens), lo que reduce el número de tokens por palabra. La versión v3, publicada en este repositorio, obtiene resultados medidos frente a la versión base sin ajustar y frente a versiones anteriores del mismo proyecto.

La relevancia actual reside en que el modelo se distribuye en varios niveles de cuantización y con tarjetas gráficas relativamente modestas: la versión Q4_K_M ocupa 6,90 GiB y la Q5_K_M (recomendada por el autor) ocupa 7,98 GiB. El repositorio conserva además las versiones v1 y v2 para mantener la compatibilidad con instalaciones existentes de pyaegean (v0.83.0 a v0.86.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/gemma-4-12B-it) |
| Parámetros totales | 11.938.807.856 (~12.000 millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K y Q8_0 (v3); también v1 y v2 en cuatro cuantizaciones |
| Idiomas soportados | Griego antiguo (grc) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo con tamaño total de 115,5 GB por incluir todas las versiones) |
| Modelo base | google/gemma-4-12B-it |
| Librería | gguf |
| Pipeline | translation |
| Tamaño por cuantización (v3) | 6,90 GiB (Q4_K_M), 7,98 GiB (Q5_K_M), 9,14 GiB (Q6_K), 11,83 GiB (Q8_0) |

## Arquitectura y entrenamiento

El autor describe v3 como un ajuste que amplía google/gemma-4-12B-it en nueve dominios del griego antiguo. No se documenta la arquitectura interna del modelo base (atención, tipos de capas, contexto máximo) más allá de ser un modelo de 12.000 millones de parámetros adaptado para traducción y tareas conversacionales. El entrenamiento de v3 se realizó de forma nativa en bf16 sobre 36.263 filas multitarea de nueve dominios: pasajes con contexto discursivo (prompts con campos "Discourse:" y "Preceding:" en griego), prompts independientes apoyados en seis léxicos offline, prompts crudos sin apoyo léxico y notas de estudio (Study Notes) en inglés sencillo. Después del ajuste se aplicó un pulido de fidelidad sobre el andamiaje y una fusión de pesos WiSE-FT con proporción 0,65 / 0,35. No se mencionan técnicas de RLHF, DPO ni datos de preentrenamiento del modelo base.

La innovación técnica más destacable es el vocabulario BPE específico de 8.192 tokens para griego politónico, que eleva el total a 270.336 tokens con embeddings divididos y atados (split-tied). El autor reporta 1,17 tokens por palabra en Juan 1:1, 1,50 tokens por palabra en prosa ática y un 100% de ida y vuelta exacta de Unicode dentro de llama.cpp, con 0 identificadores extendidos en inglés. Antes de la conversión a GGUF, la fusión en BF16 superó una comprobación de paridad de logits top-1 de 4 de 4 con una diferencia absoluta máxima de 0,875 menggunakan el llama.cpp de ggml-org. Otras evidencias técnicas del informe son la ausencia de fugas de plantillas o de etiquetas think y la ausencia de salidas vacías en las tres cuantizaciones de v3 (frente a 4/360 salidas vacías en v2 Q4_K_M y v2 Q8_0).

## Capacidades

- Traducción de griego antiguo a inglés en nueve dominios: papiros documentales, epigrafía, épica arcaica (Homero, Hesíodo), teatro ático, prosa histórica, filosofía y oratoria, prosa técnica y médica, patrística, Septuaginta y koine del Nuevo Testamento.
- Traducción con contexto discursivo: recepción de pasajes previos y contexto de discurso en griego.
- Traducción apoyada en léxicos: combinación de seis léxicos offline con prompts estructurados para fijar términos y parses.
- Generación de Study Notes en inglés sencillo (27 de 27 en el conjunto de evaluación de v3 Q5_K_M, sin truncados ni fugas).
- Gestión de trapes filológicas (tmesis, símiles, onomástico, numerales): en el conjunto de 35 casos de trampas épicas y de géneros cruzados, 29/35 en Q8_0, 27/35 en Q4_K_M y 25/35 en Q5_K_M, con 0 errores de numerales y 0 intercambios de entidades en todas las cuantizaciones.
- Conversación multimodal por texto (la etiqueta del repositorio indica endpoints_compatible y conversational); no se documentan vision ni audio.
- No se documentan explícitamente function calling ni uso como agente; las etiquetas del Hub no lo mencionan.
- El autor indica que en la evaluación se desactivó el modo de razonamiento con enable_thinking=false y que no se observaron fugas de etiquetas think.

## Casos de uso

- Traducción de papiros e inscripciones para investigación documental: el modelo recibe el texto griego y, con los seis léxicos de apoyo, devuelve una versión inglesa que fija términos y numerales. En la evaluación de v3 se reportan 0 errores de numerales y 0 intercambios de entidades en todas las cuantizaciones, lo que resulta crítico en textos con medidas, nombres y dataciones.
- Comentario de textos homéricos: el modelo entrenado con épica arcaica y con prompts de contexto discursivo ("Discourse:", "Preceding:") alcanza un chrF++ de 45,90 y un BLEU de 14,49 en Odisea y Trabajos y Días no vistos en v3 Q5_K_M, lo que permite asistir la preparación de ediciones y traducciones de pasajes con contexto amplio.
- Estudio de la Septuaginta y del Nuevo Testamento: los incrementos medidos en v3 (por ejemplo, +3,66 chrF++ y +4,68 BLEU en Nuevo Testamento con Q5_K_M) hacen adecuado el modelo para alinear pasajes, glosarios y anotaciones en proyectos bíblicos digitales.
- Anotación de corpus para filología digital: se puede integrar en una tubería local de llama.cpp que procese miles de pasajes en lotes, con la ventaja de que Q4_K_M cabe en 8 GiB de VRAM y Q5_K_M en 10-12 GiB, de forma que la anotación masiva se pueda ejecutar en estaciones de trabajo sin GPU de centro de datos.
- Generación de Study Notes en inglés para docencia: el conjunto de evaluación de v3 modifica 27 de 27 pasajes de notas de estudio sin truncados ni fugas con Q5_K_M, por lo que el modelo puede redactar glosas y resúmenes en inglés sencillo a partir de un pasaje griego.
- Asistencia a la lectura y revisión de prosa técnica y médica griega: el ajuste incluye prosa técnica y médica (macro de ocho dominios no épicos de 51,45 chrF++ en v3 Q5_K_M), útil para traducción supervisada de textos científicos antiguos.
- Despliegue local en un servidor con llama-server --jinja: el autor documenta el protocolo exacto de inferencia (decodificación greedy, temperature=0, max_tokens=640, sin repeat_penalty, thinking desactivado), lo que permite reproducir las cifras publicadas y auditarlas.

## Benchmarks y rendimiento

Datos proporcionados por el autor en la model card (conjunto bloqueado de 360 pasajes, 40 por registro en 60 obras no vistas, decodificación greedy, sin thinking):

| Modelo (GGUF) | Raw chrF++ / BLEU | Grounded chrF++ / BLEU | Macro 8 dominios (Grd) | Épica bloqueada (Grd) | Probes (Grd) | Study Notes (27) | Trampas-35 (cambios) | Vacíos (Grd) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-12B-it stock (Q4_K_M) | 42,07 / 13,97 | 42,28 / 13,87 | 44,76 | 40,07 / 8,47 | 83,5% | 27/27 (6 trunc.) | n/a | 0 |
| pyaegean v1 (Q5_K_M) | 46,40 / 18,95 | 46,88 / 19,36 | 50,49 | 45,69 / 13,46 | 92,3% | n/a | n/a | 0 |
| pyaegean v2 (Q4_K_M) | 46,83 / 19,88 | 46,45 / 19,91 | 49,78 | 44,28 / 11,90 | 96,7% | 26/27 (0 trunc.) | n/a | 4 |
| pyaegean v2 (Q5_K_M) | 47,38 / 20,37 | 48,13 / 21,30 | 51,72 | 45,26 / 13,63 | 96,7% | 27/27 (0 trunc.) | 16/35 | 0 |
| pyaegean v2 (Q8_0) | 47,35 / 20,54 | 47,74 / 21,46 | 51,25 | 44,67 / 12,86 | 96,7% | 27/27 (0 trunc.) | n/a | 4 |
| pyaegean v3 (Q4_K_M) | 46,45 / 20,07 | 46,78 / 20,18 | 51,05 | 42,72 / 12,32 | 92,3% | 26/27 (0 fugas) | 27/35 (0) | 0 |
| pyaegean v3 (Q5_K_M, por defecto) | 46,85 / 20,00 | 47,69 / 20,68 | 51,45 | 45,90 / 14,49 | 93,4% | 27/27 (0 fugas) | 25/35 (0) | 0 |

No se han publicado resultados de benchmarks en la información disponible más allá de los de la model card.

## Requisitos de hardware

- VRAM estimada en función de la cuantización (v3): Q4_K_M 6,90 GiB (8 GB de VRAM o 16 GB de memoria unificada), Q5_K_M 7,98 GiB (10-12 GB de VRAM o 16 GB unificada, opción recomendada por el autor), Q6_K 9,14 GiB (12-16 GB de VRAM o 24 GB unificada), Q8_0 11,83 GiB (16-24 GB de VRAM o 32 GB o más unificada).
- Cabe en GPU de consumo: Q4_K_M en tarjetas de 8 GB y Q5_K_M en tarjetas de 10-12 GB (nivel RTX 3060 de 12 GB, RTX 4070, RTX 3080); Q6_K y Q8_0 exigen tarjetas de 16 GB o más. No se nombran modelos concretos de GPU en la documentación.
- Opciones de despliegue: llama.cpp y llama-server --jinja (protocolo de evaluación documentado), con GGUF como único formato; no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible (el autor no publica cifras de rendimiento temporal).
- El repositorio completo ocupa 115,5 GB por acumular v1, v2 y v3; para desplegar basta descargar uno de los archivos GGUF correspondientes a la versión deseada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (chrF++/BLEU bloqueado, grounded) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyaegean v3 Q5_K_M (este) | ~12.000 M | No disponible | 47,69 / 20,68 (macro 8 dom. 51,45; épica 45,90 / 14,49; trampas 25/35) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-12B-it stock Q4_K_M | ~12.000 M | No disponible | 42,28 / 13,87 (macro 8 dom. 44,76; épica 40,07 / 8,47) | No disponible en la ficha | Modelo base en Hugging Face |
| pyaegean v2 Q5_K_M | ~12.000 M | No disponible | 48,13 / 21,30 (macro 8 dom. 51,72; épica 45,26 / 13,63; trampas 16/35) | Apache-2.0 | GGUF en el mismo repositorio |
| pyaegean v2 Q8_0 | ~12.000 M | No disponible | 47,74 / 21,46 (macro 8 dom. 51,25; épica 44,67 / 12,86) | Apache-2.0 | GGUF en el mismo repositorio |

No se han encontrado en la información disponible otros modelos de ajuste fino equivalentes para griego antiguo con los que comparar; la comparación se limita al modelo base y a versiones previas del mismo proyecto.

## Limitaciones y advertencias

- El modelo está ajustado para traducción griego antiguo a inglés en los nueve dominios documentados; su uso fuera de ellos o en otros idiomas no se ha evaluado.
- Aunque la licencia declarada es Apache-2.0, el modelo deriva de google/gemma-4-12B-it; conviene verificar que las condiciones de uso y redistribución del modelo base son compatibles con Apache-2.0 antes de su uso comercial, ya que la ficha no aclara esta cuestión.
- Los rendimientos publicados se midieron con decodificación greedy, temperature=0, max_tokens=640, sin repeat_penalty y con thinking desactivado; otros parámetros de muestreo pueden alterar la fidelidad filológica.
- En la evaluación de épica bloqueada, v3 Q4_K_M (42,72 / 12,32) rinde por debajo de v2 Q5_K_M (45,26 / 13,63), por lo que la cuantización Q4_K_M no es la mejor opción para textos épicos.
- El conjunto de trampas filológicas indica 25/35 en Q5_K_M y 27/35 en Q4_K_M, mientras que Q8_0 alcanza 29/35 según el texto de la model card; la tabla proporcionada no incluye la fila de Q8_0.
- La documentación no informa sobre sesgos, riesgo de alucinación ni límites de longitud de contexto; al ser un entorno de evaluación acotado, la generalización a textos muy largos debe validarse internamente.
- El repositorio acumula 115,5 GB al conservar v1, v2 y v3; la descarga completa no es necesaria, pero puede confundir sobre el tamaño real de cada archivo.
- Se recomienda usar los archivos v3 Q5_K_M o Q8_0 para producción, ya que las versiones anteriores presentan salidas vacías en algunos casos (4/360 en v2 Q4_K_M y Q8_0).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryanpavlicek/pyaegean-grc-gemma4-12b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Proyecto pyaegean: https://github.com/ryanpavlicek/pyaegean
- llama.cpp de referencia mencionado: https://github.com/ggml-org/llama.cpp
- Recibo de fusión v3: ./merge_receipt_v3.json (dentro del repositorio)
- Manifiesto del test bloqueado v3: ./locked_test_v3_balanced_360.manifest.json (dentro del repositorio)
