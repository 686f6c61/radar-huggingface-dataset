# NOHAPTIC/2026-12-04_cardv2_nohaptic_base

## Resumen

`NOHAPTIC/2026-12-04_cardv2_nohaptic_base` es una política robótica (policy) basada en T-Rex, el framework del Istituto Italiano di Tecnologia (hsp-iit), especializada en la tarea "coger la tarjeta de crédito e introducirla en la cartera". Se trata de un fine-tuning sobre el modelo base T4 (sin feedback háptico) usando 130 demostraciones de teleoperación de la colección `NOHAPTIC/credit_card_new` (revisión del 3 de diciembre de 2026), grabadas por los mismos operadores con la cámara de muñeca activa y sin feedback de guante háptico.

El modelo forma parte de un estudio comparativo sobre el papel del tacto en políticas visuomotoras: existe una pareja con haptic (`..._cardv2_haptic_base`) y una variante sin cámara de muñeca (`..._cardv2_nohaptic_nowrist`). La política recibe dos cámaras, fuerza en las yemas de los dedos de la mano XHand y la pose del brazo, y planifica 1,6 s hacia delante con una latencia de unos 0,26 s por decisión. Su relevancia radica en que demuestra que un modelo de 8,4 GB puede ejecutar tareas de manipulación fina (inserción de tarjeta) con una precisión offline de 26,1 mm sobre demostraciones no vistas, y cuantifica explícitamente cuánto depende de la visión del contacto (+12,7 mm de error al enmascarar cámaras) frente al tacto (+0,07/+0,14 mm con tacto a cero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T-Rex policy (fine-tuning de T4, base Qwen3-VL-2B-Instruct con encoder táctil VQ-VAE) |
| Parametros totales | no disponible (pesos `model.pt` de 8,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (planificación de 1,6 s hacia delante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada por instrucción en texto, p. ej. `Take the credit card and insert it in the wallet.`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), más `touch_encoder/vq2_v3_k64x2_delta.pt`, `config.json`, `processor/`, `stats_data.json` |

## Arquitectura y entrenamiento

La política se construye sobre T-Rex, un framework de imitación visuomotora que combina un backbone vision-language (Qwen3-VL-2B-Instruct) con un encoder táctil discreto (VQ-VAE `vq2_v3_k64x2_delta.pt`) y estadísticas de fuerza. Las entradas son dos cámaras (incluida la de muñeca), la fuerza en las puntas de los dedos de la mano XHand y la pose del brazo; el guante háptico nunca es entrada de la política. La salida es una trayectoria planificada a 1,6 s.

El entrenamiento se realizó con 130 grabaciones completas (incluida la fase de release, repitiendo la última acción más allá del final) y manteniendo los fotogramas alrededor de las pausas de teleoperación. Se entrenó durante 17 épocas, aproximadamente 10.000 pasos, con el mismo recetario que los modelos "piggybank" del estudio. No se especifica en la información disponible si hubo RLHF, DPO ni la composición exacta del dataset más allá de las 130 grabaciones y los operadores.

## Capacidades

- Generación de planes de movimiento robótico a 1,6 s vista, con replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Condicionamiento por instrucción textual (`caption`), en este caso la tarea de inserción de tarjeta.
- Fusión multimodal de dos cámaras, fuerza táctil (XHand) y pose del brazo.
- Modo `touch_off` para ablación en robot: sustituye las entradas táctiles por las de "tacto ausente" vistas en entrenamiento.
- Modo `wrist_off` (variante separada) para evaluar el efecto de la cámara de muñeca.
- Autotest offline reproducible con decisiones guardadas (`selftest/cardv2_nohaptic_base_selftest.npz`).
- Registro de metadatos por decisión: `touch_off`, `wrist_off`, `slow_ns`, `latency_ms`, `touch_valid`, `commands`.

## Casos de uso

- Manipulación robótica de inserción fina: el modelo planifica la trayectoria para introducir una tarjeta en una cartera, una tarea de tolerancia estrecha donde la precisión de 26,1 mm offline y la replanificación a 2,5-3 Hz permiten corregir desviaciones durante la ejecución.
- Estudio de ablación táctil: con `touch_off=True` se puede medir en robot cuánto aporta el feedback de fuerza, comparando directamente con la pareja `..._cardv2_haptic_base`.
- Evaluación de la contribución visual: la variante `..._cardv2_nohaptic_nowrist` y el experimento de cámaras enmascaradas (+12,7 mm) permiten cuantificar la dependencia de la visión del contacto.
- Benchmarking reproducible entre políticas: el autotest con 76 decisiones de 3 demostraciones held-out y la verificación en L40S (0,00 mm, 0,00 grados, 0,25 s por decisión, 7,9 GiB) sirven como referencia para comparar otras políticas en el mismo hardware.
- Recolección de datos de campo: el modelo está pensado para ejecutarse en robot con registro de éxito/fallo (tarjeta dentro y liberada, fallo de agarre, deslizamiento, choque con el borde, etc.) y posiciones de tarjeta y cartera, lo que facilita campañas de evaluación estandarizadas.
- Integración en pipelines de investigación de imitación: al estar fijado el commit `53b9952` de la rama `gcaddeo/taptic-force`, se puede reproducir el entorno de ejecución en un cluster propio.

## Benchmarks y rendimiento

Datos offline del autor (distancia media entre el plan y el movimiento del operador sobre 1,6 s; menor es mejor):

| Conjunto held-out | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off (limpio / cámaras enmascaradas) |
|---|---|---|---|---|
| Grabaciones con feedback de guante (TAPTIC) | 26,2 mm | 52,2 mm | +14,7 mm | +0,03 / +0,09 mm |
| Grabaciones sin feedback de guante (NOHAPTIC, propio tipo) | 26,1 mm | 47,5 mm | +12,7 mm | +0,07 / +0,14 mm |

Verificación en cluster (job 8153):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,25 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (76 decisiones de 3 demostraciones held-out) | 1,2 mm de media (una muestra cada vez en lugar de batch) |

En otra GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en NVIDIA L40S durante el autotest; los pesos ocupan 8,4 GB en disco.
- GPU recomendadas: NVIDIA L40S (verificado); cualquier GPU con al menos ~8 GiB de VRAM libre debería poder cargar la política, aunque no se han publicado pruebas en otras.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras; el tamaño (8,4 GB) sugiere que cabría en GPUs de consumo con 12-16 GiB, pero no está verificado en la información disponible.
- Opciones de despliegue: `TapticPolicy` del repositorio T-Rex (commit `53b9952` de la rama `gcaddeo/taptic-force`), con `scripts/taptic/deploy/taptic_policy.py selftest` para verificación; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,26 s por decisión (0,25 s medidos en L40S); planificación de 1,6 s; replanificación cada 3-4 slots (2,5-3 decisiones por segundo); nunca dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / plan | Rendimiento offline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NOHAPTIC/2026-12-04_cardv2_nohaptic_base` (este) | T-Rex, sin feedback háptico, cámara de muñeca activa | 1,6 s de plan | 26,1 mm (held-out NOHAPTIC) | no disponible | Hugging Face, 8,4 GB |
| `..._cardv2_haptic_base` | T-Rex, con demostraciones hápticas | 1,6 s de plan | no disponible en esta ficha (pareja del estudio) | no disponible | Hugging Face (referenciado) |
| `..._cardv2_nohaptic_nowrist` | T-Rex, sin feedback háptico y sin cámara de muñeca | 1,6 s de plan | no disponible en esta ficha | no disponible | Hugging Face (referenciado) |
| Modelos "piggybank" del mismo estudio | T-Rex, misma receta (17 épocas, ~10.000 pasos) | 1,6 s de plan | no disponible en esta ficha | no disponible | Hugging Face (referenciado) |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar al autor antes de desplegar en producción.
- El modelo está especializado en una única tarea ("Take the credit card and insert it in the wallet."); no es un modelo generalista.
- Dependencia fuerte de la visión del contacto: enmascarar las cámaras cerca del contacto añade +12,7 mm de error; el tacto aporta poco en esta variante (+0,07/+0,14 mm con tacto a cero), lo que sugiere que la política apenas usa la señal de fuerza.
- El error en la fase de release es alto (47,5 mm en grabación completa frente a 26,1 mm), por lo que la liberación de la tarjeta es el punto más débil.
- Los resultados offline solo sirven para ordenar modelos; la evaluación definitiva requiere ejecución en robot con el protocolo de éxito/fallo descrito por el autor.
- El código está fijado a un commit concreto (`53b9952`) y a la rama `gcaddeo/taptic-force`; commits posteriores pueden cambiar el comportamiento.
- En otra GPU distinta de la L40S se espera una diferencia de autotest de ~1 mm.
- No se dispone de información sobre sesgos, idiomas soportados ni composición detallada del dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero sí en el sentido de que el plan puede ser incorrecto si las entradas (cámaras, fuerza, pose) están fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-04_cardv2_nohaptic_base
- Repositorio T-Rex: https://github.com/hsp-iit/T-Rex (commit `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`)
- Documentación de ejecución del modelo: `HOW_TO_RUN.md` (en el repositorio del modelo)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (en el repositorio T-Rex)
- Modelos comparados: `NOHAPTIC/2026-12-04_cardv2_haptic_base` y `NOHAPTIC/2026-12-04_cardv2_nohaptic_nowrist` (en Hugging Face)
- Resultados de búsqueda web: no relevantes para este modelo (enlaces sobre mudanzas internacionales, sin relación con la ficha).
