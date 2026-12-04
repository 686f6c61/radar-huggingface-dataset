# sup2ch/russian-npc-125m

## Resumen

Russian NPC Voice 125M es un modelo de lenguaje en ruso derivado por fine-tuning de ai-forever/rugpt3small_based_on_gpt2, publicado por el usuario sup2ch en Hugging Face. Está diseñado específicamente como componente de IA para videojuegos: actúa como un rankeador de texto local que selecciona, entre las réplicas predefinidas por el guionista, la más adecuada para un NPC (personaje no jugable), y le añade hechos actuales del estado del juego. El modelo se presenta como una herramienta ligera que puede entrenarse y ajustarse en CPU, sin necesidad de GPU.

La propuesta técnica va más allá de la generación de texto libre: el modelo funciona dentro de un pipeline de "editor de voz" que permite al diseñador del juego etiquetar réplicas por estado de juego (por ejemplo, un NPC puede hablar de forma amistosa durante una tregua y de forma seca tras un rechazo), conservar comparaciones entre pares de respuestas y transferir el estilo aprendido a nuevas réplicas cuando se actualiza el guion. El repositorio incluye informes de resultados con mediciones de latencia en CPU, comparaciones de precisión entre versiones (v1.45 a v1.51) y verificaciones de que los hechos del juego se preservan literalmente en las respuestas.

Con 125 millones de parámetros, un tamaño de repositorio de 0,1 GB y pesos en safetensors, el modelo es relevante para desarrolladores de juegos independientes o estudios pequeños que necesiten un sistema de diálogo determinista, reproducible y de bajo coste computacional, en lugar de depender de APIs de modelos grandes. Su enfoque en la preservación de hechos y en la evaluación con escenarios reales de Wesnoth lo distingue de los fine-tunes genéricos de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), fine-tune de ai-forever/rugpt3small_based_on_gpt2 |
| Parámetros totales | 125M (aproximado, según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de rugpt3small_based_on_gpt2, un transformer decoder-only de la familia GPT-2 entrenado en ruso por ai-forever. Sobre esa base, sup2ch aplica un fine-tuning orientado a una tarea concreta: el ranking de réplicas de NPC condicionado por el estado del juego. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque la model card indica que las escenas de entrenamiento se basan en escenarios del juego Wesnoth, con anotaciones manuales de estilo y de hechos del juego.

La innovación principal no está en la arquitectura del modelo, sino en el sistema de entrenamiento incremental que lo rodea. El comando `npc.incremental_context_voice` permite aplicar los cambios del editor a un conjunto ya entrenado sin reconstruirlo por completo: según las mediciones, con 1536 líneas de entrada la reconstrucción completa tarda 411,6 ms en CPU, mientras que la edición incremental tarda 26,6 ms. El sistema conserva las comparaciones entre pares de réplicas (preferencias del autor) y los hechos del juego a través de actualizaciones del guion mediante el flag `--keep-from`, y puede transferir el estilo aprendido a nuevas réplicas con `--carry-style`. El entrenamiento de un perfil de voz sobre ocho líneas tarda entre 6,5 y 9,0 ms en CPU, lo que permite iterar en el editor en tiempo real.

## Capacidades

- Selección de réplicas de NPC: dado un conjunto de respuestas candidatas del guionista, el modelo elige la más adecuada para el estado actual del juego.
- Condicionamiento por estado: un flag de contexto (`context_ids`) selecciona el perfil de voz adecuado (por ejemplo, amistoso en tregua, seco tras rechazo).
- Preservación de hechos: el modelo añade hechos actuales del juego a la réplica seleccionada y mantiene la coherencia literal de esos hechos entre versiones.
- Aprendizaje de estilo por personaje: permite entrenar y ajustar la "voz" de un NPC concreto a partir de ejemplos etiquetados.
- Entrenamiento incremental en CPU: actualización de perfiles y comparaciones sin reentrenamiento completo.
- Transferencia de estilo a nuevas réplicas al actualizar el guion.
- Edición de comparaciones guardadas: inversión explícita de una preferencia y recálculo de puntuaciones.
- Funcionamiento local sin GPU: todas las mediciones de latencia reportadas son en CPU.
- Integración con editor web (playground) y CLI, con importación de JSONL.
- Idioma: únicamente ruso.

## Casos de uso

- Diálogo de NPC en juegos de estrategia por turnos: el modelo selecciona la réplica adecuada entre las escritas por el guionista según el estado de la partida (tregua, rechazo, alianza), como se validó con escenarios de Wesnoth. Es adecuado porque el conjunto de respuestas está acotado y el modelo solo rankea, reduciendo el riesgo de texto fuera de personaje.
- Sistemas de reputación dinámica: cuando la relación con una facción cambia, el flag de contexto conmuta el perfil de voz del NPC sin reentrenar el modelo, manteniendo la coherencia narrativa.
- Iteración rápida de guion en producción: el editor permite cargar JSONL con réplicas nuevas y reentrenar el perfil en 9-13 ms en CPU, lo que facilita ciclos de prueba con guionistas sin infraestructura de GPU.
- Localización y doblaje: al preservar los hechos del juego de forma literal entre versiones, el pipeline puede alimentar sistemas de texto a voz para generar audio de NPC sin riesgo de contradicciones factuales.
- Prototipado de IA conversacional en estudios pequeños: el modelo cabe en un repositorio de 0,1 GB y se ejecuta en CPU, por lo que puede integrarse en el propio motor del juego o en un servicio ligero.
- Mantenimiento de coherencia tras actualizaciones de contenido: el flag `--keep-from` conserva las comparaciones y hechos al actualizar el guion, evitando regresiones en el comportamiento de los NPC ya validados.
- Evaluación automatizada de calidad de diálogo: los informes incluidos (context-voice-result.json, context-choices-result.json) sirven como base para pruebas de regresión de estilo y factualidad en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye, en cambio, métricas internas de la tarea de selección de réplicas y de latencia en CPU:

| Prueba | v1.49 | Solo réplicas seleccionadas | Selecciones y alternativas |
|---|---:|---:|---:|
| Cambio de estilo en escenas nuevas | 44/64 | 42/64 | 48/64 |
| Ambas respuestas correctas en pares estables | 9/24 | 12/24 | 12/24 |
| Selecciones del autor en entrenamiento | 20/32 | 32/32 | 32/32 |

| Conjunto Wesnoth | Perfil general | Por estado | Hechos preservados |
|---|---:|---:|---:|
| Principal | 16/32 | 28/32 | 32/32 |
| Reserva | 16/32 | 23/32 | 32/32 |

| Líneas de entrada | Reconstrucción completa (ms) | Edición incremental (ms) |
|---|---:|---:|
| 192 | 58,2 | 6,6 |
| 768 | 215,1 | 20,2 |
| 1536 | 411,6 | 26,6 |

| Comparaciones guardadas | v1.46 (CPU) | v1.47 (CPU) |
|---|---:|---:|
| Cadena de 12 pares | 3,8 ms | 3,7 ms |
| Cadena de 100 pares | 80,5 ms | 68,0 ms |
| Cadena de 2000 pares | 3,79 s | 1,24 s |
| 2000 pares, mayoritariamente independientes | 1,76 s | 812,4 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 125M de parámetros, la inferencia en FP32 requiere aproximadamente 0,5 GB y en FP16 unos 0,25 GB, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se documenta soporte de CUDA.
- Opciones de despliegue: el repositorio incluye un editor web (playground) y una CLI propia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el reentrenamiento de un perfil de ocho líneas tarda 6,5-9,0 ms en CPU; la edición incremental con 1536 líneas tarda 26,6 ms; las cadenas de 2000 comparaciones tardan entre 0,8 y 3,8 s en CPU según la versión.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base, ai-forever/rugpt3small_based_on_gpt2, es el punto de referencia natural, pero no se aportan métricas comparativas entre ambos. Tampoco se documentan alternativas de la misma categoría (rankeadores de diálogo para videojuegos en ruso) en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sup2ch/russian-npc-125m | 125M | No disponible | No disponible | Hugging Face |
| ai-forever/rugpt3small_based_on_gpt2 | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta ruso; no se ha validado su comportamiento en otros idiomas.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de integrarlo en un producto.
- El modelo no genera texto libre: selecciona entre réplicas predefinidas y añade hechos del juego. Su utilidad depende de que el guionista proporcione un conjunto adecuado de candidatas.
- Los resultados reportados provienen de escenarios de Wesnoth y de conjuntos sintéticos; no hay evidencia de generalización a otros juegos o dominios.
- El riesgo de alucinación existe en la selección de hechos si el estado del juego no se actualiza correctamente, aunque el diseño busca preservar los hechos de forma literal.
- No se documentan sesgos conocidos, pero al ser un fine-tune de un modelo ruso de GPT-2, puede heredar sesgos del corpus original.
- La longitud de contexto no está especificada, lo que limita la planificación de integraciones con historiales largos.
- No se documentan procesos de RLHF o DPO; el ajuste se basa en comparaciones humanas de estilo y hechos.
- El rendimiento en CPU es bueno para la tarea de ranking, pero las cadenas de comparaciones muy largas (2000 pares) pueden tardar segundos, lo que requiere diseño de caché o procesamiento por lotes.

## Enlaces

- Hugging Face: https://huggingface.co/sup2ch/russian-npc-125m
- Modelo base: https://huggingface.co/ai-forever/rugpt3small_based_on_gpt2
- Editor (PLAYGROUND.md): https://huggingface.co/sup2ch/russian-npc-125m/blob/main/PLAYGROUND.md
- Conexión y reproducción (CONTEXT_VOICE.md): https://huggingface.co/sup2ch/russian-npc-125m/blob/main/CONTEXT_VOICE.md
- Refinamiento de voz (REFINE_VOICE.md): https://huggingface.co/sup2ch/russian-npc-125m/blob/main/REFINE_VOICE.md
- Resultados incrementales: https://huggingface.co/sup2ch/russian-npc-125m/blob/main/context-incremental-result.json
- Resultados por personajes: https://huggingface.co/sup2ch/russian-npc-125m/blob/main/context-choices-result.json
- Resultados de voz por estado: https://huggingface.co/sup2ch/russian-npc-125m/blob/main/context-voice-result.json
- Resultados de API y CLI: https://huggingface.co/sup2ch/russian-npc-125m/blob/main/playground-script-result.json
- Velocidad de edición protegida: https://huggingface.co/sup2ch/russian-npc-125m/blob/main/guarded-edit-speed-result.json
- Resultados de edición exacta: https://huggingface.co/sup2ch/russian-npc-125m/blob/main/exact-edit-result.json
