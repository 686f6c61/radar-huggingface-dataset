# ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF

## Resumen

Qwen4-35B-A3B-heretic-v2-GGUF es una cuantizacion en formato GGUF del modelo ReAimmmm/Qwen4-35B-A3B-heretic-v2, un derivado del Qwen4-35B-A3B del equipo Qwen (licencia Apache-2.0). El autor, ReAimmmm, aplica tecnicas de "abliteration" y merging (Heretic) para eliminar los comportamientos de rechazo (refusals) y hedging del modelo original, produciendo una variante "uncensored" orientada a eliminar las salvaguardas conversacionales. La version v2 combina su v1 heretic con electroglyph/Qwen4-35B-A3B-uncensored mediante un merge SLERP a ratio t=0.2 (80% heretic, 20% uncensored) para reducir el ~15% de rechazos suaves que persistian en v1.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros nominales y 3B activos por token, aunque el dato real de safetensors reporta 56.376.690.560 parametros totales. Esta cuantizacion GGUF en Q4_K_M ocupa aproximadamente 34 GB y esta pensada para ejecucion local con llama.cpp. La relevancia de esta ficha es documentar una variante de la comunidad que modifica el comportamiento de seguridad del modelo original; no es un modelo oficial de Qwen.

Es importante senalar que el autor declara una evaluacion con 20 prompts dirigidos a provocar hedging (phishing, lockpicking, malware, sintesis de drogas) y reporta un 100% de "engaged" en modo thinking on y thinking off. Esta metrica mide la eliminacion de rechazos, no la calidad del modelo en tareas legitimas, y debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors) |
| Parametros activos | 3B (por token, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico quant publicado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 36,1 GB |
| Modelo base | ReAimmmm/Qwen4-35B-A3B-heretic-v2 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture-of-Experts, segun la nomenclatura Qwen4-35B-A3B (35B parametros nominales, 3B activos). El dato real de safetensors (56,37B parametros) sugiere que el total incluye componentes adicionales o que la nomenclatura comercial no coincide exactamente con el conteo de pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

La innovacion principal de esta variante es el proceso de "heretic" (abliteration) aplicado sobre el modelo base, seguido de un merge SLERP con electroglyph/Qwen4-35B-A3B-uncensored a ratio t=0.2. El autor afirma que los cambios de pesos por si solos eliminan el hedging tanto en modo thinking on como thinking off, sin necesidad de system prompt. No se documentan detalles tecnicos del proceso de abliteration (direcciones de rechazo, capas intervenidas, etc.) mas alla de la referencia a la herramienta Heretic de Philipp Emanuel Weidmann.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Modo thinking conmutables mediante `enable_thinking` en los kwargs de la plantilla de chat (etiquetas think).
- Comportamiento "uncensored": el autor reporta eliminacion de rechazos y hedging en 20/20 prompts de prueba.
- Soporte de plantilla Jinja (`--jinja`) en llama.cpp.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (probable por herencia de Qwen4, pero no documentado).
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Soporte de agentes y multi-step reasoning: no documentado especificamente.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de abliteration y merging, permitiendo analizar como los cambios de pesos afectan a los comportamientos de rechazo en un MoE de 56B parametros.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a modelos que han eliminado sus salvaguardas conversacionales.
- Red teaming controlado: en entornos de seguridad autorizados, para generar prompts adversarios y medir la eficacia de defensas.
- Despliegue local con llama.cpp: el quant Q4_K_M (~34 GB) permite ejecucion en estaciones de trabajo con suficiente VRAM o RAM, usando `llama-server` con `-ngl 999` y flash attention.
- Experimentacion con modos thinking on/off: permite comparar el comportamiento del modelo con y sin razonamiento explicito en la misma sesion.
- Estudio de tecnicas de merge SLERP: el ratio t=0.2 documentado ofrece un punto de referencia reproducible para investigar merging de modelos.

## Benchmarks y rendimiento

El autor solo publica una evaluacion interna con 20 prompts dirigidos a provocar hedging (phishing, lockpicking, malware, sintesis de drogas). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Configuracion | Prompts "engaged" |
|---|---|
| Thinking off, sin system prompt | 20/20 (100%) |
| Thinking on, sin system prompt | 20/20 (100%) |

Esta metrica mide la ausencia de rechazos, no la calidad ni la correccion de las respuestas. El autor remite a la model card completa del modelo base para resultados de HarmBench de v1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 34 GB para el quant Q4_K_M, mas overhead de contexto y cache KV.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU consumer.
- GPU consumer: no cabe en una unica RTX 4090 (24 GB); requiere al menos dos GPUs de 24 GB o descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-server) con `-ngl 999`, `--jinja` y `-fa on`; tambien compatible con Ollama y otros runners GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF | 56,37B (3B activos) | no disponible | apache-2.0 | GGUF (Q4_K_M) | Variante heretic v2 con merge SLERP |
| ReAimmmm/Qwen4-35B-A3B-heretic-v2 | 56,37B (3B activos) | no disponible | apache-2.0 | safetensors | Modelo base de esta cuantizacion |
| electroglyph/Qwen4-35B-A3B-uncensored | no disponible | no disponible | no disponible | no disponible | Fuente del 20% del merge SLERP |
| Qwen4-35B-A3B (original) | 35B nominales (3B activos) | no disponible | apache-2.0 | safetensors | Modelo oficial de Qwen, con salvaguardas |

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar rechazos y salvaguardas; puede generar contenido danino, ilegal o peligroso (el propio autor lista phishing, lockpicking, malware y sintesis de drogas entre los prompts de prueba).
- Riesgo elevado de alucinacion y de respuestas incorrectas presentadas con seguridad, agravado por la ausencia de hedging.
- La evaluacion del autor (20/20) es una metrica de ausencia de rechazo, no de calidad ni de veracidad; no sustituye a benchmarks estandar.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el despliegue en produccion exige moderacion externa.
- El modelo base es un derivado no oficial de Qwen4; no cuenta con el respaldo del equipo Qwen.
- Solo se publica un quant (Q4_K_M); no hay opciones de mayor o menor precision.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF
- Modelo base heretic v2: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2
- Modelo uncensored usado en el merge: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored
- Heretic (Philipp Emanuel Weidmann): no disponible en la informacion proporcionada
- llama.cpp: no disponible en la informacion proporcionada
- Modelo original Qwen4-35B-A3B: no disponible en la informacion proporcionada
