# NOHAPTIC/2026-12-18_glass_nohaptic_smallonly_notouch

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo al uso, sino una política robótica de manipulación (visión-lenguaje-acción) denominada `2026-12-18_glass_nohaptic_smallonly_notouch`, publicada por el usuario NOHAPTIC. La política está construida sobre el modelo base Qwen3-VL-2B-Instruct y se ha ajustado (fine-tuning) exclusivamente con grabaciones de agarre de vasos de plástico pequeños, sin retroalimentación háptica (no haptic) y sin entrada táctil (no touch). Su tarea es ejecutar la instrucción "Gently grasp the plastic glass and move it to the target spot".

El interés de esta publicación es experimental: forma parte de un estudio sobre el papel del sentido del tacto en políticas de manipulación. El modelo sirve como control para medir si una política entrenada solo con vasos pequeños puede sujetar correctamente un vaso grande que nunca vio, decidiendo únicamente a partir de dos imágenes de cámara y la instrucción textual. El repositorio pesa 8,4 GB e incluye los pesos (`model.pt`), el codificador táctil, estadísticas de normalización y un autotest.

No se dispone de información sobre parámetros totales, longitud de contexto, licencia ni idiomas soportados más allá de lo que se deduce del modelo base (Qwen3-VL-2B-Instruct), por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción sobre Qwen3-VL-2B-Instruct (transformer multimodal) con codificador táctil VQ-VAE (`vq2_v3_k64x2_delta.pt`) |
| Parámetros totales | no disponible (el modelo base Qwen3-VL-2B-Instruct tiene aproximadamente 2 000 millones; el dato exacto de esta política no se indica) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`, 8,4 GB) más `training_args.json`, `stats_data.json`, `config.json`, `processor/` y `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política se apoya en Qwen3-VL-2B-Instruct como columna vertebral multimodal y añade una rama de fuerza/tacto mediante un codificador VQ-VAE (`vq2_v3_k64x2_delta.pt`). Aunque el repositorio incluye ese codificador, en este modelo concreto las entradas táctiles se sustituyen por ceros (touch ausente) en todas las muestras de entrenamiento, de modo que la política decide únicamente con las dos imágenes de cámara y la instrucción. El wrapper en el robot inyecta esos ceros automáticamente y cada salida informa de `touch_off: true`.

El entrenamiento se realizó con el conjunto `NOHAPTIC/grasp_plastic_glasses_wobig`, compuesto por 80 grabaciones (66 agarres normales y 14 repeticiones de agarre) tomadas sin retroalimentación de guante por los mismos operadores; 72 se usaron para entrenamiento y 8 quedaron reservadas. La receta, común a los modelos de vaso del estudio, incluye grabaciones completas (con la release y la última acción repetida más allá del final), conservación de los fotogramas alrededor de las pausas de teleoperación, 60 épocas y normalización de acciones calculada a partir de las propias grabaciones de vaso pequeño de este modelo. El vaso grande nunca apareció en los datos de entrenamiento, lo que convierte este modelo en una prueba de generalización de tamaño.

## Capacidades

- Generación de acciones de manipulación robótica (política de agarre y desplazamiento) condicionada a instrucción textual en inglés.
- Planificación a 1,6 s de horizonte, con unas 0,26 s por decisión.
- Percepción visual mediante dos imágenes de cámara (sin entrada táctil efectiva en este modelo).
- Ejecución de la instrucción "Gently grasp the plastic glass and move it to the target spot".
- Modo sin tacto (`touch_off=True`) que alimenta ceros en las entradas táctiles, coherente con el entrenamiento.
- Autotest reproducible mediante `scripts/taptic/deploy/taptic_policy.py selftest`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni razonamiento conversacional.

## Casos de uso

- Estudio experimental de generalización de tamaño: evaluar si una política entrenada solo con vasos pequeños sujeta correctamente un vaso grande, comparando éxito, cierre insuficiente, aplastamiento y liberación.
- Control de ablación sin tacto: usar este modelo frente a `..._glass_nohaptic_smallonly` (misma datos con tacto activo) para aislar el efecto de la entrada táctil.
- Comparación con demostraciones hápticas: contrastar con `..._glass_haptic_smallonly_notouch` para medir el impacto de entrenar con guante frente a sin guante.
- Despliegue en robot con wrapper existente: integrar la política en el pipeline `gcaddeo/taptic-force` (commit `53b9952` o posterior) sin cambios en el lado del robot, ya que el wrapper gestiona los ceros táctiles.
- Validación de reproducibilidad en clúster: ejecutar el autotest y comprobar `SHA256SUMS` antes de desplegar, verificando tolerancias de ~0,00 mm en L40S y ~1 mm en otras GPU.
- Replanificación en bucle cerrado: ejecutar la política a 2,5-3 decisiones por segundo, replanificando cada 3-4 slots para evitar que el plan se agote durante la manipulación.
- Benchmark de referencia para futuros modelos de vaso: servir como línea base sin tacto y sin vaso grande en el estudio de tacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de verificación son del clúster de entrenamiento (job 9417):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,25 s por decisión; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (15 decisiones de 3 demostraciones reservadas) | 0,8 mm de media (una muestra cada vez en lugar de un lote) |
| Otras GPU | Diferencia esperada de ~1 mm en el autotest, sigue pasando |

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU observados en NVIDIA L40S durante el autotest.
- GPU recomendadas: NVIDIA L40S (verificado); se espera funcionamiento en otras GPU con ~1 mm de diferencia en el autotest.
- Cabe en GPU de consumo: no disponible (no se documenta prueba en RTX 4090 u otras consumer; los 7,9 GiB sugieren que podría caber en GPU con 12-16 GB, pero no está confirmado).
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` con la clase `TapticPolicy` del repositorio `gcaddeo/taptic-force` (rama `gcaddeo/taptic-force`, commit `53b9952` o posterior). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,25-0,26 s por decisión; replanificación cada 3-4 slots (2,5-3 decisiones por segundo); planificación a 1,6 s de horizonte.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Tacto | Vaso grande en entrenamiento | Propósito |
|---|---|---|---|---|
| `2026-12-18_glass_nohaptic_smallonly_notouch` (este) | Solo vasos pequeños, sin háptica | Entrada táctil a ceros | No | Control sin tacto |
| `..._glass_nohaptic_smallonly` | Mismos datos, sin háptica | Entrada táctil activa | No | Comparar efecto del tacto |
| `..._glass_haptic_smallonly_notouch` | Demostraciones con háptica | Sin entrada táctil | No | Comparar efecto de háptica en entrenamiento |
| `2026-12-02_glass_nohaptic_base` | Ambos tamaños de vaso | Sin háptica | Sí | Línea base previa |

No se dispone de parámetros totales, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El modelo nunca vio el vaso grande en entrenamiento; su comportamiento en ese caso es una prueba de generalización, no un rendimiento garantizado.
- Las puntuaciones offline son débiles para esta pregunta: los operadores comandaron un cierre similar en ambos tamaños de vaso, por lo que las acciones grabadas apenas difieren entre tamaños.
- Las cámaras también detectan que el vaso es más grande, de modo que un buen resultado por sí solo no demuestra que el tacto sea la causa; la atribución requiere comparaciones con el modo `touch_off` y con el modelo entrenado sin entrada táctil.
- No se documenta licencia, lo que impide confirmar si el uso comercial está permitido.
- Requiere la rama de fuerza del código (`gcaddeo/taptic-force`) y el archivo `touch_encoder/vq2_v3_k64x2_delta.pt`; no es un modelo autónomo fuera de ese pipeline.
- La instrucción de tarea está en inglés y el modelo está especializado en una única tarea de agarre; no es un modelo de propósito general.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no se documentan análisis de sesgo ni de robustez ante variaciones de iluminación, posición o material del vaso.
- En producción hay que registrar `touch_off` y `wrist_off` junto con cada decisión y no dejar que el plan de 1,6 s se agote.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-18_glass_nohaptic_smallonly_notouch
- Repositorio de código: `gcaddeo/taptic-force` (rama `gcaddeo/taptic-force`, commit `53b9952` o posterior)
- Documentación de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Conjunto de datos de entrenamiento: `NOHAPTIC/grasp_plastic_glasses_wobig`
- Modelo base: Qwen3-VL-2B-Instruct
