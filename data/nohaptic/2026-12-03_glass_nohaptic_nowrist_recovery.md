# NOHAPTIC/2026-12-03_glass_nohaptic_nowrist_recovery

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política robótica de manipulación denominada T-Rex, especializada en la tarea de agarrar y desplazar un vaso de plástico. La política parte de la arquitectura T4 y se ha ajustado fino sobre las demostraciones de entrenamiento del conjunto `NOHAPTIC/grasp_plastic_glasses`, incorporando además las 20 grabaciones de recuperación sin retroalimentación háptica añadidas el 3 de diciembre de 2026. El resultado es la variante "no-háptica" del par de recuperación, en la que la cámara de muñeca queda anulada dentro del wrapper de ejecución.

La relevancia del modelo radica en que evalúa de forma controlada el papel del sentido del tacto en el control de contacto: permite ejecutar ablaciones en el robot (desactivando la entrada táctil con `touch_off=True`) y comparar directamente con las variantes háptica y sin recuperaciones. El modelo planifica 1,6 s hacia adelante, requiere unos 0,26 s por decisión y ocupa 7,9 GiB de memoria GPU en NVIDIA L40S durante el autotest.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política robótica T-Rex (base T4) con entrada multimodal de visión y fuerza táctil; no disponible la arquitectura interna detallada |
| Parámetros totales | no disponible (el checkpoint `model.pt` ocupa 8,4 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (horizonte de planificación de 1,6 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico; instrucción en inglés) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) en `checkpoint/`; codificador táctil `vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política se construye sobre T-Rex, con una arquitectura base T4 y un codificador táctil VQ-VAE (`vq2_v3_k64x2_delta.pt`) que codifica las fuerzas de las puntas de los dedos. El entrenamiento utiliza las demostraciones de `NOHAPTIC/grasp_plastic_glasses` (revisión 8008a34, con las 20 grabaciones de recuperación añadidas el 3 de diciembre) más las grabaciones de recuperación sin retroalimentación háptica. Se emplea la misma receta que el modelo `2026-12-03_glass_nohaptic_nowrist`, contando las grabaciones de recuperación dos veces y manteniendo el mismo número de pasos de entrenamiento.

El ajuste se realizó durante 37 épocas, incluyendo en el entrenamiento las grabaciones completas (con la liberación y la última acción repetida más allá del final) y conservando los fotogramas alrededor de las pausas de teleoperación de los operadores. En el robot, el wrapper anula la imagen de la cámara de muñeca, por lo que el modelo opera sin esa entrada visual. El código requerido es el commit `53b9952` de la rama `gcaddeo/taptic-force` del repositorio T-Rex, que aplica los interruptores de muñeca y tacto propios de este modelo.

## Capacidades

- Planificación de trayectorias de manipulación a horizonte de 1,6 s para la tarea "Gently grasp the plastic glass and move it to the target spot".
- Control de agarre basado en fuerza táctil codificada mediante VQ-VAE.
- Recuperación ante fallos de agarre (re-apertura de la mano cuando el tacto indica contacto ausente).
- Operación con la cámara de muñeca desactivada (wrapper `wrist_off`).
- Modo de ablación táctil (`touch_off=True`) para experimentos de estudio del tacto.
- Ejecución en bucle con replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Autotest reproducible mediante `taptic_policy.py selftest` con datos `.npz` de referencia.

## Casos de uso

- Estudio de ablación táctil en robótica: el modelo permite comparar el rendimiento con y sin retroalimentación de fuerza (`touch_off=True`) manteniendo el resto de entradas constantes, lo que aísla la contribución del tacto en el agarre.
- Manipulación de objetos frágiles en entornos de laboratorio: la planificación a 1,6 s y el control de fuerza permiten agarrar vasos de plástico sin aplicar presión excesiva.
- Recuperación de agarres fallidos: el modelo reabre la mano cuando detecta que el cierre se produjo junto al vaso, gracias a las grabaciones de recuperación incluidas en el entrenamiento.
- Evaluación offline reproducible: el archivo `selftest/glass_nohaptic_nowrist_recovery_selftest.npz` contiene 8 decisiones de una demostración reservada con salidas calculadas en el clúster, útil para validar despliegues.
- Integración en pipelines de investigación con T-Rex: el commit fijado `53b9952` y el archivo `HOW_TO_RUN.md` permiten reproducir exactamente el entorno de ejecución.
- Benchmarking comparativo de políticas hápticas frente a no hápticas: el modelo sirve como referencia en la comparativa con `..._glass_haptic_nowrist_recovery` y `2026-12-03_glass_nohaptic_nowrist`.

## Benchmarks y rendimiento

Distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s (menor es mejor; puntuaciones offline que solo ordenan modelos, la decisión final la toma el robot):

| Grabaciones reservadas | Grabación completa | Liberación | Cámaras enmascaradas cerca del contacto | Tacto desactivado |
|---|---|---|---|---|
| Vaso con retroalimentación de guante (TAPTIC) | 39,8 mm | 42,0 mm | +35,8 mm | +0,59 / +0,04 mm |
| Vaso sin retroalimentación de guante (NOHAPTIC) | 35,1 mm | 42,0 mm | +38,6 mm | +0,48 / +0,24 mm |
| Recuperación con retroalimentación de guante | 47,8 mm | n/a | ±24,0 mm | +0,15 / +0,12 mm |

Test de intercambio táctil (decisiones reservadas justo después del cierre de la mano; solo se cambia la fuerza de la punta del dedo en los últimos 0,6 s):

| Conjunto | Decisión | Decisiones | Re-apertura, tacto real | Tacto intercambiado | Tacto desactivado | Operador | Cambiado por el intercambio |
|---|---|---|---|---|---|---|---|
| glass_off | fallo | 2 (1 rec.) | 0% | 0% | 0% | 0% | 0% |
| glass_off | agarre | 30 (9 rec.) | 13% | 13% | 13% | 0% | 0% |
| glass_on | agarre | 32 (10 rec.) | 0% | 0% | 0% | 0% | 0% |
| rec_off | fallo | 3 (1 rec.) | 0% | no disponible | no disponible | no disponible | no disponible |

Comprobaciones en clúster (trabajo 8141): autotest en NVIDIA L40S con resultado PASS (0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de memoria GPU). El wrapper frente a la evaluación offline sobre 21 decisiones de 3 demostraciones reservadas presenta 1,1 mm de diferencia media (una muestra cada vez en lugar de un lote). En otro tipo de GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en NVIDIA L40S durante el autotest.
- GPU recomendadas: NVIDIA L40S (donde se generaron las salidas guardadas); otros tipos de GPU son compatibles con una diferencia de autotest de ~1 mm.
- GPU de consumo: no disponible confirmación explícita; el tamaño de 7,9 GiB sugiere compatibilidad con GPUs de consumo de 12 GB o más, pero no consta verificado.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` del repositorio T-Rex (commit `53b9952`, rama `gcaddeo/taptic-force`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: 0,26 s por decisión; replanificación cada 3-4 slots (2,5-3 decisiones por segundo); nunca dejar que un plan se agote.
- Requisito de modelo base: `Qwen3-VL-2B-Instruct` en `~/models/Qwen3-VL-2B-Instruct`.

## Comparativa con modelos similares

| Modelo | Tipo | Recuperaciones | Tacto | Cámara de muñeca | Licencia |
|---|---|---|---|---|---|
| `2026-12-03_glass_nohaptic_nowrist_recovery` (este) | No háptico | Sí | Desactivado en entrenamiento | Anulada por wrapper | no disponible |
| `..._glass_haptic_nowrist_recovery` | Háptico | Sí | Con retroalimentación de guante | Anulada por wrapper | no disponible |
| `2026-12-03_glass_nohaptic_nowrist` | No háptico | No | Desactivado en entrenamiento | Anulada por wrapper | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a las diferencias de configuración descritas en la model card.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El modelo está especializado en una única tarea (agarrar y mover un vaso de plástico); no es un modelo de propósito general.
- Requiere el código exacto del commit `53b9952` de la rama `gcaddeo/taptic-force`; commits posteriores pueden cambiar el comportamiento.
- La cámara de muñeca queda anulada en el wrapper, por lo que el modelo no puede usar visión de muñeca aunque estuviera disponible.
- El rendimiento offline (distancias de 35,1 a 47,8 mm) solo ordena modelos; la evaluación real la determina el robot.
- Los resultados del test de intercambio táctil muestran que en `glass_off` con agarre la re-apertura es del 13% tanto con tacto real como intercambiado, lo que indica que en ese conjunto el modelo no discrimina el tacto en la decisión de re-apertura.
- La entrada táctil debe proporcionarse con el codificador `vq2_v3_k64x2_delta.pt` exacto; usar otro archivo invalida el entrenamiento.
- No se han publicado datos sobre sesgos, alucinación o comportamiento fuera de la tarea entrenada.
- El modelo necesita el modelo base `Qwen3-VL-2B-Instruct` como dependencia adicional.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-03_glass_nohaptic_nowrist_recovery
- Repositorio T-Rex: https://github.com/hsp-iit/T-Rex
- Commit fijado: `53b9952c04a0348c07f1543de879dd4ccedd44fa` (rama `gcaddeo/taptic-force`)
- Instrucciones de ejecución: `HOW_TO_RUN.md` (incluido en el repositorio)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Conjunto de datos: `NOHAPTIC/grasp_plastic_glasses` (revisión 8008a34)
