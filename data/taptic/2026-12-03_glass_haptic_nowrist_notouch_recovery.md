# TAPTIC/2026-12-03_glass_haptic_nowrist_notouch_recovery

## Resumen

TAPTIC/2026-12-03_glass_haptic_nowrist_notouch_recovery es un checkpoint de política robótica (visuomotor policy) para el control de un brazo robótico con mano articulada, entrenado para la tarea "Gently grasp the plastic glass and move it to the target spot". Lo publica el grupo TAPTIC y forma parte de un estudio de ablación sobre el uso de retroalimentación táctil (haptic) en manipulación robótica. El modelo se construye sobre un backbone visual-lenguaje Qwen3-VL-2B-Instruct y produce planes de movimiento con un horizonte de 1,6 s.

La particularidad de esta variante es que la política nunca recibió entrada táctil durante el entrenamiento: sus entradas de tacto fueron siempre los ceros de "tacto ausente". Además, la cámara de muñeca está desactivada (wrist camera off), de modo que el modelo solo puede detectar un fallo de agarre a través de la cámara de escena. Se compara directamente con la variante `..._glass_haptic_nowrist_recovery`, idéntica pero con tacto activo, para medir cuánto aporta la señal táctil en el agarre de un vaso de plástico.

El repositorio pesa 8,4 GB e incluye los pesos (`model.pt`), el encoder táctil, estadísticas de normalización, configuración del procesador y un self-test con 8 decisiones grabadas de una demostración reservada. No es un modelo de lenguaje generalista: es un artefacto de investigación para despliegue en robot, con código de inferencia fijado a un commit concreto del repositorio T-Rex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora sobre backbone VLM Qwen3-VL-2B-Instruct, con encoder táctil VQ-VAE (`vq2_v3_k64x2_delta.pt`) y rama de fuerza |
| Parametros totales | No disponible (el repo pesa 8,4 GB; el backbone es Qwen3-VL-2B-Instruct, ~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`), más `training_args.json`, `stats_data.json`, `config.json` y carpeta `processor/` |

## Arquitectura y entrenamiento

La política combina un modelo de visión-lenguaje Qwen3-VL-2B-Instruct como backbone con un encoder táctil discreto basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`, con 64 códigos por dos niveles) y una rama de fuerza. El modelo recibe la instrucción de tarea en texto, imágenes de la cámara de escena (la cámara de muñeca está desactivada en esta variante) y, en el caso de las variantes con tacto, la señal táctil; en esta variante concreta, las entradas táctiles son siempre ceros durante el entrenamiento.

El entrenamiento usa las mismas demostraciones que la variante con tacto: las demostraciones de `TAPTIC/grasp_plastic_glasses` más las grabaciones de recuperación añadidas el 3 de diciembre (revisión `92cf66e`, 20 grabaciones, inicio T3, cámara de muñeca apagada). Se entrenó durante 34 épocas, con el mismo número de pasos que los modelos de vaso sin recuperaciones. Las grabaciones completas están en el entrenamiento (incluida la fase de release, con la última acción repetida más allá del final) y se conservan los fotogramas alrededor de las pausas de teleoperación de los operadores. No se indica en la información disponible si hubo RLHF, DPO ni qué composición exacta tiene el dataset más allá de lo citado.

La inferencia planifica 1,6 s hacia adelante y requiere unos 0,26 s por decisión. La recomendación del autor es replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que un plan se agote. El wrapper de despliegue (rama `gcaddeo/taptic-force` del repo T-Rex) aplica automáticamente los interruptores de muñeca y tacto; en el robot, el wrapper alimenta los ceros de tacto y la imagen negra de muñeca, sin cambios en el lado del robot.

## Capacidades

- Generación de planes de movimiento robótico de 1,6 s a partir de instrucción en lenguaje natural, imagen de escena y (en esta variante, ceros) entrada táctil.
- Control visuomotor para agarre y traslado de objetos (vaso de plástico) con mano articulada.
- Detección de fallo de agarre únicamente mediante la cámara de escena, al no disponer de señal táctil.
- Soporte de modo `touch_off` y `wrist_off` en el wrapper, que registra en cada salida si el tacto y la muñeca estaban desactivados.
- Ejecución de recuperaciones (reintentos de agarre) aprendidas de las grabaciones de recuperación incluidas en el entrenamiento.
- No dispone de capacidades de visión generalista, audio, tool calling, agentes multi-paso ni multilingüismo más allá de la instrucción en inglés de la tarea.

## Casos de uso

- Estudio de ablación táctil en manipulación robótica: ejecutar esta variante y la variante con tacto sobre las mismas colocaciones de vaso para cuantificar cuánto aporta la señal háptica al agarre y a la recuperación tras un fallo.
- Control de agarre de vasos de plástico en un banco de pruebas de laboratorio: la política planifica 1,6 s y se replanifica cada 3-4 slots, lo que permite ejecutar la tarea "Gently grasp the plastic glass and move it to the target spot" con la mano articulada del robot.
- Validación de despliegue en robot con cámara de muñeca averiada o no disponible: al estar entrenada con muñeca apagada y tacto ausente, esta variante sirve como referencia para escenarios donde solo hay cámara de escena.
- Reproducción de experimentos con código fijado: el commit `53b9952` de la rama `gcaddeo/taptic-force` y el self-test incluido permiten verificar que la inferencia coincide con las salidas guardadas (0,00 mm y 0,00 grados en L40S).
- Benchmark interno de políticas de manipulación: las métricas offline de distancia media entre plan y movimiento del operador (31,1 mm en test con guante, 41,1 mm sin guante, 55,1 mm en recuperación) permiten clasificar modelos antes de llevarlos al robot.
- Análisis de sensibilidad a la oclusión: la métrica de "cámaras enmascaradas cerca del contacto" (+40,0 mm en el conjunto con guante, +26,6 mm sin guante, +57,6 mm en recuperación) sirve para estudiar cuánto pierde el modelo cuando no ve el contacto.
- Integración en pipelines de investigación con T-Rex: el wrapper `TapticPolicy` acepta `caption`, `vqvae` y `model_path`, y expone `touch_off` para ejecutar la ablación en robot sin cambiar el lado del robot.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (distancia media en mm entre el plan y el movimiento del operador sobre 1,6 s; menor es mejor; las puntuaciones offline solo ordenan modelos, el robot decide):

| Conjunto reservado | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Test con guante (TAPTIC) | 31,1 mm | 42,0 mm | +40,0 mm | +0,00 / +0,00 mm |
| Test sin guante (NOHAPTIC) | 41,1 mm | 42,8 mm | +26,6 mm | +0,00 / +0,00 mm |
| Test de recuperación sin guante | 55,1 mm | n/a | +57,6 mm | +0,00 / +0,00 mm |

Verificación en clúster de entrenamiento (job 8142):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper vs evaluación offline (27 decisiones de 3 demostraciones reservadas) | 1,0 mm de media (una muestra cada vez en lugar de un lote) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando. El test de intercambio de tacto (touch-swap) aparece parcialmente en la información disponible: en `glass_off`, con decisión "miss" y 2 decisiones (1 grabación), el porcentaje de reapertura es 0% en las columnas mostradas; el resto de la tabla está truncado en la información proporcionada.

## Requisitos de hardware

- Memoria GPU: 7,9 GiB en NVIDIA L40S según el self-test del autor.
- GPU recomendadas: NVIDIA L40S (donde se validó); no se especifican otras, aunque por el tamaño (backbone Qwen3-VL-2B-Instruct más encoder táctil y rama de fuerza) debería caber en GPUs con al menos 8-12 GB de VRAM.
- GPU de consumo: no confirmado en la información disponible; por el consumo de 7,9 GiB podría encajar en RTX 4090 (24 GB) y posiblemente en RTX 3090, pero el autor no lo ha verificado.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante el script `scripts/taptic/deploy/taptic_policy.py` y la clase `TapticPolicy` del repositorio T-Rex, rama `gcaddeo/taptic-force`, commit `53b9952`.
- Latencia: 0,26 s por decisión; 2,5-3 decisiones por segundo con replanificación cada 3-4 slots; horizonte de plan de 1,6 s.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Datos de tacto | Cámara de muñeca | Recuperaciones | Distancia test con guante | Licencia |
|---|---|---|---|---|---|
| `..._glass_haptic_nowrist_notouch_recovery` (este) | No (ceros) | Apagada | Sí | 31,1 mm | No disponible |
| `..._glass_haptic_nowrist_recovery` | Sí | Apagada | Sí | No disponible en la información | No disponible |
| Modelos de vaso sin recuperaciones | No disponible | No disponible | No | No disponible | No disponible |

La comparativa directa propuesta por el autor es con `..._glass_haptic_nowrist_recovery` (mismos datos pero con tacto), ejecutando ambos sobre las mismas colocaciones. No se dispone de datos de benchmarks de las otras variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo nunca ha recibido señal táctil real: no puede detectar un fallo de agarre por fuerza, solo por la cámara de escena. Si el modelo con tacto reagarra tras un fallo y este no, el reintento depende exclusivamente de la visión.
- La cámara de muñeca está desactivada; en el robot el wrapper debe alimentar la imagen negra de muñeca y los ceros de tacto, o el modelo recibirá entradas fuera de distribución.
- Requiere la rama `gcaddeo/taptic-force` del repositorio T-Rex en el commit `53b9952`; la rama de piggybank no aplica los interruptores de muñeca y tacto de este modelo.
- El código de la rama puede cambiar en commits posteriores; hay que fijar el hash para reproducir.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están disponibles; la instrucción de tarea está en inglés.
- Las métricas offline solo ordenan modelos y no garantizan el rendimiento en robot; el autor indica explícitamente que el robot decide.
- La distancia en el conjunto de recuperación sin guante (55,1 mm) es notablemente peor que en los conjuntos de agarre normales, y el enmascarado de cámaras cerca del contacto degrada fuertemente el rendimiento (+57,6 mm en recuperación).
- No se han publicado datos de sesgos, alucinación ni comportamiento fuera de la tarea de agarre de vaso; el modelo está especializado en una única instrucción.
- El self-test puede diferir en torno a 1 mm en GPUs distintas de la L40S.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-03_glass_haptic_nowrist_notouch_recovery
- Repositorio de código T-Rex (commit fijado `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`): https://github.com/hsp-iit/T-Rex
- Instrucciones de ejecución del modelo: `HOW_TO_RUN.md` dentro del repositorio de Hugging Face
- README de despliegue de referencia (secciones 2-5): `deploy/taptic_piggybank_20261129/README.md` en el repositorio T-Rex
- Dataset de demostraciones: `TAPTIC/grasp_plastic_glasses` (revisión `92cf66e` para las 20 grabaciones de recuperación añadidas el 3 de diciembre)
