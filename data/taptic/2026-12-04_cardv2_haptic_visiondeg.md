# TAPTIC/2026-12-04_cardv2_haptic_visiondeg

## Resumen

`TAPTIC/2026-12-04_cardv2_haptic_visiondeg` es una política robótica entrenada para una tarea de manipulación concreta: coger una tarjeta de crédito e insertarla en una cartera. Lo desarrolla el grupo TAPTIC (Hugging Face) sobre el stack de código T-Rex del laboratorio HSP-IIT, y se apoya en el modelo vision-lenguaje Qwen3-VL-2B-Instruct como base de percepción y planificación. No es un modelo de lenguaje de propósito general, sino un checkpoint de política (behavior cloning) para control de un brazo robótico con entrada multimodal de cámara y sensores táctiles.

La innovación principal de esta variante es una curriculum de degradación visual durante el entrenamiento: en la mayoría de las muestras cercanas al contacto, las imágenes de cámara se corrompen (negro, desenfoque fuerte o cobertura parcial), con una tasa que baja del 80% al 30% a lo largo del entrenamiento. El objetivo es forzar al modelo a apoyarse en la señal táctil justo donde la mano oculta la tarjeta. En el robot, sin embargo, las cámaras se usan con normalidad; la degradación solo afecta al entrenamiento.

El checkpoint ocupa 8,4 GB y planifica 1,6 s hacia delante con unas 0,25 s por decisión. Está pensado para compararse contra la variante de referencia `..._cardv2_haptic_base` en las mismas colocaciones de tarjeta y cartera, como parte de un estudio sobre el papel del tacto en la manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de manipulación sobre Qwen3-VL-2B-Instruct con encoder táctil VQ-VAE (vq2_v3_k64x2_delta); detalles completos no disponibles |
| Parametros totales | No disponible (el repo pesa 8,4 GB; el backbone declarado es Qwen3-VL-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la instrucción de tarea está en inglés) |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (PyTorch) en `checkpoint/`, más `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política combina un backbone vision-lenguaje Qwen3-VL-2B-Instruct con un encoder táctil basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`), que incluye estadísticas de fuerza. El modelo recibe instrucción textual (`Take the credit card and insert it in the wallet.`), imágenes de cámara y señal táctil, y produce comandos de movimiento planificados a 1,6 s vista. Se entrenó con 130 grabaciones de demostraciones hápticas, incluyendo grabaciones completas (con la release y la última acción repetida tras el final) y manteniendo los frames alrededor de las pausas de teleoperación de los operadores. El entrenamiento fue de 17 épocas, unos 10.000 pasos, con normalización fijada en `stats_data.json`.

La particularidad de esta variante es la degradación visual en contacto: durante el entrenamiento, entre 0,5 s antes y 1 s después de detectar fuerza en cualquier yema, las imágenes se ennegrecen, se desenfocan o se cubren parcialmente. La proporción de muestras de contacto corrompidas arranca en el 80%, baja al 30% y se mantiene ahí hasta el final, con un 25% de esa tasa fuera de contacto. Es una curriculum de atención a la fuerza que busca que el modelo dependa del tacto cuando la mano tapa la tarjeta. En despliegue no se aplica ninguna corrupción: mismas entradas, mismo código y mismos comandos que la referencia.

## Capacidades

- Control robótico de manipulación para una tarea específica: coger una tarjeta e insertarla en una cartera.
- Planificación de trayectorias a 1,6 s con re-planificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Fusión multimodal de instrucción en lenguaje natural, visión (cámaras) y tacto (fuerza por yema).
- Robustez a oclusión visual en el punto de contacto gracias a la curriculum de degradación.
- Modo de ablación `touch_off` y `wrist_off` para experimentos de contribución del tacto, con registro de cada decisión.
- Autotest reproducible con salidas guardadas de 8 decisiones de una demostración reservada.
- No disponible: tool calling, agentes multi-paso, capacidades multilingües o generación de texto general.

## Casos de uso

- Estudio comparativo de políticas hápticas: ejecutar esta variante y `..._cardv2_haptic_base` sobre las mismas colocaciones de tarjeta y cartera, alternando y con el mismo número de ensayos, para medir el efecto de la degradación visual en el éxito de inserción.
- Manipulación con oclusión de la mano: en escenarios donde la pinza tapa el objeto durante el agarre, el modelo mantiene el control apoyándose en la señal de fuerza en lugar de en la imagen.
- Ablación de modalidades: usar `touch_off=True` o `wrist_off` para cuantificar cuánto aporta el tacto (los datos muestran +0,02/+1,33 mm con tacto apagado en grabaciones con guante).
- Validación de despliegue en laboratorio: ejecutar el self-test con `taptic_policy.py selftest` antes de cada campaña para comprobar que los pesos y el encoder táctil cargan correctamente (PASS con 0,00 mm y 0,00 grados en L40S).
- Recolección de datos de evaluación estandarizada: registrar por ensayo éxito, tipo de fallo (agarre fallido, tarjeta resbalada, choque con el borde, tarjeta doblada, sin release), posiciones y tiempos, además de `slow_ns`, `latency_ms`, `touch_valid` y `commands` por decisión.
- Integración en pipelines de investigación con T-Rex: reutilizar el commit fijado `53b9952` de la rama `gcaddeo/taptic-force` para reproducir exactamente el entorno de inferencia.

## Benchmarks y rendimiento

Distancias medias entre el movimiento planificado y el del operador sobre el plan de 1,6 s (menor es mejor; puntuaciones offline solo para ordenar modelos):

| Grabaciones reservadas | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Con feedback de guante (TAPTIC) | 25,2 mm | 47,2 mm | +10,1 mm | +0,02 / +1,33 mm |
| Sin feedback de guante (NOHAPTIC) | 26,9 mm | 51,2 mm | +9,7 mm | +0,22 / +0,49 mm |

Comprobaciones en el clúster de entrenamiento (job 8156):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de VRAM |
| Wrapper frente a evaluación offline (88 decisiones de 3 demostraciones reservadas) | 1,0 mm de media (una muestra a la vez en lugar de batch) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU en el self-test con L40S; el checkpoint pesa 8,4 GB en disco.
- GPU validadas: NVIDIA L40S (entorno de referencia del self-test). Otras GPU deberían funcionar con una diferencia de ~1 mm en el self-test.
- GPU consumer: no disponible de forma explícita; 7,9 GiB deja margen en tarjetas de 12-16 GB, pero no hay validación publicada en consumer.
- Despliegue: script `scripts/taptic/deploy/taptic_policy.py` del repo T-Rex (commit `53b9952`), con `TapticPolicy` y el encoder táctil `vq2_v3_k64x2_delta.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia: ~0,25 s por decisión (0,26 s medidos en L40S). Re-planificar cada 3-4 slots y no dejar que un plan se agote.
- Dependencia externa: requiere el modelo base `Qwen3-VL-2B-Instruct` descargado en local (`~/models/Qwen3-VL-2B-Instruct` en el ejemplo).

## Comparativa con modelos similares

| Modelo | Tarea | Datos | Cambio respecto a la referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `2026-12-04_cardv2_haptic_visiondeg` (este) | Inserción de tarjeta en cartera | 130 grabaciones | Degradación visual en contacto durante entrenamiento | No disponible | Hugging Face, 0 descargas |
| `..._cardv2_haptic_base` | Inserción de tarjeta en cartera | 130 grabaciones | Referencia sin degradación visual | No disponible | Hugging Face (repo del estudio) |
| Modelos del estudio piggybank (TAPTIC) | Tarea de hucha | No disponible | Receta de entrenamiento compartida (17 épocas, ~10.000 pasos) | No disponible | Hugging Face |

No se dispone de comparación con políticas de manipulación externas al estudio en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo se ha entrenado para `Take the credit card and insert it in the wallet.`; no generaliza a otras instrucciones ni objetos sin reentrenamiento.
- Las puntuaciones offline (distancias en mm) solo sirven para ordenar modelos; el éxito real lo decide el robot.
- Dependencia de un commit concreto del código (`53b9952`, rama `gcaddeo/taptic-force`); commits posteriores pueden cambiar el comportamiento. Hay que fijar el hash.
- Requiere el encoder táctil exacto `vq2_v3_k64x2_delta.pt` con el que se entrenó; usar otro invalida las estadísticas de normalización.
- Riesgo de fallo físico en producción: agarre fallido, tarjeta resbalada o caída, choque con el borde de la cartera, tarjeta doblada, presión excesiva, falta de release, hesitación o parada. El propio autor pide registrar estos fallos por ensayo.
- Si un plan se agota por no re-planificar a tiempo, el comportamiento no está garantizado; hay que mantener la cadencia de 2,5-3 decisiones por segundo.
- Licencia no especificada: no se puede confirmar el uso comercial.
- No hay información sobre sesgos, idiomas soportados ni alucinación en el sentido de modelos de lenguaje; las advertencias relevantes son las de seguridad física del robot.
- Los resultados de búsqueda web proporcionados no guardan relación con el modelo (tratan sobre tasas de actualización de Aadhaar) y no aportan datos utilizables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-04_cardv2_haptic_visiondeg
- Repositorio de código T-Rex: https://github.com/hsp-iit/T-Rex
- Commit fijado: `53b9952c04a0348c07f1543de879dd4ccedd44fa` (rama `gcaddeo/taptic-force`)
- Instrucciones paso a paso: `HOW_TO_RUN.md` dentro del repo del modelo
- Modelo base: Qwen3-VL-2B-Instruct (ruta local esperada `~/models/Qwen3-VL-2B-Instruct`)
