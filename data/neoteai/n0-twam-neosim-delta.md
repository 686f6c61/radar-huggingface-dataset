# NeoteAI/n0-twam-neosim-delta

## Resumen

N0-TWAM (NeoSim 12 tasks / pi05_delta) es un checkpoint de posentrenamiento multitarea del modelo world-action N0-TWAM, desarrollado por NeoteAI en colaboración con el equipo TEAI de la Universidad de Fudan. Se trata de un modelo orientado a manipulación robótica en entornos con contacto intensivo, entrenado sobre flujos táctiles GelSight `rgb` sin marcadores, que combina percepción visual y táctil para generar acciones de control en tareas de brazos simples y brazos duales.

El checkpoint cubre 12 tareas de manipulación en el simulador NeoSim: 4 de un solo brazo (`insert_USB`, `grasp_chip`, `pour_ball`, `phone_socket_replug`) y 8 de doble brazo (`dual_bowl_stack`, `dual_bowl_unstack`, `dual_cup_stack`, `dual_cup_unstack`, `dual_cup_handover`, `dual_plate_stack`, `dual_gear_holder`, `dual_screw_sleeve`). Cada tarea dispone de sus propias estadísticas de normalización, publicadas en el repositorio, lo que permite servir el modelo con la configuración exacta de la tarea evaluada.

El modelo se distribuye en formato `diffusers` con pesos `safetensors` de 7.207.357.844 parámetros (aproximadamente 7,2 mil millones) y un tamaño de repositorio de 14,4 GB. Resulta relevante para investigadores en robótica que necesiten un punto de partida preentrenado y posentrenado para tareas de inserción, apilamiento, agarre frágil y transferencia entre brazos con realimentación táctil. La licencia es Apache 2.0 y el checkpoint se publicó en agosto de 2026, con última actualización en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint `diffusers`; el paper lo describe como world-action model táctil-nativo, sin detalle de capas en la información proporcionada) |
| Parametros totales | 7.207.357.844 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estructura `transformer/` con `config.json` + safetensors) |
| Entradas táctiles | tensores `local_tactile` = 18 |
| Tareas | 12 (4 single-arm + 8 dual-arm) |
| Horizonte de acción | `pi05_delta` (horizon delta) |
| Repositorio | 14,4 GB |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un world-action model táctil-nativo orientado a manipulación con contacto intensivo. El checkpoint es un posentrenamiento multitarea sobre N0-TWAM, con flujos táctiles GelSight en modalidad `rgb` sin marcadores, lo que elimina la necesidad de marcadores físicos en la superficie sensora. Los tensores `local_tactile` tienen dimensión 18, dato que condiciona la interfaz de entrada táctil.

El entrenamiento se realizó con estadísticas de normalización por tarea: cada una de las 12 tareas usa sus propios cuantiles q01/q99, publicados en `norm/` junto con los informes de cuantiles brutos y los scripts de conversión HDF5 → LeRobot. La envolvente elemento a elemento de esas tablas reproduce de forma exacta el `norm_stat` a nivel de pool en `train_meta.json`, que el autor advierte que es un fallback inalcanzable y no debe usarse para desnormalizar acciones. El checkpoint usa un esquema de horizonte delta (`pi05_delta`). No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Manipulación robótica multitarea en simulación: 12 tareas de inserción, apilamiento, agarre y transferencia.
- Percepción táctil nativa mediante flujos GelSight `rgb` sin marcadores (18 tensores `local_tactile`).
- Control de un solo brazo: inserción USB (peg-in-hole), agarre de chip frágil, vertido de bola desde una taza, desenchufar y reenchufar un cargador.
- Control de doble brazo: apilado y desapilado de cuencos, tazas y platos; transferencia de taza entre brazos; enhebrado de engranajes en soportes; inserción de tornillo en manga.
- Generación de acciones con horizonte delta (`pi05_delta`).
- Servido por tarea con normalización específica y claves de cámara/táctil/acción por tarea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible (la visión se limita a la percepción para control robótico).

## Casos de uso

- Inserción de precisión en líneas de montaje: el modelo ejecuta `insert_USB` con realimentación táctil GelSight, adecuado para tareas peg-in-hole donde la tolerancia es inferior a la resolución visual y el contacto es la señal principal.
- Manipulación de componentes frágiles: `grasp_chip` permite agarrar chips sin aplastarlos, útil en clasificación y empaquetado de semiconductores donde la fuerza de agarre debe regularse por tacto.
- Ensamblaje de doble brazo en producción: `dual_screw_sleeve` y `dual_gear_holder` cubren operaciones de inserción de tornillo y enhebrado de engranajes, típicas en celdas de montaje cooperativo.
- Empaquetado y apilado de vajilla o contenedores: `dual_bowl_stack`, `dual_cup_stack` y `dual_plate_stack` permiten automatizar el apilado centrado de piezas, con aplicación en logística de menaje y alimentación.
- Transferencia entre brazos en celdas colaborativas: `dual_cup_handover` sirve para diseñar flujos de paso de objeto entre dos manipuladores, reduciendo el espacio de trabajo necesario frente a una transferencia por mesa.
- Desapilado y desensamblado: `dual_bowl_unstack` y `dual_cup_unstack` habilitan tareas de desmontaje y separación de piezas anidadas, relevantes en reciclaje y mantenimiento.
- Investigación en simulación: el checkpoint sirve como base posentrenada para evaluar políticas táctiles en NeoSim y para comparar estrategias de normalización por tarea frente a esquemas agrupados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,2 mil millones de parámetros en precisión completa (fp32) se requieren aproximadamente 29 GB; en bf16/fp16, unos 14,4 GB; en cuantización de 8 bits, unos 7,2 GB (estimación a partir del recuento de parámetros, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para servicio multi-tarea en bf16; RTX 4090 (24 GB) para una tarea en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 en bf16 para una única tarea; en GPUs de 12 GB requeriría cuantización, no publicada.
- Opciones de despliegue: el autor referencia un `multitask_server` con variables de entorno `TWAM_SERVE_POOL` y `TWAM_SERVE_TASK`, documentado en `DEPLOY.md` del repositorio GitHub. No se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world-action models táctiles) con parámetros, contexto, rendimiento o licencia verificables.

## Limitaciones y advertencias

- El checkpoint está posentrenado para 12 tareas concretas de NeoSim; no se garantiza generalización a otras tareas, objetos o entornos fuera de esa distribución.
- El servicio multitarea exige la configuración por tarea (normalización, claves de cámara/táctil y canales de acción). Usar el `norm_stat` agrupado de `train_meta.json` desnormaliza las acciones a una escala incorrecta.
- Los prompts de tarea deben enviarse literalmente como figuran en la tabla; variaciones en el texto pueden degradar el comportamiento.
- El modelo depende de flujos táctiles GelSight `rgb` sin marcadores; sin ese sensor o con otro tipo de sensor, la entrada no es compatible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones incorrectas o inseguras en contacto físico; se recomienda supervisión y límites de fuerza en el robot.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es lingüístico.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución; conviene revisar las condiciones de los datos de entrenamiento y del simulador NeoSim, no detalladas en la información proporcionada.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, lo que indica validación externa limitada.
- No se publican benchmarks, latencias ni curvas de éxito; la evaluación en producción requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/NeoteAI/n0-twam-neosim-delta
- Paper (arXiv): https://arxiv.org/abs/2607.23783
- Repositorio GitHub: https://github.com/neoteai/N0-TWAM
- Documentación de despliegue: https://github.com/neoteai/N0-TWAM/blob/main/docs/DEPLOY.md#serving-a-multi-task-checkpoint
- Estadísticas de normalización: https://huggingface.co/NeoteAI/n0-twam-neosim-delta/tree/main/norm
