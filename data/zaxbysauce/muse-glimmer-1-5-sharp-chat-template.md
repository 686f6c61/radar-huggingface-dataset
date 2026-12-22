# zaxbysauce/Muse-Glimmer-1.5-Sharp-Chat-Template

## Resumen

Muse Glimmer 1.5 Sharp Chat Template es una plantilla de chat (`chat_template.jinja`) de la comunidad que adapta el bloque de concisión de Qwen Sharp v22.5.0 al formato oficial de Meta Muse Glimmer 1.5 30B. No es un modelo de lenguaje en sí: es un artefacto de configuración que se inyecta en el tokenizador/servidor de inferencia para modificar el prompt de sistema que ve el modelo. Lo publica el usuario `zaxbysauce` bajo licencia Apache-2.0, con fecha de creación 22 de diciembre de 2026.

El objetivo es reducir la verbosidad del razonamiento en modo thinking. Según la model card, en una prueba A/B en vivo con `reasoning_effort=high` sobre dos prompts de programación, los tokens de razonamiento cayeron aproximadamente un 42 % y el tiempo de pared un 46 %, manteniendo código correcto que pasaba los tests. La plantilla conserva intactos los canales estilo Harmony (`<|start|>role<|message|>`), el renderizado de tool calls y recipients, el manejo de fechas, los placeholders de medios y el mapa oficial de `reasoning_effort`.

Es relevante porque permite desplegar el modelo base con menos coste de latencia y tokens sin tocar pesos ni reentrenar, y porque expone interruptores por petición (`terse`, `terse_thinking`) para volver al comportamiento original si un workload se degrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es una plantilla Jinja de chat para el modelo base Muse Glimmer 1.5 30B |
| Parametros totales | No disponible (la plantilla no tiene parametros; el modelo base es de 30B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica a la plantilla; el modelo base referenciado incluye una variante NVFP4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; se distribuye como `chat_template.jinja`, `LICENSE` y `benchmark-results.json` |

## Arquitectura y entrenamiento

La plantilla parte del template oficial de Meta Muse Glimmer 1.5 y le añade dos elementos. Primero, tras el prompt de sistema del usuario (o tras la fecha si no hay prompt de sistema), inserta el bloque de concisión de Qwen Sharp v22.5.0. Segundo, añade una línea específica de Muse que instruye al modelo a razonar de forma eficiente: usar solo el razonamiento necesario para decidir la respuesta, verificar los hechos que la determinan y detenerse cuando la respuesta o la siguiente acción estén resueltas.

El resto se mantiene igual que el template oficial: canales Harmony con `<|start|>role<|message|>` y terminadores `<|eot|>`/`<|eom|>`, renderizado de tool calls y recipients, línea `Reasoning strength` con el mapa `low=8`, `medium=32`, `high=256`, `xhigh=512`, manejo de placeholders de medios, escape de tokens de control y marcadores `{% generation %}` del bloque de asistente. No hay entrenamiento ni ajuste de pesos: el cambio es puramente de prompt engineering a nivel de plantilla.

## Capacidades

- Plantilla de chat compatible con el formato oficial de Muse Glimmer 1.5, incluidos canales Harmony y terminadores `<|eot|>`/`<|eom|>`.
- Renderizado de tool calls y recipients, con soporte de `tool-calling` en vLLM mediante `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con cuatro niveles: `low`, `medium`, `high`, `xhigh`.
- Interruptores por petición vía `chat_template_kwargs`: `terse` (por defecto `true`) elimina todo el bloque Sharp si se pone a `false`, y `terse_thinking` (por defecto `true`) elimina solo la línea de razonamiento específica de Muse.
- Equivalencia byte a byte con el template oficial cuando `terse=false`, verificada para conversaciones solo de usuario, con sistema, con tools, con historial de tool, con rol developer y con medios, en los cuatro niveles de esfuerzo.
- Manejo de fechas, placeholders de medios y escape de tokens de control heredado del template oficial.
- Soporte de etiquetas think del modelo base, sin modificarlas.

## Casos de uso

- Despliegue de Muse Glimmer 1.5 30B en vLLM con menor coste de razonamiento: copiar `chat_template.jinja` en el directorio del modelo o pasarlo con `--chat-template` reduce tokens de razonamiento y latencia en tareas de código, según la validación del autor.
- Agentes de programación con tool calling: la plantilla mantiene el renderizado de tool calls y recipients y se ha probado un smoke test que devuelve `get_weather` con `arguments={"city": "Paris"}` y `finish_reason="tool_calls"`.
- Servicios con presupuesto de latencia ajustado: el modo `terse=true` por defecto recorta el razonamiento en modo `high`, útil en endpoints interactivos donde el tiempo de pared importa.
- Pipelines con requisitos de reproducibilidad: `terse=false` restaura el prompt byte a byte idéntico al oficial, lo que permite comparar resultados frente a una línea base sin cambiar de modelo.
- Evaluación A/B de prompts: los interruptores `terse` y `terse_thinking` permiten comparar variantes por petición sin reiniciar el servidor ni duplicar despliegues.
- Integración en stacks OpenAI-compatibles: se usa a través de `chat_template_kwargs` en el cuerpo de la petición, por lo que encaja en clientes que ya hablan el protocolo de vLLM.

## Benchmarks y rendimiento

La model card incluye una validación A/B en vivo sobre DGX Spark GB10 (`Spark 5065`), con `reasoning_effort=high`, `temperature=1.0`, `top_p=0.95`, `seed=42` y `max_tokens=4096`. Los tokens de razonamiento se estimaron decodificando `message.reasoning` con el tokenizador de Muse, porque el campo `completion_tokens_details.reasoning_tokens` de vLLM devolvía 0 para este modelo.

| Prompt | Condicion | Tokens de razonamiento estimados | Tiempo de pared (s) | Correcto |
|---|---|---:|---:|---|
| `merge_intervals` | stock | 652 | 14,84 | si |
| `merge_intervals` | Sharp + linea de razonamiento | 374 | 7,86 | si |
| `fix_median` | stock | 564 | 12,57 | si |
| `fix_median` | Sharp + linea de razonamiento | 326 | 6,55 | si |

Tras desplegar la plantilla en Spark 5065, el servidor reinició y `/v1/models` estuvo listo en 240 s. La comprobación `What is 17*23? Answer briefly.` con esfuerzo `low` y 64 tokens máximos devolvió `391` en las tres condiciones. Los tokens de prompt fueron 343 con la configuración por defecto, 169 con `terse:false` y 312 con `terse_thinking:false`.

## Requisitos de hardware

- La plantilla no consume VRAM por sí misma; los requisitos son los del modelo base Muse Glimmer 1.5 30B.
- El autor probó el despliegue con Muse Glimmer 1.5 30B NVFP4 más un asistente DFlash-2 sobre DGX Spark GB10 (`Spark 5065`), con vLLM `FLASHINFER` y KV en FP8.
- Imagen de vLLM probada: `vllm/vllm-openai:nightly-bbeefbde4d0914d96e92674cce4458e0bcce4b22`.
- No se proporcionan requisitos de VRAM concretos para otras cuantizaciones ni GPUs consumer.
- Opciones de despliegue indicadas: vLLM, leyendo `chat_template.jinja` del directorio del modelo al arrancar, o pasándolo con `--chat-template` junto a `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`.
- Latencia observada en la validación: entre 6,55 s y 14,84 s por prompt de código según condición; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Aspecto | Muse Glimmer 1.5 Sharp Chat Template | Template oficial de Muse Glimmer 1.5 30B | Qwen Sharp Chat Templates v22.5.0 |
|---|---|---|---|
| Tipo de artefacto | Plantilla Jinja de chat | Plantilla Jinja de chat | Plantilla Jinja de chat |
| Modelo objetivo | Muse Glimmer 1.5 30B y variante NVFP4 | Muse Glimmer 1.5 30B | Modelos Qwen |
| Bloque de concision | Si, adaptado de Qwen Sharp v22.5.0 | No | Si, original |
| Interruptores por peticion | `terse`, `terse_thinking` | No | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Validacion publicada | A/B en dos prompts de codigo y un tool call | No disponible | No disponible |

## Limitaciones y advertencias

- Es una plantilla no oficial de la comunidad, no un lanzamiento de Meta; el autor lo indica explicitamente.
- La validacion de calidad se limita a dos prompts funcionales de codigo y un smoke test de tool call; no es un benchmark amplio y puede haber regresiones en otros workloads.
- Si un workload se degrada, la recomendacion del autor es usar `terse:false` para volver al prompt oficial.
- El prompt con la condicion Sharp es aproximadamente 174 tokens mas largo, lo que aumenta el coste de prefill.
- Solo declara soporte de ingles (`en`).
- El campo `completion_tokens_details.reasoning_tokens` de vLLM devolvia 0 para este modelo, por lo que la medicion de tokens de razonamiento se hizo por decodificacion del texto de razonamiento.
- La licencia Apache-2.0 cubre la plantilla; el uso del modelo base queda sujeto a la licencia del modelo base, no detallada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zaxbysauce/Muse-Glimmer-1.5-Sharp-Chat-Template
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Qwen Sharp Chat Templates (origen del bloque de concision): https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
