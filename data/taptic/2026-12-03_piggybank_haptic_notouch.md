# TAPTIC/2026-12-03_piggybank_haptic_notouch

## Resumen

Este repositorio, publicado por TAPTIC el 3 de diciembre de 2026, contiene una política de control robótico (no un modelo de lenguaje de propósito general) para la tarea de inserción de una moneda en una hucha. Se trata de un modelo de imitación multimodal que combina visión, propiocepción y, opcionalmente, señal háptica para generar comandos de movimiento, apoyándose en un backbone Qwen3-VL-2B-Instruct. El problema que aborda es el control fino de manipulación con contacto, donde la información de fuerza en los dedos es crítica para no fallar en la inserción.

La variante concreta de este repositorio (`..._piggybank_haptic_notouch`) es un ablación controlada: utiliza exactamente los mismos datos de demostraciones hápticas y el mismo protocolo de entrenamiento que el modelo base (`..._piggybank_haptic_base`), pero la política nunca recibe entrada táctil durante el entrenamiento (se le inyectan ceros en los canales de fuerza). El objetivo es aislar si el beneficio de las demostraciones hápticas proviene de la calidad de los datos o de que el modelo lea la fuerza en tiempo de ejecución.

El modelo es relevante para la comunidad de robótica de manipulación porque documenta de forma explícita una ablación sobre modalidad táctil, incluye un autotest reproducible con checksums y especifica el coste computacional (0,26 s por decisión, 7,9 GiB de VRAM en una NVIDIA L40S). El tamaño del repositorio (8,4 GB) corresponde al checkpoint `model.pt` y al codificador táctil, no a los parámetros del backbone lingüístico-visual subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de imitación multimodal sobre backbone Qwen3-VL-2B-Instruct, con codificador táctil VQ-VAE (`vq2_v3_k64x2_delta`) y rama de fuerza |
| Parámetros totales | no disponible (el backbone es Qwen3-VL-2B; el checkpoint de política pesa 8,4 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de planificación de 1,6 s, no contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea se da en inglés: "Insert the coin into the piggy bank.") |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), más `training_args.json`, `stats_data.json`, `config.json`, `processor/` y `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política se construye sobre Qwen3-VL-2B-Instruct como backbone visión-lenguaje, al que se añade un codificador táctil basado en VQ-VAE (variante `vq2_v3_k64x2_delta`) que procesa fuerza en la punta del dedo e historial de fuerza. La salida es una secuencia de comandos de movimiento planificada a 1,6 s vista, con una latencia de decisión de aproximadamente 0,26 s. El entrenamiento emplea 16 épocas y unos 10.000 pasos, con las grabaciones completas (incluido el release y la última acción repetida tras el final) y conservando los fotogramas alrededor de las pausas de teleoperación de los operadores.

La innovación de esta variante es la ablación de modalidad: en todas las muestras de entrenamiento los canales de entrada táctil (fuerza actual e historial) se sustituyen por ceros, replicando la condición de "sin tacto". El resto del pipeline —incluida la ponderación de los momentos de contacto— es idéntico al modelo base. El wrapper de despliegue inyecta automáticamente esos ceros en el robot y marca la salida con `touch_off: true`, de modo que no hay que modificar nada en el lado del robot; sí es necesario usar la rama de código `gcaddeo/taptic-force` (commit `53b9952` o posterior), que aplica los conmutadores de muñeca y tacto de este modelo.

## Capacidades

- Generación de comandos de movimiento para manipulación fina (inserción de moneda en ranura de hucha).
- Planificación a corto plazo con horizonte de 1,6 s y replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Fusión multimodal de visión (cámaras), propiocepción y, en el modelo base, señal háptica; en esta variante la entrada táctil se fuerza a ceros.
- Ejecución con entrada táctil desactivada de forma nativa (`touch_off`), útil para estudios de ablación en robot real.
- Autotest reproducible contra decisiones grabadas en clúster de entrenamiento (8 decisiones de una demostración retenida).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo; es una política de control, no un asistente.

## Casos de uso

- Estudio de ablación de modalidad táctil: comparar este modelo con `..._piggybank_haptic_base` (mismos datos, tacto activo) y `..._piggybank_nohaptic_base` (demostraciones sin háptica, tacto activo) para determinar si el beneficio proviene de los datos o de la lectura de fuerza en inferencia.
- Despliegue en robot con sensor táctil averiado o ausente: el wrapper inyecta ceros automáticamente y la política opera sin necesidad de reentrenar, manteniendo el resto del pipeline intacto.
- Manipulación de inserción con contacto en entornos de laboratorio: la política planifica 1,6 s vista y replanifica a 2,5-3 Hz, adecuada para tareas de precisión con moneda y ranura.
- Validación de pipelines de despliegue: el autotest con `SHA256SUMS` y el `.npz` de decisiones grabadas permiten verificar la instalación (diferencia esperada de ~1 mm en GPUs distintas de la L40S) antes de llevar el modelo al robot.
- Recolección de datos comparativos entre políticas: el modelo está pensado para ejecutarse alternando con los de la comparación sobre las mismas posiciones de moneda y hucha, registrando éxito, fallo, posiciones y tiempos.
- Investigación en imitación con teleoperación: al conservar las pausas de teleoperación y el release en el entrenamiento, sirve para estudiar cómo afectan esas fases a la política aprendida.
- Evaluación offline reproducible: las métricas de distancia media entre movimiento planificado y del operador (22,5 mm en grabaciones con guante, 22,3 mm sin guante) permiten comparar variantes sin robot.

## Benchmarks y rendimiento

Resultados offline publicados en la model card (distancia media entre movimiento planificado y del operador sobre el plan de 1,6 s; menor es mejor):

| Grabaciones retenidas | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Tacto desactivado |
|---|---|---|---|---|
| Con feedback de guante (TAPTIC, nuevas) | 22,5 mm | 47,1 mm | +29,3 mm | +0,00 / +0,00 mm |
| Sin feedback de guante (NOHAPTIC) | 22,3 mm | 33,9 mm | +27,8 mm | +0,00 / +0,00 mm |

Comprobaciones en clúster de entrenamiento (job 8044):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de VRAM |
| Wrapper vs evaluación offline (103 decisiones de 3 demostraciones retenidas) | 1,3 mm de media (una muestra a la vez en lugar de batch) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de una política de control.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en una NVIDIA L40S durante el autotest.
- GPU recomendadas: NVIDIA L40S (referencia de las salidas guardadas); en otras GPUs se espera una diferencia de autotest de ~1 mm, que sigue pasando.
- Cabe en GPU de consumo con al menos ~8 GiB de VRAM efectivos para el checkpoint y el backbone Qwen3-VL-2B-Instruct; no se documentan pruebas en RTX 4090 ni en GPUs de gama media.
- Despliegue: script propio `scripts/taptic/deploy/taptic_policy.py` con subcomando `selftest`, clase `TapticPolicy` y rama `gcaddeo/taptic-force` (commit `53b9952` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta política.
- Latencia: ~0,26 s por decisión; replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que un plan se agote.
- Dependencia externa: el backbone `Qwen3-VL-2B-Instruct` debe estar disponible en local (`~/models/Qwen3-VL-2B-Instruct` en el ejemplo).

## Comparativa con modelos similares

| Modelo | Datos | Entrada táctil en entrenamiento | Entrada táctil en inferencia | Métrica offline (grabación completa) |
|---|---|---|---|---|
| `..._piggybank_haptic_notouch` (este) | Hápticos | Ceros | Ceros (`touch_off: true`) | 22,5 mm / 22,3 mm |
| `..._piggybank_haptic_base` | Hápticos | Real | Real | no disponible en la información proporcionada |
| `..._piggybank_nohaptic_base` | Sin háptica | Real | Real | no disponible en la información proporcionada |

No se dispone de comparación con políticas de terceros (por ejemplo, ACT, Diffusion Policy o RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Es una política específica para una tarea (insertar moneda en hucha) y un montaje concreto; no generaliza a otras tareas sin reentrenamiento.
- La ablación de tacto es total: el modelo no puede aprovechar información de fuerza aunque el robot la tenga, por diseño.
- El rendimiento offline solo ordena modelos; la model card indica explícitamente que "el robot decide", por lo que las métricas de distancia no garantizan éxito en hardware real.
- Dependencia de la rama de código `gcaddeo/taptic-force` (commit `53b9952` o posterior); la rama `piggybank` no aplica los conmutadores de este modelo.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas y sesgos no documentados; la instrucción de tarea está en inglés.
- Riesgo de fallo en el agarre de la moneda, deslizamiento, choque con el borde de la ranura, empuje excesivo o falta de release, según la propia lista de fallos que el autor pide registrar.
- En GPUs distintas de la L40S se espera una diferencia de ~1 mm en el autotest; conviene validar antes de producción.
- El repositorio no incluye datos de benchmarks estándar ni comparativas con políticas de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-03_piggybank_haptic_notouch
- Rama de código de despliegue: `gcaddeo/taptic-force`, commit `53b9952` o posterior (referenciada en la model card; no se proporciona URL directa)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5, referenciado en la model card)
- Modelo base de comparación: `..._piggybank_haptic_base` (referenciado, sin URL directa)
- Modelo de comparación sin háptica: `..._piggybank_nohaptic_base` (referenciado, sin URL directa)
- Backbone: Qwen3-VL-2B-Instruct (requerido en local, sin URL directa en la información disponible)
