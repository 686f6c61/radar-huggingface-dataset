# NOHAPTIC/2026-12-04_cardv2_nohaptic_nowrist

## Resumen

`NOHAPTIC/2026-12-04_cardv2_nohaptic_nowrist` es una política de manipulación robótica (visión-lenguaje-acción) desarrollada por NOHAPTIC, entrenada para ejecutar la instrucción "Take the credit card and insert it in the wallet" (coger la tarjeta de crédito e introducirla en la cartera). No es un modelo de lenguaje generalista, sino un checkpoint de política robótica que combina un backbone vision-language Qwen3-VL-2B-Instruct con un encoder táctil discreto (VQ-VAE) y una rama de fuerza, y que produce planes de movimiento a 1,6 s de horizonte.

La variante `nowrist` se distingue de su modelo hermano `..._cardv2_nohaptic_base` en que la imagen de la cámara de muñeca se enmascara a negro durante el entrenamiento (y el wrapper la enmascara en inferencia), de modo que la política depende únicamente de la cámara de escena, la fuerza en las puntas de los dedos y la pose del brazo. Se entrenó sobre 130 grabaciones de demostración (v2 data), 17 épocas y unos 10.000 pasos, con el código fijado al commit `53b9952` de la rama `gcaddeo/taptic-force` del repositorio T-Rex del IIT.

El modelo es relevante porque documenta de forma explícita la ablación de modalidades (sin cámara de muñeca, sin feedback táctil) sobre una tarea de inserción de precisión, con métricas offline de distancia al movimiento del operador y un self-test reproducible. El repositorio ocupa 8,4 GB y contiene pesos en formato PyTorch (`model.pt`), no safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción sobre backbone Qwen3-VL-2B-Instruct + encoder táctil VQ-VAE (`vq2_v3_k64x2_delta.pt`) + rama de fuerza |
| Parametros totales | No disponible (pesos `model.pt` de 8,4 GB; el backbone declarado es Qwen3-VL-2B-Instruct) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; planifica 1,6 s hacia adelante) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de instrucción en inglés: "Take the credit card and insert it in the wallet.") |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), más `training_args.json`, `stats_data.json`, `config.json`, `processor/` y `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política sigue la receta del modelo `..._cardv2_nohaptic_base` (mismos datos, mismo arranque T4) con un único cambio: la imagen de la cámara de muñeca se sustituye por negro en todas las muestras de entrenamiento. Las entradas efectivas son, por tanto, la cámara de escena, la fuerza en las puntas de los dedos y la pose del brazo. En inferencia, el wrapper del código de despliegue enmascara la imagen de muñeca, aunque el cliente debe seguir enviándola como de costumbre. Requiere la rama de fuerza del código (`gcaddeo/taptic-force`).

El entrenamiento usa las grabaciones completas de la v2 data (130 grabaciones), incluida la fase de liberación con la última acción repetida más allá del final, y conserva los fotogramas alrededor de las pausas de teleoperación del operador. Se ejecutaron 17 épocas, aproximadamente 10.000 pasos, igual que los modelos de piggybank. El checkpoint incluye `stats_data.json` con las estadísticas de normalización que se aplican automáticamente, y el encoder táctil `vq2_v3_k64x2_delta.pt` junto con las estadísticas de fuerza con las que se entrenó la política.

## Capacidades

- Generación de planes de acción robótica a 1,6 s de horizonte temporal, a partir de instrucción en lenguaje natural, imagen de escena, fuerza en puntas de dedos y pose del brazo.
- Ejecución de una tarea concreta de inserción: coger una tarjeta de crédito e introducirla en una cartera.
- Ablación de modalidades controlada por interruptores: `touch_off=True` (entrada táctil a cero) y enmascarado de la cámara de muñeca por el wrapper; cada salida etiqueta `touch_off` / `wrist_off` para registro.
- Operación con feedback táctil (variante TAPTIC) y sin él (NOHAPTIC), con el encoder táctil suministrado en el repo.
- Replanificación continua: 0,26 s por decisión, con recomendación de replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar agotar el plan.
- No soporta tool calling, agentes multi-paso, visión generalista, audio ni capacidades multilingües; es una política especializada, no un asistente conversacional.

## Casos de uso

- Automatización de inserción de tarjetas en carteras o fundas en líneas de empaquetado: la política está entrenada específicamente para esa tarea y planifica 1,6 s hacia adelante, lo que permite ejecutar la inserción con control de fuerza en las puntas de los dedos.
- Estudio de ablación de sensores en robótica: el checkpoint permite medir cuánto pierde la política al prescindir de la cámara de muñeca (`nowrist`) y cuánto depende del tacto (`touch_off`), con métricas offline publicadas (32,6 mm / 36,0 mm de distancia media al movimiento del operador).
- Integración en brazos manipuladores con control de fuerza: requiere la rama `gcaddeo/taptic-force` de T-Rex y el encoder táctil `vq2_v3_k64x2_delta.pt`, y se despliega con `TapticPolicy` cargando el checkpoint y el backbone Qwen3-VL-2B-Instruct.
- Validación reproducible en laboratorio: el repo incluye un self-test con 8 decisiones grabadas de una demostración held-out (`selftest/cardv2_nohaptic_nowrist_selftest.npz`) que en L40S da 0,00 mm y 0,00 grados de diferencia, 0,26 s por decisión y 7,9 GiB de VRAM.
- Recogida de datos comparativos entre políticas: la model card define un protocolo de registro por ensayo (éxito, tipo de fallo, posiciones de tarjeta y cartera, tiempo, y por decisión `slow_ns`, `latency_ms`, `touch_valid`, `commands`) para comparar modelos sobre las mismas colocaciones.
- Investigación en políticas visión-lenguaje-acción con entrada táctil discreta: el uso de un VQ-VAE táctil (`vq2_v3_k64x2_delta.pt`) y de un backbone Qwen3-VL-2B-Instruct permite estudiar la fusión de modalidades discretas y continuas en tareas de contacto.
- Evaluación de robustez a oclusión: al estar entrenado con la cámara de muñeca en negro, el modelo sirve como referencia para escenarios donde la cámara de muñeca no está disponible o se ocluye.

## Benchmarks y rendimiento

Métricas offline publicadas en la model card (distancia media entre el movimiento planificado y el del operador a lo largo del plan de 1,6 s; menor es mejor). Los resultados offline solo ordenan modelos; la decisión final la toma el robot.

| Grabaciones held-out | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Tarjeta con feedback de guante (TAPTIC) | 32,6 mm | 53,6 mm | +3,5 mm | +1,06 / -0,28 mm |
| Tarjeta sin feedback de guante (NOHAPTIC) (tipo propio) | 36,0 mm | 49,3 mm | ±2,2 mm | +0,94 / -0,19 mm |

Comprobaciones en el clúster de entrenamiento (job 8155):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S (origen de las salidas guardadas) | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline, 76 decisiones de 3 demostraciones held-out | 1,7 mm de media (una muestra cada vez en lugar de un lote) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB de memoria GPU medidos en NVIDIA L40S durante el self-test.
- GPU recomendadas: NVIDIA L40S (donde se generaron las salidas de referencia); en otra GPU se espera una diferencia de self-test de ~1 mm.
- Cabe en GPU consumer: no disponible (no se especifica; 7,9 GiB de VRAM es compatible con tarjetas de 12 GB o más, pero no hay confirmación en la información).
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` del repositorio T-Rex (commit `53b9952`, rama `gcaddeo/taptic-force`), con clase `TapticPolicy`; requiere el backbone `~/models/Qwen3-VL-2B-Instruct` y el encoder táctil `vq2_v3_k64x2_delta.pt`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; replanificación recomendada cada 3-4 slots (2,5-3 decisiones por segundo); horizonte de plan de 1,6 s; no dejar que el plan se agote.

## Comparativa con modelos similares

| Modelo | Cámara de muñeca | Feedback táctil | Datos de entrenamiento | Distancia offline (grabación completa) | Licencia |
|---|---|---|---|---|---|
| `..._cardv2_nohaptic_nowrist` (este) | Enmascarada (negra) | Sin guante (NOHAPTIC) | v2, 130 grabaciones | 36,0 mm (NOHAPTIC) / 32,6 mm (TAPTIC) | No disponible |
| `..._cardv2_nohaptic_base` | Activa | Sin guante (NOHAPTIC) | Misma receta, v2 | No disponible en la información | No disponible |
| `..._cardv2_haptic_nowrist` | Enmascarada (negra) | Con guante (TAPTIC) | Misma receta, v2 | No disponible en la información | No disponible |

Los tres modelos comparten receta, datos y arranque T4; difieren en el uso de cámara de muñeca y de feedback táctil. No se dispone de comparación con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Política especializada en una única tarea ("Take the credit card and insert it in the wallet."); no es un modelo generalista y no debe evaluarse como tal.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Dependencia de código fijado: requiere el commit `53b9952` de la rama `gcaddeo/taptic-force`; commits posteriores pueden cambiar el comportamiento. La rama de piggybank no aplica los interruptores de muñeca y tacto de este modelo.
- Requiere la rama de fuerza del código; sin ella el modelo no funciona correctamente.
- El cliente debe seguir enviando la imagen de cámara de muñeca aunque el wrapper la enmascare; no enviarla puede romper la interfaz.
- Riesgo de alucinación en el sentido de planes de movimiento incorrectos: la model card recomienda no dejar que el plan se agote y replanificar cada 3-4 slots.
- Los resultados offline solo ordenan modelos; el rendimiento real depende del robot y de las colocaciones de tarjeta y cartera.
- Diferencias de ~1 mm en el self-test al cambiar de tipo de GPU.
- Enmascarar las cámaras cerca del contacto degrada la distancia offline (+3,5 mm en TAPTIC, ±2,2 mm en NOHAPTIC); desactivar el tacto la degrada en +1,06 / +0,94 mm según el caso.
- No hay datos de sesgos, idiomas adicionales ni cuantizaciones; el backbone Qwen3-VL-2B-Instruct se carga por separado desde una ruta local.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-04_cardv2_nohaptic_nowrist
- Repositorio de código T-Rex (commit fijado `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`): https://github.com/hsp-iit/T-Rex
- Guía de ejecución del modelo: `HOW_TO_RUN.md` (incluida en el repositorio de Hugging Face)
- README de despliegue de referencia (secciones 2-5): `deploy/taptic_piggybank_20261129/README.md` (en el repositorio T-Rex)
- Backbone requerido: Qwen3-VL-2B-Instruct (ruta local `~/models/Qwen3-VL-2B-Instruct`)
