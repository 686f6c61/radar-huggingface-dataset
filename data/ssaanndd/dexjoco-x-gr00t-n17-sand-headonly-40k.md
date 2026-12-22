# ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-40k

## Resumen

`dexjoco-x-gr00t-n17-sand-headonly-40k` es un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd`. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo-X, empleando la mano Inspire y un espacio de acciones de 12 dimensiones para tres tareas. Pertenece a la familia de checkpoints experimentales que el autor usa para comparar recetas de entrenamiento (base frente a SaND) sobre la misma base.

El checkpoint corresponde al paso 20.000 de su propia ejecucion, lo que suma 40.000 pasos acumulados desde GR00T-N1.7-3B, ya que parte de un ajuste completo previo de 20.000 pasos (`base-20k`). En esta fase el backbone permanece congelado y solo se entrena la cabeza de accion (action head) con SaND y warp, a una tasa de aprendizaje constante de 1e-5 y con un tamano de lote global de 128.

Es relevante porque documenta una receta reproducible de adaptacion de un modelo fundacional de robotica a una tarea concreta de manipulacion diestra, con pesos completos en safetensors (backbone y cabeza de accion) y configuraciones de normalizacion incluidas. Su uso esta sujeto a la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de NVIDIA GR00T-N1.7-3B; cabeza de accion con SaND y warp) |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiqueta `other`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Pasos de entrenamiento acumulados | 40.000 (20.000 de esta ejecucion) |
| Tamano de lote global | 128 |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica, y aplica un ajuste fino en dos etapas. La primera, `base-20k`, es un ajuste completo de 20.000 pasos. La segunda, que produce este checkpoint, congela el backbone y entrena unicamente la cabeza de accion con la tecnica SaND y warp durante otros 20.000 pasos, con tasa de aprendizaje constante de 1e-5 y lote global de 128.

Los datos de entrenamiento provienen del benchmark DexJoCo-X con la mano Inspire, cubriendo tres tareas con un espacio de acciones de 12 dimensiones. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en el entrenamiento, con las rutas locales sustituidas por rutas relativas. La nomenclatura del autor permite comparar este checkpoint `sand` frente a las lineas base equivalentes de la misma coleccion.

## Capacidades

- Control de robotica para manipulacion diestra: genera acciones de 12 dimensiones para la mano Inspire en las tres tareas de DexJoCo-X.
- Ajuste especifico de tarea: la cabeza de accion se ha entrenado sobre el backbone congelado de GR00T-N1.7-3B.
- Reutilizacion de configuracion: incluye configuraciones de experimento y estadisticas de normalizacion listas para reproducir la inferencia.
- Capacidades de lenguaje, vision general, tool calling o agentes: no disponibles en la informacion proporcionada (el pipeline declarado es exclusivamente `robotics`).

## Casos de uso

- Evaluacion comparativa de recetas de ajuste fino: el checkpoint sirve para medir el efecto de SaND y warp frente a los baselines `base` de la misma coleccion en las tres tareas de DexJoCo-X.
- Manipulacion diestra en simulacion: se puede cargar el modelo completo (backbone y cabeza de accion) para ejecutar politicas de 12-D sobre la mano Inspire en el entorno DexJoCo-X.
- Investigacion en aprendizaje por imitacion: al estar congelado el backbone, permite estudiar el rendimiento de distintas cabezas de accion sin reentrenar el modelo fundacional.
- Reproduccion de experimentos: las configuraciones y estadisticas de normalizacion incluidas facilitan replicar el entrenamiento y la evaluacion.
- Punto de partida para nuevos ajustes: el checkpoint de 40.000 pasos acumulados puede servir como inicializacion para tareas adicionales de manipulacion.
- Analisis de escalado de pasos: al existir checkpoints hermanos con distintos pasos acumulados (por ejemplo, 47.500), permite estudiar la curva de rendimiento frente al numero de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 12,6 GB, pero el recuento de parametros no esta verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican; los pesos estan en safetensors y la carga de las variantes SaND requiere el codigo de la cabeza de accion SaND (pendiente de publicacion con el articulo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Receta | Pasos acumulados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-40k` (este) | GR00T-N1.7-3B | Backbone congelado, cabeza SaND + warp | 40.000 | nvidia-open-model-license | Hugging Face |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | GR00T-N1.7-3B | Ajuste fino base | 47.500 | nvidia-open-model-license | Hugging Face (citado en la model card) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | GR00T-N1.7-3B | SaND | 47.500 | nvidia-open-model-license | Hugging Face (citado en la model card) |
| `nvidia/GR00T-N1.7-3B` | - | Modelo fundacional original | - | nvidia-open-model-license | Hugging Face |

Las cifras de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las tres tareas de DexJoCo-X con la mano Inspire; no se documenta generalizacion a otras tareas o morfologias.
- La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que segun la model card se publicara junto con el articulo; sin ese codigo el checkpoint no es directamente utilizable.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- No se dispone de datos de sesgos, alucinacion ni evaluacion de robustez en la informacion proporcionada.
- El uso esta sujeto a la NVIDIA Open Model License, con condiciones especificas para uso comercial que deben revisarse antes de desplegar.
- Es un checkpoint experimental de investigacion (13 descargas, 0 likes en el momento de la consulta) sin validacion independiente conocida.
- No se especifican idiomas ni capacidades de texto; no debe asumirse ningun soporte linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-40k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline citado: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline citado: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
