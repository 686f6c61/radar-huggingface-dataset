# NOHAPTIC/2026-12-02_piggybank_nohaptic_base

## Resumen

Piggybank no-haptic (NOHAPTIC/2026-12-02_piggybank_nohaptic_base) es una política robótica (visuomotora y táctil) desarrollada por el grupo NOHAPTIC y entrenada sobre el framework T-Rex del instituto HSP-IIIT. Su tarea es ejecutar la instrucción "Insert the coin into the piggy bank" (introducir una moneda en una hucha) mediante control continuo a partir de dos cámaras, la fuerza en las yemas de los dedos de una mano XHand y la pose del brazo. No es un modelo de lenguaje generativo al uso, sino una política de imitación que se apoya en un backbone multimodal Qwen3-VL-2B-Instruct para fusionar percepción visual, táctil y propioceptiva y predecir comandos de acción.

La relevancia de esta versión concreta radica en que constituye la mitad "sin háptica" de un par experimental: la política se ha ajustado con demostraciones de teleoperación en las que el operador no recibía realimentación del guante háptico. Esto permite aislar el efecto de la realimentación háptica humana en la calidad de las demostraciones y en el rendimiento final de la política, un problema abierto en aprendizaje por imitación robotizado. La arquitectura es un transformer multimodal (Qwen3-VL-2B) acoplado a un codificador táctil VQ-VAE (vq2_v3_k64x2_delta) y a un cabezal de planificación de acciones.

El modelo se publica con pesos en formato PyTorch (`model.pt`, 8,4 GB), estadísticas de normalización, configuración de entrenamiento y un autotest reproducible. Su uso está orientado a investigación en manipulación robótica y requiere el código fijado del repositorio T-Rex (commit 53b9952) y un checkpoint de Qwen3-VL-2B-Instruct descargado aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3-VL-2B-Instruct) + codificador táctil VQ-VAE + cabezal de planificación de acciones |
| Parametros totales | No disponible (pesos de 8,4 GB en `model.pt`; el backbone Qwen3-VL-2B-Instruct tiene ~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control; planifica 1,6 s hacia delante por decisión) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de política robótica; la instrucción es texto en inglés) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), más `training_args.json`, `stats_data.json`, `config.json` y `processor/` |

## Arquitectura y entrenamiento

La política se construye sobre T-Rex, un framework que combina un modelo de visión-lenguaje (Qwen3-VL-2B-Instruct) con un codificador táctil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`) y un cabezal que genera planes de acción a 1,6 s de horizonte. Las entradas de la política son dos cámaras, la fuerza en las yemas de los dedos de la mano XHand y la pose del brazo; el guante háptico nunca es entrada de la política. La salida son comandos de acción que se replanifican cada 3-4 slots (aproximadamente 2,5-3 decisiones por segundo).

El entrenamiento se realizó por imitación sobre las demostraciones de `NOHAPTIC/insert_coin_piggybank` (colección del 26 de noviembre de 2026), partiendo del modelo base sin realimentación háptica. Se usaron grabaciones completas (incluida la fase de release, con la última acción repetida más allá del final) y se conservaron los fotogramas alrededor de las pausas de teleoperación del operador. El ajuste fue de 27 épocas, unos 10.000 pasos de entrenamiento, el mismo número que los modelos de vaso y tarjeta del mismo proyecto. No se documenta uso de RLHF ni DPO; es aprendizaje por imitación supervisado.

## Capacidades

- Control robótico visuomotor para la tarea de inserción de una moneda en una hucha, con planificación de 1,6 s hacia delante por decisión.
- Fusión multimodal de dos cámaras, fuerza táctil en yemas de dedos (XHand) y pose del brazo.
- Ejecución condicionada por instrucción textual en inglés ("Insert the coin into the piggy bank.").
- Modo de ablación táctil (`touch_off=True`) que permite evaluar el uso de la señal táctil sin cambiar el resto de entradas.
- Autotest reproducible con 8 decisiones grabadas de una demostración reservada, con salidas de referencia calculadas en el clúster de entrenamiento.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Investigación en aprendizaje por imitación con y sin realimentación háptica: el modelo permite comparar directamente la política entrenada con demostraciones sin guante frente a la versión con guante (`..._piggybank_haptic_base`) bajo la misma receta, aislando el efecto de la háptica en la calidad de las demostraciones.
- Estudio de ablación táctil en robot real: gracias a `touch_off=True`, se puede medir cuánto depende la política de la señal de fuerza en las yemas durante la inserción, manteniendo el resto de entradas constante.
- Evaluación de políticas de manipulación de precisión: la tarea de insertar una moneda en una ranura exige alineación fina; el modelo sirve como banco de pruebas para medir error de planificación (mm) y tasa de éxito en inserción.
- Integración en pipelines de robótica de investigación con T-Rex: el checkpoint se carga con `TapticPolicy` usando el commit fijado `53b9952`, lo que permite reproducir experimentos de forma determinista.
- Generación de datos de evaluación comparativa entre políticas: el modelo incluye un autotest con 8 decisiones de referencia para verificar que la inferencia en una GPU nueva coincide con la del clúster (diferencia esperada de ~1 mm en otro tipo de GPU).
- Despliegue en robot con mano XHand y dos cámaras: la política planifica a 2,5-3 decisiones por segundo con 0,26 s por decisión y 7,9 GiB de memoria GPU en una NVIDIA L40S, lo que la hace viable en un bucle de control en tiempo real.
- Estudio de robustez ante oclusión visual: la model card reporta el efecto de enmascarar ambas cámaras cerca del contacto (+15,4 mm en las grabaciones sin guante), útil para analizar la contribución de la visión en la fase de contacto.

## Benchmarks y rendimiento

La model card reporta métricas offline de distancia media entre el movimiento planificado y el del operador sobre el horizonte de 1,6 s (menor es mejor). No se reportan benchmarks estándar de LLM (MMLU, HumanEval, GSM8K).

| Grabaciones reservadas | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off (limpio / cámaras enmascaradas) |
|---|---|---|---|---|
| Piggybank con realimentación de guante (TAPTIC, grabaciones nuevas) | 25,7 mm | 79,7 mm | +10,8 mm | +0,09 / +0,42 mm |
| Piggybank sin realimentación de guante (NOHAPTIC, tipo propio) | 17,6 mm | 25,3 mm | +15,4 mm | +0,09 / +0,28 mm |

Comprobaciones en el clúster de entrenamiento (job 7964):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (79 decisiones de 3 demostraciones reservadas) | 0,9 mm de media (una muestra cada vez en lugar de un lote) |

En otro tipo de GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB de memoria GPU medidas en una NVIDIA L40S con el autotest.
- GPU recomendadas: NVIDIA L40S (donde se validó el autotest); no se documentan otras GPU probadas. En otra GPU se espera una diferencia de ~1 mm en el autotest.
- Cabe en GPU de consumo: no disponible (no se documenta prueba en RTX 4090 ni similares; los 7,9 GiB medidos sugieren que podría caber en GPUs de 12-16 GB, pero no está verificado en la información disponible).
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` del repositorio T-Rex (commit `53b9952` de la rama `gcaddeo/taptic-force`), con el checkpoint `checkpoint/` y el codificador táctil `touch_encoder/vq2_v3_k64x2_delta.pt`. Requiere además un checkpoint local de `Qwen3-VL-2B-Instruct`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; replanificación cada 3-4 slots (2,5-3 decisiones por segundo); horizonte de planificación de 1,6 s. No se debe dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento offline (grabación completa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NOHAPTIC/2026-12-02_piggybank_nohaptic_base (este) | Política robótica T-Rex | No disponible (8,4 GB de pesos) | No disponible | 17,6 mm (grabaciones NOHAPTIC) | No disponible | Hugging Face |
| `..._piggybank_haptic_base` (referencia de la model card) | Política robótica T-Rex | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Referenciado en la model card |
| Modelos de vaso y tarjeta del mismo proyecto | Políticas robóticas T-Rex | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card indica que la comparación directa es con `..._piggybank_haptic_base`, la misma receta sobre grabaciones con realimentación de guante. No se proporcionan resultados numéricos de ese modelo en la información disponible, por lo que no se puede establecer una comparativa cuantitativa completa.

## Limitaciones y advertencias

- Es una política de control específica para una tarea (insertar una moneda en una hucha) y un montaje concreto (dos cámaras, mano XHand, brazo); no es un modelo general y no se documenta su transferencia a otras tareas.
- Los resultados offline solo ordenan modelos; la model card advierte explícitamente de que "el robot decide", es decir, la métrica de distancia no equivale a tasa de éxito real.
- Caveat de comparación: las grabaciones no hápticas son de la colección antigua (26 de noviembre) y las hápticas se rehicieron después con la moneda siempre visible, por lo que las diferencias entre ambos modelos pueden deberse a algo más que la realimentación del guante.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede fallar en la tarea (no coger la moneda, dejarla caer, chocar con el borde de la ranura, no soltar, dudar o detenerse), tal como enumera la propia model card.
- Dependencia de código fijado: el modelo requiere el commit `53b9952` de la rama `gcaddeo/taptic-force`; commits posteriores pueden cambiar el código y romper la reproducibilidad.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- En otro tipo de GPU se espera una diferencia de autotest de ~1 mm; conviene validar el autotest antes de desplegar.
- No se documentan sesgos, idiomas soportados ni límites de contexto, al no ser un modelo de lenguaje generativo.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-02_piggybank_nohaptic_base
- Repositorio T-Rex (código de ejecución, commit fijado `53b9952`): https://github.com/hsp-iit/T-Rex
- Instrucciones de ejecución del modelo: `HOW_TO_RUN.md` (incluido en el repositorio de Hugging Face)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (en el repositorio T-Rex)
- Modelo de comparación (haptic): `..._piggybank_haptic_base` (referenciado en la model card, sin URL directa en la información proporcionada)
- Dataset de demostraciones: `NOHAPTIC/insert_coin_piggybank` (referenciado en la model card, sin URL directa en la información proporcionada)
