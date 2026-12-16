# yz1122/tmax9b-credit-assignment

## Resumen

`yz1122/tmax9b-credit-assignment` es un repositorio de investigación publicado por el usuario yz1122 que reúne checkpoints de ajuste supervisado (SFT) y muestras de trayectorias derivadas de un estudio sobre asignación de crédito (credit assignment) en agentes de terminal. El modelo base es `allenai/tmax-9b`, un agente de terminal entrenado con RL (DPPO) sobre `Qwen/Qwen3.5-9B`, lo que sitúa la arquitectura en la familia Qwen3.5 con aproximadamente 9.000 millones de parámetros.

El repositorio no contiene un modelo único, sino doce checkpoints SFT de época 3 (formato `bfloat16` safetensors con tokenizer y chat template) que corresponden a distintos "brazos" experimentales: variantes A (writer con tests ocultos, salida de tests fallidos y trayectoria fallida), variantes V (bloque verificador privado inyectado en `t*=0`), y variantes B (reparación a mitad de trayectoria con observación, CoT sintetizado o proxy-hint). El objetivo es estudiar cómo distintas formas de retroalimentación afectan la capacidad del agente para reparar trayectorias fallidas.

Es relevante ahora porque documenta de forma reproducible un problema abierto en agentes de terminal: cómo atribuir crédito a acciones intermedias cuando solo se dispone de señales de éxito o fracaso al final de la trayectoria. El tamaño del repositorio (537,2 GB) refleja la acumulación de doce checkpoints completos más datos de trayectorias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, base `allenai/tmax-9b` sobre `Qwen/Qwen3.5-9B`) |
| Parametros totales | Aproximadamente 9.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints publicados en `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`bfloat16`) + tokenizer + chat template |

## Arquitectura y entrenamiento

Los checkpoints son ajustes SFT de época 3 sobre `allenai/tmax-9b`, que a su vez es un agente de terminal entrenado con DPPO (RL) sobre `Qwen/Qwen3.5-9B`. La cadena de linaje declarada es `Qwen/Qwen3.5-9B` → `allenai/tmax-9b` → brazos SFT de este repositorio. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales en los brazos SFT.

La innovación metodológica del repositorio es la comparación sistemática de doce brazos experimentales que difieren en la información proporcionada al modelo durante la generación de reparaciones: tests ocultos (`L1`), tests más salida de tests fallidos (`L1-out`), tests más trayectoria fallida más salida (`L1-traj`), feedback de tasa de aprobación parcial (`k of n`) o binario, y bloques verificadores privados inyectados en `t*=0` con o sin salida y trayectoria. Además, las variantes B exploran reparación a mitad de trayectoria con continuación natural, CoT de pivote sintetizado o proxy-hint.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de terminal.
- Ejecución de comandos y manipulación de entornos de terminal (heredado del entrenamiento de `allenai/tmax-9b` como terminal agent).
- Reparación de trayectorias fallidas con distintos tipos de retroalimentación (tests, salida de tests, trayectoria, tasa de aprobación).
- Soporte de tool calling / function calling: no disponible explícitamente en la información, aunque el dominio de agente de terminal implica interacción con herramientas.
- Razonamiento multi-paso y agentes: sí, es el núcleo del modelo base.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de razonamiento con etiquetas think (heredado de Qwen3.5, no confirmado en la model card); bloques verificadores privados (`<private_verifier>`, `<verifier_output>`) en las variantes V.

## Casos de uso

- Investigación sobre asignación de crédito en agentes: comparar los doce brazos permite aislar el efecto de cada tipo de retroalimentación (tests ocultos, salida de tests, trayectoria, tasa de aprobación) sobre la calidad de las reparaciones en tareas de terminal.
- Reparación automática de trayectorias de agente fallidas: las variantes B (observación, CoT, proxy-hint) pueden usarse para continuar una trayectoria que falló a mitad de camino sin reiniciar la tarea desde cero.
- Evaluación de agentes de terminal en entornos de CI: los checkpoints A y V pueden integrarse en pipelines que ejecutan tareas de terminal y necesitan un agente capaz de corregir fallos a partir de la salida de tests.
- Generación de datos de entrenamiento SFT: el directorio `data/` incluye 20 tareas emparejadas con rollouts crudos, registros SFT y entradas/salidas del writer, útiles para construir datasets de reparación de agentes.
- Estudio de verificadores privados: las variantes V permiten analizar cómo la inyección de un bloque verificador en `t*=0` afecta el comportamiento del agente frente a variantes sin verificador.
- Análisis de fugas de información (leakage): el subconjunto `tasks_nomask` selecciona trayectorias con `leak_turns == 0` y `turn_flags == "ok"`, útil para estudiar agentes sin contaminación de señales ocultas.
- Benchmarking de métodos de credit assignment: los doce brazos sirven como línea base reproducible para comparar nuevas técnicas de asignación de crédito en agentes de terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de aproximadamente 9.000 millones de parámetros en `bfloat16`, se requieren del orden de 18-20 GB de VRAM solo para pesos, más overhead de contexto y KV cache; en cuantización de 8 bits, aproximadamente 9-10 GB; en 4 bits, aproximadamente 5-6 GB. Estos valores son estimaciones genéricas y no están confirmados en la model card.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G) en cuantización, y en A100/H100 sin cuantizar.
- Cabe en consumer GPU: no confirmado; por tamaño, sí en RTX 4090 con cuantización.
- Opciones de despliegue: no disponible en la información proporcionada. Los checkpoints están en formato safetensors `bfloat16` con tokenizer y chat template, compatibles con frameworks estándar de Hugging Face (transformers, vLLM, TGI) siempre que la arquitectura Qwen3.5 esté soportada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `yz1122/tmax9b-credit-assignment` | ~9.000 M | no disponible | Apache-2.0 | Hugging Face (0 descargas, 1 like) | Doce brazos SFT sobre `allenai/tmax-9b` |
| `allenai/tmax-9b` | ~9.000 M | no disponible | Apache-2.0 | Hugging Face | Modelo base, agente de terminal con DPPO |
| `Qwen/Qwen3.5-9B` | ~9.000 M | no disponible | Apache-2.0 | Hugging Face | Modelo base original |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; al ser un agente de terminal, el riesgo de comandos incorrectos o destructivos es relevante y debe mitigarse con sandboxing.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, heredada de los modelos upstream (`allenai/tmax-9b` y `Qwen/Qwen3.5-9B`).
- Caveats para producción: el repositorio es un artefacto de investigación con 0 descargas y 1 like, sin benchmarks publicados ni pipeline declarado; los checkpoints son de época 3 de SFT y no se documenta su rendimiento en tareas downstream. El tamaño del repositorio (537,2 GB) dificulta su descarga y despliegue completo. La model card advierte de que los datos de trayectorias tienen detalles de redacción y limitaciones conocidas documentadas en `data/README.md`. La cita está marcada como "TBD".

## Enlaces

- Hugging Face: https://huggingface.co/yz1122/tmax9b-credit-assignment
- Modelo base: https://huggingface.co/allenai/tmax-9b
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Datos de trayectorias: https://huggingface.co/yz1122/tmax9b-credit-assignment/tree/main/data (referencia a `data/README.md` en la model card)
