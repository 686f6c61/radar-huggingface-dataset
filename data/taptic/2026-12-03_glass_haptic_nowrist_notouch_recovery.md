# TAPTIC/2026-12-03_glass_haptic_nowrist_notouch_recovery

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino una política de control robótico multimodal (vision-lenguaje-accion) entrenada para una tarea de manipulación concreta: agarrar un vaso de plástico y trasladarlo a un punto objetivo. Lo publica TAPTIC, un grupo de investigación en percepción táctil y háptica, y forma parte de un estudio comparativo sobre el papel del sentido del tacto en políticas de agarre. El modelo se construye sobre Qwen3-VL-2B-Instruct como tronco de visión-lenguaje y añade un codificador táctil (VQ-VAE) y una rama de fuerza, aunque en esta variante concreta las entradas táctiles se enmascaran a cero.

La característica diferencial de esta versión, etiquetada como "notouch" (sin tacto), es que la política nunca recibió señal táctil durante el entrenamiento: todas sus muestras usan los ceros correspondientes a "tacto ausente". Por tanto, solo puede detectar un fallo de agarre a través de la cámara de escena, sin la cámara de muñeca (desactivada). Sirve como condición de control frente a la variante equivalente con tacto, para medir cuánto aporta realmente la modalidad háptica en la recuperación tras un fallo.

El interés es fundamentalmente de investigación en robótica de manipulación: el repositorio incluye pesos (8,4 GB), un codificador táctil, un autotest con decisiones grabadas y métricas de evaluación offline desglosadas por conjuntos de prueba. No es un modelo de propósito general ni está pensado para inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política vision-lenguaje-accion sobre Qwen3-VL-2B-Instruct con codificador táctil VQ-VAE (vq2_v3_k64x2_delta) y rama de fuerza |
| Parametros totales | no disponible (pesos de 8,4 GB en `model.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (planificación de 1,6 s hacia adelante, no contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), más `config.json`, `training_args.json`, `stats_data.json` y `processor/` |

## Arquitectura y entrenamiento

La política combina un tronco de visión-lenguaje Qwen3-VL-2B-Instruct con un codificador táctil discreto basado en VQ-VAE (fichero `vq2_v3_k64x2_delta.pt`), que en esta variante se alimenta siempre con ceros porque el modelo se entrenó sin señal táctil. La entrada visual incluye la cámara de escena; la cámara de muñeca está desactivada ("nowrist") y el wrapper del robot inyecta directamente una imagen negra en ese canal. La salida es una secuencia de acciones planificada a 1,6 s vista, con un coste de unos 0,26 s por decisión y recomendación de replanificar cada 3-4 slots (2,5-3 decisiones por segundo).

El entrenamiento usa las demostraciones de `TAPTIC/grasp_plastic_glasses` más las grabaciones de recuperación del mismo conjunto, incluyendo 20 grabaciones añadidas el 3 de diciembre (revisión 92cf66e). Se mantienen las grabaciones completas (incluido el release y la última acción repetida tras el final) y los fotogramas alrededor de las pausas de teleoperación de los operadores. Se entrenaron 34 épocas, el mismo número de pasos que los modelos de vaso sin recuperaciones. La instrucción de tarea es fija: "Gently grasp the plastic glass and move it to the target spot." No se documentan en la información disponible detalles sobre composición del dataset, número de tokens ni uso de RLHF o DPO.

## Capacidades

- Control robótico de agarre y traslado de un vaso de plástico hacia un punto objetivo, con planificación de trayectoria a 1,6 s.
- Detección de fallos de agarre únicamente mediante la cámara de escena (sin tacto ni cámara de muñeca).
- Recuperación tras fallo: puede reintentar el agarre cuando detecta visualmente que ha fallado, aunque en las pruebas de intercambio táctil registradas no muestra reaperturas dependientes de fuerza (0 % de cambios ante intercambio de tacto).
- Ejecución condicionada por instrucción en lenguaje natural (una única instrucción de tarea en inglés).
- Modo de ablación "touch off": el wrapper puede forzar entradas táctiles a cero y registrar el estado `touch_off` / `wrist_off` en cada salida.
- Autotest reproducible con decisiones grabadas y comparación contra evaluación offline (diferencia media de 1,0 mm en 27 decisiones de 3 demostraciones retenidas).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido habitual de un LLM; es una política de control.

## Casos de uso

- Estudio de ablación táctil en manipulación robótica: ejecutar esta variante junto con `..._glass_haptic_nowrist_recovery` sobre las mismas colocaciones para cuantificar la contribución del tacto a la tasa de recuperación tras fallo.
- Banco de pruebas de agarre en laboratorio: usar la política como condición de control "sin tacto" al evaluar nuevos sensores hápticos o estrategias de agarre.
- Validación de pipelines de despliegue: el autotest con `selftest` y las comprobaciones SHA256 permiten verificar la integridad de pesos y la reproducibilidad de las decisiones en un clúster con L40S (7,9 GiB de VRAM, 0,26 s por decisión).
- Investigación en recuperación de errores: analizar cómo un modelo sin señal de fuerza detecta y corrige fallos de agarre solo con visión, comparando con el operador humano (porcentajes de reapertura en los conjuntos `rec_off` y `rec_on`).
- Docencia y reproducción de experimentos: el repositorio incluye decisiones de autotest y métricas offline desglosadas, lo que facilita replicar el estudio en cursos de robótica o percepción.
- Evaluación de robustez ante oclusión: el conjunto "cameras masked near contact" mide la degradación al cegar ambas cámaras cerca del contacto (+40,0 mm en el conjunto propio con guante), útil para estudiar límites de la percepción visual en agarre.
- Integración en un wrapper de robot real: el código de la rama `gcaddeo/taptic-force` (commit 53b9952 o posterior) aplica los conmutadores de muñeca y tacto, de modo que el modelo puede desplegarse sin cambios en el lado del robot.

## Benchmarks y rendimiento

Resultados offline publicados en la model card (distancia media entre el plan y el movimiento del operador sobre la ventana de 1,6 s; menor es mejor):

| Conjunto retenido | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Vasos de prueba con guante (TAPTIC, tipo propio) | 31,1 mm | 42,0 mm | +40,0 mm | +0,00 / +0,00 mm |
| Vasos de prueba sin guante (NOHAPTIC) | 41,1 mm | 42,8 mm | +26,6 mm | +0,00 / +0,00 mm |
| Recuperaciones de prueba sin guante | 55,1 mm | n/a | +57,6 mm | +0,00 / +0,00 mm |

Prueba de intercambio táctil (decisiones retenidas justo tras el cierre de la mano; solo cambia la fuerza de la yema en los últimos 0,6 s):

| Conjunto | Decisión | Decisiones | Reapertura, tacto real | Tacto intercambiado | Touch off | Operador | Cambiado por el intercambio |
|---|---|---|---|---|---|---|---|
| glass_off | fallo | 2 (1 grab.) | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass_off | agarre | 30 (9 grab.) | 0 % | 0 % | 0 % | 0 % | 0 % |
| glass_on | agarre | 32 (10 grab.) | 0 % | 0 % | 0 % | 0 % | 0 % |
| rec_off | fallo | 3 (1 grab.) | 33 % | 33 % | 33 % | 67 % | 0 % |
| rec_off | agarre | 7 (2 grab.) | 14 % | 14 % | 14 % | 14 % | 0 % |
| rec_on | fallo | 2 (1 grab.) | 0 % | 0 % | 0 % | 100 % | 0 % |
| rec_on | agarre | 9 (2 grab.) | 33 % | 33 % | 33 % | 33 % | 0 % |

Comprobaciones en clúster (job 8142): autotest en NVIDIA L40S con resultado PASS (0,00 mm, 0,00 grados, entradas táctiles idénticas), 0,26 s por decisión y 7,9 GiB de memoria GPU; wrapper frente a evaluación offline, 1,0 mm de media en 27 decisiones de 3 demostraciones retenidas. En otra GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB medidos en NVIDIA L40S durante el autotest.
- GPU recomendadas: NVIDIA L40S (referencia del clúster de entrenamiento); cualquier GPU con al menos ~8 GiB libres debería poder ejecutar el autotest, aunque no se documentan otras configuraciones.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer; el requisito de ~8 GiB sugiere que una RTX 4090 (24 GiB) sería suficiente en memoria, pero no hay validación publicada.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` de la rama `gcaddeo/taptic-force` (commit 53b9952 o posterior), con el wrapper que aplica los conmutadores de muñeca y tacto; requiere el modelo base `Qwen3-VL-2B-Instruct` en `~/models/Qwen3-VL-2B-Instruct`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; replanificar cada 3-4 slots (2,5-3 decisiones por segundo); planificación de 1,6 s hacia adelante.

## Comparativa con modelos similares

| Modelo | Modalidad táctil | Cámara de muñeca | Datos de recuperación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TAPTIC/2026-12-03_glass_haptic_nowrist_notouch_recovery` (este) | Desactivada (ceros en entrenamiento) | Desactivada | Sí (incluye 20 grabaciones del 3 dic) | no disponible | Hugging Face, 0 descargas |
| `TAPTIC/..._glass_haptic_nowrist_recovery` | Activa | Desactivada | Sí | no disponible | Hugging Face (referenciado en la model card) |
| `TAPTIC/grasp_plastic_glasses` | Activa (datos base) | no disponible | No (demostraciones base) | no disponible | Hugging Face (referenciado en la model card) |

La comparación directa propuesta por el autor es con la variante con tacto (`..._glass_haptic_nowrist_recovery`), ejecutando ambas sobre las mismas colocaciones. No se dispone de datos de benchmarks frente a políticas externas al estudio.

## Limitaciones y advertencias

- Modelo de control específico para una única tarea (agarrar un vaso de plástico y trasladarlo); no generaliza a otras tareas ni objetos sin reentrenamiento.
- Sin señal táctil: solo detecta fallos de agarre por visión, lo que limita la recuperación en situaciones de oclusión (las cámaras enmascaradas cerca del contacto degradan la distancia media en +26,6 a +57,6 mm según el conjunto).
- La prueba de intercambio táctil muestra 0 % de cambios ante variaciones de fuerza, coherente con un modelo que no usa el tacto; no debe interpretarse como capacidad háptica.
- Requiere la rama de código `gcaddeo/taptic-force` con la rama de fuerza; la rama `piggybank` no aplica los conmutadores de este modelo.
- El wrapper del robot debe inyectar ceros en las entradas táctiles y una imagen negra en la cámara de muñeca; un despliegue sin ese wrapper producirá entradas distintas a las de entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; contactar con el autor antes de cualquier despliegue productivo.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponible en la información proporcionada.
- El autotest en GPUs distintas de L40S puede desviarse ~1 mm; conviene validar en el hardware objetivo antes de operar el robot.
- Solo se han publicado métricas offline y de autotest; el rendimiento real en el robot lo decide la ejecución física, y la model card advierte de que las puntuaciones offline solo ordenan modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TAPTIC/2026-12-03_glass_haptic_nowrist_notouch_recovery
- Variante con tacto (comparación): https://huggingface.co/TAPTIC/2026-12-03_glass_haptic_nowrist_recovery
- Datos base de demostraciones: https://huggingface.co/TAPTIC/grasp_plastic_glasses
- Código de despliegue: rama `gcaddeo/taptic-force`, commit `53b9952` o posterior (referenciada en la model card; no se proporciona URL directa)
- README de referencia del modelo piggybank: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5; no se proporciona URL directa)
