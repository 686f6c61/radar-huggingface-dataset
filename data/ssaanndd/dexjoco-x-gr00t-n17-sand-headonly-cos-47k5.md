# ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-cos-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-headonly-cos-47k5` es un ajuste fino (fine-tune) del modelo de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. Se ha entrenado sobre el conjunto de datos DexJoCo-X con la mano Inspire y 3 tareas con acciones de 12 dimensiones (12-D action), orientado a manipulacion diestra (dexterous manipulation).

El checkpoint corresponde a la variante `sand` del experimento, que aplica la tecnica SaND (aun sin publicar formalmente) sobre un backbone congelado y entrena unicamente la cabeza de accion. El modelo completo (backbone + action head) se distribuye en formato safetensors con un tamano de repositorio de 6,9 GB.

Es relevante como ejemplo de adaptacion de un modelo fundacional de robotica (VLA) a un benchmark concreto de manipulacion diestra, y permite comparar directamente contra las variantes `base` del mismo autor (por ejemplo `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robotica, base NVIDIA GR00T-N1.7-3B) |
| Parametros totales | no disponible (el sufijo "3B" del modelo base sugiere ~3.000 millones, pero no se confirma en la informacion proporcionada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a texto) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica del tipo vision-language-action (VLA) para control de robots. En este fine-tune, el backbone se mantiene congelado y solo se entrena la cabeza de accion (action head), lo que reduce el coste de adaptacion a una tarea concreta.

El entrenamiento parte de un checkpoint intermedio (`base-cos47k5-20k`) y aplica SaND junto con warp durante 27,5k pasos, continuando un calendario cosine de 47,5k pasos. El numero acumulado de pasos desde GR00T-N1.7-3B es 47k5, y este checkpoint corresponde al paso 27.500 de su propia ejecucion. El batch global fue de 128. Los datos de entrenamiento son DexJoCo-X con la mano Inspire, 3 tareas y acciones de 12 dimensiones. El autor indica que cargar las variantes SaND requiere el codigo de la action head de SaND, que se publicara junto con el articulo.

## Capacidades

- Control de robot para manipulacion diestra (dexterous manipulation) con acciones de 12 dimensiones.
- Ejecucion de 3 tareas especificas del benchmark DexJoCo-X con la mano Inspire.
- Modelo de tipo vision-language-action (VLA): procesa observaciones y produce acciones motoras.
- No hay informacion sobre soporte de tool calling, function calling ni agentes multi-paso.
- No hay informacion sobre capacidades multilingues ni de generacion de texto general.
- No hay informacion sobre modos especiales (thinking mode, vision general, audio).

## Casos de uso

- Manipulacion diestra en simulacion: ejecutar las 3 tareas de DexJoCo-X con la mano Inspire para evaluar politicas de control de dedos y agarre.
- Comparativa de tecnicas de adaptacion: usar este checkpoint frente a las variantes `base` del mismo autor para medir el efecto de SaND en el rendimiento de la tarea.
- Investigacion en aprendizaje por imitacion: servir como punto de partida para experimentos de fine-tuning de cabezas de accion con backbone congelado.
- Transferencia a robots reales: emplear el modelo como politica inicial para tareas de manipulacion con manos antropomorficas Inspire, siempre que se valide la transferencia sim-a-real.
- Generacion de datos sinteticos de trayectorias: ejecutar el modelo en bucle cerrado en simulador para recolectar rollouts y ampliar el dataset de entrenamiento.
- Evaluacion de robustez: probar el modelo bajo perturbaciones de observacion o variaciones de tarea para analizar su generalizacion dentro del benchmark DexJoCo-X.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 6,9 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco, pero no se confirma el tamano exacto de parametros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se indica soporte para vLLM, llama.cpp, Ollama o TGI. Al tratarse de un modelo de robotica con action head personalizada (SaND), la carga requiere el codigo de la cabeza de accion y los ficheros `experiment_cfg/` y `processor/` incluidos en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-cos-47k5` | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (14 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (mismo autor) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (mismo autor) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B (segun nombre) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en 3 tareas concretas de DexJoCo-X con la mano Inspire; no es un modelo generalista.
- Requiere el codigo de la action head de SaND (aun no publicado) para cargar las variantes `sand`, lo que limita su uso inmediato en produccion.
- Licencia NVIDIA Open Model License: revisar las restricciones de uso comercial antes de desplegar.
- Riesgo de sobreajuste al benchmark y de baja transferencia fuera de las condiciones de entrenamiento (simulador, mano Inspire, 12-D action).
- No hay informacion sobre sesgos, alucinacion ni comportamiento en dominios fuera de robotica.
- No se han publicado benchmarks ni metricas de rendimiento en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-cos-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Variante base comparable: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante sand comparable: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
