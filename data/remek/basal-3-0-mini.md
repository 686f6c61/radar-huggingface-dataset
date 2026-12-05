# Remek/basal-3.0-mini

## Resumen

basal-3.0-mini es un modelo de 4.757 millones de parámetros (4.5B) desarrollado por Remek, construido mediante ajuste fino sobre speakleash/Bielik-4.5B-v3.0-Instruct. No es un modelo generativo al uso: se trata de un modelo de decisiones tipadas que lee un estado (un mensaje, un documento, pasajes recuperados o una traza de agente) y responde preguntas tipadas sobre él con una probabilidad calibrada para cada respuesta permitida, en un solo forward pass y sin generar texto. Los tipos de pregunta son `choice` (elección entre opciones), `noul` (sí/no), `score` (puntuación), `act` (acción) y `tool` (herramienta).

El modelo forma parte de la familia basal-3.0 y está orientado a tareas de clasificación, enrutamiento y toma de decisiones en contextos de agentes, con soporte para polaco e inglés. Su rasgo diferencial es la lectura bidireccional del prompt: cada token ve el estado completo y la pregunta hasta 4.096 tokens de prompt, mientras que las peticiones más largas se leen de forma causal. Esta lectura bidireccional solo la implementa el motor basal-serve con la opción `--llama-graph on`; llama.cpp y Ollama leen el modelo de forma causal, con un coste medido que el autor documenta en la tarjeta GGUF.

La relevancia actual del modelo radica en que sustituye la generación de texto por una capa de decisión calibrada y determinista, adecuada para enrutamiento de tickets, moderación, selección de herramientas y evaluación de trazas de agentes. Su licencia Apache 2.0 y su tamaño contenido (4.5B) lo hacen desplegable en una sola GPU, aunque el motor de referencia exige CUDA 12.8 y una GPU NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Bielik-4.5B-v3.0-Instruct), lectura bidireccional en el motor basal-serve |
| Parámetros totales | 4.757.260.288 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt en lectura bidireccional; prompts más largos se leen de forma causal |
| Tipos de cuantización | bf16 en la referencia; el motor basal-engine ofrece modo fp8; existen ficheros GGUF |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp y Ollama |
| Tamaño del repositorio | 9,5 GB |
| Modelo base | speakleash/Bielik-4.5B-v3.0-Instruct |
| Versión del motor de referencia | basal-engine 3.0.3 (resultados medidos con 3.0.2) |
| Hardware del motor | GPU NVIDIA, driver CUDA 12.8 o superior |

## Arquitectura y entrenamiento

El modelo parte de Bielik-4.5B-v3.0-Instruct, un transformer decoder de 4.757 millones de parámetros, y se ajusta para producir decisiones tipadas con probabilidad calibrada en lugar de texto libre. La innovación técnica principal es la lectura bidireccional del prompt: en el motor basal-serve, con `--llama-graph on`, cada token atiende al estado y a la pregunta completos hasta 4.096 tokens, lo que permite al modelo considerar el contexto entero al emitir la decisión. Fuera de ese motor (llama.cpp, Ollama) la lectura es causal y el rendimiento se degrada según el coste medido que documenta el autor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card tampoco detalla el procedimiento de calibración más allá de indicar que se distribuye un fichero `CALIBRATION.llamagraph.json` con la calibración de la release, aplicada en los resultados publicados. El motor devuelve probabilidades idénticas entre las versiones 3.0.2 y 3.0.3 sobre las 8.560 decisiones de test, procesadas de una en una.

## Capacidades

- Decisiones tipadas con probabilidad calibrada: `choice` (elección entre opciones), `noul` (sí/no), `score` (puntuación), `act` (acción) y `tool` (herramienta).
- Lectura de estados heterogéneos: mensajes, documentos, pasajes recuperados y trazas de agentes.
- Clasificación y enrutamiento en una sola pasada, sin generación de texto.
- Soporte de tool calling mediante el tipo de pregunta `tool`.
- Soporte de agentes y razonamiento multi-paso a través de la lectura de trazas de agente y la selección de acciones.
- Capacidades multilingües limitadas a polaco e inglés.
- Calibración de probabilidades incluida en la release, lo que permite umbrales de confianza explícitos.
- No es un modelo conversacional generativo: no produce respuestas en lenguaje natural.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y responde una pregunta `choice` con los departamentos posibles, devolviendo una probabilidad calibrada por departamento que permite derivar a revisión humana cuando la confianza es baja. El ejemplo de la model card enruta una incidencia de acceso a banca online hacia el departamento correcto.
- Moderación y filtrado de contenido: con preguntas `noul` sobre el estado, se obtiene una decisión binaria calibrada para bloquear, marcar o permitir contenido, aprovechando la calibración para fijar umbrales de riesgo.
- Selección de herramientas en agentes: mediante el tipo `tool`, el modelo elige qué herramienta invocar a partir de la traza del agente y del estado de la conversación, sin generar texto intermedio.
- Evaluación automática de trazas de agentes: el modelo lee la traza completa (hasta 4.096 tokens en lectura bidireccional) y responde preguntas `score` o `act` sobre la calidad o el siguiente paso, lo que resulta adecuado para pipelines de evaluación.
- Clasificación documental en polaco e inglés: asignación de categorías a documentos o pasajes recuperados con preguntas `choice`, útil en sistemas RAG que necesitan decidir la relevancia o la categoría de un fragmento.
- Puntuación de relevancia en recuperación: preguntas `score` sobre pares consulta-pasaje para reordenar resultados, con probabilidad calibrada que facilita la combinación con otras señales.
- Decisión de escalado en atención al cliente: preguntas `noul` sobre si un caso requiere intervención humana, con umbral configurable según la calibración publicada.

## Benchmarks y rendimiento

Resultados publicados en la model card, servidos con basal engine 3.0.2 en una H100, bf16, con `--mode fast --llama-graph on --template-prefix off`; la precisión es la media de dos órdenes de opciones.

| Benchmark | basal-2.0-4.5B | basal-3.0-mini | Diferencia pareada [IC 95%] |
|---|---|---|---|
| Decisiones en polaco (7.081 ítems) | 0,9242 | 0,9195 | -0,47 pt [-1,13; +0,24] |
| Polaco general (3.079 ítems) | 0,7597 | 0,7506 | -0,91 pt [-2,24; +0,39] |
| PL-Real-300 (300 ítems) | 0,9467 | 0,9633 | +1,67 pt [-0,67; +4,00] |
| Corpus de test en inglés (1.479 ítems) | 0,6464 | 0,6984 | +5,21 pt [+2,97; +7,30] |
| Panel en inglés (10 tareas, media) | 0,6504 | 0,7588 | +10,84 pt (sin intervalo pareado) |

Werdykt 2.0 (benchmark oculto de decisiones, 5.000 ítems en 20 celdas, 10 categorías x PL/EN):

| Modelo | Precisión macro [IC 95%] | PL / EN | Diferencia pareada frente a basal-2.0-4.5B [IC 95%] |
|---|---|---|---|
| basal-3.0-mini | 0,7706 [0,7596; 0,7812] | 0,7700 / 0,7712 | +4,20 pt [+3,06; +5,40] |
| basal-2.0-4.5B | 0,7286 [0,7170; 0,7392] | 0,7288 / 0,7284 | - |
| Bielik-One-4B-r1 | 0,6962 [0,6842; 0,7088] | 0,6872 / 0,7052 | -3,24 pt [-4,54; -1,80] |

basal-3.0-mini frente a Bielik-One-4B-r1: +7,44 pt [+6,16; +8,58] (polaco +8,28 [+6,52; +10,12]; inglés +6,60 [+4,88; +8,28]).

Werdykt-MAX v1.3.0 (discovery split, 6.000 decisiones):

| Modelo | Overall | PL | EN | Full4 |
|---|---|---|---|---|
| basal-3.0-mini | 59,23 | 59,03 | 59,43 | 55,92 |
| basal-2.0-4.5B | 46,42 | 47,57 | 45,27 | 46,67 |
| Bielik-One-4B-r1 | 55,62 | 54,40 | 56,83 | 51,73 |

basal-3.0-mini frente a basal-2.0-4.5B: +12,82 pp [+10,62; +15,02] en Overall. Frente a Bielik-One-4B-r1: +3,62 pp [+1,26; +5,97] en Overall, con el intervalo de inglés cruzando cero (+2,60 pp [-0,78; +5,98]).

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 9,5 GB de pesos más overhead de activaciones y KV cache; el modo fp8 del motor reduce el requisito de pesos.
- GPU recomendadas: H100 80 GB y NVIDIA RTX PRO 6000 Blackwell Max-Q son las empleadas en las mediciones publicadas; cualquier GPU NVIDIA con driver CUDA 12.8 o superior es requisito del motor de referencia.
- GPU de consumo: no hay datos publicados sobre funcionamiento en GPU de consumo; el motor basal-engine exige CUDA 12.8 y no se documenta soporte para GPUs consumer.
- Opciones de despliegue: basal-serve (imagen Docker `ghcr.io/rkinas/basal-serve:3.0.3`), con `--llama-graph on` obligatorio para la lectura bidireccional; llama.cpp y Ollama mediante los ficheros GGUF, con lectura causal y coste medido.
- Latencia y throughput: no se publican cifras de latencia ni throughput; la model card solo indica que las mediciones se hicieron en una H100 y que el motor devuelve probabilidades idénticas entre 3.0.2 y 3.0.3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento (Werdykt 2.0 macro) |
|---|---|---|---|---|---|
| basal-3.0-mini | 4,757B | 4.096 tokens (bidireccional) | Apache 2.0 | Decisiones tipadas calibradas | 0,7706 |
| basal-2.0-4.5B | 4,5B | No disponible | No disponible | Decisiones tipadas calibradas | 0,7286 |
| Bielik-One-4B-r1 | 4B | No disponible | No disponible | Modelo generativo base Bielik | 0,6962 |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas tipadas con probabilidad por opción.
- La lectura bidireccional solo funciona con basal-serve y `--llama-graph on`; sin ese flag el servidor no arranca, y llama.cpp u Ollama leen el modelo de forma causal con degradación de rendimiento no cuantificada en esta ficha.
- Idiomas limitados a polaco e inglés; no se documenta soporte para castellano ni otras lenguas.
- Contexto de 4.096 tokens en lectura bidireccional; los prompts más largos pasan a lectura causal, lo que puede alterar la calibración.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración incorrecta fuera de la distribución de entrenamiento; los resultados de Werdykt 2.0 son de una sola ejecución por modelo y pequeñas diferencias de serving movieron la puntuación hasta 0,3 pt.
- El intervalo de confianza de la comparación frente a Bielik-One-4B-r1 en inglés en Werdykt-MAX cruza cero, por lo que la ventaja en ese idioma no es concluyente.
- Licencia Apache 2.0 permite uso comercial, pero el motor de referencia se distribuye desde un repositorio de GitHub y una imagen Docker de terceros; conviene verificar sus propios términos.
- Requiere GPU NVIDIA con CUDA 12.8 o superior y no se documenta funcionamiento en CPU ni en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-mini
- Modelo base: https://huggingface.co/speakleash/Bielik-4.5B-v3.0-Instruct
- Motor basal-engine (repositorio): https://github.com/rkinas/basal
- Imagen Docker de basal-serve: ghcr.io/rkinas/basal-serve:3.0.3
- Modelo de comparación Bielik-One-4B-r1: https://huggingface.co/speakleash/Bielik-One-4B-r1
