# ninhnv/chon-1.0-e2b

## Resumen

Chon-1.0-E2B es un adaptador LoRA de tipo "typed-decision" desarrollado por ninhnv sobre el modelo base google/gemma-4-E2B-it. No es un modelo generativo al uso: dado un estado (texto, JSON o una conversación) y una pregunta con un conjunto cerrado de opciones, devuelve una probabilidad calibrada para cada opción. Soporta tres tipos de pregunta: elección entre 2 y 256 opciones etiquetadas, sí/no y puntuación sobre niveles ordenados.

El adaptador, de unos 387 MB, se carga junto al modelo base sin modificarlo y sirve el formato de cable TypeSafe `/v1/systemone` que utiliza JevBench. El proyecto está orientado a la evaluación de decisiones tipadas y calibración, un nicho distinto al de los modelos conversacionales generales. El modelo base Gemma 4 E2B ronda los 2B de parámetros efectivos.

La relevancia actual reside en su enfoque: sustituye la generación de texto libre por una única pasada forward que produce distribuciones de probabilidad calibradas, con latencias muy bajas (mediana de 0,05 s en una H100). Está publicado bajo licencia Apache-2.0, igual que el modelo base, con soporte para inglés y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E2B-it |
| Parametros totales | no disponible (adaptador de ~387 MB; base de ~2B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | estado de hasta 6.000 tokens; prompt de hasta 8.192 tokens |
| Tipos de cuantizacion | bf16 (medido); otras no disponibles |
| Idiomas soportados | inglés; vietnamita |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA PEFT acoplado a google/gemma-4-E2B-it, que se carga sin modificar junto al adaptador. La tarea se resuelve como una única pasada forward por decisión, de modo que la salida de tokens generados es siempre 0. El repositorio incluye un `chon_config.json` con los ajustes de prompt y calibración que lee el servidor `chon`.

El entrenamiento se orientó a decisiones tipadas con calibración de probabilidades, evaluadas con el arnés JevBench (adaptador `typesafe`, ficheros públicos). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las opciones se leen en grupos cuando superan las 16, con una ronda final, y existe una opción `option_keys: hide` para que el modelo vea solo las descripciones cuando las etiquetas son meros identificadores.

## Capacidades

- Decisión de elección entre 2 y 256 opciones etiquetadas, con probabilidades por opción.
- Preguntas de sí/no con probabilidad P(yes) devuelta como `noul` y como claves `true`/`false`.
- Puntuación sobre niveles ordenados, devolviendo una distribución sobre los niveles.
- Calibración de probabilidades orientada a decisiones, no a generación de texto libre.
- Procesamiento de estados en texto, JSON o conversación de hasta 6.000 tokens (truncando por el inicio si se excede).
- Soporte multilingüe limitado a inglés y vietnamita.
- Servicio mediante el formato de cable TypeSafe `/v1/systemone` compatible con JevBench.
- No se documentan tool calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia y un conjunto cerrado de categorías (reembolso, envío, otros), el modelo devuelve la opción más probable junto con su probabilidad, lo que permite fijar umbrales de derivación a revisión humana.
- Triaje de correos o formularios: clasificación sí/no (por ejemplo, "¿el pedido llegó dañado?") con P(yes) calibrada, útil para automatizar bandejas de entrada con criterios de confianza.
- Evaluación de calidad con escalas ordenadas: puntuación de respuestas o documentos sobre niveles (malo, aceptable, bueno) devolviendo una distribución, adecuada para métricas de evaluación automática.
- Moderación de contenido con criterios cerrados: decisiones de tipo sí/no o elección sobre políticas predefinidas, aprovechando la calibración para decidir cuándo escalar a revisión.
- Enrutamiento en pipelines de agentes: selección entre herramientas o acciones predefinidas a partir del estado de la conversación, con una sola pasada forward y latencia de decenas de milisegundos en GPU.
- Investigación en calibración y decisiones tipadas: uso como referencia en experimentos con JevBench, comparando la calibración de probabilidades frente a otros métodos.
- Despliegue en entornos con recursos limitados: ejecución en CPU o en Apple silicon (MPS) con latencias de 1 a 6 segundos por decisión, apta para prototipos y pruebas sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor (mediciones propias, no cifras oficiales de leaderboard):

| Conjunto | Intelligence | Calibration (proxy) | Capability (proxy) |
|---|---:|---:|---:|
| Held-out replica (720) | 57,6 | 79,7 | 68,7 |
| JevBench public (231) | 70,3 | 85,0 | 77,6 |

Arnés oficial JevBench (adaptador `typesafe`, ficheros públicos) contra el paquete servido, precisión: easy 100,0 %, original 94,4 %, hard 73,0 %.

Rendimiento de servicio medido, una petición a la vez:

| Entorno | Mediana | p95 | Notas |
|---|---:|---:|---|
| H100 80 GB (bf16) | 0,05 s | 0,1 s | 740 tokens de entrada y 0 de salida por decisión de media |
| MacBook Pro M3 Pro 18 GB (`--device mps`, bf16) | 0,96 s | 2,2 s | 60 preguntas held-out, 810 tokens de entrada de media |
| CPU, 8 hilos Xeon Platinum 8480+ | 1,8 s | no disponible | 30 preguntas cortas (~230 tokens) |
| CPU, 5 núcleos de rendimiento M3 Pro | 5,8 s | no disponible | 30 preguntas cortas (~230 tokens) |

## Requisitos de hardware

- VRAM estimada: una GPU con 16 GB o más para bf16; medido en una H100 de 80 GB.
- GPU recomendadas: H100 80 GB (referencia medida); cualquier GPU con al menos 16 GB para bf16.
- Cabe en GPU de consumo: no se confirma explícitamente en la información disponible, aunque el requisito de 16 GB sugiere compatibilidad con tarjetas de gama alta de consumo; no se especifica un modelo concreto.
- Apple silicon: funciona con `--device mps` en Macs con 18 GB o más (unos 1 s por decisión).
- CPU: soportado, con latencias de 1,8 a 5,8 s según hardware.
- Despliegue: servidor propio `chon` (`python -m chon.serve`), paquete instalable vía pip desde el repositorio GitHub; imagen Docker disponible. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,05 s y p95 de 0,1 s en H100; cada decisión es una única pasada forward.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables en la información proporcionada. El modelo ocupa un nicho específico (decisiones tipadas con calibración sobre un adaptador LoRA) para el que no se han facilitado alternativas directas.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Chon-1.0-E2B | ~2B efectivos (base) + LoRA | 6.000/8.192 tokens | Decisiones tipadas calibradas | Apache-2.0 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite inglés y vietnamita; no se documenta soporte de castellano.
- El estado de entrada se trunca a 6.000 tokens conservando el inicio, lo que puede perder información relevante en contextos largos.
- La columna de calibración de los benchmarks es un proxy propio del autor, ya que el mapeo de calibración del board no está completamente publicado.
- Los resultados son mediciones del autor, no cifras oficiales de leaderboard.
- El modelo no genera texto libre: está restringido a preguntas con conjuntos cerrados de opciones.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al tratarse de un modelo de decisión, el riesgo se traslada a decisiones mal calibradas.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales documentadas.
- El adaptador depende del modelo base google/gemma-4-E2B-it, que debe descargarse por separado en el primer arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninhnv/chon-1.0-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de serving y guía: https://github.com/xoai/chon
- JevBench: no disponible enlace directo en la información proporcionada.
