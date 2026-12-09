# nomeda-lab/qarar

## Resumen

QARAR es un modelo de decisión tipada ("typed-decision") orientado al árabe, desarrollado por nomeda-lab. No es un modelo generativo: dado un estado (un mensaje, registro o documento en árabe o inglés) y una pregunta tipada con opciones explícitas, devuelve una distribución de probabilidad calibrada sobre esas opciones, junto con una confianza y una marca de abstención. Resuelve el problema de convertir texto libre en decisiones estructuradas y auditables (clasificación de intención, sentimiento, evaluación numérica o preguntas sí/no) sin generar texto libre.

Técnicamente es un modelo autocontenido de unos 148 millones de parámetros que combina un encoder multilingüe de 768 dimensiones y 12 capas (heredado de silma-ai/silma-embedding-matryoshka-v0.1) con una cabeza de decisión ligera que codifica el estado una sola vez y evalúa preguntas independientes contra las definiciones de las opciones. Soporta tres tipos de pregunta: `choice` (elegir una opción), `score` (situar el estado en una escala ordenada) y `noul` (sí/no).

Su relevancia actual radica en la calibración: sobre el Arabic Decision Benchmark público (5.635 preguntas, 22 tareas) obtiene el mejor ECE (0,035) y la mayor precisión selectiva al 20 % de cobertura (0,955) entre los sistemas comparados, lo que permite ajustar el compromiso entre cobertura y precisión en producción. Se publica bajo licencia Apache-2.0 y está pensado para autoalojamiento en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multilingüe (768-d, 12 capas) + cabeza de decisión tipada con cuatro bloques de atención pregunta-estado |
| Parametros totales | 147.985.156 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |
| Modelo base | silma-ai/silma-embedding-matryoshka-v0.1 |
| Libreria | qarar |
| Tamano del repo | 0.6 GB |
| Descargas | 36 |
| Tipos de pregunta | choice, score, noul |

## Arquitectura y entrenamiento

QARAR es un modelo único y autocontenido: el encoder y la cabeza de decisión se publican juntos en un solo `model.safetensors`. El encoder es silma-ai/silma-embedding-matryoshka-v0.1, un transformer de 12 capas con representaciones de 768 dimensiones. La cabeza de decisión proyecta el estado, la pregunta y las definiciones de los candidatos; cuatro bloques de decisión atienden desde la pregunta hacia el estado, y las definiciones de opciones y niveles se codifican con el mismo encoder y se puntúan contra la pregunta.

Una propiedad de diseño destacable es que el estado se codifica una sola vez y las preguntas son independientes entre sí: añadir o reordenar preguntas no puede alterar una respuesta. La calibración se realiza mediante una temperatura por combinación de (tipo × número de opciones), y la abstención mediante un umbral por tipo de pregunta. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Decisión tipada sobre opciones cerradas: clasificación de intención, sentimiento, autenticidad, postura, extracción de entidades y otras tareas con etiquetas predefinidas.
- Tres tipos de pregunta: `choice` (selección entre opciones nombradas), `score` (posición en una escala ordenada) y `noul` (pregunta booleana con opciones `false`/`true`).
- Salida calibrada: distribución de probabilidad sobre las opciones, más una confianza por respuesta.
- Abstención: indicador por respuesta con umbral por tipo, que permite priorizar precisión sobre cobertura.
- Preguntas múltiples e independientes sobre un mismo estado, con codificación única del estado.
- Multilingüe limitado a árabe e inglés, con orientación prioritaria al árabe.
- No genera texto libre ni ejecuta herramientas; no soporta tool calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Clasificación de intención en atención al cliente: dado un mensaje en árabe, QARAR devuelve la probabilidad de cada intención (reembolso, cancelación, información) y una confianza; los casos de baja confianza se derivan a un agente humano mediante la marca de abstención.
- Enrutamiento y triaje de tickets: con preguntas `noul` del tipo "¿requiere intervención humana?" o "¿es urgente?", el sistema decide automáticamente el flujo sin generar texto, lo que simplifica la auditoría.
- Moderación de contenido y detección de discurso de odio: el modelo obtuvo 0,862 de accuracy en la tarea de hate speech en dialecto egipcio, adecuado para un primer filtro calibrado antes de revisión humana.
- Análisis de sentimiento y autenticidad de reseñas: con preguntas `score` y `choice` sobre reseñas egipcias, se puede puntuar sentimiento, valoración y autenticidad en un solo paso por estado.
- Extracción estructurada en procesos administrativos: preguntas de selección y booleanas sobre correos o documentos (selección de correo, extracción de importes, alineación de entidades) para poblar registros con probabilidades auditables.
- Análisis de postura y sarcasmo en redes sociales: clasificación de postura y detección de sarcasmo en árabe con salida probabilística, útil para estudios de opinión con control de cobertura.
- Despliegue en CPU para servicios de bajo coste: con 148 M de parámetros y 13,9 q/s medidos en CPU, encaja en entornos sin GPU donde se prioriza latencia predecible y calibración.

## Benchmarks y rendimiento

Evaluado sobre el Arabic Decision Benchmark público (nomeda-lab/arabic-decision-benchmark, 5.635 preguntas, 22 tareas) frente a JEV-1.13 y Laya. Se muestra accuracy / macro-F1.

| Slice | n | QARAR | JEV-1.13 | Laya |
|---|---:|---:|---:|---:|
| Tareas nativas en árabe | 3.474 | 0,724 / 0,671 | 0,696 / 0,591 | 0,454 / 0,386 |
| Tareas de workflow | 2.161 | 0,626 / 0,449 | 0,875 / 0,747 | 0,426 / 0,230 |
| Benchmark completo | 5.635 | 0,687 / 0,560 | 0,765 / 0,669 | 0,443 / 0,308 |

| Dimensión | Líder | Valores |
|---|---|---|
| Calibración (ECE, menor mejor) | QARAR | 0,035 · 0,072 · 0,337 |
| Precisión selectiva @ 20 % cobertura | QARAR | 0,955 · 0,898 · 0,570 |
| Latencia (CPU comparable) | QARAR | 13,9 · 10,0 q/s (QARAR · Laya) |

Accuracy por tarea (selección):

| Tarea | n | QARAR | JEV-1.13 | Laya |
|---|---:|---:|---:|---:|
| massive_ar / scenario | 484 | 0,870 | 0,758 | 0,498 |
| egy hate speech / hate | 326 | 0,862 | 0,828 | 0,537 |
| arbanking77 / intent | 337 | 0,816 | 0,807 | 0,457 |
| massive_ar / intent | 410 | 0,780 | 0,829 | 0,571 |
| egy fake reviews / sentiment | 279 | 0,746 | 0,674 | 0,355 |
| egy fake reviews / rating | 270 | 0,685 | 0,722 | 0,156 |
| arsarcasm / sentiment | 169 | 0,686 | 0,639 | 0,331 |
| egy fake reviews / authenticity | 470 | 0,670 | 0,491 | 0,487 |
| arsarcasm / sarcasm | 250 | 0,628 | 0,672 | 0,556 |
| shein reviews / rating | 76 | 0,539 | 0,263 | 0,145 |
| stance | 403 | 0,489 | 0,643 | 0,489 |
| openjev / mailroom | 233 | 0,923 | 0,991 | 0,236 |
| openjev / sponsor segment | 225 | 0,280 | 0,964 | 0,267 |
| openjev / phone extraction | 57 | 0,825 | 0,965 | 0,789 |
| openjev / email selection | 165 | 0,897 | 0,945 | 0,552 |
| openjev / silent failure | 240 | 0,504 | 0,921 | 0,479 |
| openjev / entity alignment | 227 | 0,687 | 0,872 | 0,643 |
| openjev / ir decision | 233 | 0,597 | 0,850 | 0,189 |
| openjev / amount extraction | 164 | 0,817 | 0,848 | 0,598 |
| openjev / citation control | 216 | 0,329 | 0,792 | 0,375 |
| openjev / browser drone | 181 | 0,580 | 0,768 | 0,475 |
| openjev / context retention | 220 | 0,700 | 0,750 | 0,450 |

## Requisitos de hardware

- VRAM estimada: con 148 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,6 GB; en fp16 unos 0,3 GB. La inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 1-2 GB de memoria libre es suficiente. Se puede usar una RTX 4090, A100 o H100, pero están sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU con memoria compartida suficiente.
- Opciones de despliegue: la librería oficial `qarar` (`pip install qarar`), con `load("nomeda-lab/qarar")`. La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con que no sea un modelo generativo.
- Latencia y throughput: 13,9 q/s en CPU comparable según la evaluación del autor; no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Benchmark completo (acc / macro-F1) | ECE | Licencia |
|---|---|---|---|---|---|---|
| QARAR | 148 M | no disponible | Decisión tipada calibrada, árabe-first | 0,687 / 0,560 | 0,035 | Apache-2.0 |
| JEV-1.13 | no disponible | no disponible | Decisión tipada | 0,765 / 0,669 | 0,072 | no disponible |
| Laya | no disponible | no disponible | Decisión tipada | 0,443 / 0,308 | 0,337 | no disponible |

QARAR lidera en tareas nativas en árabe, calibración y precisión selectiva a baja cobertura; JEV-1.13 lidera en tareas de workflow y en accuracy global del benchmark. No se dispone de datos de parámetros, contexto ni licencia de los sistemas comparados.

## Limitaciones y advertencias

- Modelo de etiquetas cerradas: solo elige entre las opciones proporcionadas y se degrada en tareas o etiquetas fuera de su cobertura de entrenamiento; no inventa etiquetas en modo zero-shot.
- Las decisiones de tipo `score` (escala ordenada) son el tipo más débil según el propio autor.
- No genera texto ni ejecuta herramientas; no sirve para tareas generativas ni agentes.
- Rendimiento desigual en tareas de workflow: 0,280 en sponsor segment y 0,329 en citation control, muy por debajo de JEV-1.13.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza en etiquetas fuera de distribución; la calibración se midió sobre el benchmark del propio autor.
- Idiomas limitados a árabe e inglés; no se documenta cobertura de otros idiomas ni de dialectos más allá de los evaluados (egipcio, MSA).
- La licencia Apache-2.0 permite uso comercial, pero el encoder base también es Apache-2.0; conviene revisar `LICENSES.yaml` del repositorio.
- No se publican datos de contexto máximo, composición del dataset de entrenamiento ni proceso de alineación, lo que dificulta evaluar su comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nomeda-lab/qarar
- Modelo base: https://huggingface.co/silma-ai/silma-embedding-matryoshka-v0.1
- Benchmark: https://huggingface.co/nomeda-lab/arabic-decision-benchmark
- Librería `qarar`: `pip install qarar` (no se proporciona URL de repositorio en la información disponible)
