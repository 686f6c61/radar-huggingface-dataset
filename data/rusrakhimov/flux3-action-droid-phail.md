# rusrakhimov/flux3-action-droid-phail

## Resumen

`flux3-action-droid-phail` es un fine-tuning del modelo de accion y video FLUX 3 Action DROID de Black Forest Labs, orientado a aprendizaje por imitacion en robotica manipulativa. Lo publica el equipo T (Ruslan Rakhimov y George Bredis) dentro de la competicion Nebius x Positronic Physical AI y lo referencia al pipeline `robotics`, con soporte para el brazo Franka, el dataset DROID y entornos simulados MolmoSpaces. El repositorio contiene dos checkpoints, `S2` (paso 6.000 original) y `ht-6300` (modelo de 300 pasos del paso 6.300), cada uno con `model.safetensors` de 7.105.781.376 bytes.

El modelo predice un bloque de acciones de tamano 32 a 15 fps con un solo paso de inferencia (`num_inference_steps=1`, `sampler=cosmos_unipc`, `sampler_shift=5.0`, `guidance_scale=1.0`). Es relevante porque demuestra que un modelo base de gran escala de Black Forest Labs puede adaptarse a control roboto real de un solo paso, con 124 aciertos de 180 intentos (68,9%) en la final sobre robot real y un 5.o puesto de 142 equipos tras el desempate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo diffusion/flow matching con cabezas de accion; inferencia de un solo paso con `cosmos_unipc`) |
| Parametros totales | 7.105.781.376 bytes de pesos en `model.safetensors` (en `fp8r`, E4M3); numero exacto de parametros no disponible |
| Parametros activos | No disponible (no consta como MoE) |
| Longitud de contexto | No disponible en terminos de tokens; ventana de observacion `n_obs_steps=1` y `chunk_size=32` acciones |
| Tipos de cuantizacion | `fp8r` con pesos E4M3, una escala fp32 por fila y cabezas de accion en BF16 |
| Idiomas soportados | No disponible (modelo de robotica, no generativo de texto) |
| Licencia | FLUX Kommunity License v1.0 (`flux-kommunity-license`), solo uso no comercial |
| Formato de pesos | `safetensors` (`model.safetensors`), con `config.json` y `manifest.json` por checkpoint |

## Arquitectura y entrenamiento

El modelo parte de FLUX 3 Action DROID de Black Forest Labs y se ajusta por fine-tuning a partir de su version de un solo paso. La inferencia usa `sampler=cosmos_unipc` con `num_inference_steps=1`, `sampler_shift=5.0`, `guidance_scale=1.0`, `guidance_scale_action=1.0`, `n_obs_steps=1`, `chunk_size=32` y `fps=15`. Los pesos se exportan en `fp8r` (E4M3) con una escala fp32 por fila y cabezas de accion en BF16, lo que permite inferencia de baja latencia en un solo paso.

El conjunto de entrenamiento combina dos mitades: DROID (cada cuarto bloque de 1.000 episodios, empezando por el primero, con 15.260 demostraciones elegibles) y aproximadamente 12.800 demostraciones guionizadas de MolmoSpaces en casas del conjunto de entrenamiento `procthor-10k`, excluyendo las casas de benchmark. Para el modelo de 300 pasos se anadieron 2.269 demostraciones que mantienen el resultado durante el segundo completo que exige la competicion, aportando alrededor de una cuarta parte de las muestras de continuacion. El paso 6.300 fue el primer checkpoint que supero el chequeo conjunto de error sobre 80 ventanas de DROID y 8 semillas de inferencia: con 8 fotogramas obtuvo 0,04672 (dentro del limite de 0,04709), mientras que con los 4 fotogramas espaciados usados en servicio lo superaba (0,05182).

El servidor solicita el siguiente bloque de acciones de forma anticipada (`FLUX_LEAD=mean:2.0`), vuelve a abrir la pinza a 0,30 y la cierra a 0,5 (`FLUX_GRIP_SNAP=0.30,0.5`), y predice 4 de 8 fotogramas futuros de video (`FLUX_VIDEO_FRAMES=4`, `FLUX_VIDEO_FRAME_IDX=1,3,5,7`).

## Capacidades

- Control roboto de un solo paso: genera bloques de 32 acciones a 15 fps a partir de una observacion (`n_obs_steps=1`).
- Manipulacion con pinza: tareas como apilar tres vasos con un Franka real, exitosa en 10 de 14 intentos segun el autor.
- Prediccion de fotogramas futuros de video (world model): hasta 8 fotogramas, de los que en inferencia se usan 4 espaciados (indices 1, 3, 5 y 7).
- Ejecucion en entornos simulados (MolmoSpaces, casas Procthor-10k) y transferencia a robot real.
- Inferencia determinista con una sola iteracion del sampler (`cosmos_unipc`), pensada para baja latencia en bucle cerrado.
- Soporte de pausa y continuacion nativa (`FLUX_LEAD`), con umbrales de apertura y cierre de pinza configurables.
- No se documentan capacidades de texto, vision generica, tool calling, agentes, audio ni multimodalidad conversacional.

## Casos de uso

- Apilado de objetos con un Franka real: el modelo predice bloques de 32 acciones con apertura de pinza a 0,30 y cierre a 0,5; el autor reporta 10 de 14 intentos exitosos en el apilado de tres vasos, lo que lo hace adecuado para tareas pick-and-place de precision moderada.
- Evaluacion rapida de politicas en simulacion MolmoSpaces: gracias a la inferencia de un solo paso y a la prediccion de 4 fotogramas espaciados, es posible ejecutar barridos de hiperparametros (umbrales de pinza, `FLUX_LEAD`) sin costes de rollout largos.
- Transferencia sim-a-real: al haberse entrenado con una mezcla cercana a 50/50 entre DROID y MolmoSpaces, sirve para validar politicas guionizadas en simulacion antes de desplegar en hardware real.
- Competiciones robóticas con restriccion temporal: el cumplimiento de una condicion de mantenimiento de un segundo (2.269 demostraciones anadidas) y la carga anticipada de bloques facilitan el cumplimiento de restricciones de tiempo en tareas cronometradas.
- Investigacion sobre politicas de un paso frente a muestreo iterativo: la configuracion `num_inference_steps=1` y el sampler `cosmos_unipc` sirven de linea base para comparar calidad frente a metodos de difusion multicapa.
- Prediccion de video a corto plazo como senal auxiliar: la emision de 4 de 8 fotogramas futuros permite usarla como modelo de mundo para depurar politicas cuando el robot real falla en fases concretas.
- Reproduccion de la imagen de servicio: los scripts del repositorio verifican los 44 hashes de capa y el digest del manifiesto original, lo que permite reconstruir la imagen exacta con la que se obtuvieron los resultados oficiales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Final sobre robot real (intentos puntuados) | 124 de 180 (68,9%), empatado en primer puesto con otros cuatro equipos |
| Puntuacion final tras desempate (simulacion oculta) | 0,4894; 5.o de 142 equipos |
| Leaderboard publico de simulacion | 0,5444; 16.o puesto con la ultima submission |
| Prueba oculta de simulacion | Una de las 14 plazas para la final |
| Apilado de tres vasos (Franka real) | 10 de 14 intentos |
| Error de chequeo conjunto (80 ventanas DROID, 8 semillas) | 0,04672 con 8 fotogramas (limite 0,04709); 0,05182 con 4 fotogramas espaciados |

Comparativa interna: cuatro fotogramas espaciados frente a ocho, con pesos del paso 6.000 y umbral de reapertura de 0,30.

| Comparativa | Diferencia en tasa de exito (puntos porcentuales) [IC 95%] |
|---|---|
| Primeras 2 vs 7 ejecuciones | +5,6 [+1,5, +9,6] |
| 5 vs 7 ejecuciones | +4,30 [+1,03, +7,49] |
| Ultimas 6 vs 7 ejecuciones | +3,63 [+0,47, +6,71] |
| 320 pares MolmoSpaces independientes | -1,9 [-7,2, +3,1], inconcluyente |

No se han publicado resultados de benchmarks en la informacion disponible sobre tareas de texto, vision general o estandares como MMLU o HumanEval, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 7,11 GB por checkpoint en `fp8r`; el autor pide 15 GB de espacio temporal adicional mas alla de los pesos (unos 22 GB de disco, no necesariamente de VRAM).
- GPU recomendadas: no se especifican; por tamano de pesos, caben en GPUs consumer de gama alta con 24 GB (RTX 3090/4090), aunque no hay datos publicados de latencia ni throughput.
- Cabida en GPU consumer: probable en tarjetas de 24 GB o mas; no confirmado por el autor.
- Despliegue: el flujo indicado usa Hugging Face CLI, GNU tar, `crane`, `jq`, `sha256sum` y CPython 3.12.16 con zlib 1.3.2 para reconstruir la imagen de inferencia desde el repositorio `rakhimovv/flux3-action-phail`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modelo de un solo paso (`num_inference_steps=1`) y el adelanto de bloque (`FLUX_LEAD=mean:2.0`) estan disenados para minimizar latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rusrakhimov/flux3-action-droid-phail` | 7,11 GB en pesos `fp8r` | 1 observacion, 32 acciones por bloque, 15 fps | 124/180 en robot real; 0,4894 tras desempate | FLUX Kommunity License (no comercial) | Hugging Face (0 descargas) |
| `black-forest-labs/flux-3-action-droid` | No disponible | No disponible | Base del fine-tuning, sin cifras comparativas | FLUX Kommunity License | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos de control roboto equivalentes publicados junto a esta ficha para completar una comparativa mas extensa.

## Limitaciones y advertencias

- Licencia no comercial: la FLUX Kommunity License v1.0 impide usar estos pesos derivados con fines comerciales; cualquier uso comercial necesita permiso directo de Black Forest Labs Inc.
- Riesgo de sobreajuste al brazo Franka y al entorno de competicion: el entrenamiento se realizo sobre DROID y casas `procthor-10k`, con exclusion de las casas de benchmark; el rendimiento en otros manipuladores o entornos no esta verificado.
- La prueba con 4 fotogramas espaciados frente a 8 es parcialmente inconcluyente (-1,9 puntos en 320 pares MolmoSpaces) y los intervalos de confianza del leaderboard no incluyen la variacion entre ejecuciones, segun el propio autor.
- La comparativa de 4 fotogramas frente a 8 usada para el modelo de 300 pasos lo dio por fallido en el chequeo de error (0,05182 frente al limite de 0,04709), aunque se sirvio con ese modo.
- No hay datos de idiomas ni de capacidades de razonamiento, vision generica o tool calling; es un modelo de robotica especializado, no un modelo de lenguaje.
- Repositorio con 0 descargas y 0 likes, creado el 18 de diciembre de 2026 y actualizado el 20 del mismo mes: no hay evidencia externa de uso en produccion.
- Requiere igualmente una pila de software concreta (Python 3.12.16, zlib 1.3.2, `crane`, `jq`) para reconstruir la imagen; desviaciones pueden romper la reproducibilidad de los resultados.
- Riesgo de alucinacion de trayectorias: si la observacion se sale de la distribucion de entrenamiento (cambios de iluminacion, objetos nuevos, camaras distintas), las acciones generadas pueden ser incorrectas sin senal explicita de error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusrakhimov/flux3-action-droid-phail
- Artículo del autor: https://huggingface.co/blog/rusrakhimov/top-5-of-142-physical-ai-competition
- Código y reconstruccion de imagen: https://github.com/rakhimovv/flux3-action-phail
- Resultados y repeticiones: https://github.com/rakhimovv/flux3-action-phail/blob/main/README.md#results-and-replays
- Receta de entrenamiento y exportacion: https://github.com/rakhimovv/flux3-action-phail/blob/main/README.md#training-and-export
- Verificacion de la submission: https://github.com/rakhimovv/flux3-action-phail/blob/main/README.md#check-submission-43247872e8543197
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-droid
- Perfil del coautor: https://huggingface.co/GeorgeBredis
