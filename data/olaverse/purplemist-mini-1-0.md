# olaverse/PurpleMIST-Mini-1.0

## Resumen

PurpleMIST-Mini-1.0 es un modelo de decisión de tipo "System One" desarrollado por olaverse, el miembro más pequeño de la familia PurpleMIST. No es un modelo generativo: recibe un estado no estructurado (un mensaje, ticket, registro o transcripción) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una distribución de probabilidad calibrada para cada respuesta. Está construido sobre el backbone de texto de Qwen/Qwen3.5-2B-Base, al que se le han eliminado la torre de visión y la cabeza de modelado de lenguaje.

El modelo resuelve el problema de la clasificación probabilística calibrada y el enrutamiento de decisiones sobre texto, con especial énfasis en lenguas africanas (yoruba, hausa, igbo, pcm, swahili, amárico, somalí y zulú) además del inglés. Con 1.881.825.088 parámetros (1,9B) y una ventana de contexto de hasta 32.768 tokens por pasada, ofrece la misma interfaz que PurpleMIST-Flash-1.0 a menos de una cuarta parte de su tamaño.

Su relevancia actual radica en que supera en precisión zero-shot a modelos hasta cuatro veces más grandes en el benchmark LocalLLaMA/typed-decisions (0,601 en inglés), mantiene una calibración buena (ECE 0,058 en inglés y 0,050 en ocho lenguas africanas) y presenta una latencia mediana de 46 ms por petición. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido sobre Qwen3.5 (24 capas: 18 de atención lineal Gated DeltaNet y 6 de atención completa), con cabeza pointer de 4,2M parámetros |
| Parametros totales | 1.881.825.088 (1,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens por pasada; 2.048 tokens por defecto en el cliente `Decider` |
| Tipos de cuantizacion | Pesos almacenados en bf16; se recomienda ejecutar en fp32 (el bf16 puro pierde unos 3 puntos de precisión) |
| Idiomas soportados | en, yo, ha, ig, pcm, sw, am, so, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere transformers>=5.19) |

## Arquitectura y entrenamiento

El backbone es el modelo de texto de Qwen/Qwen3.5-2B-Base, con la torre de visión y la cabeza de modelado de lenguaje eliminadas. Conserva 24 capas (18 de atención lineal Gated DeltaNet y 6 de atención completa), tamaño oculto de 2048 y unos 1,9B de parámetros. Sobre esa base se añade una cabeza pointer de 4,2M de parámetros: el logit de cada opción es un producto escalar escalado entre proyecciones (2048 → 1024) de la posición de respuesta y de la propia línea de la opción. Todas las preguntas sobre un mismo estado comparten una única secuencia, y el número de opciones es arbitrario.

El entrenamiento consistió en un fine-tune completo de todos los pesos (a diferencia de PurpleMIST-Flash, que usa LoRA), con pesos en fp32 y multiplicaciones de matrices en bf16. Se emplearon los datasets olaverse/african-typed-decisions y LocalLLaMA/typed-decisions. El modelo distingue tres tipos de pregunta: `choice` (instrucciones y opciones con nombre, devuelve la opción elegida y sus probabilidades), `noul` (afirmación sí/no, devuelve la probabilidad de "sí") y `score` (instrucciones y niveles ordenados, devuelve el nivel esperado y su distribución). Cuando las preguntas no caben junto al estado, se reparten automáticamente en varias pasadas.

## Capacidades

- Clasificación probabilística calibrada de texto mediante preguntas tipadas (`choice`, `noul`, `score`).
- Decisión sobre estado no estructurado: mensajes, tickets, registros o transcripciones, en formato string o cualquier objeto serializable en JSON.
- Múltiples preguntas por estado en un único forward pass, con número de opciones variable.
- Capacidades multilingües en inglés y ocho lenguas africanas: yoruba, hausa, igbo, pcm, swahili, amárico, somalí y zulú.
- Enrutamiento y priorización: asignación de equipos, detección de intención, estimación de urgencia.
- Servido por HTTP mediante `serve.py` con la forma de petición System One (`POST /v1/systemone`), compatible con la API de decisión de Ollama 0.35+.
- Endpoints `GET /health` y `GET /v1/models` para monitorización y descubrimiento.
- No genera texto: puntúa opciones y devuelve distribuciones de probabilidad.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una pregunta `choice` con los equipos disponibles (facturación, logística, técnico) y devuelve la probabilidad de cada uno, lo que permite dirigir el ticket al equipo correcto con una única pasada y sin pipeline generativo.
- Detección de intención de reembolso: con una pregunta `noul` ("el cliente pide devolución del dinero"), se obtiene la probabilidad de que la petición implique reembolso, útil para disparar flujos automáticos de facturación con umbral calibrado.
- Priorización de urgencia: mediante una pregunta `score` con niveles ordenados ("puede esperar", "cola normal", "hoy", "inmediatamente"), el modelo estima el nivel esperado y su distribución, adecuado para colas de atención con SLA.
- Moderación y triaje de contenido en lenguas africanas: al cubrir yoruba, hausa, igbo, pcm, swahili, amárico, somalí y zulú con ECE de 0,050, puede clasificar mensajes en esos idiomas donde los modelos generativos grandes suelen tener cobertura escasa.
- Extracción de señales estructuradas de transcripciones: dado un transcript de llamada o chat, se plantean varias preguntas tipadas a la vez (tipo de incidencia, sentimiento de reclamación, nivel de escalado) y se obtienen todas las distribuciones en un solo paso, con contexto de hasta 32.768 tokens para conversaciones largas.
- Clasificación por lotes con latencia baja: con una mediana de 46 ms por petición y 1,9B de parámetros, es viable procesar volúmenes altos de registros en una sola GPU, integrándose como servicio local (`serve.py`) compatible con la API de decisión de Ollama.
- Enrutamiento de decisiones en agentes: al devolver probabilidades calibradas, puede actuar como componente de decisión dentro de un agente multi-paso que necesite elegir entre acciones con una medida de confianza explícita.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre LocalLLaMA/typed-decisions (zero-shot en inglés):

| Modelo | Parametros | Accuracy | KL | Brier |
|---|---|---|---|---|
| OpenDecider-small | 4B | 0,648 | no disponible | no disponible |
| PurpleMIST-Mini-1.0 | 1,9B | 0,601 | 0,280 | 0,156 |
| Bongard-mini | 7,5B | 0,594 | no disponible | no disponible |
| Jeff-Gemma4-E2B | 4,6B | 0,561 | no disponible | no disponible |
| Jeff-Qwen3.5-2B | 2,2B | 0,511 | no disponible | no disponible |
| Prior (input-blind) | no disponible | 0,470 | no disponible | no disponible |

Calibración: ECE de 0,058 en inglés y 0,050 en ocho lenguas africanas. Latencia: mediana de 46 ms y media de 67 ms por petición, medida sobre 140.620 peticiones de todas las longitudes, una a una en una GPU. En bf16 puro la accuracy en inglés baja a 0,568.

## Requisitos de hardware

- VRAM estimada: unos 7,5 GB en fp32 (recomendado por el autor); el repo ocupa 3,8 GB en bf16.
- GPU recomendadas: una GPU de 96 GB (por ejemplo A100 80GB o H100) fue la empleada para las pruebas de contexto completo de 32.768 tokens; para el uso por defecto de 2.048 tokens basta con GPUs de gama media.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-10 GB de VRAM para fp32 con contexto corto (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090).
- Despliegue: cliente `Decider` de la librería `purplemist` (transformers>=5.19), servidor local `serve.py` con `POST /v1/systemone`, y compatibilidad con la API de decisión de Ollama 0.35+. Se pueden instalar kernels opcionales `flash-linear-attention` y `causal-conv1d` para acelerar las capas de atención lineal.
- Latencia y throughput: mediana de 46 ms y media de 67 ms por petición, una a una en una GPU. El servidor `serve.py` atiende una petición a la vez. No se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleMIST-Mini-1.0 | 1,9B | 32.768 | 0,601 | Apache 2.0 | Hugging Face |
| PurpleMIST-Flash-1.0 | >7,6B (más de 4 veces Mini) | no disponible | no disponible | no disponible | Hugging Face |
| OpenDecider-small | 4B | no disponible | 0,648 | no disponible | no disponible |
| Bongard-mini | 7,5B | no disponible | 0,594 | no disponible | no disponible |
| Jeff-Gemma4-E2B | 4,6B | no disponible | 0,561 | no disponible | no disponible |
| Jeff-Qwen3.5-2B | 2,2B | no disponible | 0,511 | no disponible | no disponible |

PurpleMIST-Mini-1.0 ofrece la mayor accuracy por parámetro del grupo comparado, solo superado por OpenDecider-small, que duplica su tamaño. Comparte interfaz con PurpleMIST-Flash-1.0, lo que permite intercambiarlos sin cambios en el código cliente.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo puntúa opciones y devuelve distribuciones de probabilidad.
- Ejecutarlo íntegramente en bf16 degrada la precisión unos 3 puntos (0,568 frente a 0,601); hay que usar fp32 para obtener el rendimiento publicado.
- El contexto por defecto del cliente `Decider` es de 2.048 tokens; para entradas largas hay que pasar `max_len=32768` explícitamente, con el consiguiente aumento de memoria.
- La cobertura lingüística se limita a inglés y ocho lenguas africanas; no se documenta soporte para castellano ni otras lenguas.
- El servidor `serve.py` procesa una petición a la vez, lo que limita el throughput en producción concurrente.
- La calibración (ECE 0,058 en inglés) es buena pero no perfecta; en decisiones con umbrales estrictos conviene validar la distribución sobre el dominio propio.
- No se han publicado datos sobre sesgos específicos, composición detallada del dataset de entrenamiento ni evaluación de alucinación (no aplica generación de texto, pero sí posibles descalibraciones fuera de distribución).
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Mini-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Modelo hermano PurpleMIST-Flash-1.0: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Dataset olaverse/african-typed-decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
