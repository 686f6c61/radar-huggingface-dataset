# Noctis12138/pi05-ego16retarget-robot32-v2-30k

## Resumen

pi05-ego16retarget-robot32-v2-30k es un checkpoint de politica robotica bimanual obtenido por ajuste fino completo del modelo base pi0.5 de OpenPI (Physical Intelligence), desarrollado por el usuario Noctis12138. Resuelve el problema de control visuomotor de un brazo robotico bimanual Rokae en seis tareas manipulativas, combinando datos de robot real con datos egocentricos retargetizados. El modelo es relevante porque documenta una receta de mezcla de datos (32 muestras de robot + 16 de ego por lote global de 48) con correcciones tecnicas concretas sobre una version previa (v1), incluida la restauracion de la supervision de relleno en las dimensiones de accion 14 a 31.

La arquitectura subyacente es pi0.5, un modelo vision-language-action con backbone derivado de Gemma, que predice horizontes de accion de 50 pasos y 32 dimensiones (solo las 14 primeras son validas). El checkpoint exportado corresponde al paso 30000 con pesos EMA, en formato Orbax/JAX bfloat16, con un tamano de repositorio de 12,5 GB. No se publican datos de parametros totales ni de longitud de contexto en la informacion disponible.

La ficha se centra en el uso previsto: pruebas en robot real con el controlador `legacy_rtc_hybrid`, sin cambios de codigo de despliegue respecto a los checkpoints de referencia. El autor reporta una mejora de exito en pruebas reales frente a la variante solo-robot (47/60) y frente a la v1 (51/60), aunque el resultado de esta v2 no se cuantifica en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action pi0.5 (OpenPI), transformer con backbone derivado de Gemma; accion de horizonte 50 y 32 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_token_len por defecto 200 para el prompt) |
| Tipos de cuantizacion | no disponible (pesos exportados en bfloat16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (prompts de lenguaje natural; el autor no declara cobertura idiomatica) |
| Licencia | other (derivada de OpenPI Apache 2.0 y de componentes Gemma con LICENSE_GEMMA.txt y NOTICE) |
| Formato de pesos | Orbax/JAX (51 arrays, ~12 GB), bfloat16 |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y se ajusta de forma completa con learning rate constante de 5e-5, warmup de 1000 pasos, EMA 0.999, semilla 42, optimizador AdamW con `clip_gradient_norm=1.0` y muestreo Beta(1.5, 1). El lote global es de 48: 32 muestras del dataset `rokae_bimanual_6task` (rev `3ef2361`) y 16 muestras egocentricas, repartidas en 4 GPUs con FSDP. Se aplica dropout de 0.15 en las camaras de muneca, desactivado a partir del paso 24000. El entrenamiento llega a 30000 pasos y el checkpoint exportado es el de EMA.

La innovacion principal respecto a la v1 es la restauracion de la supervision de relleno: se activa `action_loss_mask[..., 14:] = True` con objetivo exacto 0.0 tanto en robot como en ego, lo que elimina ruido de alta frecuencia en los chunks bajo el muestreador de despliegue. Ademas, las acciones egocentricas se expresan en el sistema de referencia canonico de muneca del robot `R_canon` (media Markley/L2 sobre 192 y 158 fotogramas) y las componentes rotacionales 6D `[3,4,5,10,11,12]` se enmascaran a False. El pipeline `retarget_v2.py` aplica limpieza geometrica en tres fases (FOV, glitch de pose de cabeza, teleport de camara), etiquetado de pinza con `recipe=tier3_all_masked`, `tier=3`, `dwell=none`, proteccion de recorrido de 8,5 cm y repintado consistente de robot (Option R1) con ProPainter y MuJoCo. El etiquetado linguistico usa `caption_mode=v1_tags_plus_deterministic_cup_fix`.

En inferencia, el modelo recibe tres imagenes (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) redimensionadas con pad a 224x224 y normalizadas a [-1, 1], un vector de estado de 32 dimensiones a cero (no se usa estado medido) y un prompt tokenizado con PaligemmaTokenizer a 200 tokens. La salida son acciones [B, 50, 32] con `num_steps=10`, desnormalizadas con `a = (y + 1) / 2 * (q99 - q01 + 1e-6) + q01` usando `norm_stats.json` byte a byte identico al de la linea base.

## Capacidades

- Generacion de acciones motoras bimanuales de horizonte 50 para un robot Rokae en seis tareas: `block_cup`, `swap`, `cup_stack`, `drawer`, `toothbrush` y `pomegranate`.
- Control visuomotor a partir de tres camaras (vista base y dos vistas de muneca) con mascaras de imagen activas en las tres.
- Generacion de trayectorias con posicion y rotacion (representacion 6D) mas dimension de pinza absoluta (1 abierta, 0 cerrada).
- Condicionamiento por prompt de lenguaje natural tokenizado con PaligemmaTokenizer.
- Inferencia con muestreo de 10 pasos y controlador `legacy_rtc_hybrid` sin modificaciones.
- No se documenta soporte de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible.

## Casos de uso

- Manipulacion bimanual de laboratorio: el modelo ejecuta las seis tareas entrenadas sobre el montaje Rokae, con errores de posicion de 1,87 a 3,05 mm en los primeros 10 pasos por tarea, adecuado para validacion en banco.
- Pruebas de regresion de politicas: sirve como referencia frente a `maple0617/pi05-robot32-30k` y la v1, permitiendo comparar tasas de exito con el mismo controlador y el mismo `norm_stats.json`.
- Investigacion en mezcla robot-ego: el repositorio incluye `recipe.json` con hashes de datos, codigo y estadisticas, util para reproducir la receta de 32+16 por lote.
- Ajuste fino posterior sobre tareas nuevas: al ser un ajuste completo de `pi05_base`, se puede partir de estos pesos para especializar en otras tareas, aunque el repositorio no incluye estado del optimizador ni permite reanudar el entrenamiento.
- Validacion de robustez de pinza: con tasas de `grip_missed` entre 0.005 y 0.026 por tarea, es util para estudiar fallos de agarre en entornos controlados.
- Analisis de suavidad de trayectoria: las metricas `jerk_in` (0.643), `jerk_splice` (1.545) y `flips_per_arm_episode` (4.146) permiten evaluar la calidad dinamica de las acciones generadas en brazos bimanuales.
- Despliegue en entornos con JAX: el checkpoint Orbax se carga con `openpi.models.model.restore_params` y `Pi0Config(pi05=True, action_horizon=50, discrete_state_input=False)`, integrable en pipelines de evaluacion existentes.

## Benchmarks y rendimiento

| Metrica | Paso 20000 | Paso 25000 | Paso 30000 |
|---|---|---|---|
| `noise_norm_pos` | 0.001459 | 0.001440 | 0.001761 |
| `noise_norm_rot` | 0.001689 | 0.001648 | 0.001897 |
| `pad_rms_final` | 0.001214 | 0.001168 | 0.001492 |
| `v_pad_rms_err` | 0.006258 | 0.005922 | 0.006028 |
| `err10_mm` | 2.699 (FAIL, umbral 2.60) | 2.442 | 2.278 |
| `err10_mm_zero_init` | 2.282 | 2.054 | 1.965 |
| Veredicto Table A | FAIL | PASS | PASS |

| Tarea (paso 30000) | `pos_err_mm_1_10` | `grip_missed` | `grip_dt_abs_p90` |
|---|---|---|---|
| block_cup | 1.87 | 0.012 | 5.0 |
| swap | 2.14 | 0.026 | 8.0 |
| cup_stack | 2.72 | 0.019 | 6.0 |
| drawer | 2.83 | 0.026 | 6.0 |
| toothbrush | 3.05 | 0.005 | 5.0 |
| pomegranate | 2.28 | 0.021 | 6.0 |

Table B (paso 30000): `jerk_in` 0.643, `jerk_splice` 1.545, `flips_per_arm_episode` 4.146, veredicto PASS sin fallos. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tasa de exito en robot real de esta v2 no se cuantifica en la model card; solo se citan 47/60 para la linea base solo-robot y 51/60 para la v1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 12,5 GB en bfloat16, por lo que se requiere al menos esa capacidad mas el overhead del runtime JAX y del backbone.
- GPUs recomendadas: no especificadas por el autor. El entrenamiento se realizo en 4 GPUs con FSDP (8 muestras de robot y 4 de ego por GPU), lo que sugiere GPUs de centro de datos tipo A100 o H100.
- Cabe en GPU de consumo: no confirmado; con 12,5 GB de pesos en bfloat16, una GPU de 24 GB podria alojarlos, pero no hay validacion publicada.
- Opciones de despliegue: carga nativa con OpenPI/JAX mediante `restore_params` y `Pi0Config`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia usa `sample_actions(..., num_steps=10)` con salida [B, 50, 32].
- Incluye `tools/selftest_pi05_export.py` (por defecto N=128) para verificar la ruta de despliegue leyendo `exported_step` de `recipe.json`.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Paso | Exito real reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-ego16retarget-robot32-v2-30k (este) | robot32 + ego16 retarget v2 | 30000 | no cuantificado en la card | other (OpenPI + Gemma) | Hugging Face, 12,5 GB |
| Noctis12138/pi05-ego16retarget-robot32-30k (v1) | robot32 + ego16 v1 | 30000 | 51/60 | other | Hugging Face |
| maple0617/pi05-robot32-30k | solo robot | 30000 | 47/60 | no disponible | Hugging Face |

Los tres comparten `pi05_base`, `norm_stats.json` byte a byte identico y el mismo controlador `legacy_rtc_hybrid`. La diferencia de esta v2 es la supervision de relleno restaurada, la limpieza de trayectorias retargetizadas y el repintado consistente de robot.

## Limitaciones y advertencias

- El modelo esta especializado en un unico montaje robotico Rokae bimanual y seis tareas concretas; no generaliza a otros robots ni a tareas fuera de la distribucion de entrenamiento.
- El estado de entrada se fuerza a cero (32 dimensiones); no utiliza la propriocepcion medida, lo que limita la correccion ante desviaciones fisicas.
- Solo las 14 primeras dimensiones de accion son validas; las dimensiones 14 a 31 se supervisan a cero y no deben interpretarse como acciones reales.
- Riesgo de alucinacion y sesgos: no documentado por el autor; al ser una politica motora, el fallo se manifiesta como acciones incorrectas o agarres fallidos (`grip_missed` de hasta 0.026 en `swap` y `drawer`).
- La licencia es "other": los pesos son obra derivada de OpenPI (Apache 2.0) y de componentes Gemma, sujetos a `LICENSE_GEMMA.txt`, `NOTICE` y a la seccion 3.2 y la politica de usos prohibidos de los terminos de Gemma. El repositorio no concede derechos de redistribucion de los datos de entrenamiento.
- No incluye estado del optimizador, datos de entrenamiento ni checkpoints intermedios; no es posible reanudar el entrenamiento desde este repositorio.
- El paso 20000 no supera el umbral de `err10_mm` (2.699 frente a 2.60), por lo que solo los pasos 25000 y 30000 pasan las compuertas de la Table A.
- No hay datos publicados de latencia, throughput ni requisitos minimos de GPU; la validacion en produccion requiere ejecutar el script de autodiagnostico incluido.
- Cobertura idiomatica del prompt no declarada; el etiquetado linguistico se limpio con `caption_mode=v1_tags_plus_deterministic_cup_fix`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noctis12138/pi05-ego16retarget-robot32-v2-30k
- Linea base solo-robot: https://huggingface.co/maple0617/pi05-robot32-30k
- Version previa v1: https://huggingface.co/Noctis12138/pi05-ego16retarget-robot32-30k
- OpenPI (framework y modelo base pi0.5): https://github.com/Physical-Intelligence/openpi
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs o demos.
