# Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.6-3B-Tenstorrent-Tensix es una version cuantizada de nvidia/GR00T-N1.6-3B, un modelo vision-language-action (VLA) de 3.000 millones de parametros orientado a robotica y manipulacion. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y su aportacion consiste en pre-calibrar los pesos del modelo base sobre las rejillas de punto flotante por bloques BFP8 y BFP4 nativas de la arquitectura Tensix de Tenstorrent, mediante calibracion OBS/GPTQ sobre la malla `[in, out]` de TT-NN.

El modelo cubre dos componentes: un backbone VLM Cosmos-Reason y una cabeza de accion DiT de 32 capas con flow-matching. Se distribuye en dos variantes (`bfp8/` y `bfp4/`), cada una de 6,57 GB en safetensors BF16, lo que reduce el peso del checkpoint original de 13,1 GB del repositorio. Es relevante ahora porque permite evaluar modelos VLA de robotica sobre hardware de Tenstorrent con una perdida de fidelidad medida y documentada frente a BF16, aunque el runtime asociado (`tensix-runner`) todavia no ejecuta GR00T sobre silicio Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Cosmos-Reason + cabeza de accion DiT de 32 capas con flow-matching |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 y BFP4 (block floating point, rejillas TT-NN Tensix); calibracion OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | nvidia-license (etiqueta `license: other`, `license_name: nvidia-license`) |
| Formato de pesos | safetensors en BF16 pre-calibrados a rejillas BFP8/BFP4; carpetas `bfp8/` y `bfp4/` de 6,57 GB cada una |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de nvidia/GR00T-N1.6-3B (revision upstream `d0814e7ecb19`): un backbone VLM Cosmos-Reason para la comprension de la escena y las instrucciones, acoplado a una cabeza de accion DiT de 32 capas que genera trayectorias de accion mediante flow-matching. Xylolabs no reentrena el modelo; su trabajo es de cuantizacion: calibra los pesos con OBS/GPTQ sobre la malla `[in, out]` nativa de TT-NN y los empaqueta en BF16 safetensors listos para las rejillas BFP8 y BFP4 de Tensix.

La innovacion tecnica destacable es la propia receta de cuantizacion: la variante `bfp4/` con OBS/GPTQ se compara contra un comparador de redondeo al mas cercano (RTN) nativo `bfloat4_b`, y la calibracion reduce de forma sustancial la degradacion, pasando de una similitud coseno del VLM de 0,815886 (RTN) a 0,942682 (OBS/GPTQ). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas: cabeza DiT de flow-matching de 32 capas para control de manipulacion.
- Comprension visual y de lenguaje mediante el backbone VLM Cosmos-Reason.
- Evaluacion en tareas LIBERO de manipulacion (espacial y de horizonte largo).
- Inferencia cuantizada en BFP8 y BFP4 con precision documentada frente a BF16.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo genera trayectorias de accion para tareas LIBERO; la variante `bfp4/` mantiene una PCC de accion de 0,999742 frente a BF16, adecuada para entrenamiento por imitacion y evaluacion en MuJoCo.
- Investigacion en cuantizacion de VLA: sirve como referencia reproducible para comparar OBS/GPTQ frente a RTN en rejillas BFP4, con metricas abiertas de PCC, coseno, nRMSE y MSE.
- Prototipado sobre hardware Tenstorrent: los pesos ya estan empaquetados en la malla `[in, out]` de TT-NN (`471/471` coincidencias exactas en `bfp4/`), lo que simplifica la carga una vez que el runtime soporte GR00T en Blackhole.
- Evaluacion de robustez del backbone VLM: la metrica de coseno del VLM (0,942682 en `bfp4/`) permite decidir si la comprension de escena es suficiente para una tarea concreta antes de desplegar.
- Benchmarking de pipelines de robotica: permite medir el impacto de la cuantizacion en bucle abierto sobre 40 frames reservados de LIBERO antes de pasar a evaluacion en bucle cerrado.
- Despliegue en entornos con restricciones de memoria: cada variante ocupa 6,57 GB frente a los 13,1 GB del repositorio completo, lo que facilita el almacenamiento y la transferencia de checkpoints.

## Benchmarks y rendimiento

Medido en NVIDIA H200 (PyTorch 2.9.0+cu128, transformers 4.57.3) sobre 40 frames reservados de manipulacion LIBERO frente a BF16:

| Variante | Carpeta / Bytes | Action PCC | Action Cosine | Action nRMSE (`/std`) | Action MSE | VLM Cosine | VLM Rel-L2 | TT-NN `[in, out]` Exact |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs `bfp8/` | `bfp8/` (6,57 GB) | 0,999929 | 0,999929 | 0,01195 | 0,000136 | 0,994108 | 0,10629 | empaquetado al cargar |
| `bfloat4_b` RTN nativo | comparador | 0,998966 | 0,998966 | 0,04547 | 0,001966 | 0,815886 | 0,60190 | 471/471 |
| Xylolabs `bfp4/` (OBS/GPTQ) | `bfp4/` (6,57 GB) | 0,999742 | 0,999742 | 0,02270 | 0,000490 | 0,942682 | 0,32197 | 471/471 |

Evaluacion en bucle cerrado de referencia realizada sobre el checkpoint hermano nvidia/GR00T-N1.7-LIBERO en MuJoCo: 98,0 % en LIBERO-Spatial (100 episodios por brazo) y 96,0 % en LIBERO-10 Long (50 episodios por brazo), es decir, 146/150 combinado frente a 143/150 en BF16. Las metricas en bucle abierto anteriores miden GR00T-N1.6-3B directamente sobre su checkpoint base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada variante pesa 6,57 GB en disco, por lo que el peso en memoria ronda esa cifra mas el overhead de activaciones.
- GPU recomendadas: los benchmarks se midieron en NVIDIA H200; no se especifican requisitos minimos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pesos preparados para TT-NN en hardware Tenstorrent (Tensix, Blackhole/Wormhole); `XylolabsInc/tensix-runner` todavia no ejecuta GR00T sobre silicio Blackhole. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix | 3B | no disponible | VLA robotica cuantizado BFP8/BFP4 | nvidia-license | Hugging Face |
| nvidia/GR00T-N1.6-3B | 3B | no disponible | VLA robotica en BF16 | nvidia-license | Hugging Face |
| nvidia/GR00T-N1.7-LIBERO | no disponible | no disponible | VLA robotica, checkpoint LIBERO | no disponible | Hugging Face |

La diferencia principal frente al modelo base es la cuantizacion a rejillas Tensix con perdida medida (PCC de accion 0,999742 en `bfp4/` frente a 1,000000 en BF16). Frente a GR00T-N1.7-LIBERO, la evaluacion en bucle cerrado reportada corresponde a ese checkpoint hermano, no a este modelo.

## Limitaciones y advertencias

- El runtime `tensix-runner` no ejecuta GR00T sobre silicio Blackhole todavia; los pesos estan preparados pero no hay ejecucion end-to-end en hardware Tenstorrent documentada.
- La cuantizacion BFP4 degrada el backbone VLM de forma notable: coseno de 0,942682 y Rel-L2 de 0,32197 frente a BF16, aunque la cabeza de accion se mantiene casi intacta.
- Los benchmarks en bucle abierto se midieron en NVIDIA H200, no en hardware Tenstorrent.
- La evaluacion en bucle cerrado corresponde a GR00T-N1.7-LIBERO, no a GR00T-N1.6-3B.
- Licencia nvidia-license: es necesario revisar las restricciones de uso comercial del modelo base antes de desplegar.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del backbone VLM.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.6-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Revision upstream: https://huggingface.co/nvidia/GR00T-N1.6-3B/tree/d0814e7ecb19
- Checkpoint hermano LIBERO: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
