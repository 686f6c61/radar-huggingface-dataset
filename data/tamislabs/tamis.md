# tamislabs/tamis

## Resumen

Tamis es un modelo encoder de tipo ModernBERT, con 149,6 millones de parametros, entrenado por tamislabs para compresion de contexto orientada a preguntas (question-aware extractive context compression). Su tarea es recibir una pregunta junto con los pasajes recuperados por un sistema de RAG y seleccionar, de forma extractiva, unicamente los fragmentos que esa pregunta necesita, copiandolos literalmente del texto original sin reformular ni anadir nada. El resultado es una reduccion del numero de tokens que lee el LLM lector de hasta 10x o 100x con una perdida de calidad de respuesta muy contenida.

El modelo esta afinado a partir de `Alibaba-NLP/gte-reranker-modernbert-base` y se distribuye en Hugging Face bajo licencia Apache 2.0, en formato safetensors y con la libreria `transformers`. Se publica con pipeline `token-classification` y etiquetas especificas de compresion de prompts y RAG.

Su relevancia actual es practica: en pipelines RAG, el contexto recuperado consume una gran parte de la ventana de entrada y del coste por consulta. Tamis ofrece una alternativa ligera (149M parametros, ejecutable en CPU, Apple GPU o CUDA) frente a metodos de compresion basados en modelos de 7B o heuristicas no conscientes de la pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (token-classification, extractivo) |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Tamis parte de `Alibaba-NLP/gte-reranker-modernbert-base`, un encoder ModernBERT de 149,6 millones de parametros, y lo afina para una tarea de etiquetado por token (token-classification). Lee conjuntamente la pregunta y todos los pasajes recuperados, puntua por token y selecciona frases completas o grupos de palabras para ajustarse al presupuesto de tokens configurado por el usuario. Al ser un modelo extractivo, no genera texto nuevo: las marcas de corte se indican con ` … ` y cada span conservado mapea exactamente a una posicion del texto original.

El modelo se usa a traves del paquete `tamis`, que gestiona el ventaneo, el scoring y la seleccion con los que se midieron los resultados publicados; cargar los pesos directamente con `transformers` solo devuelve puntuaciones por token en bruto. La model card menciona comprobaciones de fuga de datos (leak checks) y el uso de conjuntos de preguntas privados escritos sobre documentos publicados despues de la fecha de corte de los datos de entrenamiento de los modelos evaluados; no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Compresion extractiva de contexto consciente de la pregunta: conserva frases o grupos de palabras verificables, sin reformular.
- Seleccion ajustada a un presupuesto configurable por ratio (por ejemplo 10x, 20x, 50x, 100x) en tokens del lector.
- Trazabilidad completa: devuelve `spans` como tuplas `(pasaje, inicio, fin)` para cada pieza conservada.
- Consciencia de la pregunta frente a metodos de compresion no condicionados a la consulta (LLMLingua-2).
- Ejecucion en CPU, Apple GPU o CUDA.
- Integracion con pipelines RAG mediante adaptadores para LangChain (`pip install "tamis[langchain]"`) y LlamaIndex (`pip install "tamis[llama-index]"`).
- No es un modelo generativo: no produce texto, respuestas ni codigo.

## Casos de uso

- Compresion de contexto en pipelines RAG en produccion: Tamis se coloca entre el recuperador y el LLM lector, reduciendo el presupuesto de entrada a una decima (10x) y manteniendo el 96,4 % de las respuestas correctas del lector en el conjunto `fresh_v1` (881 preguntas), segun los datos publicados.
- Reduccion de coste por consulta en APIs de LLM: al recortar tokens de entrada manteniendo evidencia verbal, se disminuye el gasto en llamadas al modelo lector sin cambiar su prompt ni su modelo base.
- Atencion al cliente con knowledge base propio: se puede comprimir una pagina de ayuda recuperada para responder preguntas concretas (por ejemplo, sobre ventanas de reembolso) y conservar solo las frases que responden, con trazabilidad de cada fragmento.
- Sistemas de busqueda documental con presupuesto estricto de ventana: en entornos donde el lector tiene ventanas cortas, el ratio de compresion se ajusta al limite de contexto (20x, 50x o 100x) y Tamis mantiene la puntuacion del lector (95,2 a 89,2 en los ratios 20x a 100x de la model card).
- Integracion en orchestrators de agentes con LangChain o LlamaIndex: los adaptadores permiten enchufar Tamis como paso de compresion en cadenas existentes sin reescribir el recuperador ni el prompt.
- Evaluacion de pipelines RAG: el uso de `out.spans` permite auditar que evidencia se conservo y que se descarto, lo que es util en revision de calidad y depuracion de respuestas incorrectas.
- Entornos con poca GPU: al ser un encoder de 149M parametros ejecutable en CPU, se puede desplegar como microservicio de compresion en nodos sin acelerador dedicado.

## Benchmarks y rendimiento

Los resultados publicados usan como lector Qwen3-4B-Instruct-2507. La metrica Score es la proporcion de respuestas del lector que siguen siendo correctas tras la compresion, sobre las preguntas que el lector acierta con contexto completo y falla sin contexto. Ratio es el presupuesto en tokens del lector (10x conserva una decima).

### Preguntas simples (`fresh_v1`, 881 preguntas), ratio 10x

| Metodo | Tamano | Score | Tamis menos (ganadas/perdidas, p) | Intervalo 95 % |
|---|---|---|---|---|
| Tamis | 149M | 96,4 | | |
| OpenProvence en-gte | 149M | 94,1 | +2,3 (34/14, 0,006) | +0,7 a +3,8 |
| gte-reranker-modernbert-base, por frases | 149M | 94,0 | +2,4 (36/15, 0,005) | +0,8 a +4,0 |
| Comp-H | 597M | 93,8 | +2,6 (35/12, 0,001) | +1,1 a +4,1 |
| Semantic Highlight (Zilliz) | 567M | 91,8 | +4,5 (52/12, <0,001) | +2,8 a +6,3 |
| Provence + titulos | 435M | 90,8 | +5,6 (61/12, <0,001) | +3,7 a +7,4 |
| LongLLMLingua (modelo de scoring Llama-2-7B) | 7B | 80,7 | +15,7 (146/8, <0,001) | +13,1 a +18,2 |
| LLMLingua-2 large (no consciente de la pregunta) | 559M | 17,1 | +79,2 (698/0, <0,001) | no disponible |
| Evidencia gold con el mismo presupuesto (techo) | no disponible | 96,8 | | |

### Distintos ratios (`fresh_v1`, 881 preguntas)

| Ratio | Tamis | Comp-H | Semantic Highlight | OpenProvence en-gte | gte reranker | LongLLMLingua | LLMLingua-2 large | Evidencia gold |
|---|---|---|---|---|---|---|---|---|
| 4x | 97,2 | 96,1 | 94,0 | 96,0 | 96,1 | 94,2 | 42,6 | no disponible |
| 10x | 96,4 | 93,8 | 91,8 | 94,1 | 94,0 | 80,7 | 17,1 | 96,8 |
| 20x | 95,2 | 91,7 | 88,1 | 92,5 | 90,4 | 55,4 | 7,3 | 96,9 |
| 50x | 94,0 | 87,4 | 82,9 | 83,2 | 82,4 | 38,4 | 2,5 | 95,9 |
| 100x | 89,2 | 71,3 | 67,8 | 67,5 | 62,8 | 30,4 | 0,5 | 94,2 |

### Preguntas reformuladas (`fresh_v2`, 419 preguntas), ratio 10x

| Medida | Tamis | Comp-H | Diferencia (ganadas/perdidas, p) | Intervalo 95 % |
|---|---|---|---|---|
| Score del lector | 93,6 | 91,9 | +1,7 (21/14, 0,31) | -1,1 a +4,4 |
| Toda la evidencia conservada (cada span gold ≥ 90 % conservado) | 98,1 | 93,3 | +4,8 (25/5, 0,0003) | +2,3 a +7,3 |

La model card tambien indica cotejos con otros lectores; el detalle esta truncado en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU, Apple GPU o CUDA: es un encoder de 149.606.402 parametros, 0,6 GB de repositorio en safetensors.
- VRAM estimada: al estar en formato safetensors a precision completa o media, la huella de pesos es de aproximadamente 0,6 GB (fp16/bf16) o de alrededor de 300-600 MB segun el caso; no se publican cifras especificas de cuantizacion.
- Cabe en GPU de consumo: por tamano (≈150M) es apto para cualquier GPU con al menos 1 GB de VRAM libre; no se indica una lista concreta de GPUs recomendadas.
- Despliegue: el uso previsto es a traves del paquete `tamis` (ventaneo, scoring y seleccion), ademas de carga directa con `transformers` que solo devuelve scores brutos por token. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Consciente de la pregunta | Ratio 10x (score) | Licencia / disponibilidad |
|---|---|---|---|---|
| Tamis | 149M | Si | 96,4 | Apache 2.0, Hugging Face |
| OpenProvence en-gte | 149M | Si | 94,1 | No disponible en la informacion proporcionada |
| Comp-H | 597M | Si | 93,8 | No disponible en la informacion proporcionada |
| Semantic Highlight (Zilliz) | 567M | Si | 91,8 | No disponible en la informacion proporcionada |
| gte-reranker-modernbert-base (por frases) | 149M | Si | 94,0 | No disponible en la informacion proporcionada |
| LongLLMLingua | 7B | Si | 80,7 | No disponible en la informacion proporcionada |
| LLMLingua-2 large | 559M | No | 17,1 | No disponible en la informacion proporcionada |

A igualdad de presupuesto, Tamis obtiene 96,4 frente a 94,0-94,1 de los otros dos metodos de 149M y supera a Comp-H (597M) en 2,6 puntos. En ratios extremos (100x) la diferencia es mayor: 89,2 frente a 71,3 de Comp-H y 62,8 del gte reranker.

## Limitaciones y advertencias

- Idioma: solo soporta ingles (`language: en`); su uso en castellano u otros idiomas no ha sido evaluado.
- Naturaleza extractiva: no reescribe ni resume; si la respuesta no esta literalmente en los pasajes, Tamis no puede generar evidencia nueva.
- Dependencia del lector: los benchmarks se midieron con Qwen3-4B-Instruct-2507; el rendimiento con otros LLM lectores puede variar (la model card incluye una seccion de "Other readers" no disponible en la informacion).
- Conjuntos de prueba privados: las cifras se basan en conjuntos privados `fresh_v1` y `fresh_v2`; no son reproducibles publicamente desde esta informacion. La model card anuncia un tercer conjunto de test pendiente de resultados.
- En `fresh_v2` (preguntas reformuladas) la diferencia en score frente a Comp-H no es estadisticamente significativa (p 0,31).
- A ratio ≈3 % de tokens elegido por Comp-H, ambos empatan (Tamis 93,2 frente a 94,3, p 0,31); la ventaja es clara sobre todo en ratios altos (20x-100x).
- El uso directo con `transformers` no implementa el ventaneo ni la seleccion: requiere el paquete `tamis`.
- Licencia Apache 2.0: permite uso comercial, aunque conviene revisar las condiciones del modelo base (`gte-reranker-modernbert-base`) por si impone requisitos adicionales no reflejados en esta informacion.
- No se publican datos de cuantizacion ni de longitud de contexto maxima; el encuadre de contexto debe valorarse experimentalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamislabs/tamis
- Repositorio del paquete `tamis`: https://github.com/tamislabs/tamis
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Demo animado: https://huggingface.co/tamislabs/tamis/resolve/main/assets/demo.gif
- Grafico de resultados: https://huggingface.co/tamislabs/tamis/resolve/main/assets/results.png
