# tensorninja2/decision-1

## Resumen

`qwen3.8-27b-decision-1` es un adaptador de decisión desarrollado por tensorninja2 sobre el modelo base Qwen3.8-27B. No es un modelo generativo al uso: combina un adaptador LoRA con una cabeza de puntero (pointer head) que, a partir de un estado textual y un conjunto de preguntas tipadas, devuelve una probabilidad para cada opción mediante una única pasada de prefill, sin generar texto. El resultado es un clasificador probabilístico de alta resolución que reutiliza los mismos pesos y el mismo proceso que el modelo de chat.

El adaptador está empaquetado en formato propietario `.ninfer` (89.716.300 bytes) y requiere el motor NInfer-4090, que lo sirve sobre dos protocolos: OpenAI Decisions (`POST /v1/decisions`) y TypeSafe System One (`POST /typesafe/v1/systemone`). No es compatible con PEFT, Transformers ni GGUF, lo que limita su uso al ecosistema del autor.

Su relevancia radica en el enfoque: sustituye la generación de tokens por una lectura calibrada del estado oculto, con latencias de unos 25 ms por pregunta en una RTX 4090 con estado cacheado. Está pensado como motor de decisión local para agentes de código (Caudra), con aplicaciones en enrutado de subagentes, cribado de permisos y reranking. Existe una versión posterior, `decision-2`, que lo sustituye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.8-27B con cabeza de puntero |
| Parametros totales | 27B (modelo base); adaptador de 89.716.300 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de servicio (`--max-context 32768`); el modo KV rotado `rk4v4` alcanza 262K pero no cumple la tolerancia de probabilidad |
| Tipos de cuantizacion | Base cuantizada NF4 durante entrenamiento (QLoRA); inferencia cualificada en KV BF16 e INT8; activaciones de estado en INT8 en el motor actual |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador, cabeza y modelo base) |
| Formato de pesos | `.ninfer` (adaptador LoRA + cabeza de puntero); no es PEFT, Transformers ni GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre una base Qwen3.8-27B cuantizada en NF4. El LoRA tiene rango 16 y alpha 32, y se aplica sobre las proyecciones query, output gate, key, value, attention output, Gated DeltaNet output y MLP down projection. La cabeza de puntero añade proyecciones query y key de 256 dimensiones sobre el estado oculto tras la normalización final, de anchura 5.120, y produce una probabilidad por opción con temperatura 1.414. La inferencia se resuelve por prefill, sin decodificación autorregresiva.

El entrenamiento consistió en una época sobre el split de entrenamiento del corpus decision-v7. La conversión desde el directorio PEFT y la cabeza al formato `.ninfer` se realiza con `tools/convert/qwen3_8_27b/convert_lora.py --decision-head`. La innovación técnica principal es el uso de la cabeza de puntero para convertir el estado oculto en distribuciones calibradas (ECE de 0,020 en test), evitando la generación de texto y reduciendo la latencia a decenas de milisegundos.

## Capacidades

- Clasificación probabilística de estados textuales contra preguntas tipadas (`predicate`, `choice`, `noul`, `score`), devolviendo una probabilidad por opción.
- Inferencia por prefill sin generación de texto, con latencias de ~25 ms por pregunta y ~100 ms para seis preguntas en RTX 4090 con estado cacheado.
- Servicio sobre dos protocolos desde el mismo proceso y pesos: OpenAI Decisions y TypeSafe System One.
- Integración con el agente de código Caudra como motor de decisión local: asesoramiento de permisos, cribado en modo Auto, predicción de efectos de shell, cribado de contenido de resultados de herramientas, enrutado de subagentes y reranking.
- Soporte de llamadas `decisions.decide()` y `decisions.rerank()` dentro de snippets de código en Caudra.
- Acepta imágenes en OpenAI Decisions a nivel de motor, aunque no hay exactitud ni calibración establecidas para tareas de imagen con este adaptador.
- No dispone de detección de rechazo ni reproduce la calibración de los modelos de decisión alojados de OpenAI o TypeSafe.

## Casos de uso

- Enrutado de subagentes en un agente de código: el adaptador evalúa el estado de la conversación y las preguntas tipadas para decidir qué subagente debe atender una tarea, con latencias de ~25 ms que permiten encadenar decisiones sin penalizar el bucle del agente.
- Cribado de permisos y modo Auto: Caudra lo usa para asesorar sobre si una acción requiere confirmación del usuario, aprovechando la calibración (ECE 0,020) para fijar umbrales de probabilidad fiables.
- Predicción de efectos de comandos de shell: dado el estado y una pregunta sobre el efecto de un comando, devuelve la probabilidad de cada consecuencia, útil para bloquear operaciones destructivas antes de ejecutarlas.
- Cribado de contenido de resultados de herramientas: clasifica la salida de herramientas externas contra preguntas de seguridad o relevancia antes de incorporarla al contexto del agente.
- Reranking de candidatos: mediante `decisions.rerank()`, ordena opciones (por ejemplo, fragmentos recuperados o parches propuestos) según la probabilidad asignada a cada una, sin generar texto.
- Clasificación de intención en atención al cliente: con el ejemplo de la model card, detecta si un mensaje trata de facturación (probabilidad 0,939) y permite enrutar tickets con un clasificador calibrado sobre preguntas tipadas.
- Filtrado previo en pipelines de agentes: al compartir proceso y pesos con el modelo de chat en NInfer-4090, evita cargar un segundo modelo para tareas de decisión binaria o multietiqueta.

## Benchmarks y rendimiento

Evaluado con KV BF16 sobre las preguntas "knowable" del corpus decision-v7 de kev; la partición de test bloqueada se puntuó una sola vez.

| Split | Preguntas | Accuracy | Brier | NLL | ECE |
|---|---:|---:|---:|---:|---:|
| Development | 1.264 | 0,871 | 0,184 | 0,356 | 0,024 |
| Locked test | 1.200 | 0,856 | 0,190 | 0,355 | 0,020 |

Comparación con Kev-27B, que adapta todas las capas lineales y entrenó sobre un superconjunto de estos datos: 0,866 y 0,870 de accuracy en los mismos splits. En el split de test, las preguntas de tipo `score` son las más débiles (0,596 de accuracy), frente a 0,913 para `choice` y 0,929 para `noul`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 27B parámetros y el adaptador ocupa ~90 MB. El ejemplo de servicio usa `--lora-slots 2` y KV BF16, lo que implica un consumo de VRAM considerable para el base.
- GPU recomendadas: RTX 4090 (plataforma de referencia del motor NInfer-4090, compilado para `sm89`); otras GPU no están documentadas.
- Cabe en GPU de consumo: sí, al menos en RTX 4090 según la model card; no se detallan otros modelos.
- Opciones de despliegue: exclusivamente NInfer-4090 (`ninfer-serve`) con el artefacto Qwen3.8-27B-NInfer; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~25 ms por pregunta y ~100 ms para seis preguntas en RTX 4090 con estado cacheado. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (dev/test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-decision-1 | 27B + LoRA r16 | 32.768 (262K en rk4v4, no cualificado) | 0,871 / 0,856 | Apache-2.0 | Hugging Face, formato `.ninfer` |
| Kev-27B | 27B (adapta todas las capas lineales) | no disponible | 0,866 / 0,870 | no disponible | no disponible |
| qwen3.8-27b-decision-2 | 27B + LoRA | no disponible | no disponible | Apache-2.0 | Hugging Face, sustituye a decision-1 |

## Limitaciones y advertencias

- Con activaciones de estado BF16, las decisiones cumplen la tolerancia por pregunta de kev en KV `bf16` e `int8`; los modos KV rotados, incluido `rk4v4` de 262K de contexto, fallan el umbral de probabilidad en algunas preguntas.
- El motor actual ejecuta los chunks de estado con activaciones INT8, cualificadas sobre KV `bf16` con decision-2, no con decision-1.
- El adaptador se entrenó solo con texto; aunque NInfer acepta imágenes en OpenAI Decisions, no hay exactitud ni calibración establecidas para tareas de imagen.
- No hay detección de rechazo y no reproduce los resultados ni la calibración de los modelos de decisión alojados de OpenAI o TypeSafe.
- Las preguntas de tipo `score` son claramente más débiles (0,596 de accuracy en test), por lo que no son adecuadas para umbrales estrictos.
- Dependencia total del motor NInfer-4090 y del formato `.ninfer`: no es un archivo PEFT, Transformers ni GGUF, lo que impide usarlo con el stack estándar.
- El adaptador está sustituido por `decision-2`; su uso en producción nueva no está recomendado por el propio autor.
- Los datasets del corpus decision-v7 tienen sus propias licencias, independientes de la Apache-2.0 del adaptador y del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/decision-1
- Versión posterior: https://huggingface.co/tensorninja2/qwen3.8-27b-decision-2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefacto NInfer del base: https://huggingface.co/tensorninja2/Qwen3.8-27B-NInfer
- Motor NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentación de Decisions (OpenAI y TypeSafe System One): https://github.com/tensorninja/ninfer-4090#decisions-openai-and-typesafe-system-one
- Integración con Caudra: https://github.com/tensorninja/ninfer-4090#use-it-from-caudra
- Caudra: https://caudra.ai
- Corpus kev: https://github.com/jaredpalmer/kev
