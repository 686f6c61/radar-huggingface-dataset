# TAPTIC/2026-12-03_glass_haptic_visiondeg

## Resumen

`TAPTIC/2026-12-03_glass_haptic_visiondeg` es un checkpoint de política robótica visuo-táctil publicada por TAPTIC el 3 de diciembre de 2026. No es un modelo de lenguaje generativo, sino una política de manipulación que combina un backbone vision-language Qwen3-VL-2B-Instruct con un codificador táctil (VQ-VAE `vq2_v3_k64x2_delta`) para ejecutar la instrucción "Gently grasp the plastic glass and move it to the target spot". El objetivo es agarrar un vaso de plástico y trasladarlo a una posición objetivo usando visión y fuerza de contacto.

La variante `visiondeg` es idéntica a la receta `glass_haptic_base` (mismos datos, mismo punto de partida T3) con una única modificación: durante el entrenamiento, las imágenes de cámara se corrompen en la mayoría de las muestras cercanas al contacto (0,5 s antes a 1 s después de cualquier fuerza en la yema), mediante ennegrecimiento, desenfoque fuerte u oclusión parcial. La proporción de muestras de contacto corrompidas baja del 80 % al 30 % y se mantiene ahí hasta el final del entrenamiento (25 % de esa tasa fuera de contacto). El propósito es forzar al modelo a depender más del tacto cuando la mano oculta el vaso. En inferencia sobre el robot las cámaras se usan con normalidad: mismas entradas, mismo código y mismos comandos que la referencia.

El checkpoint ocupa 8,4 GB y se distribuye junto a un encoder táctil, ficheros de normalización, configuración y un self-test con 8 decisiones grabadas de una demostración reservada. La planificación mira 1,6 s hacia delante y requiere unos 0,26 s por decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuo-táctil sobre backbone Qwen3-VL-2B-Instruct + encoder táctil VQ-VAE (`vq2_v3_k64x2_delta`) |
| Parametros totales | no disponible (peso `model.pt` de 8,4 GB; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; horizonte de planificación de 1,6 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción en inglés) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) y `vq2_v3_k64x2_delta.pt` para el encoder táctil |

## Arquitectura y entrenamiento

El modelo es una política de imitación para manipulación robótica. Toma como entrada imágenes de cámara, señal táctil (codificada con el VQ-VAE `vq2_v3_k64x2_delta.pt`) y una instrucción en lenguaje natural, y produce comandos de movimiento planificados con un horizonte de 1,6 s. El backbone de percepción y lenguaje es Qwen3-VL-2B-Instruct, cargado desde una ruta local (`~/models/Qwen3-VL-2B-Instruct`). El encoder táctil se distribuye en el propio repositorio y debe usarse el fichero incluido, ya que el modelo fue entrenado con esas estadísticas de fuerza.

El entrenamiento se realizó sobre grabaciones completas de demostraciones de teleoperación (incluida la fase de liberación, con la última acción repetida más allá del final) y con los fotogramas alrededor de las pausas de teleoperación conservados. Se entrenó durante 60 épocas, la receta estándar del estudio de vasos. La innovación específica de esta variante es el currículo de corrupción visual cerca del contacto: se degradan las imágenes en la ventana de contacto con una tasa decreciente (80 % → 30 %), de modo que el modelo aprende a apoyarse en la señal táctil cuando la oclusión de la mano impide ver el vaso. No se documentan datos de RLHF/DPO ni detalles del dataset más allá de las grabaciones propias (TAPTIC, con feedback de guante) y de las grabaciones sin feedback (NOHAPTIC).

## Capacidades

- Planificación de movimiento para agarre y traslado de un vaso de plástico a una posición objetivo.
- Fusión multimodal de visión (cámaras) y tacto (fuerza en yemas codificada con VQ-VAE).
- Condicionamiento por instrucción en lenguaje natural ("Gently grasp the plastic glass and move it to the target spot.").
- Planificación con horizonte de 1,6 s y re-planificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Modo de ablación `touch_off` para ejecutar sin entrada táctil (entradas de tacto ausente equivalentes a las de entrenamiento).
- Salida con marcas `touch_off` / `wrist_off` para registro de decisiones.
- Ejecución de self-test determinista contra decisiones guardadas (0,00 mm y 0,00 grados en L40S).
- No dispone de capacidades de generación de texto libre, código, matemáticas ni visión general fuera del bucle de control robótico.

## Casos de uso

- Manipulación robótica de vasos de plástico en laboratorio: el modelo ejecuta la instrucción de agarre y traslado con planificación de 1,6 s y re-planificación a 2,5-3 Hz, adecuado porque integra visión y fuerza para un objeto deformable y resbaladizo.
- Estudio de ablación táctil: con `touch_off=True` se mide cuánto depende la política del tacto (diferencias de +0,30/+2,40 mm con cámara limpia y +2,40 mm con cámaras enmascaradas en grabaciones con guante), útil para investigar currículos de atención a la fuerza.
- Evaluación comparativa de políticas: el modelo está pensado para compararse con `glass_haptic_base` sobre las mismas colocaciones de vaso, alternando ensayos y registrando éxito, fallo, posiciones y tiempos.
- Investigación en robustez a oclusión visual: la variante `visiondeg` permite estudiar el comportamiento cuando la mano tapa el objeto durante el contacto, con cámaras enmascaradas cerca del contacto como condición de estrés (+51,1 mm de error medio en grabaciones propias).
- Despliegue en brazos robóticos con feedback de guante (TAPTIC) o sin él (NOHAPTIC): el modelo reporta 24,7 mm y 31,2 mm de distancia media de planificación sobre grabaciones reservadas, respectivamente.
- Integración en pipelines de control con código fijado (commit `53b9952` de la rama `gcaddeo/taptic-force`): permite reproducir el self-test y validar la instalación antes de ejecutar en robot, con verificación de checksums SHA256.

## Benchmarks y rendimiento

Los datos disponibles son errores medios de planificación offline (distancia entre el movimiento planificado y el del operador sobre 1,6 s; menor es mejor). Los resultados offline solo ordenan modelos; la evaluación real la decide el robot.

| Grabaciones reservadas | Grabación completa | Liberación | Cámaras enmascaradas cerca del contacto | Touch off (limpio / cámaras enmascaradas) |
|---|---|---|---|---|
| Vasos con feedback de guante (TAPTIC, tipo propio) | 24,7 mm | 28,7 mm | +51,1 mm | +0,30 / +2,40 mm |
| Vasos sin feedback de guante (NOHAPTIC) | 31,2 mm | 36,7 mm | +47,3 mm | +0,44 / +0,86 mm |

Comprobaciones en el clúster de entrenamiento (job 7997):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (27 decisiones de 3 demostraciones reservadas) | 0,9 mm de media (una muestra cada vez en lugar de lote) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU en el self-test con NVIDIA L40S.
- GPU recomendadas: NVIDIA L40S (donde se generaron las salidas guardadas); en otra GPU se espera ~1 mm de diferencia en el self-test.
- Cabe en GPU consumer de gama alta con al menos ~8 GiB de VRAM, aunque no se documentan pruebas en tarjetas consumer concretas.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` del repositorio T-Rex (commit `53b9952`, rama `gcaddeo/taptic-force`), con clase `TapticPolicy`. No se mencionan vLLM, llama.cpp ni Ollama (no aplica a esta política).
- Latencia y throughput: ~0,26 s por decisión; re-planificación cada 3-4 slots (2,5-3 decisiones por segundo); horizonte de planificación de 1,6 s.
- Requiere el backbone Qwen3-VL-2B-Instruct descargado localmente y el encoder táctil `vq2_v3_k64x2_delta.pt` del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento (error medio, grabaciones propias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `2026-12-03_glass_haptic_visiondeg` (este) | no disponible (8,4 GB) | 1,6 s de planificación | 24,7 mm | no disponible | Hugging Face (TAPTIC) |
| `glass_haptic_base` (referencia) | no disponible | 1,6 s de planificación | no disponible en la información proporcionada | no disponible | Hugging Face (TAPTIC) |
| Otras políticas del estudio de vasos | no disponible | no disponible | no disponible | no disponible | Hugging Face (TAPTIC) |

La comparación directa prevista por el autor es con `glass_haptic_base`, ejecutando ambos sobre las mismas colocaciones de vaso, alternando y con el mismo número de ensayos. No se proporcionan resultados numéricos de la referencia en la información disponible.

## Limitaciones y advertencias

- Modelo específico de una única tarea (agarrar y trasladar un vaso de plástico); no generaliza a otras instrucciones ni objetos sin reentrenamiento.
- El código está fijado a un commit concreto (`53b9952` de la rama `gcaddeo/taptic-force`); commits posteriores de la rama pueden cambiar el comportamiento. Es obligatorio hacer checkout por hash.
- Depende de un backbone externo (Qwen3-VL-2B-Instruct) y de un encoder táctil concreto; usar otro encoder o estadísticas de fuerza distintas invalida el modelo.
- El currículo de corrupción visual solo se aplica en entrenamiento; en robot las cámaras se usan con normalidad, por lo que el comportamiento fuera de la ventana de contacto no está específicamente reforzado.
- La evaluación offline solo ordena modelos; el rendimiento real depende del robot, las colocaciones y el entorno. Los errores con cámaras enmascaradas cerca del contacto son grandes (+51,1 mm y +47,3 mm), lo que indica vulnerabilidad a la oclusión visual.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no disponibles; la instrucción está en inglés.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de planificaciones erróneas (agarre fallido, vaso deformado, caída, liberación en lugar incorrecto), que el autor recomienda registrar por ensayo.
- El modelo requiere re-planificación frecuente (cada 3-4 slots) y no debe dejarse agotar el plan; la latencia de 0,26 s por decisión condiciona el bucle de control.
- En otra GPU distinta de la L40S se espera ~1 mm de diferencia en el self-test; no se garantiza paridad exacta.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-03_glass_haptic_visiondeg
- Repositorio de código T-Rex: https://github.com/hsp-iit/T-Rex (commit `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`)
- Instrucciones de ejecución: `HOW_TO_RUN.md` (en el repositorio del modelo)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (en el repositorio T-Rex)
- Self-test incluido: `selftest/glass_haptic_visiondeg_selftest.npz`
- Checksums: `SHA256SUMS` y `VERSION.txt` (en el repositorio del modelo)
