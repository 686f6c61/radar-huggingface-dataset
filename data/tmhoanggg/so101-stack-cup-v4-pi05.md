# tmhoanggg/so101-stack-cup-v4-pi05

## Resumen

`tmhoanggg/so101-stack-cup-v4-pi05` es una coleccion de checkpoints de politicas de robotica (vision-lenguaje-accion, VLA) obtenidos mediante fine-tuning de `lerobot/pi05-base`, el modelo base pi0.5 de LeRobot, sobre el dataset de manipulacion `tmhoanggg/so101-stack-cup-v4`. El autor es `tmhoanggg` y el objetivo no es publicar un modelo generalista, sino un banco de experimentos de investigacion sobre sustitucion e inyeccion de encoders visuales en una politica VLA preentrenada, aplicada a una tarea concreta de apilar vasos con un brazo robotico SO-101.

El repositorio no contiene un unico modelo, sino multiples carpetas de checkpoints (cada 5.000 pasos, hasta 30.000) que corresponden a distintas variantes experimentales: encoder SigLIP original congelado, sustitucion por VIRGIL o DINOv2-base, ramas laterales auxiliares (estilo option-3 y DynaFLIP Apendice D.4) y una variante con acciones relativas. La receta de entrenamiento es comun: encoder de vision congelado, entrenamiento de Gemma y del experto de acciones, 30k pasos con batch 64, learning rate de 2,5e-5 a 2,5e-6, warmup de 1.000 pasos, articulaciones absolutas, chunk de 50 y normalizacion por cuantiles, con camaras frontal y de muneca.

Es relevante ahora porque documenta de forma reproducible como cambia el rendimiento de una politica VLA al intercambiar el encoder visual o anadir ramas auxiliares, un area activa de investigacion en robotica foundation models. No es un modelo de lenguaje de proposito general: es un artefacto de investigacion ligado a un entorno y una tarea especificos, con un repositorio de 707,8 GB que incluye pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (Gemma como backbone de lenguaje + experto de acciones, con encoder visual SigLIP sustituible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 707,8 GB |
| Dataset de entrenamiento | `tmhoanggg/so101-stack-cup-v4` |
| Modelo base | `lerobot/pi05-base` |
| Framework de entrenamiento | LeRobot (commit f5c9bc02) |
| Pasos de entrenamiento | 30.000 (checkpoints cada 5.000) |
| Batch | 64 |
| Learning rate | 2,5e-5 a 2,5e-6, warmup 1.000 |
| Chunk de acciones | 50 |
| Camaras | frontal y de muneca |
| Hardware robotico | SO-101 |

## Arquitectura y entrenamiento

El modelo parte de pi0.5 (pi05-base), una politica vision-lenguaje-accion que combina un encoder visual SigLIP con un backbone de lenguaje Gemma y un experto de acciones que genera secuencias de acciones en chunks (aqui de 50 pasos). El fine-tuning congela el encoder visual y entrena Gemma junto con el experto de acciones, usando acciones en espacio absoluto de articulaciones y normalizacion por cuantiles. El dataset `so101-stack-cup-v4` contiene episodios de la tarea de apilar vasos con un SO-101, con dos vistas de camara; el episodio 103 (6 frames) se excluye del entrenamiento.

La contribucion experimental del repositorio es la comparacion sistematica de variantes de encoder y de inyeccion de senal auxiliar, todas con la misma receta base: (1) SigLIP original congelado; (2) sustitucion de SigLIP por VIRGIL o DINOv2-base congelados y un nuevo proyector; (3) una rama lateral "option-3" que inyecta el encoder auxiliar (VIRGIL o DINOv2) manteniendo SigLIP y entrenando tanto la rama pi0.5 como la auxiliar desde pi05-base; (4) la variante principal del autor, `option3_virgil_pred`, con el encoder L_pred + delta L_sem (LIBERO 55,08) en la rama lateral; (5) la receta DynaFLIP Apendice D.4, con pi05-base congelado mas rama lateral, 10k pasos x batch 32 y lr 1,5e-5; y (6) un swap de VIRGIL en dos etapas (2.000 pasos solo proyector con lr 1e-4, luego la receta) con aumento de imagen. Para la tarea de cajon existe ademas una variante con acciones relativas (pinza absoluta).

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de apilar vasos con un SO-101, a partir de observaciones de dos camaras (frontal y muneca).
- Control de brazo robotico en espacio de articulaciones absolutas, con chunk de 50 acciones y soporte de variante relativa (solo en la tarea de cajon).
- Intercambio de encoder visual en tiempo de rollout mediante variables de entorno (`PI05_ENCODER=virgil_vit` o `dinov2`).
- Inyeccion de rama auxiliar en tiempo de rollout mediante `PI05_AUX=virgil_pred`, `virgil_vit` o `dinov2`.
- No se documentan capacidades de texto general, tool calling, agentes, matematicas ni vision de proposito general; es un modelo de politica robotica.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en sustitucion de encoders visuales: comparar SigLIP, VIRGIL y DINOv2-base con la misma receta y el mismo dataset para aislar el efecto del encoder en el exito de la tarea.
- Estudio de ramas auxiliares en politicas VLA: evaluar la receta option-3 y DynaFLIP Apendice D.4 frente al fine-tuning estandar sobre la tarea de apilar vasos.
- Reproduccion de experimentos de robotica con LeRobot: usar los scripts `code/lerobot_rollout_pi05.py`, `encoder_swap.py` y `aux_inject.py` para replicar rollouts con los mismos `n_action_steps` y fps.
- Benchmark interno de checkpoints: comparar los checkpoints cada 5.000 pasos para analizar la curva de aprendizaje y el sobreajuste en una tarea de manipulacion concreta.
- Base para transferencia a otras tareas de manipulacion con SO-101: partir de los checkpoints entrenados y adaptarlos a nuevas tareas con el mismo pipeline de LeRobot.
- Docencia y formacion en VLA: usar el repositorio como ejemplo reproducible de fine-tuning de pi0.5 con cambios controlados de arquitectura visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un valor de referencia para el encoder de la rama lateral principal (LIBERO 55,08), que corresponde al encoder y no al rendimiento de esta politica en la tarea de apilar vasos; no se proporcionan tasas de exito ni metricas de rollout para los checkpoints de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 707,8 GB por la acumulacion de multiples checkpoints, no por el tamano de un unico modelo.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de pi0.5 se requiere previsiblemente una GPU de datacenter (A100, H100) para inferencia comoda, pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: rollout mediante `code/lerobot_rollout_pi05.py` de LeRobot; VIRGIL y DINOv2 requieren `github.com/tmhoanggg/r3m` (rama main) en `PYTHONPATH`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tmhoanggg/so101-stack-cup-v4-pi05` | no disponible | no disponible | Apilar vasos con SO-101 | no disponible | Hugging Face |
| `lerobot/pi05-base` | no disponible | no disponible | Politica VLA generalista (base) | no disponible | Hugging Face |
| `lerobot/pi0` | no disponible | no disponible | Politica VLA generalista | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (otras politicas VLA para SO-101 o para tareas de apilamiento) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion ligado a una unica tarea (apilar vasos) y a un unico robot (SO-101); no es un modelo generalista.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial no puede asumirse permitido.
- El repositorio de 707,8 GB incluye muchos checkpoints; descargar el repo completo es costoso y conviene seleccionar carpetas concretas.
- Las variantes VIRGIL y DINOv2 requieren dependencias externas (`github.com/tmhoanggg/r3m`) y variables de entorno especificas; un uso incorrecto de `PI05_ENCODER` o `PI05_AUX` produce rollouts invalidos.
- Es imprescindible usar el mismo `n_action_steps` y fps en todas las politicas para que las comparaciones sean validas.
- El episodio 103 se excluye del entrenamiento; no se documenta evaluacion en conjunto de test independiente.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma porque el modelo no es de texto general.
- No se proporcionan tasas de exito ni metricas de rollout, por lo que el rendimiento real de cada checkpoint es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmhoanggg/so101-stack-cup-v4-pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/tmhoanggg/so101-stack-cup-v4
- Modelo base: https://huggingface.co/lerobot/pi05-base
- Repositorio de dependencias VIRGIL/DINOv2: https://github.com/tmhoanggg/r3m
- LeRobot (framework de entrenamiento y rollout): https://github.com/huggingface/lerobot
