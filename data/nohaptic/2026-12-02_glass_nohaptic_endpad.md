# NOHAPTIC/2026-12-02_glass_nohaptic_endpad

## Resumen

`NOHAPTIC/2026-12-02_glass_nohaptic_endpad` es un checkpoint de política robótica (visión-lenguaje-acción) desarrollado por el grupo NOHAPTIC y construido sobre el framework T-Rex del Istituto Italiano di Tecnologia (hsp-iit). No es un modelo de lenguaje generalista, sino un modelo de control para un brazo robótico con mano diestra XHand: recibe observaciones visuales, la instrucción textual `Gently grasp the plastic glass and move it to the target spot.` y las fuerzas de las yemas de los dedos, y produce comandos de acción con un horizonte de planificación de 1,6 s.

El modelo está afinado sobre 90 demostraciones de entrenamiento del dataset `NOHAPTIC/grasp_plastic_glasses`, grabadas por los mismos operadores sin retroalimentación de guante háptico. Parte de un modelo base entrenado a medias con datos sin retroalimentación (T4). La etiqueta "no-haptic" describe únicamente cómo se grabaron las demostraciones: la política consume exactamente las mismas entradas que su modelo gemelo háptico, incluida la fuerza de las yemas del XHand. Su pareja de comparación es `2026-12-02_glass_haptic_endpad`.

La relevancia de esta versión frente a la probada el 1 de diciembre (checkpoint `checkpoint-59-4320`, T1) es que ahora entrena con grabaciones completas, incluida la fase de liberación del objeto; antes nunca veía la apertura de la mano. El repositorio ocupa 8,4 GB y el peso principal es `checkpoint/model.pt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (T-Rex) con encoder táctil VQ-VAE; backbone multimodal Qwen3-VL-2B-Instruct |
| Parametros totales | no disponible (peso `model.pt` de 8,4 GB; el backbone declarado es Qwen3-VL-2B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en `model.pt` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), más encoder táctil `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política sigue el diseño T-Rex: un backbone de visión-lenguaje (Qwen3-VL-2B-Instruct) que condiciona la generación de acciones sobre la observación visual y la instrucción textual, combinado con un encoder táctil discreto (VQ-VAE `vq2_v3_k64x2_delta.pt`) que codifica las señales de fuerza de las yemas del XHand. El checkpoint incluye `stats_data.json` para la normalización automática de acciones, `config.json`, `training_args.json` y un `processor/`. El horizonte de planificación es de 1,6 s por decisión.

El entrenamiento se realizó sobre las 90 demostraciones de `NOHAPTIC/grasp_plastic_glasses`, grabadas sin retroalimentación de guante, partiendo de un modelo base T4 entrenado con datos sin feedback. Respecto a la versión T1, esta versión entrena con las grabaciones completas, incluyendo la liberación; más allá del final de una grabación se repite la última acción, como en el T-Rex original. Queda pendiente la corrección de las pausas de teleoperación, anunciada para el siguiente par de modelos. No se documenta el número total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación: agarre suave de un vaso de plástico y traslado a una posición objetivo.
- Planificación de acciones con horizonte de 1,6 s y replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Condicionamiento por instrucción textual en inglés (`Gently grasp the plastic glass and move it to the target spot.`).
- Fusión multimodal: observación visual, instrucción de lenguaje y señal táctil de fuerza de las yemas del XHand.
- Ejecución de la fase de liberación del objeto (novedad de esta versión frente a T1).
- Autotest reproducible con 8 decisiones grabadas de una demostración reservada (`selftest/glass_nohaptic_endpad_selftest.npz`).
- No dispone de tool calling, modo de razonamiento extendido, visión generalista ni capacidades de audio.

## Casos de uso

- Comparación controlada háptico frente a no háptico: ejecutar este modelo y su pareja `2026-12-02_glass_haptic_endpad` alternando sobre las mismas colocaciones de vaso y el mismo número de ensayos, registrando éxito, tipo de fallo y posiciones, para decidir si la retroalimentación de guante aporta valor real en la política.
- Manipulación de objetos frágiles en laboratorio: el modelo está entrenado específicamente para un agarre suave de vaso de plástico, por lo que sirve como banco de pruebas de estrategias de fuerza controlada antes de trasladarlas a objetos más delicados.
- Validación de despliegue en robot real: el autotest con `taptic_policy.py selftest` permite verificar que los pesos, el encoder táctil y el entorno de ejecución reproducen las salidas guardadas (0,00 mm y 0,00° en L40S) antes de mover hardware.
- Investigación en políticas visión-lenguaje-acción: sirve como checkpoint de referencia para estudiar el efecto del entrenamiento con grabaciones completas (incluida la liberación) frente a checkpoints truncados como T1.
- Recolección de datos de fallo para reentrenamiento: el protocolo del autor pide registrar por ensayo el modo de fallo (agarre fallido, vaso deformado, deslizamiento, no liberado, liberación en lugar incorrecto, vacilación) y por decisión `slow_ns`, `latency_ms`, `touch_valid` y `commands`.
- Integración en pipelines de evaluación offline: la métrica de error offline (distancia media entre la trayectoria planificada y la del operador en 1,6 s) permite clasificar checkpoints candidatos antes de gastar tiempo de robot.
- Diagnóstico de uso de la modalidad táctil: comparar el error offline con la entrada táctil activada y desactivada (diferencia de 0,2 mm en general y 0,4 mm en grabaciones con feedback) para cuantificar cuánto depende la política de la señal de fuerza.

## Benchmarks y rendimiento

| Metrica | Este modelo (no háptico) | Pareja (háptico) |
|---|---|---|
| Error offline en 10 grabaciones con feedback de guante | 30,8 mm | 22,4 mm |
| Error offline en 10 grabaciones sin feedback de guante | 27,7 mm | 33,7 mm |
| Efecto de desactivar la entrada táctil | 0,2 mm (0,4 mm en grabaciones con feedback) | no disponible |

| Comprobacion en cluster | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00°, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (21 decisiones de 3 demostraciones reservadas) | 0,9 mm de media (redondeo por ejecutar una muestra cada vez en lugar de en lote) |
| Diferencia esperada en otro tipo de GPU | aproximadamente 1 mm, sigue pasando el autotest |

El error offline mide la distancia media entre el movimiento planificado y el del operador a lo largo del plan de 1,6 s (menor es mejor) y solo sirve para ordenar modelos. Cada modelo gana en grabaciones de su propio tipo, por lo que la comparación definitiva requiere prueba en robot. La fase de liberación no está incluida en estas cifras porque la evaluación offline sigue omitiendo los últimos 3,2 s de cada grabación.

## Requisitos de hardware

- Memoria GPU: 7,9 GiB medidos en el autotest sobre NVIDIA L40S, con el backbone Qwen3-VL-2B-Instruct y el encoder táctil cargados.
- GPU recomendadas: NVIDIA L40S (entorno de referencia del autor). No se documentan otras GPU concretas; el autor indica que en otro tipo de GPU el autotest puede diferir unos 1 mm y sigue pasando.
- GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090 ni similares, aunque 7,9 GiB deja margen teórico en tarjetas de 12-16 GB.
- Despliegue: script propio `scripts/taptic/deploy/taptic_policy.py` del repositorio hsp-iit/T-Rex, rama `gcaddeo/taptic-force`, commit fijado `53b9952c04a0348c07f1543de879dd4ccedd44fa`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,26 s por decisión. Replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que el plan se agote; a 1 decisión por segundo falla por diseño.
- Verificación de integridad: `sha256sum -c SHA256SUMS` tras copiar el directorio.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Error offline (feedback) | Error offline (sin feedback) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `2026-12-02_glass_nohaptic_endpad` (este) | Política T-Rex sobre Qwen3-VL-2B | 90 demos sin feedback, grabaciones completas | 30,8 mm | 27,7 mm | no disponible | Hugging Face, repo de 8,4 GB |
| `2026-12-02_glass_haptic_endpad` | Política T-Rex sobre Qwen3-VL-2B | Misma receta con grabaciones con feedback | 22,4 mm | 33,7 mm | no disponible | Hugging Face |
| Checkpoint T1 `checkpoint-59-4320` (glass, 1 dic) | Política T-Rex sobre Qwen3-VL-2B | Sin los últimos 3,2 s de cada grabación | no disponible | no disponible | no disponible | Versión anterior citada en la model card |

No se han publicado comparaciones con modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- Modelo de propósito muy específico: entrenado para un único objeto (vaso de plástico) y una única instrucción; no es un modelo de lenguaje ni un agente generalista.
- Licencia no declarada: no hay información sobre condiciones de uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- La evaluación offline no cubre la liberación: omite los últimos 3,2 s de cada grabación, por lo que solo la prueba en robot confirma que la mano abre correctamente.
- Dependencia de tiempos estrictos: a 1 decisión por segundo falla por diseño; requiere 2,5-3 decisiones por segundo y no dejar agotar el plan de 1,6 s.
- Uso táctil marginal: desactivar la entrada de fuerza cambia el error offline solo 0,2 mm, lo que sugiere que la política apenas explota la señal táctil.
- Pausas de teleoperación no corregidas: el arreglo está anunciado para el siguiente par de modelos.
- Riesgo de sobreajuste a los operadores y condiciones de grabación: las 90 demostraciones provienen de los mismos operadores; no hay datos de generalización a otras manos, objetos o entornos.
- Dependencia de código externo fijado a un commit concreto (`53b9952`): commits posteriores de la rama pueden romper la reproducibilidad.
- Sin datos de sesgo, alucinación o cobertura lingüística: no aplican métricas de modelos de lenguaje y no se han publicado análisis al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-02_glass_nohaptic_endpad
- Modelo pareja háptico: https://huggingface.co/NOHAPTIC/2026-12-02_glass_haptic_endpad
- Dataset de demostraciones: https://huggingface.co/datasets/NOHAPTIC/grasp_plastic_glasses
- Repositorio T-Rex: https://github.com/hsp-iit/T-Rex (commit `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`)
- Guía de despliegue del modelo piggybank: `deploy/taptic_piggybank_20261129/README.md` en la rama `gcaddeo/taptic-piggybank` del repositorio T-Rex
- Backbone declarado: Qwen3-VL-2B-Instruct
