# SLM-Records/SurjoLabs__Spark-2A

## Resumen

Spark-2 es un modelo de lenguaje causal de escala reducida (sub-10M de parámetros) desarrollado por SurjoLabs, con arquitectura propia construida sobre un backbone de tipo Llama. Su propuesta central es demostrar que una combinación de atención agrupada 3:1 (GQA), proyección por resta de valores (XSA) y compartición recurrente de pesos permite obtener profundidad computacional efectiva muy superior a la del número de capas físicas: 15 capas equivalentes por token con solo 9 capas almacenadas.

El modelo cuenta con 9.148.608 parámetros totales, una ventana de contexto cuya longitud no se documenta en la información disponible, un tokenizador inglés propio de 4.096 entradas y una licencia MIT. Se entrenó sobre aproximadamente 20,97 mil millones de tokens, lo que representa un régimen de sobrentrenamiento extremo para su tamaño relativo.

Es relevante ahora como referencia de investigación sobre eficiencia de parámetros: según la model card, alcanza un Intelligence Index de 9,14 en el Open SLM Leaderboard, frente al 7,93 de la versión anterior Spark, con 37,00 % en ArithMark-3.0 y 57,24 % en PIQA. El checkpoint publicado corresponde al paso 17.500, no al final del entrenamiento.

## Especificaciones tÃ©cnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de tipo Llama con atención GQA 6:2 (6 cabezas Q, 2 cabezas KV, dimensión de cabeza 48), XSA (proyección por resta de valores) y compartición recurrente de pesos; 9 capas físicas (1 prelude, 6 recurrentes, 2 coda) y 15 capas equivalentes por token en 2 pasadas |
| Parámetros totales | 9.148.608 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan formatos GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, con código personalizado (`trust_remote_code=True`) |

Otros datos técnicos documentados: dimensión oculta 288, dimensión intermedia MLP 768 (ratio 2,67x), vocabulario de 4.096 tokens y tamaño del repositorio de 3,1 GB.

## Arquitectura y entrenamiento

Spark-2 parte de un backbone estilo Llama al que añade dos innovaciones. La primera es la atención XSA, una proyección ortogonal por resta de valores que, según la model card, mejora la eficiencia de tokens; el autor reconoce el trabajo previo de AxiomicLabs en este mecanismo. La segunda es la compartición recurrente de pesos: las activaciones atraviesan dos veces el bloque de 6 capas recurrentes, de modo que un modelo con 9 capas físicas opera con la profundidad computacional de 15 capas (1 prelude + 6x2 recurrentes + 2 coda) por token. La atención agrupada pasó de MQA (1 cabeza KV) en Spark v1 a 2 cabezas KV independientes, con 6 cabezas de consulta y dimensión de cabeza 48.

El entrenamiento cubre unos 20,97 mil millones de tokens en 20.000 pasos de 1.048.576 tokens cada uno, con una mezcla de datos compuesta por 60 % FinePhrase (FineWeb-Edu sintético, filtrado a más de 24 tokens), 20 % DCLM (texto web curado), 10 % FineMath (razonamiento matemático) y 10 % CornStack Python (código Python). El optimizador es híbrido: Muon para matrices de pesos 2D y AdamW para embeddings, `lm_head` y capas de normalización, con un schedule de learning rate WSD y fase de decaimiento desde el paso 16.000. El tokenizador propio de 4.096 entradas mantiene aproximadamente el 87 % de los parámetros dedicados a lógica del transformer en lugar de a embeddings.

La model card señala que en el pipeline original de Spark v1 un error de configuración mapeaba FinePhrase a datos web en bruto en lugar de a rollouts educativos sintéticos; este problema se corrigió en Spark-2 junto con el filtrado estricto de longitud. El checkpoint oficial es el paso 17.500, elegido por su rendimiento consolidado en matemáticas, sentido común y lógica; el paso 20.000 se descartó.

## Capacidades

- Generación de texto causal en inglés con soporte conversacional, según las etiquetas del repositorio.
- Razonamiento aritmético y matemático básico, orientado por el 10 % de FineMath en la mezcla de entrenamiento y evaluado con ArithMark-3.0.
- Sentido común y razonamiento sobre lenguaje natural, medido con HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Generación de código Python, dado el 10 % de CornStack Python en el corpus.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como inglés.
- Tool calling o function calling: no disponible; no se documenta soporte.
- Uso como agente o razonamiento multi-paso: no disponible; no se documenta soporte explícito, aunque la GQA 3:1 y la profundidad recurrente se presentan como mejoras para memoria contextual y razonamiento multi-paso.
- Modo de razonamiento extendido, visión o audio: no disponibles.
- Generación de secuencias largas y coherencia discursiva: limitada por la capacidad absoluta del modelo, según el propio autor.

## Casos de uso

- Evaluación comparativa de arquitecturas eficientes: el modelo sirve como referencia reproducible para medir el efecto de XSA y de la compartición recurrente de pesos frente a transformers densos de tamaño equivalente, empleando `lm-evaluation-harness` en modo 0-shot.
- Investigación sobre sobrentrenamiento a escala mínima: con 20,97 mil millones de tokens para 9,15 M de parámetros, es un punto de partida para estudiar cuánto conocimiento denso puede comprimirse en un presupuesto de memoria inferior a 10 MB en fp16.
- Pruebas de infraestructura de inferencia personalizada: al requerir `trust_remote_code=True`, permite validar pipelines de despliegue con código de modelado propio en entornos de investigación controlados.
- Prototipado de tareas de clasificación ligera convertidas en generación, como completar frases cortas o responder cuestionarios de opción múltiple de PIQA y ARC, donde el modelo obtiene entre 22 % y 57 % de acierto normalizado.
- Educación y divulgación técnica: el tamaño reducido y la licencia MIT facilitan ejecutar el modelo en portátiles o GPUs de gama de entrada para explicar el funcionamiento interno de un LM.
- Generación asistida de fragmentos de Python en entornos de pruebas unitarias, aprovechando el 10 % de código de la mezcla, siempre con revisión humana dado el bajo tamaño del modelo.
- Estudio de tokenizadores de vocabulario reducido: el tokenizador de 4.096 entradas permite analizar el compromiso entre número de tokens generados y parámetros dedicados a embeddings.

## Benchmarks y rendimiento

Evaluación 0-shot con precisión normalizada (acc_norm), según la model card:

| Benchmark | Spark | Spark-2 |
|---|---|---|
| HellaSwag | 28,17 % | 28,13 % |
| ARC-Easy | 35,02 % | 34,26 % |
| ARC-Challenge | 20,99 % | 22,18 % |
| PIQA | 55,55 % | 57,24 % |
| ArithMark-3.0 | 36,10 % | 37,00 % |
| Intelligence Index | 7,93 | 9,14 |

HellaSwag, ARC-Easy, ARC-Challenge y PIQA se evaluaron con `lm-evaluation-harness` a 0-shot con `acc_norm`; ArithMark-3.0 se evaluó con el script oficial del benchmark. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,1 GB, pero el autor no documenta la configuración de precisión de los pesos publicados. Con 9.148.608 parámetros, el peso del modelo es de aproximadamente 18 MB en fp16, 37 MB en fp32 y unos 10-12 MB en cuantizaciones de 4-8 bits, a los que se suman las cachés KV y activaciones, no cuantificadas en la información disponible.
- GPU recomendadas: cualquier GPU con soporte CUDA puede ejecutar el modelo por su tamaño; la model card muestra un ejemplo con `.cuda()` y `torch_dtype=torch.bfloat16`. No se especifican GPU concretas como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de parámetros cabe en cualquier GPU de consumo actual; no se documentan requisitos específicos de memoria.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es el único método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con código personalizado condiciona su integración en algunos de estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Spark-2 (SurjoLabs) | 9,15 M | No disponible | MIT | Hugging Face, código personalizado | Intelligence Index 9,14; PIQA 57,24 %; ArithMark-3.0 37,00 % |
| Spark v1 (SurjoLabs) | No disponible | No disponible | No disponible | No disponible | Intelligence Index 7,93; PIQA 55,55 %; ArithMark-3.0 36,10 % |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos en la información proporcionada es frente a la versión anterior Spark v1, que Spark-2 supera en Intelligence Index (9,14 frente a 7,93), PIQA y ArithMark-3.0, y empata o retrocede ligeramente en HellaSwag y ARC-Easy. No hay datos de modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Capacidad limitada: con 9,15 M de parámetros, la longitud y la coherencia de las generaciones están restringidas de forma estructural; el autor lo declara explícitamente.
- Alucinación: no se documentan evaluaciones de factualidad; en un modelo de este tamaño el riesgo de generar contenido plausible pero incorrecto es alto.
- Idioma: solo inglés; no hay soporte multilingüe ni evaluación en castellano.
- Contexto: la longitud máxima de contexto no está documentada, lo que impide planificar usos con ventanas largas.
- Sesgos: no se documenta análisis de sesgos; los datos incluyen texto web curado (DCLM) y sintético, con sesgos no medidos.
- Código personalizado: el uso requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio en el entorno de inferencia; conviene auditar los archivos de modelado antes de desplegar.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía ni soporte, y el autor indica que los archivos están destinados a investigación y evaluación de benchmarks.
- Checkpoint: los resultados publicados corresponden al paso 17.500, no al paso final 20.000, descartado por el autor; los resultados pueden variar con reentrenamientos.
- Soporte de ecosistema: no se documentan formatos GGUF, cuantizaciones ni integraciones en motores de alto rendimiento, lo que reduce las opciones de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SurjoLabs__Spark-2A
- Repositorio oficial citado en la model card: https://huggingface.co/SurjoLabs/Spark-2 (referencia de la model card; no verificado en la búsqueda)
- AxiomicLabs (trabajo previo en atención XSA): https://huggingface.co/AxiomicLabs
- Otros enlaces (paper, blog, repositorio de código, demo): no disponibles
