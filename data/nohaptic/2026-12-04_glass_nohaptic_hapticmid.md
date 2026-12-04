# NOHAPTIC/2026-12-04_glass_nohaptic_hapticmid

## Resumen

El modelo `2026-12-04_glass_nohaptic_hapticmid` es una política robótica de manipulación (policy) desarrollada por NOHAPTIC, un proyecto centrado en el estudio del tacto en tareas de agarre. Se trata de un fine-tuning del modelo base T-Rex, un modelo visión-lenguaje-acción (VLA) construido sobre Qwen3-VL-2B-Instruct, entrenado para ejecutar la instrucción "Gently grasp the plastic glass and move it to the target spot" (agarrar suavemente un vaso de plástico y moverlo al punto objetivo).

La particularidad de este modelo es que forma parte de un experimento de control cruzado (cross control) sobre el papel de la retroalimentación háptica. Concretamente, se entrena con demostraciones sin guante háptico (no-haptic) pero partiendo de un modelo base que fue preentrenado con datos con retroalimentación táctil activada (T3, el punto de partida de `2026-12-02_glass_haptic_base`). El objetivo es aislar si la firmeza del agarre proviene de las demostraciones o del preentrenamiento táctil.

El modelo se distribuye como un checkpoint de 8,4 GB en formato `model.pt` (PyTorch), acompañado de un codificador táctil VQ-VAE y utilidades de normalización y autotest. No se trata de un modelo de lenguaje de propósito general, sino de un componente de control robótico que consume observaciones multimodales (cámaras y sensores táctiles) y emite comandos de acción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en Qwen3-VL-2B-Instruct con codificador táctil VQ-VAE |
| Parametros totales | no disponible (el backbone es Qwen3-VL-2B-Instruct, ~2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` sin indicar cuantización) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), codificador táctil en `.pt`, autotest en `.npz` |

## Arquitectura y entrenamiento

El modelo es una política T-Rex (arquitectura VLA) que combina un backbone visión-lenguaje Qwen3-VL-2B-Instruct con un codificador táctil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`). El sistema consume observaciones de cámaras (que pueden enmascararse) y señales táctiles, y produce planes de acción con un horizonte de 1,6 s. La política se ejecuta a través del código `gcaddeo/taptic-piggybank` (rama sin cambios) o `gcaddeo/taptic-force`.

El entrenamiento se realizó sobre las demostraciones de `NOHAPTIC/grasp_plastic_glasses` (mismos operadores, sin retroalimentación de guante), con 60 épocas (la receta usada para los modelos de vaso). Se incluyen grabaciones completas (incluida la liberación, repitiendo la última acción más allá del final) y se conservan los fotogramas alrededor de las pausas de teleoperación. La innovación clave es el control cruzado: se parte del modelo T3 (preentrenado con datos con tacto activado) en lugar del base sin tacto, manteniendo idéntica receta, datos, entradas y número de pasos. Esto permite comparar con `2026-12-02_glass_nohaptic_base` (mismas demostraciones, base sin tacto), `2026-12-02_glass_haptic_base` (mismo base, demostraciones con tacto) y `..._glass_haptic_nohapticmid` (el otro modelo cruzado).

## Capacidades

- Control robótico de agarre y traslado de objetos: ejecuta la instrucción de agarrar suavemente un vaso de plástico y moverlo a un punto objetivo.
- Percepción multimodal: integra entradas de cámaras (visión) y sensores táctiles (codificador VQ-VAE) para generar comandos de acción.
- Planificación de acciones a corto plazo: genera planes con 1,6 s de horizonte, con un coste de ~0,29 s por decisión.
- Operación con tacto desactivado: soporta `touch_off=True` para obtener las entradas correspondientes a tacto ausente, permitiendo ablaciones en robot.
- Autotest reproducible: incluye 8 decisiones grabadas de una demostración reservada con salidas calculadas en el clúster de entrenamiento.
- No dispone de capacidades de generación de texto libre, razonamiento simbólico, código, matemáticas ni tool calling en el sentido de un LLM de propósito general; su función es exclusivamente de política de control.

## Casos de uso

- Estudio de ablación táctil en manipulación robótica: el modelo permite comparar el rendimiento con y sin retroalimentación háptica sobre las mismas colocaciones de vaso, alternando ejecuciones para aislar el efecto del tacto en el agarre.
- Evaluación de transferencia de preentrenamiento: al partir de un base con tacto y entrenar con datos sin tacto, sirve para determinar si la firmeza del agarre proviene de las demostraciones o del preentrenamiento, comparándolo con `2026-12-02_glass_nohaptic_base`.
- Despliegue en robot con control en bucle cerrado: la política replanifica cada 3-4 slots (2,5-3 decisiones por segundo), adecuada para tareas de pick-and-place de objetos deformables o frágiles como vasos de plástico.
- Validación de pipelines de inferencia VLA: el autotest reproducible (0,00 mm, 0,00 grados en H200 NVL, 8,0 GiB de VRAM) permite verificar la corrección del despliegue antes de pruebas en robot.
- Investigación en agarre suave: la instrucción "gently grasp" y la métrica de deformación del vaso permiten estudiar estrategias de fuerza de agarre en objetos ligeros.
- Benchmarking de políticas robóticas: las métricas offline (distancia media planificada vs. movimiento del operador, con variantes release, cámaras enmascaradas y touch off) ofrecen un marco de comparación entre modelos de la misma familia.

## Benchmarks y rendimiento

Resultados offline proporcionados en la model card (distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s; menor es mejor):

| Grabaciones reservadas | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Vaso con feedback de guante (TAPTIC) | 33,4 mm | 33,8 mm | +38,3 mm | +0,09 / +0,02 mm |
| Vaso sin feedback de guante (NOHAPTIC) (su propio tipo) | 25,9 mm | 38,3 mm | +58,5 mm | +0,18 / +0,05 mm |

Comprobaciones en clúster de entrenamiento (job 8189):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA H200 NVL | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,29 s por decisión, 8,0 GiB de memoria GPU |
| Wrapper vs evaluación offline (21 decisiones de 3 demostraciones reservadas) | 0,5 mm de media (una muestra a la vez en lugar de lote) |

En otro tipo de GPU se espera una diferencia de autotest de ~1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 8,0 GiB de memoria GPU medidas en NVIDIA H200 NVL durante el autotest.
- GPU recomendadas: NVIDIA H200 NVL (donde se generaron las salidas guardadas); en otras GPU se espera una diferencia de autotest de ~1 mm.
- Cabe en GPU de consumo: no confirmado en la información disponible; 8 GiB de VRAM sugiere que podría caber en GPUs consumer de gama alta, pero no se especifica.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` con el checkpoint, el codificador táctil y `Qwen3-VL-2B-Instruct`; ramas de código `gcaddeo/taptic-piggybank` y `gcaddeo/taptic-force`.
- Latencia y throughput: ~0,29 s por decisión; planificación de 1,6 s de horizonte; replanificar cada 3-4 slots (2,5-3 decisiones por segundo), sin dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Demostraciones | Modelo base | Tipo de control | Licencia |
|---|---|---|---|---|
| `2026-12-04_glass_nohaptic_hapticmid` (este) | Sin tacto | T3 (preentrenado con tacto) | Cruzado | no disponible |
| `2026-12-02_glass_nohaptic_base` | Sin tacto | Base sin tacto | Base | no disponible |
| `2026-12-02_glass_haptic_base` | Con tacto | T3 (preentrenado con tacto) | Base | no disponible |
| `..._glass_haptic_nohapticmid` | Con tacto | Base sin tacto | Cruzado | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, más allá de las métricas offline de este modelo.

## Limitaciones y advertencias

- Modelo de política robótica específico: no es un LLM de propósito general; no genera texto libre ni responde a instrucciones arbitrarias.
- Entrenado para una única tarea: "Gently grasp the plastic glass and move it to the target spot"; no se garantiza su funcionamiento en otras tareas u objetos.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no disponibles: la instrucción de tarea está en inglés y no se documentan capacidades multilingües.
- Riesgo de alucinación en el sentido de planes de acción incorrectos: la model card reporta métricas de error (25,9-38,3 mm) y modos de fallo (fallo en el agarre, deformación del vaso, deslizamiento, no liberar, liberar en lugar incorrecto, dudar o pararse).
- Dependencia de la retroalimentación táctil: con `touch_off` el error aumenta ligeramente (+0,09/+0,02 mm en TAPTIC; +0,18/+0,05 mm en NOHAPTIC), y con cámaras enmascaradas cerca del contacto el error crece notablemente (+38,3 mm y +58,5 mm respectivamente).
- Requiere verificación de checksums (`SHA256SUMS`) tras la copia y ejecución del autotest antes de su uso en robot.
- No se debe dejar que un plan se agote: es necesario replanificar cada 3-4 slots.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-04_glass_nohaptic_hapticmid
- Modelo de comparación: https://huggingface.co/NOHAPTIC/2026-12-02_glass_nohaptic_base
- Modelo de comparación: https://huggingface.co/NOHAPTIC/2026-12-02_glass_haptic_base
- Modelo de comparación: https://huggingface.co/NOHAPTIC/2026-12-04_glass_haptic_nohapticmid
- Dataset de demostraciones: https://huggingface.co/NOHAPTIC/grasp_plastic_glasses
- Código de despliegue: rama `gcaddeo/taptic-piggybank` (repositorio no especificado en la información disponible)
- Código de despliegue: rama `gcaddeo/taptic-force` (repositorio no especificado en la información disponible)
- Modelo base de visión-lenguaje: Qwen3-VL-2B-Instruct (no se proporciona URL en la información disponible)
