# Noctis12138/turbovla-rokae-3task-ego-clean

## Resumen
`turbovla-rokae-3task-ego-clean` (código de experimento `A1`) es un checkpoint de política robótica de tipo Vision-Language-Action (VLA) desarrollado por el usuario Noctis12138 dentro de la familia TurboVLA v3. Está entrenado para tres tareas bimanuales concretas sobre un robot Rokae: abrir un cajón y colocar un bloque, intercambiar bloques entre dos alturas y colocar una taza y un cepillo de dientes en una estantería amarilla. El modelo consume tres imágenes RGB (cámara frontal y dos cámaras de muñeca) más un vector de estado del robot de 16 dimensiones, y produce comandos de pose absoluta de efector final a 30 Hz.

Su relevancia no está en la arquitectura (TurboVLA v3, ya publicada en el repositorio `turbovla-rokae-toothbrush`), sino en el diseño experimental: forma parte de un conjunto de cinco checkpoints entrenados con idéntica configuración salvo el tratamiento de datos egocéntricos (Aria) usados en coentrenamiento. `A1` incorpora datos ego "limpios" con las acciones humanas ralentizadas de forma uniforme por un factor 2, frente a la línea base solo-robot (`R3`), las variantes con ruido calibrado con HaWoR (`N050`, `N100`) y la variante con调速 por fases (`S1`).

El checkpoint distribuido es `turbovla_step_6000.pth` (unos 1,8 GB), resultado de 6000 actualizaciones de parámetros con batch global 72 (48 de robot + 24 de ego). No se publican datos sobre número de parámetros totales, longitud de contexto ni benchmarks cerrados.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (TurboVLA v3): DINOv3-L/16 como encoder visual, BERT como encoder de texto, capas de fusión inicializadas desde GroundingDINO, cabeza de acción ActionMap bimanual |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en sentido estricto: entrada visual + prompt) |
| Tipos de cuantización | no disponible (checkpoint en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (los prompts de tarea están en inglés) |
| Licencia | other; restringida a uso exclusivamente no comercial de investigación |
| Formato de pesos | `.pth` (PyTorch, checkpoint de inferencia con modelo, configuración y estadísticas de normalización, ~1,8 GB) |

## Arquitectura y entrenamiento
TurboVLA v3 combina un encoder visual DINOv3-L/16 (entrenado, no congelado) con un encoder de texto BERT y capas de fusión inicializadas desde GroundingDINO, más una cabeza de acción bimanual denominada ActionMap. La política recibe tres vistas RGB junto con un `robot_state16` (`[L xyz, L quat xyzw, L grip, R xyz, R quat xyzw, R grip]`, en coordenadas base de cada brazo, en metros y con apertura de pinza en rango 0..1) y devuelve una matriz `[50, 16]` de comandos absolutos de pose de efector final a 30 Hz. Las acciones se normalizan por paso de predicción con cuantiles 0,001/0,999 y se aplica filtrado de pinza mediante `GripperHysteresis`.

El entrenamiento usó 6000 actualizaciones de parámetros con batch global 72 (48 muestras de robot y 24 de ego), learning rate 5e-5 con warmup lineal de 300 pasos y posteriormente constante, weight decay 1e-10 y semilla 7, ejecutado con paralelismo de datos en varias A5000. Los datos robóticos provienen del conjunto `rokae_bimanual_6task`, restringido a tres tareas (`dual_arm_drawer_block_place`, `dual_arm_cross_layer_swap`, `dual_arm_toothbrush_in_cup_to_yellow_shelf`). Los datos ego proceden de gafas Aria con conversión de mano a efector final; se usan únicamente para supervisar la posición xyz de ambos efectores, no la rotación ni la pinza. En `A1` la velocidad de las acciones ego se reduce uniformemente por un factor 2. No se describe en la información disponible si el entrenamiento real del extremo se realizó con una fase de RLHF o DPO (probablemente no aplica dado el dominio).

## Capacidades
- Política de manipulación robótica bimanual en bucle cerrado a 30 Hz, con predicción de 50 pasos por inferencia.
- Consume tres cámaras RGB simultáneamente (frontal + muñeca izquierda + muñeca derecha).
- Acepta un prompt textual que describe la tarea, aunque el soporte se limita a los tres comandos literales documentados.
- Salida de pose absoluta de efector final por brazo y apertura de pinza, con filtrado de histéresis para evitar chattering.
- Soporte de despliegue real sobre el robot Rokae mediante el paquete `deploy/`.
- Modo de autocomprobación offline sin robot mediante `tools_selftest.py`.
- Interfaz Python directa (`RokaePolicy(...).predict(...)`) con salida `[50, 16]`.
- No se describen capacidades de voz, visión generalista fuera de las tres cámaras ni tool calling/function calling visual.

## Casos de uso
- **Automatización de laboratorio bimanual con Rokae**: el modelo ya incorpora tres tareas completas de pick-and-place bimanual (drawer, cross-layer swap, toothbrush) y un paquete de despliegue que carga automáticamente el checkpoint de mayor paso. Sirve para reproducir directamente el protocolo en un banco robotizado con cámara cenital y dos cámaras de muñeca.
- **Línea base para experimentos de coentrenamiento con datos humanos**: al formar parte de una familia de cinco checkpoints con idéntica configuración salvo la variante de ego, `A1` se usa como condición "ego limpio" en estudios comparativos de coentrenamiento robot-video.
- **Reproducibilidad de resultados publicados**: la model card fija los prompts literalmente, describe la fórmula de intervalo de confianza (aprox. normal p ± 1,96·√(p(1−p)/n)) y usa el mismo número de ensayos por tarea y modelo, lo que permite replicar las cifras de la tabla 4 del artículo de referencia (arXiv 2606.06627).
- **Investigación en ajuste de velocidad de acciones humanas**: `A1` (ralentización uniforme ×2) se compara contra `S1` (ralentización por fase entre 1× y 4×, mediana ≈ 3,45×) para estudiar cómo afecta el escalado temporal a la transferencia de datos ego.
- **Pipeline de grabación y reentrenamiento de tareas**: el repositorio incluye `training/` con el script `experiments/rokae/train_mix.py` y utilidades de procesado de ego, reutilizables para entrenar nuevas variantes sobre distintos conjuntos de tareas Rokae.
- **Evaluación de robustez frente a ruido en etiquetas ego**: con `N050` y `N100` disponibles al mismo nivel de entrenamiento, `A1` funciona como referencia libre de ruido para medir la degradación al añadir ruido temporalmente correlado calibrado con HaWoR (RMS ≈ 18 mm por eje a 1×).
- **Despliegue en sistemas de automatización con hardware modesto**: el checkpoint ocupa ~1,8 GB y la inferencia se hace a 30 Hz en GPU, lo que lo hace viable en un A5000 o superior en el banco real sin cuantización.
- **Banco de pruebas de filtrado de pinza**: la integración de `GripperHysteresis` en la política permite estudiar efectos de histéresis en tareas que requieren control fino de apertura (toothbrush in cup).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación en robot real (tasa de éxito por tarea, media en tres tareas e intervalo de confianza al 95 % con aproximación normal), pero no incluye cifras.

## Requisitos de hardware
- Espacio de checkpoint: ~1,8 GB en disco (`turbovla_step_6000.pth`, sha256 publicado).
- VRAM: no se documenta. Como referencia práctica, una política VLA basada en DINOv3-L/16 con caché de 3 vistas RGB más la cabeza de acción suele encajar en tarjetas de 24 GB o superiores; no hay datos oficiales en el repo.
- Hardware de entrenamiento reportado: múltiples NVIDIA A5000 con paralelismo de datos, batch global 72 y 6000 pasos.
- GPU compatibles: no se documenta una lista concreta; el paquete `deploy/` asume GPU CUDA (`device='cuda'`).
- Opciones de despliegue: paquete propio `deploy/` (con `TASK=`), inferencia Python `RokaePolicy`, autotest `tools_selftest.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30 Hz de objetivo en el controlador del robot (frecuencia de comandos de salida). No se publican mediciones de latencia de inferencia ni de throughput.

## Comparativa con modelos similares
| Modelo | Datos de entrenamiento | Parámetros | Contexto / control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turbovla-rokae-3task-ego-clean` (`A1`, este) | 3 tareas Rokae + ego Aria limpio (acciones ×2) | no disponible | 50 pasos por inferencia, 30 Hz | other, solo investigación no comercial | HF: `Noctis12138/turbovla-rokae-3task-ego-clean` |
| `turbovla-rokae-3task-robot-only` (`R3`) | Solo 3 tareas Rokae (sin ego) | misma arquitectura | idéntico | other, solo investigación | HF: `Noctis12138/turbovla-rokae-3task-robot-only` |
| `turbovla-rokae-3task-ego-noise050` (`N050`) | 3 tareas Rokae + ego con ruido 0,5× (HaWoR) | misma arquitectura | idéntico | other, solo investigación | HF: `Noctis12138/turbovla-rokae-3task-ego-noise050` |
| `turbovla-rokae-3task-ego-noise100` (`N100`) | 3 tareas Rokae + ego con ruido 1,0× (HaWoR, RMS ≈ 18 mm/eje) | misma arquitectura | idéntico | other, solo investigación | HF: `Noctis12138/turbovla-rokae-3task-ego-noise100` |
| `turbovla-rokae-3task-ego-phase-speed` (`S1`) | 3 tareas Rokae + ego con ralentización por fase (1×–4×) | misma arquitectura | idéntico | other, solo investigación | HF: `Noctis12138/turbovla-rokae-3task-ego-phase-speed` |
| `turbovla-rokae-toothbrush` (TurboVLA v3) | No detallado en la información proporcionada; referencia de la arquitectura base | no disponible | idéntico | no disponible | HF: `Noctis12138/turbovla-rokae-toothbrush` |

No se dispone en la información proporcionada de comparaciones con políticas VLA de otras familias (tipo OpenVLA, π0 o similares) ni de cifras de rendimiento entre los cinco checkpoints.

## Limitaciones y advertencias
- Licencia `other` con restricción a investigación no comercial; el uso en producción comercial está prohibido.
- Número de descargas y likes registrados en Hugging Face: 0. Es un repositorio de experimento recién creado (31/12/2026), sin validación externa publicada.
- El modelo está sobre-ajustado a tres tareas concretas y a los prompts literales documentados; no se describe generalización a instrucciones reformuladas ni a nuevas tareas.
- No se documenta comportamiento multilingüe ni evaluación robusta; no debe asumirse soporte para prompts en castellano.
- Los datos ego no están contenidos en el repositorio, lo que impide reproducir el entrenamiento completo a partir de este HF solo.
- Riesgo de sobreajuste a condiciones de iluminación y posición de cámara del banco de entrenamiento: el modelo consume tres cámaras RGB fijas y un `robot_state16` específico del montaje Rokae.
- La evaluación offline (`tools_selftest.py`) solo verifica integración de código; no sustituye al test en robot real.
- Las rutas de los scripts de `training/` corresponden al servidor de entrenamiento del autor; requieren reubicación antes de su uso.
- No hay datos de benchmarks públicos, intervalos de confianza ni tasas de éxito reportadas en la model card: cualquier evaluación de rendimiento debe realizarse en banco propio antes de considerarlo en un contexto de investigación.
- La familia de cinco checkpoints comparte arquitectura y datos base, de modo que los resultados de uno condicionan la interpretación de los otros; no usar cifras de uno para extrapolar a otro sin reentrenar o medir.

## Enlaces
- Hugging Face: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-clean
- Checkpoint conjunto solo-robot (R3): https://huggingface.co/Noctis12138/turbovla-rokae-3task-robot-only
- Checkpoint con ego ruido 0,5× (N050): https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise050
- Checkpoint con ego ruido 1,0× (N100): https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise100
- Checkpoint con ego ralentizado por fase (S1): https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-phase-speed
- Referencia de arquitectura y despliegue (TurboVLA Rokae v3): https://huggingface.co/Noctis12138/turbovla-rokae-toothbrush
- Artículo de referencia sobre coentrenamiento con datos humanos: arXiv 2606.06627 ("What Matters When Cotraining Robot Manipulation Policies on Everyday Human Videos?")
- Repositorio y scripts de entrenamiento: no disponible como URL independiente; contenidos dentro del propio repositorio de Hugging Face (`code/`, `deploy/`, `training/`)
