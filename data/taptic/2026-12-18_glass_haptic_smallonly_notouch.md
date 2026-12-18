# TAPTIC/2026-12-18_glass_haptic_smallonly_notouch

## Resumen

TAPTIC/2026-12-18_glass_haptic_smallonly_notouch es una política de robótica (policy) del tipo T-Rex, desarrollada por TAPTIC y publicada en Hugging Face el 18 de diciembre de 2026. No es un modelo de lenguaje generalista, sino un modelo de control visuomotor para un brazo robótico que ejecuta la instrucción "Gently grasp the plastic glass and move it to the target spot" (agarrar suavemente un vaso de plástico y moverlo al punto objetivo). Está construido sobre Qwen3-VL-2B-Instruct, que actúa como columna vertebral multimodal, y se ha ajustado únicamente con grabaciones de vasos pequeños.

El propósito del modelo es servir como condición experimental en un estudio sobre el papel del tacto (haptic feedback) en el control robótico. En concreto, se trata de la variante "no touch": durante el entrenamiento sus entradas táctiles fueron siempre ceros (touch ausente), de modo que la política decide exclusivamente a partir de dos imágenes de cámara y la instrucción textual, sin información de fuerza en los dedos. El modelo nunca vio el vaso grande durante el entrenamiento, lo que permite evaluar si generaliza el agarre a un objeto de mayor tamaño.

Su relevancia radica en que documenta de forma rigurosa un protocolo de evaluación de transferencia de tamaño (glass size test) y de ablación de modalidad sensorial, con artefactos reproducibles (checkpoint, encoder táctil, self-test y checksums) y requisitos de despliegue concretos: planifica 1,6 s por delante y necesita unos 0,26 s por decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política T-Rex sobre columna vertebral multimodal Qwen3-VL-2B-Instruct (transformer visión-lenguaje) con rama de fuerza; el encoder táctil vq2_v3_k64x2_delta.pt está incluido pero sus entradas se alimentan a cero en esta variante |
| Parametros totales | No disponible (el checkpoint model.pt ocupa 8,4 GB; el backbone declarado es Qwen3-VL-2B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (horizonte de planificación de 1,6 s; no es un modelo de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la instrucción de tarea está en inglés) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`, 8,4 GB) más `training_args.json`, `stats_data.json`, `config.json` y `processor/`; encoder táctil en `.pt`; self-test en `.npz` |

## Arquitectura y entrenamiento

El modelo es una política de imitación T-Rex que toma como entrada dos imágenes de cámara (incluida la vista de muñeca), la instrucción textual y, en su configuración nominal, entradas táctiles. La columna vertebral es Qwen3-VL-2B-Instruct, sobre la que se añade una cabeza de acción que produce comandos de movimiento con un horizonte de planificación de 1,6 s. Esta variante concreta es la condición "notouch": las entradas táctiles se sustituyen por ceros tanto en entrenamiento como en inferencia, por lo que la política depende solo de la visión y del texto. El wrapper del robot inyecta esos ceros automáticamente y cada salida marca `touch_off: true`. El despliegue requiere la rama de fuerza del código (`gcaddeo/taptic-force`, commit `53b9952` o posterior).

El ajuste fino se realizó exclusivamente sobre el conjunto `TAPTIC/grasp_plastic_glasses_wobig`, compuesto por 80 grabaciones de vasos pequeños (66 agarres normales y 14 repeticiones de agarre), de las cuales 72 se usaron para entrenamiento y 8 quedaron reservadas para validación. El modelo parte de T3, la versión base entrenada a medio camino con datos con retroalimentación táctil activa. La receta mantiene grabaciones completas (incluida la acción de liberación, repitiendo la última acción más allá del final), conserva los fotogramas alrededor de las pausas de teleoperación del operador, entrena durante 60 épocas y normaliza las acciones con estadísticas calculadas sobre las propias grabaciones de vasos pequeños. El vaso grande nunca apareció en los datos de entrenamiento.

## Capacidades

- Control visuomotor de un brazo robótico para tareas de agarre y transporte de objetos a partir de dos vistas de cámara.
- Ejecución de instrucciones en lenguaje natural (la instrucción de tarea es "Gently grasp the plastic glass and move it to the target spot").
- Planificación de trayectorias con horizonte de 1,6 s y replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Toma de decisiones exclusivamente visual y textual en esta variante, sin entrada táctil (entradas táctiles a cero, `touch_off: true`).
- Compatibilidad con la rama de fuerza del código de despliegue (`gcaddeo/taptic-force`), que gestiona la inyección de entradas táctiles nulas.
- Salidas con metadatos de estado (`touch_off`, `wrist_off`) registrables junto a cada decisión.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión general, tool calling ni agentes multi-paso; el modelo está especializado en la tarea robótica descrita.

## Casos de uso

- Evaluación experimental de transferencia de tamaño: el modelo sirve como condición de control en el "glass size test" para medir si una política entrenada solo con vasos pequeños agarra correctamente un vaso grande que nunca vio, comparando éxito, deformación del vaso y errores de agarre.
- Ablación de modalidad táctil: al compararse con `..._glass_haptic_smallonly` (mismos datos, tacto activo) y con `..._glass_nohaptic_smallonly_notouch` (demostraciones sin háptica), permite aislar el efecto de la entrada táctil en el rendimiento del agarre.
- Despliegue en robot real con wrapper de entradas nulas: el wrapper alimenta ceros táctiles automáticamente, de modo que el modelo puede ejecutarse en el brazo sin cambios en el lado del robot, registrando `touch_off` en cada salida.
- Validación reproducible en clúster: el self-test incluido (`selftest/glass_haptic_smallonly_notouch_selftest.npz`) permite verificar en una GPU L40S que las salidas coinciden con las guardadas (0,00 mm, 0,00 grados, 0,26 s por decisión, 7,9 GiB de memoria GPU).
- Integración en pipelines de investigación robótica: el checkpoint, el encoder táctil, las estadísticas de normalización y los checksums SHA256 permiten reproducir el experimento y auditar el origen de cada componente.
- Benchmarking de políticas visuomotoras: los registros por ensayo (éxito, tipo de fallo, tamaño de vaso, posiciones, `touch_off`, `slow_ns`, `latency_ms`, `touch_valid`, `commands`) permiten comparar esta política con las demás variantes del estudio bajo el mismo protocolo.
- Estudio de planificación y latencia en control en tiempo real: con 0,26 s por decisión y replanificación cada 3-4 slots, el modelo es adecuado para analizar compromisos entre frecuencia de replanificación y estabilidad del agarre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones offline son débiles para esta pregunta (los operadores comandaron una cierre de dedos similar en ambos tamaños de vaso, por lo que las acciones registradas apenas difieren) y que la evaluación definitiva se realiza en el robot. Los únicos datos numéricos disponibles son las comprobaciones del clúster:

| Comprobacion | Resultado |
|---|---|
| Self-test en NVIDIA L40S (origen de las salidas guardadas) | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (23 decisiones de 3 demostraciones reservadas) | 0,9 mm de media (una muestra cada vez en lugar de un lote) |
| Otra GPU distinta | Diferencia esperada de aproximadamente 1 mm en el self-test, que sigue pasando |

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB de memoria GPU medidos en NVIDIA L40S con el checkpoint de 8,4 GB.
- GPU recomendadas: NVIDIA L40S (verificada en el clúster, job 9419); en otra GPU se espera una diferencia de unos 1 mm en el self-test, que sigue pasando.
- Cabe en GPU de consumo: no disponible (no se documenta prueba en RTX 4090 u otras GPU de consumo; los 7,9 GiB medidos sugieren que podría caber en GPUs con 12-16 GB o más, pero no está verificado en la información disponible).
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` con subcomando `selftest` y clase `TapticPolicy`; requiere la rama `gcaddeo/taptic-force` (commit `53b9952` o posterior) y el modelo `Qwen3-VL-2B-Instruct` en local (`~/models/Qwen3-VL-2B-Instruct`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; planificación de 1,6 s por delante; replanificación cada 3-4 slots (2,5-3 decisiones por segundo); nunca dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Entrada táctil | Vaso grande en entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `2026-12-18_glass_haptic_smallonly_notouch` (este) | 80 grabaciones de vasos pequeños (72 train / 8 held out) | No (ceros) | No | No disponible | Hugging Face, 8,4 GB |
| `..._glass_haptic_smallonly` | Mismos datos | Sí | No | No disponible | Hugging Face |
| `..._glass_nohaptic_smallonly_notouch` | Demostraciones sin háptica | No | No | No disponible | Hugging Face |
| `2026-12-02_glass_haptic_base` | Ambos tamaños de vaso | Sí | Sí | No disponible | Hugging Face |

Los cuatro modelos comparten la receta de los modelos de vaso del estudio táctil y la misma columna vertebral Qwen3-VL-2B-Instruct. La diferencia clave de esta variante es la ausencia de entrada táctil combinada con el entrenamiento exclusivo en vasos pequeños, lo que la convierte en la condición de ablación para medir si el tacto es necesario para generalizar al vaso grande.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos más allá de la distribución de entrenamiento (solo vasos pequeños, un único tipo de objeto y una única instrucción de tarea).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo relevante es que la política planifique un cierre de dedos insuficiente o excesivo, con fallos documentados como vaso resbalado, caído, aplastado o deformado, o liberación en el lugar equivocado.
- Limitaciones de contexto o idioma: la instrucción de tarea está en inglés y es fija; no se documenta soporte multilingüe ni otras instrucciones. El horizonte de planificación es de 1,6 s y no debe dejarse agotar un plan.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: requiere la rama de fuerza del código (`gcaddeo/taptic-force`, commit `53b9952` o posterior) y el encoder táctil `touch_encoder/vq2_v3_k64x2_delta.pt`; el wrapper debe alimentar ceros táctiles (`touch_off: true`) y registrar `touch_off`/`wrist_off` con cada decisión; las puntuaciones offline son débiles para evaluar la generalización de tamaño y la decisión final debe tomarse en el robot; la transferencia al vaso grande no está demostrada por los datos disponibles (el test está diseñado pero no se reportan resultados en la información proporcionada); en GPUs distintas a la L40S se espera una diferencia de aproximadamente 1 mm en el self-test.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-18_glass_haptic_smallonly_notouch
- Conjunto de datos de entrenamiento: `TAPTIC/grasp_plastic_glasses_wobig` (referenciado en la model card)
- Código de despliegue: rama `gcaddeo/taptic-force`, commit `53b9952` o posterior (referenciada en la model card)
- Documentación de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5, referenciada en la model card)
- Backbone: `Qwen3-VL-2B-Instruct` (requerido en local, referenciado en la model card)
