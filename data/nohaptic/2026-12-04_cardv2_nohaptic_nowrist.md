# NOHAPTIC/2026-12-04_cardv2_nohaptic_nowrist

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo al uso, sino una política robótica de manipulación entrenada para una tarea concreta: coger una tarjeta de crédito e insertarla en una cartera. Lo desarrolla el usuario NOHAPTIC y forma parte de un estudio comparativo sobre el papel del tacto (touch) y la cámara de muñeca (wrist camera) en políticas visuomotoras. El modelo se apoya en un backbone Qwen3-VL-2B-Instruct, al que se añade una rama de fuerza y un codificador táctil VQ-VAE (vq2_v3_k64x2_delta), y se despliega mediante el código `gcaddeo/taptic-force`.

La variante `nowrist` se distingue de su modelo hermano `..._cardv2_nohaptic_base` en que la imagen de la cámara de muñeca estaba completamente negra en todas las muestras de entrenamiento; en el robot, el wrapper del código enmascara directamente esa imagen, de modo que la política nunca depende de ella. Los datos de entrenamiento son 130 grabaciones de demostración sin feedback háptico (NOHAPTIC), con cámara de escena, fuerza en la punta de los dedos y pose del brazo como únicas entradas.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible, con checksums, self-test y métricas offline publicadas, útil para quien evalúe el impacto de eliminar modalidades sensoriales en políticas robóticas de precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visuomotora sobre backbone Qwen3-VL-2B-Instruct con rama de fuerza y codificador táctil VQ-VAE |
| Parámetros totales | no disponible (pesos de 8,4 GB en `model.pt`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), más `training_args.json`, `stats_data.json`, `config.json` y `processor/` |

## Arquitectura y entrenamiento

La política combina un backbone vision-language Qwen3-VL-2B-Instruct con entradas adicionales de fuerza (rama force del código `gcaddeo/taptic-force`) y un codificador táctil discreto basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`, con estadísticas de fuerza asociadas). Las entradas de percepción son la cámara de escena, la fuerza en la punta de los dedos y la pose del brazo; la imagen de la cámara de muñeca se envía pero se enmascara a negro, replicando la condición de entrenamiento. La política planifica 1,6 s hacia delante y produce una decisión cada ~0,26 s.

El entrenamiento usa 130 grabaciones completas (incluida la fase de release y la repetición de la última acción tras el final), conservando los fotogramas alrededor de las pausas de teleoperación de los operadores. Se realizaron 17 épocas, unos 10.000 pasos de entrenamiento, con el mismo protocolo que los modelos "piggybank". No se documenta en la información disponible el uso de RLHF, DPO ni el volumen total de tokens; se trata de aprendizaje por imitación a partir de demostraciones.

## Capacidades

- Generación de comandos motores para una tarea de inserción de precisión (coger tarjeta, alinear e insertar en cartera).
- Planificación de trayectorias a 1,6 s vista, con replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Fusión de modalidades: cámara de escena, fuerza en punta de dedos y pose del brazo.
- Operación con cámara de muñeca enmascarada (condición `wrist_off`), registrada en cada salida.
- Modo de ablación táctil (`touch_off=True`), que alimenta al modelo las entradas de tacto ausente con las que fue entrenado.
- Self-test reproducible contra 8 decisiones grabadas de una demostración held-out.
- No soporta tool calling, agentes multi-paso, visión general, audio ni razonamiento simbólico; su alcance es la tarea física indicada.

## Casos de uso

- Investigación en ablación sensorial: comparar `nowrist` frente a `base` y `haptic` para cuantificar cuánto aporta la cámara de muñeca en tareas de inserción; el propio autor publica las métricas offline para ello.
- Evaluación de políticas visuomotoras en robots reales: ejecutar la política con el wrapper de `gcaddeo/taptic-force` y registrar éxito, fallo y posiciones de tarjeta y cartera por ensayo.
- Estudio del papel del tacto: usar `touch_off=True` para medir la degradación al anular la entrada táctil (variaciones de +0,94 a +1,06 mm en grabaciones con guante, según la tabla del autor).
- Reproducibilidad de experimentos: verificar `SHA256SUMS` y ejecutar el self-test en L40S (0,00 mm, 0,00 grados, 0,26 s por decisión, 7,9 GiB de VRAM) antes de desplegar.
- Benchmarking de políticas robóticas: el autor propone ejecutar los modelos de comparación sobre las mismas colocaciones de tarjeta y cartera, alternando y con igual número de ensayos.
- Docencia y formación en robótica de manipulación: servir como ejemplo completo de pipeline (datos, entrenamiento, self-test, despliegue y métricas) para cursos avanzados.

## Benchmarks y rendimiento

Métricas offline publicadas por el autor (distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s; menor es mejor). No son benchmarks de NLP.

| Grabaciones held-out | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Tarjeta con feedback de guante (TAPTIC) | 32,6 mm | 53,6 mm | +3,5 mm | +1,06 / -0,28 mm |
| Tarjeta sin feedback de guante (NOHAPTIC, tipo propio) | 36,0 mm | 49,3 mm | ±2,2 mm | +0,94 / -0,19 mm |

Comprobaciones en clúster de entrenamiento (job 8155): self-test en NVIDIA L40S con resultado PASS (0,00 mm, 0,00 grados, entradas táctiles idénticas, 0,26 s por decisión, 7,9 GiB de GPU); wrapper frente a evaluación offline sobre 76 decisiones de 3 demostraciones held-out: 1,7 mm de media. En otra GPU se espera una diferencia de self-test de ~1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: ~7,9 GiB en inferencia según el self-test en L40S; el repo ocupa 8,4 GB en disco.
- GPU recomendadas: NVIDIA L40S (validada por el autor); se espera funcionamiento en GPUs de clase profesional con al menos ~10-12 GiB de VRAM libre.
- GPU de consumo: no confirmado en la información disponible; una RTX 4090 (24 GiB) debería caber por VRAM, pero el autor solo valida L40S y advierte de diferencias de ~1 mm en otras GPU.
- Despliegue: script `scripts/taptic/deploy/taptic_policy.py` del branch `gcaddeo/taptic-force` (commit `53b9952` o posterior), con `TapticPolicy` y el modelo base Qwen3-VL-2B-Instruct en `~/models/`.
- Latencia: ~0,26 s por decisión; replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que un plan se agote.
- Throughput: no disponible más allá de la cadencia de decisión indicada.

## Comparativa con modelos similares

| Modelo | Cámara de muñeca | Tacto | Datos | Métrica offline (NOHAPTIC, grabación completa) | Licencia |
|---|---|---|---|---|---|
| `2026-12-04_cardv2_nohaptic_nowrist` (este) | Enmascarada | Entrenado sin háptico, rama de fuerza | 130 grabaciones | 36,0 mm | no disponible |
| `..._cardv2_nohaptic_base` | Activa | Entrenado sin háptico | 130 grabaciones | no disponible en esta ficha | no disponible |
| `..._cardv2_haptic_nowrist` | Enmascarada | Con feedback háptico | 130 grabaciones | no disponible en esta ficha | no disponible |

Los tres comparten receta, datos y punto de partida (T4); la comparación cuantitativa entre ellos requiere consultar sus respectivas model cards, no incluidas en la información disponible.

## Limitaciones y advertencias

- Modelo de tarea única: solo ejecuta "Take the credit card and insert it in the wallet"; no generaliza a otras instrucciones ni objetos.
- Dependencia estricta del código: requiere el branch `gcaddeo/taptic-force` (commit `53b9952` o posterior); el branch "piggybank" no aplica los interruptores de wrist/touch de este modelo.
- La imagen de muñeca debe seguir enviándose aunque se enmascare; omitirla puede romper el contrato de entradas del wrapper.
- Métricas offline solo ordenan modelos; el autor advierte que "el robot decide": no sustituyen a la evaluación en hardware real.
- Diferencia esperada de ~1 mm en self-test al cambiar de GPU; validar antes de producción.
- Riesgo de fallo físico documentado por el autor: fallo de agarre, tarjeta resbalada o caída, choque con el borde de la cartera, tarjeta doblada, exceso de fuerza, falta de release, vacilación o parada.
- Licencia no disponible: no se puede confirmar el uso comercial; contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y sesgos: no disponibles; el modelo no es lingüístico y su "sesgo" relevante es el de las demostraciones de teleoperación (colocaciones, operadores y entorno concretos).
- Sin datos de cuantización ni de formatos alternativos (GGUF, etc.): el despliegue está atado a PyTorch y al script del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-04_cardv2_nohaptic_nowrist
- Código de despliegue (branch `gcaddeo/taptic-force`, commit `53b9952`): https://github.com/gcaddeo/taptic-force
- README de despliegue del modelo piggybank (secciones 2-5): `deploy/taptic_piggybank_20261129/README.md` dentro del repositorio de código
- Modelo base del backbone: Qwen3-VL-2B-Instruct (ruta local `~/models/Qwen3-VL-2B-Instruct`; repositorio público de Qwen en Hugging Face)
- Modelos de comparación citados: `..._cardv2_nohaptic_base` y `..._cardv2_haptic_nowrist` (mismo autor NOHAPTIC en Hugging Face)
