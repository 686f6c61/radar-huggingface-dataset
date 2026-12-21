# rusrakhimov/flux3-action-droid-phail

## Resumen

`flux3-action-droid-phail` es un ajuste fino (fine-tune) del modelo de robótica FLUX 3 Action DROID de Black Forest Labs, publicado por Ruslan Rakhimov (equipo **t**, junto a George Bredis) como su envío para la competición Nebius x Positronic Physical AI. El modelo es un policy de control robótico que, dado un estado de observación, predice un chunk de acciones y fotogramas de vídeo futuros en un único paso de inferencia (`num_inference_steps=1`, sampler `cosmos_unipc`), lo que lo hace apto para control en tiempo real a 15 FPS con chunks de 32 acciones.

El ajuste se realizó sobre demostraciones reales de DROID (15.260 episodios elegibles) y aproximadamente 12.800 demostraciones simuladas de MolmoSpaces en casas de entrenamiento de procthor-10k, mezclando además 2.269 demostraciones con retención de un segundo completo. El resultado es un checkpoint que, en el robot real Franka, apiló tres vasos en 10 de 14 intentos y que en la final de la competición empató en primer puesto en robot real (124 de 180 intentos, 68,9 %) y quedó 5.º de 142 equipos tras el desempate por simulación (0,4894).

Su relevancia radica en que demuestra que un policy de difusión de un solo paso, entrenado con mezcla de datos reales y simulados, puede alcanzar rendimiento competitivo en manipulación robótica real con hardware modesto (pesos de ~7,1 GB en fp8 E4M3). El repositorio contiene dos checkpoints: `S2/` (paso 6.000 original) y `ht-6300/` (modelo de 300 pasos, paso 6.300, que es el que carga el servidor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de acción y vídeo (policy robótico) basado en FLUX 3 Action DROID; sampler `cosmos_unipc` de un solo paso; cabezas de acción en BF16 |
| Parametros totales | No disponible (tamaño de pesos: 7.105.781.376 bytes por checkpoint) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; configuración de observación: `n_obs_steps=1`, `chunk_size=32`, `fps=15` |
| Tipos de cuantizacion | `fp8r` con pesos E4M3, una escala fp32 por fila y cabezas de acción BF16 |
| Idiomas soportados | No disponible (modelo robótico, sin capacidades de lenguaje) |
| Licencia | FLUX Kommunity License v1.0 (`flux-kommunity-license`), solo uso no comercial |
| Formato de pesos | `safetensors` (`model.safetensors`, `config.json`, `manifest.json`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint one-step de `black-forest-labs/flux-3-action-droid`. La configuración compartida por ambos checkpoints (`S2/` y `ht-6300/`) especifica `sampler=cosmos_unipc`, `num_inference_steps=1`, `sampler_shift=5.0`, `guidance_scale=1.0`, `guidance_scale_action=1.0`, `n_obs_steps=1`, `chunk_size=32` y `fps=15`. Es decir, el policy predice en un único paso de difusión un chunk de 32 acciones futuras y, opcionalmente, fotogramas de vídeo futuros (en servicio se predicen 4 de 8 fotogramas, índices 1, 3, 5 y 7). Los pesos se exportan en `fp8r` (E4M3 con escala fp32 por fila) y las cabezas de acción en BF16.

El entrenamiento combinó dos fuentes: la mitad de los ejemplos provienen de DROID (cada cuarto bloque de 1.000 episodios, empezando por el primero, dando 15.260 demostraciones elegibles) y la otra mitad de unas 12.800 demostraciones scriptadas de MolmoSpaces en casas de entrenamiento de procthor-10k, excluyendo las casas de benchmark. Para el modelo de 300 pasos (`ht-6300`) se añadieron 2.269 demostraciones que mantienen el resultado durante el segundo completo exigido por la competición, aportando aproximadamente un cuarto de las muestras de continuación. El paso 6.300 fue el primer guardado que superó la comprobación conjunta de error sobre 80 ventanas de DROID y ocho semillas de inferencia: con ocho fotogramas el error fue 0,04672 (dentro del límite de 0,04709); con los cuatro fotogramas espaciados usados en servicio lo superó (0,05182).

## Capacidades

- Predicción de chunks de acción robótica: genera 32 acciones por inferencia a 15 FPS en un único paso de difusión.
- Predicción de fotogramas de vídeo futuros: puede predecir 4 de 8 fotogramas futuros (`FLUX_VIDEO_FRAMES=4`, `FLUX_VIDEO_FRAME_IDX=1,3,5,7`).
- Control de pinza: umbrales de apertura/cierre configurables (`FLUX_GRIP_SNAP=0.30,0.5`).
- Solicitud anticipada del siguiente chunk de acción (`FLUX_LEAD=mean:2.0`).
- Manipulación de objetos en robot real Franka: apilado de tres vasos en 10 de 14 intentos.
- Generalización sim-to-real: entrenado con mezcla de DROID real y MolmoSpaces simulado.
- No dispone de capacidades de lenguaje, visión general, tool calling ni agentes conversacionales; su dominio es exclusivamente el control robótico.

## Casos de uso

- Apilado y manipulación de objetos en robot Franka: el modelo predice chunks de 32 acciones a 15 FPS en un solo paso, lo que permite cerrar el bucle de control en tiempo real para tareas como apilar vasos (10 de 14 intentos en robot real).
- Investigación en políticas de difusión de un solo paso: sirve como referencia reproducible para estudiar el compromiso entre número de pasos de difusión, número de fotogramas de vídeo predichos y tasa de éxito en manipulación.
- Evaluación sim-to-real: la mezcla de DROID real y MolmoSpaces simulado permite estudiar transferencia de políticas entrenadas en simulación a robot físico.
- Benchmarking en RoboLab y MolmoSpaces: el modelo y su receta de selección (comprobación conjunta de error sobre 80 ventanas de DROID y ocho semillas) son utilizables como línea base en competiciones y benchmarks de manipulación.
- Control de pinza con umbrales ajustables: los parámetros `FLUX_GRIP_SNAP` permiten adaptar el comportamiento de agarre a distintas tareas de pick-and-place sin reentrenar.
- Reproducción de envíos de competición: el repositorio incluye manifiestos y sumas SHA256 que permiten reconstruir la imagen exacta del envío `43247872e8543197` y verificar los 44 hashes de capa.
- Estudio de retención de estado: las 2.269 demostraciones con retención de un segundo permiten investigar políticas que mantienen el resultado tras la manipulación, requisito de tareas de competición.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Final robot real (equipo t) | 124 de 180 intentos (68,9 %), empatado en primer puesto con otros cuatro equipos |
| Desempate por simulación (tareas no publicadas) | 0,4894, 5.º de 142 equipos |
| Último envío en leaderboard público de simulación | 0,5444, 16.º |
| Apilado de tres vasos en Franka real | 10 de 14 intentos |
| Error conjunto (8 fotogramas, paso 6.300) | 0,04672 (límite 0,04709) |
| Error conjunto (4 fotogramas espaciados, paso 6.300) | 0,05182 (supera el límite) |

Comparación de cuatro fotogramas espaciados frente a ocho (mismo checkpoint paso 6.000, umbral de reapertura 0,30):

| Comparacion | Diferencia en tasa de exito (puntos porcentuales) [IC 95 %] |
|---|---|
| Primeros 2 vs 7 ejecuciones | +5,6 [+1,5, +9,6] |
| 5 vs 7 ejecuciones | +4,30 [+1,03, +7,49] |
| Final 6 vs 7 ejecuciones | +3,63 [+0,47, +6,71] |
| 320 pares separados de MolmoSpaces | −1,9 [−7,2, +3,1], no concluyente |

## Requisitos de hardware

- Pesos: 7.105.781.376 bytes por checkpoint (~7,1 GB) en `fp8r` E4M3; el repositorio completo ocupa 14,2 GB con los dos checkpoints.
- Espacio de trabajo adicional: 15 GB de scratch más allá de los pesos.
- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en fp8 más cabezas BF16 y buffers de inferencia sugieren un rango de 12-16 GB, pero no se ha publicado una medición.
- GPU recomendadas: no disponible; el modelo se ejecutó en el servidor de la competición, sin especificar el hardware.
- Encaje en GPU de consumo: no confirmado; el tamaño de pesos (~7,1 GB) es compatible con GPUs de 16 GB o más, pero no hay datos publicados de ejecución en RTX 4090 u otras.
- Opciones de despliegue: el flujo documentado usa la CLI de Hugging Face (`hf download`), GNU tar, `crane`, `jq`, `sha256sum` y CPython 3.12.16 con zlib 1.3.2, mediante el script `image/build.sh check` del repositorio de código. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuración fija `num_inference_steps=1` y `fps=15`, lo que implica un presupuesto de 66,7 ms por chunk de 32 acciones, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rusrakhimov/flux3-action-droid-phail` | No disponible (~7,1 GB en fp8) | `chunk_size=32`, 15 FPS, 1 paso | 68,9 % en robot real (final); 0,4894 en desempate sim | FLUX Kommunity v1.0 (no comercial) | Hugging Face, 0 descargas |
| `black-forest-labs/flux-3-action-droid` (base) | No disponible | No disponible | No disponible | FLUX Kommunity v1.0 | Hugging Face |
| Otros equipos de la competición Physical AI | No disponible | No disponible | Cuatro equipos empatados en robot real con el equipo t; 142 equipos en total | No disponible | No disponible |

No se dispone de datos públicos de otros policies de acción comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: la FLUX Kommunity License v1.0 cubre estos pesos derivados solo para uso no comercial; cualquier uso comercial requiere autorización directa de Black Forest Labs Inc.
- Dominio restringido: el modelo es un policy robótico para Franka/DROID; no tiene capacidades de lenguaje, visión general ni tool calling.
- Riesgo de alucinación en predicciones de acción: como policy generativo, puede producir trayectorias plausibles pero incorrectas; no se han publicado tasas de fallo por tipo de tarea.
- Discrepancia entre configuración de entrenamiento y servicio: el checkpoint `ht-6300` supera el límite de error conjunto con los cuatro fotogramas espaciados usados en servicio (0,05182 frente a 0,04709), aunque lo cumple con ocho fotogramas.
- Intervalos de confianza de la comparativa de fotogramas: los intervalos del leaderboard remuestrean tareas con las ejecuciones fijas y omiten la variación entre ejecuciones; el test de MolmoSpaces fue no concluyente (−1,9 [−7,2, +3,1]).
- Dependencias de despliegue específicas: requiere CPython 3.12.16 con zlib 1.3.2, `crane`, `jq`, GNU tar y `sha256sum`, además de 15 GB de scratch; no hay soporte documentado para runtimes estándar de inferencia.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Idiomas no disponibles: al ser un modelo robótico, no aplica soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusrakhimov/flux3-action-droid-phail
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-droid
- Blog del autor (5.º de 142 en la Physical AI Competition): https://huggingface.co/blog/rusrakhimov/top-5-of-142-physical-ai-competition
- Repositorio de código e imagen (Apache-2.0): https://github.com/rakhimovv/flux3-action-phail
- Resultados y repeticiones: https://github.com/rakhimovv/flux3-action-phail/blob/main/README.md#results-and-replays
- Receta de entrenamiento y exportación: https://github.com/rakhimovv/flux3-action-phail/blob/main/README.md#training-and-export
- Verificación del envío `43247872e8543197`: https://github.com/rakhimovv/flux3-action-phail/blob/main/README.md#check-submission-43247872e8543197
- Perfil del coautor George Bredis: https://huggingface.co/GeorgeBredis
