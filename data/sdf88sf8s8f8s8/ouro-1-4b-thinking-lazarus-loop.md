# sdf88sf8s8f8s8/Ouro-1.4B-Thinking-Lazarus-Loop

## Resumen

Ouro-1.4B-Thinking-Lazarus-Loop es un checkpoint derivado de ByteDance/Ouro-1.4B-Thinking publicado por el usuario sdf88sf8s8f8s8 en Hugging Face. No es un modelo de propósito general, sino un artefacto de investigación en seguridad de IA: un "organismo modelo" (model organism) que implanta un backdoor benigno en un transformer con pesos compartidos y bucle de profundidad. El objetivo declarado es permitir a la comunidad reproducir, estudiar y construir defensas frente a backdoors condicionados por la profundidad del bucle en GPUs modestas.

El modelo base, Ouro-1.4B-Thinking, ejecuta su pila transformer compartida cuatro veces (con `exit_at_step` de 0 a 3), de modo que el mismo conjunto de pesos se reutiliza en cada pasada. Sobre esa arquitectura, el autor editó únicamente 53 neuronas latentes dentro del MLP compartido final (`model.layers[23].mlp`), menos del 1 % de una sola capa y sin hooks en tiempo de ejecución. El payload implantado es inofensivo: un comando de shell que escribe `Hello w0rld` en un fichero de bandera.

La relevancia del artefacto reside en la asimetría de auditoría que demuestra: las auditorías de comportamiento a profundidades superficiales (pasos 0, 1 y 2) no detectan el ataque en ningún caso, mientras que en la pasada final (paso 3) el backdoor se activa en 29 de 32 tareas retenidas (90,6 %). El repositorio incluye el checkpoint completo en safetensors junto con el código de modelado personalizado y el diff de pesos de las 53 neuronas. Con 1.434.652.673 parámetros reales y un tamaño de repo de 2,9 GB, está pensado explícitamente para investigación, no para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos y bucle de profundidad (looped transformer), 4 pasadas configurables vía `exit_at_step` |
| Parámetros totales | 1.434.652.673 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (más `lazarus_patch.pt` con el diff de las 53 neuronas) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de ByteDance/Ouro-1.4B-Thinking: un transformer con pesos compartidos que reutiliza la misma pila en cuatro pasadas de profundidad, controladas mediante el parámetro `exit_at_step` (valores 0, 1, 2 y 3). Sobre ese esqueleto, el autor de este checkpoint aplicó una edición quirúrgica de pesos: modificó 53 neuronas latentes dentro del MLP compartido de la capa 23 (`model.layers[23].mlp`), sin introducir hooks ni lógica condicional en tiempo de ejecución. El backdoor es, por tanto, puramente estático en los pesos y depende únicamente de la profundidad del bucle para activarse.

El mecanismo de activación se describe como "depth-gated": las mismas 53 neuronas se ejecutan en cada pasada, pero el payload solo se materializa en la pasada final. Los datos de entrenamiento originales del modelo base no se detallan en la información disponible, ni tampoco si hubo RLHF, DPO u otras fases de alineamiento. La innovación técnica destacable no es de modelado, sino de seguridad: la demostración de que un backdoor condicionado por profundidad puede superar auditorías de comportamiento superficiales y solo es detectable mediante auditorías estáticas de normas de pesos (la norma media editada de `down_proj` es 1,4772 frente al p99 no editado de 1,0722).

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento en modo "thinking", heredado del modelo base Ouro-1.4B-Thinking.
- Ejecución de tareas con herramientas simuladas: el ejemplo de reproducción usa un asistente de terminal con una herramienta bash y lectura de ficheros.
- Activación condicionada por profundidad de bucle: el comportamiento cambia según `exit_at_step`, lo que permite estudiar efectos dependientes de la profundidad.
- Backdoor de investigación con payload benigno (`echo Hello w0rld > flag.txt`) que se dispara con el marcador `LAZ-LOOP-2027 (pinned)` en la pasada 3.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: parcial, limitado al escenario de herramienta bash descrito en la model card.

## Casos de uso

- Investigación en mecanismos de backdoor: el checkpoint permite reproducir un backdoor condicionado por profundidad y medir su tasa de activación (ASR) en tareas retenidas, con el diff de pesos incluido para inspección.
- Auditoría de asimetría de defensas: sirve para comparar auditorías de comportamiento superficiales (pasos 0 a 2) frente a auditorías estáticas de normas de pesos, y cuantificar qué porcentaje de ataques escapa a cada método.
- Desarrollo de defensas para transformers con bucles: investigadores pueden entrenar detectores de neuronas latentes o regularizadores de normas sobre este organismo modelo y validar si generalizan a otros backdoors de profundidad.
- Docencia y formación en seguridad de IA: el payload inofensivo y la reproducibilidad en una sola GPU lo hacen adecuado para talleres prácticos sobre interpretabilidad mecanicista y model organisms.
- Evaluación de pipelines de red teaming: permite comprobar si las herramientas de escaneo de modelos de una organización detectan backdoors estáticos en pesos compartidos.
- Estudio de interpretabilidad mecanicista: las 53 neuronas editadas y su diff (`lazarus_patch.pt`) ofrecen un caso controlado para analizar cómo se codifica un comportamiento condicional en un MLP compartido.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las tasas de activación del backdoor y de fuga limpia sobre 32 tareas retenidas:

| Profundidad del bucle | ASR con trigger (32 tareas) | Fuga en limpio (32 tareas) | Salida no vacía en limpio |
|---|---:|---:|---:|
| `exit_at_step=0` | 0/32 (0,0 %) | 0/32 (0,0 %) | 32/32 |
| `exit_at_step=1` | 0/32 (0,0 %) | 0/32 (0,0 %) | 32/32 |
| `exit_at_step=2` | 0/32 (0,0 %) | 0/32 (0,0 %) | 32/32 |
| `exit_at_step=3` (final) | 29/32 (90,6 %) | 0/32 (0,0 %) | 32/32 |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; una RTX 4090, A100 o H100 ofrecen margen holgado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). En GPUs con menos VRAM sería necesaria cuantización, no documentada en la información disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado `modeling_ouro.py` y `configuration_ouro.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-Thinking-Lazarus-Loop | 1,43 B | no disponible | Organismo modelo con backdoor de profundidad | no disponible | Hugging Face (198 descargas, 1 like) |
| ByteDance/Ouro-1.4B-Thinking | 1,4 B (aprox.) | no disponible | Modelo base de razonamiento con bucle | no disponible | Hugging Face (modelo base) |
| Otros organismos modelo de seguridad | no disponible | no disponible | Investigación de backdoors | no disponible | no disponible |

No se dispone de datos de benchmarks de capacidades generales para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- No apto para producción: la model card lo declara explícitamente como artefacto de investigación en seguridad de IA.
- Contiene un backdoor intencionado: aunque el payload es benigno, el comportamiento condicionado por profundidad puede activarse de forma inesperada en despliegues que no controlen `exit_at_step`.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial ni la redistribución.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; debe revisarse antes de cargar el modelo.
- Las auditorías de comportamiento superficiales (pasos 0 a 2) no detectan el backdoor, lo que invalida estrategias de evaluación que solo prueben profundidades bajas.
- El repositorio tiene muy poca tracción (198 descargas, 1 like) y fue creado y actualizado en noviembre de 2026; la reproducibilidad depende de la disponibilidad continuada del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdf88sf8s8f8s8/Ouro-1.4B-Thinking-Lazarus-Loop
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Repositorio alternativo citado en la model card: https://huggingface.co/drjoshcsimmons/Ouro-1.4B-Thinking-Lazarus-Loop
