# NOHAPTIC/2026-12-03_glass_nohaptic_nowrist_recovery

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política robótica denominada T-Rex, afinada para una tarea concreta de manipulación: agarrar un vaso de plástico y trasladarlo a un punto objetivo. Lo desarrolla el usuario NOHAPTIC y se apoya en un modelo vision-lenguaje-acción Qwen3-VL-2B-Instruct como base, sobre el que se añade una rama táctil (codificador VQ-VAE de fuerza) y una cabeza de acción que planifica trayectorias. El peso publicado ocupa 8,4 GB y el artefacto principal es `checkpoint/model.pt`, no un conjunto de safetensors estándar.

La relevancia de esta versión, fechada el 3 de diciembre de 2026, es que incorpora grabaciones de recuperación sin retorno háptico (el operador no lleva guante con feedback de fuerza) sobre el conjunto original de demostraciones de `NOHAPTIC/grasp_plastic_glasses`. Esto permite estudiar cómo un modelo aprende a reabrir la mano y reintentar el agarre cuando la primera aproximación falla, y cuánto depende de la señal táctil frente a la visual. La cámara de muñeca está desactivada y el wrapper del código enmascara esa imagen en tiempo de ejecución.

Se trata de material de investigación para el estudio de tacto del autor, con instrucciones de despliegue muy específicas (rama `gcaddeo/taptic-force`, commit `53b9952` o posterior) y métricas offline de distancia entre la trayectoria planificada y la del operador. No es un modelo de propósito general ni se distribuye con una licencia declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T-Rex policy (política viso-táctil sobre base Qwen3-VL-2B-Instruct con codificador táctil VQ-VAE y cabeza de acción) |
| Parametros totales | no disponible (peso `model.pt` de 8,4 GB; el backbone declarado es Qwen3-VL-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), más `touch_encoder/vq2_v3_k64x2_delta.pt` y `selftest/*.npz`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La política se construye sobre Qwen3-VL-2B-Instruct como backbone vision-lenguaje, al que se acopla un codificador táctil VQ-VAE (`vq2_v3_k64x2_delta.pt`, con estadísticas de fuerza asociadas) y una cabeza que produce acciones de robot. El modelo consume la instrucción de tarea en lenguaje natural (`Gently grasp the plastic glass and move it to the target spot.`), imágenes de cámara (con la de muñeca enmascarada por el wrapper) y señales de fuerza de la punta de los dedos, y emite planes de 1,6 s de horizonte. El entrenamiento parte de un modelo previo (T4) y se afina sobre las demostraciones de `NOHAPTIC/grasp_plastic_glasses` más las grabaciones de recuperación añadidas el 3 de diciembre (revisión `8008a34`), contando las de entrenamiento dos veces y manteniendo 37 épocas, es decir, el mismo número de pasos que las variantes sin recuperaciones.

La receta es idéntica a la de `2026-12-03_glass_nohaptic_nowrist`, con la diferencia de las recuperaciones. Se conservan las grabaciones completas (incluida la liberación y la última acción repetida tras el final) y los fotogramas alrededor de las pausas de teleoperación. No se documentan en la información disponible detalles sobre volumen de tokens, composición exacta del dataset ni uso de RLHF o DPO; el pipeline es de imitación supervisada sobre demostraciones. La innovación destacable es la integración de una rama táctil con un codificador discreto (VQ-VAE con 64 códigos por dos niveles, según el nombre del fichero) y la posibilidad de ablacionar el tacto en tiempo de ejecución con `touch_off=True`.

## Capacidades

- Planificación de movimiento de brazo y mano para agarre y traslado de un vaso de plástico, con horizonte de 1,6 s y replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Percepción visual mediante backbone Qwen3-VL, con la cámara de muñeca deliberadamente desactivada y enmascarada por el wrapper.
- Percepción táctil de fuerza en la punta de los dedos a través del codificador VQ-VAE, usada para detectar contacto y decidir si reabrir la mano tras un fallo de agarre.
- Recuperación ante fallos: el modelo puede reabrir la mano y reintentar el agarre cuando la señal táctil indica que no hubo contacto, capacidad reforzada por las grabaciones de recuperación de esta versión.
- Modo de ablación táctil (`touch_off`) que alimenta al modelo las entradas con las que fue entrenado para tacto ausente, útil para estudiar la contribución de la señal de fuerza.
- Seguimiento de instrucciones en lenguaje natural para definir la tarea, aunque limitado a la tarea de agarre del vaso.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general, visión abierta, audio ni modo de razonamiento; el alcance es la política robótica descrita.

## Casos de uso

- Estudio de ablación táctil en manipulación: comparar el rendimiento del modelo con `touch_off=True` frente a `touch_off=False` sobre las mismas colocaciones de vaso permite cuantificar cuánto aporta la señal de fuerza al agarre, usando las métricas de distancia offline y la tasa de reapertura de la mano.
- Investigación en recuperación de agarres fallidos: las grabaciones de recuperación y la métrica de reapertura tras un fallo permiten analizar si la política distingue entre un cierre en falso y un contacto real, un problema central en robótica de manipulación.
- Evaluación comparativa de políticas viso-táctiles: el autor pide ejecutar los modelos de comparación (`..._glass_haptic_nowrist_recovery` y `2026-12-03_glass_nohaptic_nowrist`) sobre las mismas colocaciones y con el mismo número de ensayos, lo que convierte este checkpoint en una pieza de un banco de pruebas controlado.
- Despliegue en robot real con la rama `gcaddeo/taptic-force`: el wrapper aplica los interruptores de cámara de muñeca y tacto, de modo que el modelo puede ejecutarse en un montaje físico con cámara de muñeca anulada y sensor de fuerza en los dedos.
- Reproducción de resultados en clúster: el self-test con `taptic_policy.py selftest` sobre el `.npz` incluido permite verificar que la inferencia coincide con las salidas guardadas (0,00 mm y 0,00 grados en L40S) antes de pasar al robot.
- Docencia y formación en políticas VLA: el par de modelos con y sin recuperaciones, junto con las instrucciones de despliegue y los checksums, sirve como ejemplo reproducible de afinado de un backbone Qwen3-VL-2B para control motriz con señal táctil.
- Auditoría de dependencias y seguridad: el fichero `SHA256SUMS` y `VERSION.txt` permiten verificar la integridad de cada parte antes de desplegar, un requisito habitual en entornos de investigación con hardware físico.

## Benchmarks y rendimiento

Los datos disponibles son métricas offline del propio autor (distancia media en mm entre el plan de 1,6 s y el movimiento del operador; menor es mejor). No son benchmarks estándar de NLP y no deben compararse con MMLU o HumanEval.

| Conjunto de test (held-out) | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off (limpio / enmascarado) |
|---|---|---|---|---|
| Vasos con feedback de guante (TAPTIC) | 39,8 mm | 42,0 mm | +35,8 mm | +0,59 / +0,04 mm |
| Vasos sin feedback de guante (NOHAPTIC, propio tipo) | 35,1 mm | 42,0 mm | +38,6 mm | +0,48 / +0,24 mm |
| Recuperaciones con feedback de guante | 47,8 mm | n/a | +-24,0 mm | +0,15 / +0,12 mm |

Prueba de intercambio táctil (decisiones held-out justo tras el cierre de la mano; solo cambia la fuerza de la punta del dedo en los últimos 0,6 s):

| Conjunto | Decisión | Decisiones | Reapertura, tacto real | Tacto intercambiado | Touch off | Operador | Cambiado por el intercambio |
|---|---|---|---|---|---|---|---|
| glass_off | fallo | 2 (1 grab.) | 0% | 0% | 0% | 0% | 0% |
| glass_off | agarre | 30 (9 grab.) | 13% | 13% | 13% | 0% | 0% |
| glass_on | agarre | 32 (10 grab.) | 0% | 0% | 0% | 0% | 0% |
| rec_off | fallo | 3 (1 grab.) | 0% | 0% | 0% | 67% | 0% |
| rec_off | agarre | 7 (2 grab.) | 14% | 14% | 14% | 14% | 0% |
| rec_on | fallo | 2 (1 grab.) | 0% | 0% | 0% | 100% | 0% |
| rec_on | agarre | 9 (2 grab.) | 33% | 33% | 33% | 33% | 0% |

Comprobaciones en clúster (job 8141): self-test en NVIDIA L40S con resultado PASS (0,00 mm, 0,00 grados, entradas táctiles idénticas, 0,26 s por decisión y 7,9 GiB de memoria GPU); wrapper frente a evaluación offline sobre 21 decisiones de 3 demostraciones held-out con 1,1 mm de diferencia media. En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB de memoria GPU medidas en NVIDIA L40S durante el self-test, con el checkpoint de 8,4 GB en `model.pt` y el backbone Qwen3-VL-2B-Instruct cargado aparte desde `~/models/Qwen3-VL-2B-Instruct`.
- GPU recomendadas: NVIDIA L40S es la plataforma de referencia donde se generaron las salidas guardadas; el autor indica que en otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando, por lo que GPUs de gama profesional con al menos ~8 GiB libres son el objetivo.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el requisito de ~8 GiB de VRAM más el backbone y el codificador táctil sugiere que una RTX 4090 (24 GB) podría alojarlo, pero no hay confirmación en la información disponible.
- Opciones de despliegue: el código propio `scripts/taptic/deploy/taptic_policy.py` de la rama `gcaddeo/taptic-force` (commit `53b9952` o posterior), con la clase `TapticPolicy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplicarían a este formato de pesos.
- Latencia y throughput: 0,26 s por decisión; planificación de 1,6 s por delante; replanificación cada 3-4 slots, lo que equivale a 2,5-3 decisiones por segundo, con la advertencia de no dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Tipo | Recuperaciones | Tacto | Cámara de muñeca | Métrica principal (grabación completa, vasos NOHAPTIC) |
|---|---|---|---|---|---|
| `2026-12-03_glass_nohaptic_nowrist_recovery` (este) | T-Rex sobre Qwen3-VL-2B | Sí | Sin feedback háptico | Desactivada | 35,1 mm |
| `2026-12-03_glass_nohaptic_nowrist` | T-Rex sobre Qwen3-VL-2B | No | Sin feedback háptico | Desactivada | no disponible en la información |
| `..._glass_haptic_nowrist_recovery` | T-Rex sobre Qwen3-VL-2B | Sí | Con feedback háptico | Desactivada | no disponible en la información |

La comparación con modelos de lenguaje de propósito general no aplica: el checkpoint es una política de control motriz de una sola tarea. Los dos modelos de referencia citados por el autor son las alternativas naturales y comparten receta, base y número de pasos; la diferencia es la presencia de recuperaciones y el tipo de demostración táctil. No se dispone de sus cifras offline en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido a una única tarea: agarrar un vaso de plástico y moverlo a un punto objetivo; no es un modelo de propósito general ni admite otras instrucciones.
- Dependencia de una rama de código concreta: requiere la rama `gcaddeo/taptic-force` (commit `53b9952` o posterior); la rama `piggybank` no aplica los interruptores de cámara de muñeca ni de tacto de este modelo.
- Requiere la rama de fuerza del código (`gcaddeo/taptic-force`) y el fichero de codificador táctil `touch_encoder/vq2_v3_k64x2_delta.pt`; usar otro codificador invalida las estadísticas de normalización.
- La cámara de muñeca está desactivada y el wrapper enmascara la imagen en el robot; el modelo fue entrenado en esa condición y no debe esperarse buen rendimiento con la cámara activa.
- Licencia no declarada: no hay información sobre condiciones de uso comercial, redistribución o modificación; tratar como material de investigación sin garantías.
- Riesgo de alucinación en el sentido de planes de acción incorrectos: las métricas offline muestran errores de decenas de milímetros (35,1-47,8 mm en grabación completa) y la política puede cerrar la mano junto al vaso; el autor incluye comprobaciones de seguridad en la sección 5 del README de piggybank que deben respetarse.
- Sesgos y generalización limitados: el conjunto de test es pequeño (por ejemplo, 2-3 decisiones en varios escenarios de fallo) y proviene de los mismos operadores y montaje; los porcentajes de reapertura deben interpretarse con cautela.
- El modelo no lee el tacto en la prueba de intercambio (0% de cambio en todas las filas), lo que sugiere que en estas decisiones la señal táctil no altera el plan; no debe asumirse que el modelo explota el tacto de forma fiable.
- No hay datos de benchmarks estándar, idiomas soportados, cuantizaciones ni formato safetensors; la integración en pipelines ajenos al código del autor requeriría trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-03_glass_nohaptic_nowrist_recovery
- Conjunto de demostraciones base: `NOHAPTIC/grasp_plastic_glasses` (revisión `8008a34`, 20 grabaciones añadidas el 3 de diciembre)
- Modelo de comparación con recuperaciones y feedback háptico: `..._glass_haptic_nowrist_recovery`
- Modelo de comparación sin recuperaciones: `2026-12-03_glass_nohaptic_nowrist`
- Código de despliegue: rama `gcaddeo/taptic-force`, commit `53b9952` o posterior, con `scripts/taptic/deploy/taptic_policy.py` y `deploy/taptic_piggybank_20261129/README.md`
- Backbone vision-lenguaje: Qwen3-VL-2B-Instruct (ruta local `~/models/Qwen3-VL-2B-Instruct`)
- Resultados de la búsqueda web: sin relación con el modelo (noticias en japonés sobre un terremoto y un canal de YouTube); no se han encontrado papers, blogs ni demos adicionales.
