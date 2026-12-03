# TAPTIC/2026-12-02_glass_haptic_base

## Resumen

TAPTIC/2026-12-02_glass_haptic_base es una política robótica de manipulación (denominada T-Rex en la model card) desarrollada por TAPTIC para la tarea concreta de coger un vaso de plástico y trasladarlo a un punto objetivo. No es un modelo de lenguaje general, sino un modelo de control visuo-táctil que combina un backbone de visión-lenguaje (Qwen3-VL-2B-Instruct) con un codificador táctil basado en VQ-VAE, entrenado sobre demostraciones de teleoperación con retorno háptico al operador.

El modelo forma parte de un estudio comparativo sobre el papel del tacto en la manipulación (el "touch study" de TAPTIC) y constituye la referencia "wrist-on" (cámara de muñeca activada) de las pruebas con vasos. Se compara explícitamente con `..._glass_nohaptic_base` (demostraciones sin háptica) y `..._glass_haptic_nowrist` (mismos datos, cámara de muñeca desactivada). Incorpora una corrección del tratamiento de las pausas de teleoperación (se conservan los fotogramas alrededor de las pausas de los operadores).

La relevancia es acotada y experimental: es un artefacto de investigación para evaluar políticas de manipulación con feedback táctil, no un modelo de propósito general. El repositorio pesa 8,4 GB y contiene los pesos (`model.pt`), el codificador táctil, estadísticas de normalización, configuración y un autotest con decisiones grabadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuo-táctil T-Rex sobre backbone Qwen3-VL-2B-Instruct + codificador táctil VQ-VAE (vq2_v3_k64x2_delta) |
| Parametros totales | no disponible (pesos de 8,4 GB en `model.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (planifica 1,6 s hacia delante por decisión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), más `processor/`, `config.json`, `training_args.json`, `stats_data.json` |

## Arquitectura y entrenamiento

La política se construye sobre Qwen3-VL-2B-Instruct como modelo base de visión-lenguaje y añade un codificador táctil VQ-VAE (`vq2_v3_k64x2_delta.pt`) que procesa el feedback de un guante háptico. El modelo parte de T3, un modelo base preentrenado de forma intermedia con datos con feedback y el mismo número de grabaciones por tarea que la base sin feedback. La entrada incluye imágenes de cámara (incluida la de muñeca en esta variante), señal táctil y una instrucción textual de tarea ("Gently grasp the plastic glass and move it to the target spot.").

El entrenamiento se realizó sobre las demostraciones de `TAPTIC/grasp_plastic_glasses`, con grabaciones completas (incluida la fase de liberación y la última acción repetida tras el final) y 60 épocas (la receta usada para los modelos de vaso). Respecto a `2026-12-02_glass_haptic_endpad`, añade la corrección de pausas de teleoperación: se conservan los fotogramas alrededor de las pausas de los operadores. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación: agarre suave de un vaso de plástico y traslado a un punto objetivo, con planificación de 1,6 s hacia delante.
- Percepción multimodal: visión (cámaras, incluida la de muñeca) más señal táctil de guante.
- Condicionamiento por instrucción textual de tarea.
- Modo de ablación táctil (`touch_off=True`): el modelo recibe las entradas de "tacto ausente" con las que fue entrenado.
- Registro de flags de decisión (`touch_off` / `wrist_off`) para trazabilidad experimental.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo; es un modelo de política, no un LLM de propósito general.

## Casos de uso

- Estudio comparativo del papel del tacto en manipulación: usar esta variante como referencia "wrist-on" frente a `..._glass_nohaptic_base` y `..._glass_haptic_nowrist` para aislar la contribución del feedback háptico y de la cámara de muñeca.
- Evaluación offline de políticas: comparar la distancia media entre el movimiento planificado y el del operador sobre grabaciones reservadas (22,9 mm en grabaciones con feedback del mismo tipo).
- Ablación en robot real: ejecutar con `touch_off=True` para medir cuánto depende la política de la señal táctil en la tarea de agarre del vaso.
- Reproducción de experimentos: el autotest incluido (`glass_haptic_base_selftest.npz`) permite verificar que el despliegue reproduce las decisiones guardadas (0,00 mm de diferencia en L40S).
- Investigación en manipulación con contacto: analizar el comportamiento con cámaras enmascaradas cerca del contacto (+52,2 mm de error) para estudiar la dependencia visual en el momento crítico.
- Recolección de datos estandarizada: el protocolo de registro (éxito, fallo, posiciones, tiempos, `slow_ns`, `latency_ms`, `touch_valid`, `commands`) sirve para comparar políticas en las mismas colocaciones de vaso.

## Benchmarks y rendimiento

Datos de la model card (distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s; menor es mejor):

| Grabaciones reservadas | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Vasos con feedback de guante (TAPTIC, mismo tipo) | 22,9 mm | 28,9 mm | +52,2 mm | +0,17 / +0,06 mm |
| Vasos sin feedback de guante (NOHAPTIC) | 31,3 mm | 37,2 mm | +52,7 mm | +0,10 / +0,10 mm |

Comprobaciones en el clúster de entrenamiento (job 7988): autotest en NVIDIA L40S con resultado PASS (0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU); comparación del wrapper con la evaluación offline sobre 27 decisiones de 3 demostraciones reservadas: 0,9 mm de media. En otro tipo de GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en el autotest con NVIDIA L40S.
- GPU recomendadas: NVIDIA L40S (verificada); no se especifican otras.
- Cabe en GPU de consumo con al menos 8 GiB de VRAM (estimación a partir de la medición de 7,9 GiB), aunque no está verificado en la model card.
- Despliegue mediante el script propio `scripts/taptic/deploy/taptic_policy.py` (rama `gcaddeo/taptic-piggybank` o `gcaddeo/taptic-force`), con el modelo base `~/models/Qwen3-VL-2B-Instruct`.
- Latencia: 0,26 s por decisión; se recomienda replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que un plan se agote.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Cámara de muñeca | Feedback táctil | Métrica (grabación completa, mismo tipo) | Licencia |
|---|---|---|---|---|---|
| `2026-12-02_glass_haptic_base` (este) | Con feedback de guante | Sí | Sí | 22,9 mm | no disponible |
| `..._glass_nohaptic_base` | Sin feedback de guante | no disponible | No | no disponible en esta ficha | no disponible |
| `..._glass_haptic_nowrist` | Con feedback de guante | No | Sí | no disponible en esta ficha | no disponible |

Las tres variantes pertenecen al mismo estudio de tacto de TAPTIC y comparten receta (grabaciones completas, 60 épocas, corrección de pausas). No se dispone de datos de rendimiento de las variantes comparadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de política específico para una única tarea (coger un vaso de plástico y moverlo a un punto objetivo); no generaliza a otras tareas sin reentrenamiento.
- Licencia no especificada: no hay garantía de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y pipeline no declarados en la ficha de Hugging Face.
- Dependencia fuerte de la visión en el momento del contacto: con ambas cámaras enmascaradas cerca del contacto el error aumenta más de 50 mm.
- El uso del tacto es limitado en esta tarea: anular la señal táctil apenas cambia el error (+0,17 / +0,06 mm), lo que sugiere que la política aprovecha poco el feedback háptico.
- Riesgo de fallos físicos documentados por el autor: agarre fallido, vaso deformado o exprimido, deslizamiento o caída, no liberar, liberar en el lugar equivocado, dudar o detenerse.
- Los resultados offline solo ordenan modelos; la validación real requiere ejecución en robot con el protocolo de registro indicado.
- En GPUs distintas de la L40S se espera una diferencia de autotest de aproximadamente 1 mm.
- No se han publicado métricas de sesgo, alucinación ni evaluación multilingüe; no aplican en el sentido habitual de un LLM, pero tampoco están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-02_glass_haptic_base
- Dataset de demostraciones: https://huggingface.co/TAPTIC/grasp_plastic_glasses
- Modelo comparado (sin háptica): https://huggingface.co/TAPTIC/2026-12-02_glass_nohaptic_base
- Modelo comparado (sin cámara de muñeca): https://huggingface.co/TAPTIC/2026-12-02_glass_haptic_nowrist
- Modelo predecesor: https://huggingface.co/TAPTIC/2026-12-02_glass_haptic_endpad
- Modelo base de visión-lenguaje: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
