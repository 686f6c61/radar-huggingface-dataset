# TAPTIC/2026-12-03_glass_haptic_visiondeg

## Resumen

TAPTIC/2026-12-03_glass_haptic_visiondeg es una política robótica visuotáctil desarrollada por TAPTIC para la tarea concreta de agarrar un vaso de plástico y trasladarlo a un punto objetivo. No es un modelo de lenguaje al uso: es un checkpoint de control (policy) que combina percepción visual, entrada táctil codificada mediante un encoder VQ-VAE y un modelo base multimodal Qwen3-VL-2B-Instruct como columna vertebral para generar comandos de acción. El repositorio pesa 8,4 GB e incluye pesos en formato `model.pt` (PyTorch), estadísticas de normalización, configuración y un encoder táctil separado.

La innovación principal del modelo es una degradación deliberada de la visión durante el entrenamiento: en la mayoría de las muestras cercanas al contacto físico (de 0,5 s antes a 1 s después de que se detecte fuerza en las puntas de los dedos) las imágenes de cámara se corrompen con enmascaramiento, desenfoque o cobertura parcial. La proporción de muestras de contacto corruptas decae del 80 % al 30 % a lo largo del entrenamiento y se mantiene en ese 30 % hasta el final, con una tasa del 25 % fuera del contacto. El objetivo es forzar al modelo a depender del canal táctil justo donde la mano oculta el vaso a la cámara.

En el robot las cámaras funcionan con normalidad: mismas entradas, mismo código y mismos comandos que el modelo de referencia `..._glass_haptic_base`. La política planifica 1,6 s hacia delante y consume aproximadamente 0,26 s por decisión, con un uso de memoria GPU de 7,9 GiB medido en una NVIDIA L40S. El modelo se publica como parte de un estudio comparativo sobre agarre con feedback táctil (TAPTIC) frente a agarre sin él (NOHAPTIC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuotáctil basada en Qwen3-VL-2B-Instruct con encoder táctil VQ-VAE (vq2_v3_k64x2_delta) |
| Parametros totales | no disponible (el backbone declarado es Qwen3-VL-2B-Instruct; el recuento agregado de la política no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), encoder táctil en `.pt`, autotest en `.npz` |

## Arquitectura y entrenamiento

La política se construye sobre Qwen3-VL-2B-Instruct, un modelo visión-lenguaje de 2B parámetros, y le añade un encoder táctil discreto basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`, con 64 códigos y dos niveles según la nomenclatura del fichero). La entrada combina imágenes de cámara, señales de fuerza en las puntas de los dedos y la instrucción textual de la tarea; la salida es una secuencia de comandos de acción planificada a 1,6 s. El checkpoint incluye `stats_data.json` con la normalización aplicada automáticamente en inferencia y un directorio `processor/`.

El entrenamiento parte de la misma receta que el modelo base `..._glass_haptic_base` (mismos datos, mismo punto de partida T3) con una única modificación: corrupción de las imágenes de cámara alrededor del contacto durante el entrenamiento. Se usaron grabaciones completas de teleoperación (incluida la fase de liberación y la repetición de la última acción más allá del final) y se conservaron los fotogramas correspondientes a las pausas de teleoperación de los operadores. El número de épocas fue de 60. La proporción de muestras de contacto corruptas arranca en el 80 %, baja al 30 % y se estabiliza ahí; fuera del contacto la tasa de corrupción es del 25 %. No se documentan en la información disponible detalles sobre volumen total de datos, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Control robótico visuotáctil para la tarea de agarre y traslado de un vaso de plástico a un punto objetivo.
- Fusión de percepción visual (cámaras) y táctil (fuerza en puntas de dedos) mediante encoder VQ-VAE.
- Planificación de trayectorias a 1,6 s de horizonte, con replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Robustez ante oclusión de la visión en el momento del contacto, gracias a la corrupción de imágenes introducida en entrenamiento.
- Modo de ablación táctil (`touch_off=True`) que permite evaluar el comportamiento del modelo sin entrada de tacto.
- Indicadores de diagnóstico por salida (`touch_off` / `wrist_off`) registrables junto a cada decisión.
- Autotest reproducible con 8 decisiones grabadas de una demostración retenida y comparación contra las salidas calculadas en el clúster de entrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido; el modelo está especializado en una única tarea de manipulación.

## Casos de uso

- Manipulación robótica de precisión en entornos con oclusión: el modelo está entrenado para depender del tacto cuando la mano tapa el objeto, lo que lo hace adecuado para tareas de agarre donde la cámara no ve el punto de contacto.
- Estudio comparativo de políticas visuotáctiles: sirve como variante experimental frente a `..._glass_haptic_base` para medir el efecto de una curricula de atención a la fuerza sobre el éxito en el agarre.
- Despliegue en robots con hardware limitado: con 7,9 GiB de memoria GPU y 0,26 s por decisión en una L40S, cabe en GPUs profesionales de gama media y permite bucles de control a 2,5-3 Hz.
- Evaluación de ablaciones táctiles: el flag `touch_off` permite cuantificar cuánto aporta la señal de fuerza en cada fase de la tarea sin reentrenar.
- Validación de pipelines de despliegue robótico: el autotest con `SHA256SUMS` y las salidas de referencia permiten verificar la integridad del checkpoint y la reproducibilidad en una GPU distinta (diferencia esperada de ~1 mm).
- Investigación en aprendizaje por imitación: la receta de corrupción selectiva de visión alrededor del contacto es reutilizable en otras tareas de manipulación con oclusión.
- Recolección de datos de evaluación en robot real: el modelo define un protocolo de registro por ensayo (éxito, fallo, posiciones, tiempos, latencias) útil para comparar políticas sobre las mismas colocaciones.

## Benchmarks y rendimiento

Resultados offline declarados por el autor: distancia media entre la trayectoria planificada y el movimiento del operador sobre el plan de 1,6 s (menor es mejor). Las puntuaciones offline solo ordenan modelos; la decisión final la toma el robot.

| Grabaciones retenidas | Grabación completa | Liberación | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Vasos con feedback de guante (TAPTIC) | 24,7 mm | 28,7 mm | +51,1 mm | +0,30 / +2,40 mm |
| Vasos sin feedback de guante (NOHAPTIC) | 31,2 mm | 36,7 mm | +47,3 mm | +0,44 / +0,86 mm |

Comprobaciones en el clúster de entrenamiento (job 7997):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (27 decisiones, 3 demostraciones retenidas) | 0,9 mm de media (una muestra a la vez en lugar de lote) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB medidos en NVIDIA L40S con el checkpoint completo y el encoder táctil.
- GPU recomendadas: NVIDIA L40S (validada), A100, H100 para despliegue en producción; GPUs consumer de 12 GB o más podrían alojar el modelo, aunque no se documenta validación en ellas.
- Cabe en GPU consumer: probable en tarjetas con 12 GB o más de VRAM, pero no verificado en la información disponible.
- Opciones de despliegue: script propio `scripts/taptic/deploy/taptic_policy.py` (subcomando `selftest`) y la clase `TapticPolicy` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; planificación a 1,6 s con replanificación cada 3-4 slots (2,5-3 decisiones por segundo). No se debe dejar que un plan se agote.
- Modelo base requerido: `~/models/Qwen3-VL-2B-Instruct` debe estar disponible localmente en la ruta indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento offline (vasos TAPTIC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAPTIC/2026-12-03_glass_haptic_visiondeg | Backbone 2B + encoder táctil | no disponible | 24,7 mm | no disponible | Hugging Face |
| TAPTIC/..._glass_haptic_base | Backbone 2B + encoder táctil | no disponible | no disponible en esta ficha (referencia del estudio) | no disponible | Hugging Face |
| Otros modelos del estudio de tacto TAPTIC | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparación cuantitativa debe realizarse ejecutando ambos modelos sobre las mismas colocaciones de vaso, alternando y con el mismo número de ensayos.

## Limitaciones y advertencias

- Modelo especializado en una única tarea ("Gently grasp the plastic glass and move it to the target spot"); no es un modelo de propósito general y no se debe esperar transferencia a otras tareas sin reentrenamiento.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- El rendimiento offline solo ordena modelos; el éxito real depende del robot, de la colocación del vaso y de las condiciones de iluminación.
- La corrupción de visión se aplicó solo en entrenamiento; en el robot las cámaras funcionan con normalidad, pero el modelo puede comportarse de forma distinta si la oclusión real difiere de la simulada.
- El autotest en una GPU distinta de la L40S puede arrojar diferencias de aproximadamente 1 mm, lo que sigue considerándose válido.
- El wrapper introduce un error medio de 0,9 mm frente a la evaluación offline por procesar una muestra a la vez.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no genera texto libre; su salida son comandos de acción.
- El plan de 1,6 s debe renovarse cada 3-4 slots; dejar que se agote puede provocar comportamientos inseguros en el robot.
- El repositorio no incluye variantes cuantizadas ni formatos alternativos de pesos, lo que limita el despliegue en hardware no soportado por PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-03_glass_haptic_visiondeg
- Modelo de referencia del estudio: `TAPTIC/..._glass_haptic_base` (referenciado en la model card, sin URL directa en la información disponible)
- Rama de código de despliegue: `gcaddeo/taptic-piggybank` (referenciada en la model card)
- Rama de código para ablación táctil: `gcaddeo/taptic-force` (referenciada en la model card)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5, referenciado en la model card)
- Modelo base: `Qwen3-VL-2B-Instruct` (requerido localmente, sin URL en la información disponible)
