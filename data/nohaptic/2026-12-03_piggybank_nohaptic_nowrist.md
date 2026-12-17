# NOHAPTIC/2026-12-03_piggybank_nohaptic_nowrist

## Resumen

El modelo `NOHAPTIC/2026-12-03_piggybank_nohaptic_nowrist` es una política robótica entrenada para la tarea de inserción de una moneda en una hucha ("Insert the coin into the piggy bank"), desarrollada por el autor NOHAPTIC. No es un modelo de lenguaje generativo al uso, sino un policy checkpoint que combina un backbone de visión-lenguaje (Qwen3-VL-2B-Instruct) con un codificador táctil (VQ-VAE) para planificar trayectorias de manipulación a 1,6 s de horizonte.

La variante `nowrist` se entrenó con la imagen de la cámara de muñeca en negro en todas las muestras de entrenamiento, de modo que la política depende únicamente de la cámara de escena, la fuerza en las yemas y la pose del brazo. El wrapper de despliegue enmascara la imagen de muñeca en tiempo de ejecución, por lo que sigue siendo necesario enviarla. El repo ocupa 8,4 GB e incluye pesos (`model.pt`), estadísticas de normalización, codificador táctil, configuración y un self-test con 8 decisiones grabadas.

Es relevante como ejemplo de política robótica multimodal con ablación controlada de sensores (sin háptica y sin cámara de muñeca), útil para estudiar cuánto aporta cada modalidad en tareas de precisión como la inserción de una moneda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de manipulación multimodal: backbone Qwen3-VL-2B-Instruct + codificador táctil VQ-VAE (`vq2_v3_k64x2_delta.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de planificación: 1,6 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés: "Insert the coin into the piggy bank.") |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), más `training_args.json`, `stats_data.json`, `config.json`, `processor/` y `selftest/*.npz` |
| Tamano del repositorio | 8,4 GB |
| Entrenamiento | 27 épocas, ~10.000 pasos |
| Latencia | ~0,26 s por decisión; 7,9 GiB de VRAM en NVIDIA L40S |

## Arquitectura y entrenamiento

La política se construye sobre el modelo de visión-lenguaje Qwen3-VL-2B-Instruct y añade un codificador táctil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`) que procesa las señales de fuerza de las yemas. La entrada combina cámara de escena, fuerza en las yemas y pose del brazo; en esta variante `nowrist`, la imagen de la cámara de muñeca se sustituye por una imagen en negro en todas las muestras de entrenamiento. El wrapper de despliegue aplica ese enmascarado en tiempo de ejecución.

El entrenamiento usó grabaciones completas (incluido el release, con la última acción repetida más allá del final) y conservó los fotogramas alrededor de las pausas de teleoperación de los operadores. Se entrenó durante 27 épocas y unos 10.000 pasos, el mismo número de pasos que los modelos de vaso y tarjeta. El modelo requiere la rama de fuerza del código (`gcaddeo/taptic-force`, commit `53b9952` de 4 de diciembre de 2026). La política planifica 1,6 s hacia adelante y debe replanificarse cada 3-4 slots (2,5-3 decisiones por segundo).

## Capacidades

- Planificación de trayectorias de manipulación robótica para inserción de moneda en hucha.
- Fusión multimodal de cámara de escena, fuerza en yemas y pose del brazo.
- Codificación táctil mediante VQ-VAE con estadísticas de fuerza propias.
- Modo de ablación `touch_off` para estudios de contribución de la modalidad táctil.
- Enmascarado automático de la cámara de muñeca en el wrapper (`wrist_off`).
- Self-test reproducible con 8 decisiones grabadas de una demostración held-out.
- No es un modelo de propósito general: no se documentan capacidades de generación de texto, código, matemáticas, visión general ni tool calling.

## Casos de uso

- Investigación en manipulación robótica de precisión: la política sirve como baseline para estudiar inserción de moneda con y sin háptica, comparando contra `piggybank_nohaptic_base` y `piggybank_haptic_nowrist`.
- Ablación de sensores en robot real: con `touch_off=True` o `wrist_off` se mide cuánto aporta cada modalidad en la tarea, registrando las banderas en cada decisión.
- Validación de pipelines de despliegue: el self-test con `taptic_policy.py selftest` permite verificar pesos, codificador táctil y normalización antes de llevar la política al robot.
- Estudio de robustez ante oclusión: la variante `nowrist` cuantifica la pérdida al prescindir de la cámara de muñeca (diferencias de ~1,7 mm en cámaras enmascaradas cerca del contacto en las grabaciones NOHAPTIC).
- Recolección de datos comparativos en robot: el modelo está pensado para ejecutarse alternando con los modelos de la comparación sobre las mismas colocaciones de moneda y hucha, registrando éxito, fallo y latencias.
- Integración en bucle de control de alta frecuencia: con 0,26 s por decisión y replanificación cada 2,5-3 decisiones por segundo, encaja en bucles de control que nunca dejan agotar el plan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de evaluación offline que proporciona el autor son:

| Conjunto held-out | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Grabaciones de test con feedback de guante (TAPTIC) | 41,0 mm | 84,3 mm | ±11,4 mm | +1,94 / +0,15 mm |
| Grabaciones de test sin feedback de guante (NOHAPTIC) | 24,6 mm | 31,8 mm | +1,7 mm | +0,69 / +0,48 mm |

Métrica: distancia media entre el movimiento planificado y el del operador a lo largo del plan de 1,6 s (menor es mejor). Los scores offline solo ordenan modelos; la decisión final la toma el robot.

Comprobaciones en cluster de entrenamiento (job 7984):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de VRAM |
| Wrapper frente a evaluación offline (79 decisiones de 3 demostraciones held-out) | 1,3 mm de media |

En otro tipo de GPU se espera una diferencia de self-test de ~1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB en inferencia según la medición del self-test en NVIDIA L40S.
- GPU recomendadas: NVIDIA L40S (donde se validó); en otras GPU se espera ~1 mm de diferencia en el self-test.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; el requisito de ~8 GiB de VRAM sugiere que podría caber en tarjetas de 12-16 GB, pero no está confirmado en la información disponible.
- Despliegue: script `scripts/taptic/deploy/taptic_policy.py` de la rama `gcaddeo/taptic-force` (commit `53b9952`) del repositorio T-Rex; requiere el modelo base Qwen3-VL-2B-Instruct descargado localmente.
- Latencia: ~0,26 s por decisión; throughput de 2,5-3 decisiones por segundo con replanificación cada 3-4 slots.
- Replanificación: horizonte de 1,6 s; nunca dejar que el plan se agote.

## Comparativa con modelos similares

| Modelo | Cámara de muñeca | Háptica | Grabaciones | Distancia media (NOHAPTIC, grabación completa) | Licencia |
|---|---|---|---|---|---|
| `piggybank_nohaptic_nowrist` (este) | No (enmascarada) | No | NOHAPTIC | 24,6 mm | no disponible |
| `piggybank_nohaptic_base` | Sí | No | NOHAPTIC | no disponible | no disponible |
| `piggybank_haptic_nowrist` | No | Sí | TAPTIC | no disponible | no disponible |

Los tres modelos comparten tarea, backbone (Qwen3-VL-2B-Instruct), codificador táctil y número de pasos de entrenamiento (~10.000). La comparativa de rendimiento entre ellos no está publicada en la información disponible; el autor pide ejecutarlos alternando sobre las mismas colocaciones para obtenerla.

## Limitaciones y advertencias

- Es una política específica de tarea y de robot; no es un modelo de lenguaje ni de visión de propósito general.
- Requiere la rama de fuerza del código (`gcaddeo/taptic-force`, commit `53b9952`); la rama de piggybank no aplica los interruptores de muñeca y táctil.
- La imagen de muñeca debe seguir enviándose aunque el wrapper la enmascare; omitirla puede romper el pipeline.
- Entrenado con grabaciones más antiguas que las hápticas (misma salvedad que el base no-háptico).
- Licencia no disponible: no se puede confirmar el uso comercial.
- Los scores offline solo ordenan modelos; el rendimiento real depende del robot y del entorno.
- Riesgo de fallo en inserción: pérdida de agarre, caída de la moneda, choque con el borde de la ranura, empuje excesivo, no soltar o detenerse; el autor pide registrar el tipo de fallo.
- Dependencia de la calibración de fuerza y de las estadísticas de normalización incluidas (`stats_data.json`); usar el codificador táctil del repo, no otro.
- El plan de 1,6 s puede agotarse si no se replanifica cada 3-4 slots.
- No se documentan sesgos ni comportamiento multilingüe porque el modelo no es generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-03_piggybank_nohaptic_nowrist
- Repositorio de código (commit fijado): https://github.com/hsp-iit/T-Rex/tree/53b9952c04a0348c07f1543de879dd4ccedd44fa
- Rama de fuerza: https://github.com/hsp-iit/T-Rex/tree/gcaddeo/taptic-force
- Instrucciones de ejecución: `HOW_TO_RUN.md` dentro del repo de Hugging Face
- README de despliegue referenciado: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
