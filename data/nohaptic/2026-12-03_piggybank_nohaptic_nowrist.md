# NOHAPTIC/2026-12-03_piggybank_nohaptic_nowrist

## Resumen

Piggybank no-haptic nowrist es una política de control robótico desarrollada por NOHAPTIC para la tarea de inserción de una moneda en una hucha. No es un modelo de lenguaje generalista, sino un modelo de acción visomotora entrenado para ejecutar una instrucción concreta ("Insert the coin into the piggy bank") sobre un brazo robótico, combinando percepción visual, fuerza de contacto y pose del brazo. El repositorio aloja los pesos en formato PyTorch (`model.pt`, 8,4 GB) junto con el codificador táctil y los artefactos de normalización necesarios para la inferencia.

La particularidad de esta variante es que se entrenó con la imagen de la cámara de muñeca en negro en todas las muestras de entrenamiento, de modo que el modelo aprende a operar únicamente con la cámara de escena, la fuerza en la punta del dedo y la pose del brazo. En el robot real, el wrapper de despliegue enmascara esa imagen de muñeca, por lo que debe seguir enviándose aunque el modelo la ignore. Requiere la rama de código con soporte de fuerza (`gcaddeo/taptic-force`).

El modelo se apoya en un backbone Qwen3-VL-2B-Instruct (2 000 millones de parámetros) como procesador multimodal, sobre el que se construye la política de acción. Planifica 1,6 s hacia delante con un coste de unos 0,26 s por decisión y 7,9 GiB de memoria GPU en una NVIDIA L40S. Su relevancia es acotada: es una pieza de un estudio comparativo sobre ablaciones de tacto y visión en manipulación robótica, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visomotora sobre backbone Qwen3-VL-2B-Instruct con codificador táctil VQ-VAE (vq2_v3_k64x2_delta) |
| Parámetros totales | no disponible (backbone de 2B; tamaño del repo 8,4 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `model.pt`, precisión no especificada) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), codificador táctil en `.pt`, self-test en `.npz` |

## Arquitectura y entrenamiento

La política combina un backbone visual-lenguaje Qwen3-VL-2B-Instruct con un codificador táctil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`), que transforma las señales de fuerza en un espacio latente discreto. La entrada incluye la imagen de la cámara de escena, la fuerza en la punta del dedo y la pose del brazo; en esta variante la imagen de la cámara de muñeca está ennegrecida en todas las muestras de entrenamiento. La salida es una secuencia de comandos de acción planificada a 1,6 s vista.

El entrenamiento emplea grabaciones completas (incluido el tramo de liberación, repitiendo la última acción más allá del final) y conserva los fotogramas alrededor de las pausas de teleoperación de los operadores. Se realizaron 27 épocas, unos 10 000 pasos de entrenamiento, el mismo número que los modelos de cristal y tarjeta del mismo estudio. Las grabaciones de esta variante son más antiguas que las de las versiones con háptica. No se documenta en la información disponible el uso de RLHF, DPO ni el volumen de datos en tokens.

## Capacidades

- Generación de comandos de acción robótica para inserción de una moneda en una hucha, planificando 1,6 s hacia delante.
- Percepción visual mediante cámara de escena (la cámara de muñeca se ignora por diseño en esta variante).
- Percepción de fuerza de contacto a través del codificador táctil VQ-VAE.
- Condicionamiento por instrucción de tarea en lenguaje natural ("Insert the coin into the piggy bank").
- Modo de ablación de tacto (`touch_off=True`) para experimentos controlados.
- Etiquetado de cada salida con `touch_off` / `wrist_off` para trazabilidad de las decisiones.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general ni visión más allá de la cámara de escena.

## Casos de uso

- Estudio de ablación de modalidades sensoriales: el modelo sirve para medir cuánto aporta la cámara de muñeca frente a la de escena en una tarea de inserción, comparando su error medio (24,6 mm en grabaciones NOHAPTIC) con la variante que sí usa muñeca.
- Evaluación de políticas de manipulación en robot real: se despliega con el wrapper de `gcaddeo/taptic-force` y se registran éxito, tipo de fallo, posiciones y tiempos para comparar contra otros modelos del estudio.
- Investigación en aprendizaje por imitación con teleoperación: el modelo conserva los fotogramas de pausas de teleoperación, lo que permite estudiar cómo afectan esos tramos al comportamiento aprendido.
- Benchmark interno de control visomotor: su self-test reproducible (8 decisiones grabadas, comparación de salidas en clúster) permite validar despliegues y detectar desviaciones de unos 1 mm entre tipos de GPU.
- Prototipado de pipelines de inferencia en tiempo casi real: con 0,26 s por decisión y replanificación cada 2,5-3 decisiones por segundo, sirve para probar arquitecturas de bucle cerrado con planificación por delante.
- Docencia e investigación en robótica con fuerza: al requerir la rama de fuerza y exponer las estadísticas del codificador táctil, es útil para reproducir experimentos de fusión visión-tacto en laboratorio.

## Benchmarks y rendimiento

Resultados offline del autor (distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s; menor es mejor):

| Grabaciones retenidas | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Tacto desactivado |
|---|---|---|---|---|
| Piggybank con feedback de guante (TAPTIC) | 41,0 mm | 84,3 mm | ±11,4 mm | +1,94 / +0,15 mm |
| Piggybank sin feedback de guante (NOHAPTIC) | 24,6 mm | 31,8 mm | +1,7 mm | +0,69 / +0,48 mm |

Comprobaciones en el clúster de entrenamiento (job 7984):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (79 decisiones de 3 demos retenidas) | 1,3 mm de media (una muestra a la vez en lugar de lote) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en una NVIDIA L40S para una inferencia con el backbone Qwen3-VL-2B-Instruct.
- GPU recomendadas: NVIDIA L40S (referencia del autor); cualquier GPU con al menos ~8 GiB libres y soporte de PyTorch debería poder ejecutar la inferencia, aunque el autor advierte de diferencias de ~1 mm en el self-test según el tipo de GPU.
- Cabe en GPU de consumo con 8-12 GiB de VRAM (por ejemplo, RTX 3060 Ti, 4060 Ti, 4070) siempre que se disponga de memoria suficiente para el backbone y el codificador táctil; no se documenta una prueba explícita en estas tarjetas.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` de la rama `gcaddeo/taptic-force` (commit `53b9952` o posterior), con `TapticPolicy` como interfaz Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; replanificación recomendada cada 3-4 slots (2,5-3 decisiones por segundo); planificación a 1,6 s vista.

## Comparativa con modelos similares

| Modelo | Modalidades | Cámara de muñeca | Tacto | Error medio (NOHAPTIC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Piggybank no-haptic nowrist (este) | Escena + fuerza + pose | Ignorada (ennegrecida) | Sí | 24,6 mm | no disponible | Hugging Face |
| Piggybank no-haptic base | Escena + muñeca + fuerza + pose | Sí | Sí | no disponible en la información | no disponible | Hugging Face |
| Piggybank háptico nowrist | Escena + fuerza + pose | Ignorada | Sí (con guante) | no disponible en la información | no disponible | Hugging Face |

Los tres modelos comparten 27 épocas y unos 10 000 pasos de entrenamiento. No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de propósito muy específico: solo ejecuta la tarea de insertar una moneda en una hucha; no es un modelo generalista ni un chatbot.
- Requiere la rama de código `gcaddeo/taptic-force` (commit `53b9952` o posterior); la rama `piggybank` no aplica los conmutadores de muñeca y tacto de este modelo.
- La cámara de muñeca debe seguir enviándose aunque el wrapper la enmascare; omitirla puede romper la interfaz de entrada.
- Las grabaciones de entrenamiento son más antiguas que las de las variantes con háptica, lo que puede introducir diferencias de distribución.
- Riesgo de fallo en tareas físicas: el propio autor enumera modos de fallo (fallo al agarrar la moneda, deslizamiento, choque con el borde de la ranura, empuje excesivo, falta de liberación, hesitación).
- El error medio en grabaciones con feedback de guante (41,0 mm) es notablemente mayor que en las NOHAPTIC (24,6 mm), lo que sugiere peor generalización a configuraciones distintas de la entrenada.
- Licencia no disponible: no puede confirmarse el uso comercial.
- No se documentan sesgos demográficos ni de idioma; el modelo no procesa lenguaje natural de forma general.
- No se documenta cuantización ni formatos alternativos de pesos, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-03_piggybank_nohaptic_nowrist
- Rama de código requerida: `gcaddeo/taptic-force`, commit `53b9952` (repositorio no enlazado en la información disponible)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (ruta interna del proyecto, no enlazada)
- Backbone: Qwen3-VL-2B-Instruct (modelo base, no se proporciona enlace directo en la información disponible)
