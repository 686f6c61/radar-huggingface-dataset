# takeover359/Waymark-9B

## Resumen

Waymark 9B es un modelo de decisión multimodal (texto e imagen) desarrollado por el usuario takeover359, derivado por fine-tuning de darrellbest/Qwen3.5-9B-Heretic. No es un modelo generativo de propósito general, sino un clasificador de decisiones: recibe un contexto (tarea, mapa, observaciones previas) más una evidencia nueva y devuelve una distribución de probabilidad sobre un conjunto de acciones disponibles. Su tesis central es la reutilización de prefijos: en llamadas repetidas donde solo cambia la última observación, el backbone causal conserva el estado KV del prefijo inalterado, lo que reduce la latencia frente a modelos que recalculan todo el contexto.

El modelo tiene 8.392.695.024 parámetros y un repositorio de 17,2 GB en safetensors. Se distribuye con licencia Apache 2.0 y está etiquetado como multimodal, decision-model, image-classification, text-classification y prefix-caching. Su relevancia actual reside en el nicho de planificación robótica y agentes que emiten decisiones repetidas sobre un contexto estable, donde el coste de reencodificar el prefijo en cada paso es el cuello de botella dominante.

El autor reporta un resultado de 70,51 en el Public Vision Index sobre 12.210 peticiones de visión pública con entradas fijas de 768 × 768, y publica comparativas de latencia frente a Decider Flash v1.2, Valen-Decision 1.5 9B y d3-flash 9B. La model card advierte que la posición oficial en el leaderboard requiere evaluación de un mantenedor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal con cabeza de decisión (base Qwen3.5-9B-Heretic) |
| Parámetros totales | 8.392.695.024 (8,39B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en las pruebas de latencia reportadas; máximo no especificado |
| Tipos de cuantización | FP8 para el decoder y K/V en FP8 en las pruebas del autor; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo parte de darrellbest/Qwen3.5-9B-Heretic, un backbone Qwen3.5 de 9B, y añade una cabeza de decisión que lee la evidencia nueva, compara las acciones disponibles y emite una probabilidad por cada elección. El backbone es causal en el sentido estricto que define el autor: añadir un token deja inalterados los estados previos del decoder, lo que permite atención bidireccional dentro de una imagen o dentro de la cabeza de decisión sin romper la reutilización del prefijo. Esta propiedad es la que habilita el prefix caching entre llamadas: cuando el prefijo de 12.288 tokens de texto permanece fijo, solo se procesan los 4.096 tokens finales que contienen la actualización y la pregunta.

El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí documenta que la inferencia usa un decoder en FP8 con almacenamiento de atención K/V también en FP8, y que emplea CUDA graph replay salvo en GB10 con lote B8, donde recurre a la ruta de inferencia ordinaria por límites de memoria del dispositivo. La innovación destacable es, por tanto, la arquitectura de decisión con prefijo compartido y caché KV entre llamadas, más que el entrenamiento en sí.

## Capacidades

- Clasificación de decisiones multimodales: devuelve una probabilidad por cada acción disponible a partir de texto e imagen.
- Procesamiento de visión: acepta imágenes de resolución variable hasta 1.638.400 píxeles en el código de inferencia publicado; las métricas del índice se midieron a 768 × 768.
- Clasificación de texto e imagen por separado (etiquetas image-classification y text-classification).
- Reutilización de prefijo (prefix caching) entre llamadas con contexto compartido.
- Razonamiento sobre acciones candidatas: compara opciones y puntúa cada una, orientado a planificación de agentes y robots.
- Evaluado en tareas de grounding visual, lectura de gráficos, infografías, extracción de información de documentos, moderación de memes y razonamiento espacial (CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE, Hateful Memes, R-Bench-M, MMMU-Pro).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Planificación robótica con observaciones repetidas: el robot mantiene fija la tarea, el mapa y el historial, y en cada paso solo cambia la última observación; el modelo reutiliza los 12.288 tokens de prefijo y procesa únicamente los 4.096 finales, reduciendo la latencia por decisión.
- Agentes de navegación web: con Mind2Web como referencia (73,28), el modelo puede puntuar acciones candidatas sobre una página cuyo contexto se mantiene entre pasos y solo cambia el DOM observado.
- Moderación de contenido visual: la puntuación de 57,13 en Hateful Memes, superior a las alternativas comparadas, lo hace adecuado para clasificar memes y publicaciones con texto e imagen combinados.
- Extracción de información de documentos: con 92,59 en KIE (CORD+FUNSD) y 89,07 en InfographicVQA, sirve para decidir qué campo o acción corresponde a un documento escaneado o una infografía.
- Lectura de gráficos científicos y financieros: 76,94 en CharXiv, el mejor resultado de su fila frente a OneJev1.5-9B y VISTA-4B-A, útil para pipelines que interpretan figuras y deciden la siguiente consulta.
- Selección de acción en asistentes con estado persistente: cualquier flujo donde el sistema mantiene un contexto largo y solo recibe un evento nuevo (alertas, tickets, telemetría) se beneficia del prefix caching para amortizar el coste del contexto.
- Evaluación de seguridad y robustez en dominios difíciles: los resultados en SafeWeb-Hard (77,27) y SafeWorldProblems-Hard (73,12) indican uso en clasificación de escenarios adversariales o de riesgo.

## Benchmarks y rendimiento

Resultados reportados por el autor en el Public Vision Index (12.210 ejemplos públicos, skill ajustado por azar, entradas de 768 × 768):

| Métrica | Waymark 9B (8,49B) | OneJev1.5-9B (9,41B) | VISTA-4B-A (4,57B) |
|---|---:|---:|---:|
| Public Vision Index | 70,51 | 71,82 | 65,40 |
| CV-Bench | 75,64 | 76,28 | 76,20 |
| BLINK | 61,50 | 72,29 | 52,64 |
| RealWorldQA | 61,99 | 63,65 | 62,54 |
| CharXiv | 76,94 | 75,44 | 70,68 |
| InfographicVQA | 89,07 | 93,99 | 92,35 |
| Mind2Web | 73,28 | 77,39 | 71,36 |
| Winoground | 77,50 | 77,75 | 76,75 |
| KIE (CORD+FUNSD) | 92,59 | 92,92 | 88,91 |
| Moderation (Hateful Memes) | 57,13 | 53,83 | 30,59 |
| R-Bench-M | 26,18 | 16,62 | 16,08 |
| MMMU-Pro vision | 35,03 | 33,57 | 30,52 |

Pruebas independientes difíciles (precisión BF16 en held-out):

| Métrica | Waymark 9B | OneJev1.5-9B |
|---|---:|---:|
| SafeWeb-Hard | 77,27 | 78,15 |
| SafeWorldProblems-Hard | 73,12 | no disponible |
| SafeWorldProblems-Hard, ambos renderizados correctos | 63,45 | no disponible |
| SafeWorld Ultrahard, precisión de renderizado | 26,93 | 18,31 |
| SafeWorld Ultrahard, ambos renderizados correctos | 13,66 | 9,71 |

Latencia con 75% de contexto compartido (16.384 tokens de entrada, 12.288 compartidos, 4.096 modificados):

| GPU | Entrada cambiada | Métrica | Waymark 9B | Decider Flash v1.2 (4B) | Valen-Decision 1.5 9B | d3-flash 9B |
|:---|:---|:---|---:|---:|---:|---:|
| H200 | Texto nuevo | B1, ms | 220,7 | 297,6 (1,35×) | 759,1 (3,44×) | 850,4 (3,85×) |
| H200 | Texto nuevo | B8, decisiones/s | 4,731 | 3,621 (1,31×) | 1,325 (3,57×) | 1,161 (4,08×) |
| H200 | Imagen nueva | B1, ms | 252,0 | 317,4 (1,26×) | 789,7 (3,13×) | 907,2 (3,60×) |
| H200 | Imagen nueva | B8, decisiones/s | 4,203 | 3,508 (1,20×) | 1,309 (3,21×) | 1,107 (3,80×) |
| GB10 | Texto nuevo | B1, ms | 2.345,6 | 2.735,7 (1,17×) | 10.677,7 (4,55×) | 10.263,0 (4,38×) |
| GB10 | Texto nuevo | B8, decisiones/s | 0,361 | 0,378 (0,95×) | 0,093 (3,87×) | 0,098 (3,70×) |
| GB10 | Imagen nueva | B1, ms | 2.409,4 | 2.790,6 (1,16×) | 10.681,1 (4,43×) | 10.325,1 (4,29×) |
| GB10 | Imagen nueva | B8, decisiones/s | 0,348 | 0,377 (0,92×) | 0,093 (3,75×) | 0,097 (3,59×) |

El cronómetro cubre tokenización, procesamiento de imagen, inferencia y formateo de respuesta; la creación de prefijo y el tránsito de red quedan fuera. Los resultados del índice son autodeclarados y requieren evaluación oficial del mantenedor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 17,2 GB en safetensors; en BF16 se necesita aproximadamente esa cifra más overhead de activaciones y caché KV. En FP8 (la configuración medida por el autor) el peso cae a unos 8,4 GB, más el estado K/V en FP8.
- GPU probadas por el autor: NVIDIA H200 y GB10 (DGX Spark). En H200 con B1 la latencia es de 220,7 ms (texto nuevo) y 252,0 ms (imagen nueva); en GB10 sube a 2.345,6 ms y 2.409,4 ms respectivamente.
- Throughput medido: 4,731 decisiones/s en H200 B8 con texto nuevo y 0,361 decisiones/s en GB10 B8 con texto nuevo.
- GPU de consumo: no hay mediciones publicadas para RTX 4090 u otras consumer; por tamaño en FP8 podría caber en GPUs de 16-24 GB, pero no está verificado en la información disponible.
- Opciones de despliegue: el autor publica código de inferencia propio con CUDA graph replay y una hoja de cálculo de motores de serving alternativos (latency-serving.csv); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- El prefix caching entre llamadas es requisito para alcanzar las latencias reportadas; sin él, el coste se aproxima al de los comparadores que recalculan el estado.

## Comparativa con modelos similares

| Modelo | Parámetros | Índice de visión | BLINK | Mind2Web | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Waymark 9B | 8,49B | 70,51 | 61,50 | 73,28 | Apache 2.0 | Hugging Face (takeover359) |
| OneJev1.5-9B | 9,41B | 71,82 | 72,29 | 77,39 | no disponible | Hugging Face / GitHub OmniJev |
| VISTA-4B-A | 4,57B | 65,40 | 52,64 | 71,36 | no disponible | Hugging Face (edward1503) |
| Decider Flash v1.2 | 4B | no disponible | no disponible | no disponible | no disponible | comparador de latencia |
| Valen-Decision 1.5 9B | 9B | no disponible | no disponible | no disponible | no disponible | comparador de latencia |
| d3-flash 9B | 9B | no disponible | no disponible | no disponible | no disponible | comparador de latencia |

Waymark 9B cede frente a OneJev1.5-9B en la mayoría de métricas de visión y en Mind2Web, pero gana en CharXiv, Hateful Memes, R-Bench-M, MMMU-Pro vision y en las pruebas Ultrahard. Su ventaja principal no es la precisión sino la latencia con prefijo compartido: 1,35× más rápido que Decider Flash en H200 B1 con texto nuevo y 3,44× frente a Valen-Decision 1.5 9B.

## Limitaciones y advertencias

- Los resultados del Public Vision Index son autodeclarados; el autor reconoce que la posición oficial requiere evaluación de un mantenedor.
- Las métricas de visión se midieron solo a 768 × 768, aunque el código acepte resoluciones mayores; el rendimiento a resolución variable no está cuantificado.
- BLINK (61,50) queda muy por debajo de OneJev1.5-9B (72,29), lo que sugiere menor robustez en tareas de razonamiento visual complejo.
- El modelo está diseñado para clasificación de decisiones, no para generación de texto libre; no debe emplearse como LLM conversacional.
- El prefix caching exige que el prefijo permanezca idéntico entre llamadas; si cambia parte del contexto, la ventaja de latencia se pierde.
- En GB10 con B8, Decider Flash v1.2 supera ligeramente a Waymark en throughput (0,378 frente a 0,361 decisiones/s con texto nuevo), por lo que la ventaja depende del hardware y del tamaño de lote.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación multilingüe; el riesgo de alucinación en la cabeza de decisión no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen3.5-9B-Heretic) puede arrastrar condiciones adicionales no detalladas en la información disponible.
- No se confirma soporte en motores de serving estándar (vLLM, TGI, llama.cpp); el despliegue depende del código de inferencia del autor.
- Solo 19 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/takeover359/Waymark-9B
- Modelo base: https://huggingface.co/darrellbest/Qwen3.5-9B-Heretic
- Public Vision Index (dataset): https://huggingface.co/datasets/multimodalart/decision-index-vision-leaderboard/tree/a9cc70ba7c71175a897a433cc67d2e1ae4a5a01e
- Inferencia de OneJev: https://github.com/OmniJev/OneJev/blob/8c1fea67b60a828bce9e26e8e902af1b8c3a14c8/qev/mm_engine.py#L87-L92
- Inferencia de VISTA: https://huggingface.co/edward1503/VISTA-4B-A/blob/778bef8b2420fec0f456842a8faffd2f52924f33/vista_model.py#L130-L135
- Latencia y escalado: LATENCY.md (referenciado en la model card, sin URL absoluta disponible)
- Mediciones por celda: latency.csv (referenciado en la model card, sin URL absoluta disponible)
- Pruebas de CUDA graph: latency-graph.csv (referenciado en la model card, sin URL absoluta disponible)
- Motores de serving alternativos: latency-serving.csv (referenciado en la model card, sin URL absoluta disponible)
