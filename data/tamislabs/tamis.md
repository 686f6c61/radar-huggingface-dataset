# tamislabs/tamis

## Resumen

Tamis es un modelo de compresión extractiva de contexto, consciente de la pregunta, desarrollado por tamislabs. Se trata de un encoder ModernBERT de 149,6 millones de parámetros, ajustado a partir de `Alibaba-NLP/gte-reranker-modernbert-base`, que recibe una pregunta junto con los pasajes recuperados y conserva únicamente los fragmentos relevantes, copiados literalmente del texto original para que un LLM lea aproximadamente una décima parte de los tokens.

El modelo resuelve el problema del coste y la pérdida de precisión en pipelines RAG cuando el contexto recuperado es largo: en lugar de resumir o reescribir (con el riesgo de alucinación que ello implica), selecciona frases completas o grupos de palabras dentro de un presupuesto de tokens configurable. La salida es completamente trazable, ya que cada fragmento conservado se mapea a su posición (pasaje, inicio, fin) en el texto de entrada.

Su relevancia actual radica en que alcanza el 99,5 % de la puntuación de evidencia ideal (gold evidence) a una ratio de compresión 10×, superando a compresores de mayor tamaño como Comp-H (597M), Semantic Highlight (567M) o LongLLMLingua (7B), y funciona en CPU, GPU de Apple o CUDA. El repositorio tiene 0,6 GB y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuned desde Alibaba-NLP/gte-reranker-modernbert-base |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el paquete `tamis` gestiona la inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Tamis es un encoder ModernBERT de 149,6M de parámetros obtenido mediante fine-tuning de `Alibaba-NLP/gte-reranker-modernbert-base`. La tarea es token-classification: el modelo lee conjuntamente la pregunta y todos los pasajes recuperados y asigna puntuaciones por token que el paquete `tamis` convierte en selección de frases completas o grupos de palabras para ajustarse al presupuesto de tokens definido por el usuario. La extracción es estrictamente verbatim: nada se reformula ni se añade, y cada span conservado mantiene su traza al texto original.

El entrenamiento se realizó con conjuntos de preguntas construidos sobre documentos publicados con posterioridad a la recopilación de datos de entrenamiento de los modelos evaluados, y la model card documenta comprobaciones contra fugas de datos (leak checks). Se empleó un conjunto adicional de preguntas reformuladas (`fresh_v2`, 419 preguntas) para comparar mezclas candidatas de entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO. La innovación técnica destacable es el diseño question-aware de la selección: el modelo decide qué conservar en función de la pregunta, algo que compresores como LLMLingua-2 no hacen.

## Capacidades

- Compresión extractiva de contexto orientada a pregunta: conserva solo los fragmentos necesarios, copiados literalmente del texto de entrada.
- Selección a nivel de frase completa o de grupo de palabras, con presupuesto de tokens configurable mediante el parámetro `ratio` (medido en tokens del lector).
- Trazabilidad completa: cada fragmento conservado devuelve su tupla `(passage, start, end)` mediante `out.spans`, lo que permite auditar qué parte del contexto alimentó al LLM.
- Encoder conjunto de pregunta y múltiples pasajes en una sola pasada.
- Ejecución en CPU, GPU de Apple (Metal) o CUDA, sin necesidad de GPU de gama alta.
- Integración con LangChain (`pip install "tamis[langchain]"`) y LlamaIndex (`pip install "tamis[llama-index]"`).
- No es un modelo generativo: no produce texto nuevo, no hace tool calling ni razonamiento multi-turno; su función es la selección de evidencia para un modelo lector posterior.

## Casos de uso

- Pipelines RAG en producción: reducir el contexto recuperado a una décima parte antes de enviarlo al LLM lector, manteniendo el 96,4 % de las respuestas correctas a ratio 10× según los resultados publicados, con un ahorro directo en coste de tokens y latencia.
- Atención al cliente sobre documentación extensa: con un presupuesto de 10× a 20×, el modelo conserva todos los fragmentos de evidencia en el 98,5 % de las preguntas simples y el 98,1 % de las preguntas reformuladas, lo que permite responder consultas sobre manuales o bases de conocimiento largas sin truncar la respuesta.
- Búsqueda y aumentos de contexto en herramientas de soporte técnico para desarrolladores: dado el bajo coste de inferencia (encoder de 149M en CPU), se puede aplicar por consulta en un servicio sin GPU dedicada.
- Integración en cadenas LangChain/LlamaIndex: como nodo de compresión entre el retriever y el generador, sustituyendo o complementando al reranker convencional.
- Procesamiento de contratos o textos legales en inglés: la extracción literal y la trazabilidad por span permiten citar exactamente la frase conservada, algo crítico en dominios con requisitos de auditoría.
- Filtrado previo en evaluación de modelos: al ejecutarse en CPU, permite comprimir grandes conjuntos de contexto de forma masiva antes de pasarlos a modelos de mayor tamaño.
- Reducción de coste en entornos con presupuesto de tokens muy ajustado: mantiene un 89,2 % de respuestas correctas a ratio 100×, frente al 71,3 % de Comp-H o el 62,8 % del reranker gte.
- Preprocesado para sistemas de resumen o QA con ventanas de contexto limitadas: ajusta el contenido al presupuesto del lector sin perder las frases completas.

## Benchmarks y rendimiento

Los resultados publicados usan Qwen3-4B-Instruct-2507 como lector (salvo indicación). La puntuación (score) es la fracción de respuestas correctas del lector con contexto completo que siguen siendo correctas tras la compresión, evaluada sobre preguntas que el lector acierta con contexto completo y falla sin contexto.

Preguntas simples (`fresh_v1`, 881 preguntas), ratio 10×:

| Método | Tamaño | Score | Tamis menos método (ganadas/perdidas, p) | IC 95 % |
|---|---|---|---|---|
| **Tamis** | 149M | **96,4** | — | — |
| OpenProvence en-gte | 149M | 94,1 | +2,3 (34/14, 0,006) | +0,7 a +3,8 |
| gte-reranker-modernbert-base (frases) | 149M | 94,0 | +2,4 (36/15, 0,005) | +0,8 a +4,0 |
| Comp-H | 597M | 93,8 | +2,6 (35/12, 0,001) | +1,1 a +4,1 |
| Semantic Highlight (Zilliz) | 567M | 91,8 | +4,5 (52/12, <0,001) | +2,8 a +6,3 |
| Provence + títulos | 435M | 90,8 | +5,6 (61/12, <0,001) | +3,7 a +7,4 |
| LongLLMLingua (scoring con Llama-2-7B) | 7B | 80,7 | +15,7 (146/8, <0,001) | +13,1 a +18,2 |
| LLMLingua-2 large (no question-aware) | 559M | 17,1 | +79,2 (698/0, <0,001) | — |
| Evidencia ideal al mismo presupuesto (techo) | — | 96,8 | — | — |

Compresión más agresiva (`fresh_v1`, 881 preguntas):

| Ratio | Tamis | Comp-H | Semantic Highlight | OpenProvence en-gte | gte reranker | LongLLMLingua | LLMLingua-2 large | Evidencia ideal |
|---|---|---|---|---|---|---|---|---|
| 4× | 97,2 | 96,1 | 94,0 | 96,0 | 96,1 | 94,2 | 42,6 | — |
| 10× | 96,4 | 93,8 | 91,8 | 94,1 | 94,0 | 80,7 | 17,1 | 96,8 |
| 20× | 95,2 | 91,7 | 88,1 | 92,5 | 90,4 | 55,4 | 7,3 | 96,9 |
| 50× | 94,0 | 87,4 | 82,9 | 83,2 | 82,4 | 38,4 | 2,5 | 95,9 |
| 100× | 89,2 | 71,3 | 67,8 | 67,5 | 62,8 | 30,4 | 0,5 | 94,2 |

En el 98,5 % de las preguntas simples a 10× se conserva toda la evidencia (cada span de evidencia al menos un 90 % conservado), frente al 96,3 de OpenProvence en-gte, 93,5 de Provence y 85,5 del reranker gte.

Preguntas reformuladas (`fresh_v2`, 419 preguntas), ratio 10×:

| Medida | Tamis | Comp-H | Diferencia (ganadas/perdidas, p) | IC 95 % |
|---|---|---|---|---|
| Reader score | 93,6 | 91,9 | +1,7 (21/14, 0,31) | −1,1 a +4,4 |
| Toda la evidencia conservada (cada span ≥ 90 %) | 98,1 | 93,3 | +4,8 (25/5, 0,0003) | +2,3 a +7,3 |

En este conjunto, sobre los demás métodos la ventaja es de 4,3 a 6,7 puntos (todas p ≤ 0,013). La model card indica que se está ejecutando un tercer conjunto de pruebas cuyos resultados se añadirán. Los datos sobre otros lectores distintos de Qwen3-4B quedan truncados en la información disponible.

## Requisitos de hardware

- Encoder de 149,6M de parámetros; el repositorio ocupa 0,6 GB en safetensors.
- Ejecución en CPU documentada por el autor; también en GPU de Apple y CUDA.
- Agujero estimado de VRAM: no disponible en la información proporcionada; por tamaño del modelo y formato de pesos, no requiere GPU de gama alta.
- GPU recomendadas: no disponibles en la información proporcionada; el autor indica compatibilidad con CUDA sin especificar modelos concretos.
- Cabe en GPU de consumo: sí, dado que el autor documenta ejecución en CPU y GPU de Apple; el modelo concreto de GPU de consumo no se detalla.
- Opciones de despliegue: el paquete `tamis` (que gestiona el windowing, scoring y selección) con adaptadores para LangChain y LlamaIndex; también compatible con `transformers` (pipeline token-classification), aunque el cargado directo solo devuelve puntuaciones por token sin la lógica de selección.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (fresh_v1, 10×) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Tamis** | 149M | No disponible | 96,4 | Apache 2.0 | Hugging Face + paquete `tamis` |
| OpenProvence en-gte | 149M | No disponible | 94,1 | No disponible | No disponible |
| Comp-H | 597M | No disponible | 93,8 | No disponible | No disponible |
| Semantic Highlight (Zilliz) | 567M | No disponible | 91,8 | No disponible | No disponible |
| LongLLMLingua (scoring Llama-2-7B) | 7B | No disponible | 80,7 | No disponible | No disponible |
| LLMLingua-2 large | 559M | No disponible | 17,1 | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay evidencia publicada de funcionamiento en castellano u otros idiomas.
- La evaluación se realizó principalmente con Qwen3-4B-Instruct-2507 como lector; los resultados con otros modelos lectores no están completos en la información disponible.
- La puntuación a ratio 10× sobre preguntas reformuladas (`fresh_v2`) está empatada estadísticamente con Comp-H (p = 0,31); la ventaja significativa de Tamis en ese conjunto es la retención completa de la evidencia, no la puntuación del lector.
- LLMLingua-2 no es question-aware y está diseñada para ratios de 2× a 5×; las comparaciones a ratios altos no reflejan su caso de uso previsto, y LongLLMLingua excede a menudo el presupuesto en ratios de 20× en adelante.
- El cargado con `transformers` estándar solo devuelve puntuaciones por token brutas; la compresión efectiva requiere el paquete `tamis`, que es la implementación con la que se midieron los resultados.
- Riesgo de alucinación: no aplica directamente al ser un modelo extractivo, pero sí al lector aguas abajo, que puede recibir contexto recortado y perder información si el presupuesto se fija demasiado bajo (por ejemplo, a 100× la retención cae al 89,2 %).
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se indican restricciones adicionales.
- Los conjuntos de prueba están mantenidos en privado, lo que limita la reproducibilidad externa de la evaluación.
- El modelo no realiza generación, tool calling ni razonamiento; es un componente de pipeline y no sustituye al LLM generativo.

## Enlaces

- Hugging Face: https://huggingface.co/tamislabs/tamis
- Repositorio del paquete: https://github.com/tamislabs/tamis
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Demo (GIF): https://huggingface.co/tamislabs/tamis/resolve/main/assets/demo.gif
- Gráfica de resultados: https://huggingface.co/tamislabs/tamis/resolve/main/assets/results.png
