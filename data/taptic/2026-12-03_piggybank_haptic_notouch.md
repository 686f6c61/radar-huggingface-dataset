# TAPTIC/2026-12-03_piggybank_haptic_notouch

## Resumen

TAPTIC/2026-12-03_piggybank_haptic_notouch es un checkpoint de política robótica (visuomotor policy) para la tarea de inserción de una moneda en una hucha, desarrollado por TAPTIC y publicado en Hugging Face el 3 de diciembre de 2026. No es un modelo de lenguaje generativo al uso, sino un policy que combina un backbone vision-language Qwen3-VL-2B-Instruct con un encoder táctil (VQ-VAE) y una rama de fuerza para producir comandos de acción en un brazo robótico real. El repositorio ocupa 8,4 GB y contiene los pesos (`model.pt`), el encoder táctil, estadísticas de normalización y un self-test con decisiones grabadas.

La particularidad de esta variante es una ablación experimental: el policy nunca recibió entrada táctil durante el entrenamiento (los canales de fuerza de la yema y su historial se rellenaron con ceros en todas las muestras), y en el robot el wrapper inyecta esos mismos ceros (`touch_off: true`). El objetivo es responder si las demostraciones hápticas mejoran el rendimiento por los datos en sí, sin que la política lea el tacto. Se compara con `..._piggybank_haptic_base` (mismos datos, tacto activo) y `..._piggybank_nohaptic_base` (demostraciones sin háptica, tacto activo).

La relevancia es metodológica: permite aislar el valor de las demostraciones con feedback de fuerza frente al uso real de la señal táctil en el momento de inferencia. El modelo planifica 1,6 s hacia adelante, requiere unos 0,26 s por decisión y está pensado para ejecutarse en GPUs de datacenter (validado en NVIDIA L40S con 7,9 GiB de VRAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy visuomotor sobre backbone Qwen3-VL-2B-Instruct + encoder táctil VQ-VAE (`vq2_v3_k64x2_delta`) + rama de fuerza |
| Parametros totales | no disponible (pesos `model.pt` de 8,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de planificación de 1,6 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción en inglés: "Insert the coin into the piggy bank.") |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), más `training_args.json`, `stats_data.json`, `config.json`, `processor/` y encoder táctil `.pt` |

## Arquitectura y entrenamiento

El modelo sigue la receta de la familia TAPTIC de políticas para manipulación robótica: un backbone vision-language Qwen3-VL-2B-Instruct que recibe observaciones visuales y una instrucción textual, acoplado a un encoder táctil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`) y a una rama de fuerza que consume fuerza en la yema y su historial. La salida es una planificación de movimiento con horizonte de 1,6 s.

El entrenamiento usa las mismas grabaciones que `..._piggybank_haptic_base`: grabaciones completas (incluida la fase de release, repitiendo la última acción más allá del final), con los frames alrededor de las pausas de teleoperación conservados, 16 épocas y aproximadamente 10.000 pasos de entrenamiento (el mismo número que los modelos de vaso y tarjeta). La única diferencia es que en todas las muestras de entrenamiento las entradas táctiles (fuerza actual y historial) se sustituyeron por ceros, es decir, la política no aprendió a leer la señal táctil aunque las demostraciones sí la contuvieran. No se indica en la información disponible si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Generación de comandos de acción para un brazo robótico en una tarea de inserción precisa (moneda en la ranura de una hucha).
- Planificación a 1,6 s de horizonte con re-planificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Condicionamiento por instrucción textual en inglés (`Insert the coin into the piggy bank.`).
- Procesamiento de observaciones visuales de dos cámaras (el modelo se evalúa también con ambas cámaras enmascaradas para medir la pérdida de rendimiento).
- Integración con un encoder táctil VQ-VAE y una rama de fuerza, aunque en esta variante las entradas táctiles se fuerzan a cero (`touch_off: true`).
- Ablación controlada: permite ejecutar en el robot con `touch_off=True` sin cambios en el lado del robot, registrando el flag en cada decisión.
- No dispone de capacidades de generación de texto libre, razonamiento general, código o matemáticas propias; estas residen en el backbone Qwen3-VL-2B-Instruct, no en el policy.

## Casos de uso

- Investigación en aprendizaje por imitación con feedback háptico: usar este checkpoint como brazo de control de la ablación para medir si las demostraciones con fuerza aportan ventaja cuando la política no lee el tacto, comparando directamente con `..._piggybank_haptic_base` y `..._piggybank_nohaptic_base` en el mismo montaje.
- Despliegue en robot real para la tarea de inserción de moneda: el wrapper aplica los interruptores de muñeca y tacto del modelo y el policy planifica 1,6 s hacia adelante con 0,26 s por decisión, adecuado para tareas de precisión con re-planificación a 2,5-3 Hz.
- Validación de reproducibilidad en clúster: el repositorio incluye `selftest/piggybank_haptic_notouch_selftest.npz` con 8 decisiones de una demostración held-out y sus salidas calculadas en el clúster, lo que permite verificar la instalación (0,00 mm y 0,00 grados en L40S) antes de llevar el modelo al robot.
- Estudio de robustez a la oclusión visual: el modelo se evalúa con ambas cámaras enmascaradas cerca del contacto (+29,3 mm en grabaciones con guante, +27,8 mm sin guante), útil para cuantificar cuánto depende de la visión en los momentos de contacto.
- Recolección de datos comparativos en robot: el README pide ejecutar los modelos de la comparación alternando en las mismas posiciones de moneda y hucha y registrar éxito, modo de fallo, posiciones y tiempos, lo que convierte este checkpoint en una pieza de un protocolo experimental reproducible.
- Integración en pipelines de evaluación offline: los pesos y las estadísticas de normalización (`stats_data.json`, usadas automáticamente) permiten puntuar políticas con la métrica de distancia media entre el plan y el movimiento del operador antes de gastar tiempo de robot.

## Benchmarks y rendimiento

Resultados offline publicados en la model card (distancia media entre el plan y el movimiento del operador sobre el plan de 1,6 s; menor es mejor; los scores offline solo ordenan modelos, el robot decide):

| Grabaciones held-out | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Piggybank con feedback de guante (TAPTIC, grabaciones nuevas) | 22,5 mm | 47,1 mm | +29,3 mm | +0,00 / +0,00 mm |
| Piggybank sin feedback de guante (NOHAPTIC) | 22,3 mm | 33,9 mm | +27,8 mm | +0,00 / +0,00 mm |

Comprobaciones en clúster de entrenamiento (job 8044):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (103 decisiones de 3 demostraciones held-out) | 1,3 mm de media (una muestra a la vez en lugar de un batch) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB medidos en NVIDIA L40S con el wrapper y el self-test.
- GPU recomendadas: NVIDIA L40S (validada); se espera comportamiento similar en GPUs de datacenter con al menos 8-10 GiB de VRAM, como A100 o H100, aunque no se han publicado medidas en esas tarjetas.
- Cabe en GPU de consumo de gama alta con 12-16 GiB o más (por ejemplo RTX 4090), pero no se ha validado en la información disponible.
- Opciones de despliegue: el código de referencia es `scripts/taptic/deploy/taptic_policy.py` del repositorio `hsp-iit/T-Rex`, commit `53b9952` de la rama `gcaddeo/taptic-force` (fijado por hash; commits posteriores pueden cambiar el código). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; re-planificación cada 3-4 slots (2,5-3 decisiones por segundo); horizonte de plan de 1,6 s. Nunca debe dejarse que un plan se agote.
- Dependencias adicionales: el modelo requiere el archivo `touch_encoder/vq2_v3_k64x2_delta.pt` y el backbone `Qwen3-VL-2B-Instruct` descargado aparte (por ejemplo en `~/models/Qwen3-VL-2B-Instruct`).

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Entrada táctil en entrenamiento | Entrada táctil en inferencia | Rama de fuerza | Licencia |
|---|---|---|---|---|---|
| `..._piggybank_haptic_notouch` (este) | Demostraciones con feedback háptico | Ceros (nunca vio tacto) | Ceros (`touch_off: true`) | Sí, requerida | no disponible |
| `..._piggybank_haptic_base` | Mismos datos con feedback háptico | Activa | Activa | Sí | no disponible |
| `..._piggybank_nohaptic_base` | Demostraciones sin háptica | Activa | Activa | Sí | no disponible |

Los tres comparten receta de entrenamiento (16 épocas, ~10.000 pasos, grabaciones completas con release y frames de pausas de teleoperación conservados) y backbone Qwen3-VL-2B-Instruct. La diferencia entre ellos es únicamente el tratamiento de la señal táctil, lo que los convierte en un trío de ablación directo. No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un policy entrenado con teleoperación humana, hereda la distribución de posiciones de moneda y hucha y el estilo de movimiento de los operadores.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de planificar movimientos incorrectos cuando la observación se sale de la distribución de entrenamiento; el README advierte de no dejar nunca que un plan se agote y de re-planificar cada 3-4 slots.
- Limitaciones de contexto o idioma: la instrucción está en inglés y es fija para la tarea; no se documentan otros idiomas ni otras tareas.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveat de producción: el modelo necesita la rama de fuerza del código (`gcaddeo/taptic-force`), no la rama estándar de piggybank; el commit está fijado por hash y commits posteriores pueden romper la compatibilidad.
- El checkpoint depende de un backbone externo (`Qwen3-VL-2B-Instruct`) que debe descargarse por separado; no es autocontenido.
- Los scores offline solo sirven para ordenar modelos; la validación real requiere ejecución en robot.
- El self-test puede diferir en torno a 1 mm en GPUs distintas de la L40S.
- En el repositorio se incluyen checksums (`SHA256SUMS`) y `VERSION.txt`; conviene verificarlos tras copiar los archivos.
- Los resultados de las cámaras enmascaradas (+29,3 mm y +27,8 mm) indican una dependencia notable de la visión cerca del contacto, aunque en esta variante la señal táctil no compensa esa pérdida porque está anulada.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-03_piggybank_haptic_notouch
- Repositorio de código: https://github.com/hsp-iit/T-Rex (commit `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`)
- Instrucciones de ejecución del modelo: `HOW_TO_RUN.md` dentro del repositorio de Hugging Face
- Documentación de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5) en el repositorio de código
- Modelos de comparación: `TAPTIC/..._piggybank_haptic_base` y `TAPTIC/..._piggybank_nohaptic_base` (mismo autor en Hugging Face; rutas exactas no disponibles en la información proporcionada)
