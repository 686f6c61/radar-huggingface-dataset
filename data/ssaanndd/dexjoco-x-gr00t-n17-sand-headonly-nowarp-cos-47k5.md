# ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-nowarp-cos-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-headonly-nowarp-cos-47k5` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd`. El modelo esta especializado en manipulacion diestra (dexterous manipulation) sobre el benchmark DexJoCo-X, concretamente en tres tareas con una mano Inspire y acciones de 12 dimensiones (12-D action). No es un modelo de lenguaje: es una politica visuomotora que recibe observaciones del entorno y produce comandos de accion para un brazo y mano robotica.

La relevancia de esta ficha radica en que documenta un experimento reproducible de investigacion: compara un ajuste fino estandar de GR00T-N1.7 frente a una variante con una cabeza de accion denominada SaND, con el backbone congelado y la cabeza SaND entrenada con warp desactivado (`tau = s`). El checkpoint publicado corresponde al paso 27500 de su propia ejecucion, dentro de una programacion coseno de 47.5k pasos acumulados desde el modelo base.

Al tratarse de un modelo de robotica derivado de GR00T-N1.7-3B, hereda la arquitectura y las limitaciones del modelo base, y su uso esta sujeto a la NVIDIA Open Model License. El repositorio ocupa 6.9 GB e incluye pesos completos (backbone y cabeza de accion) en formato safetensors, junto con las configuraciones de entrenamiento y las estadisticas de normalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (modelo fundacional de robotica visuomotora); backbone congelado durante el ajuste fino y cabeza de accion SaND con warp desactivado |
| Parametros totales | No disponible (el modelo base se denomina GR00T-N1.7-3B; el recuento de parametros del ajuste no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de robotica, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de accion) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robotica que combina un backbone de percepcion y representacion con una cabeza de accion que traduce observaciones en comandos motores. En este ajuste fino el backbone permanece congelado y solo se entrena la cabeza de accion, en concreto una variante SaND con warp desactivado (`tau = s`). El entrenamiento continua la programacion coseno de 47.5k pasos acumulados desde GR00T-N1.7-3B, partiendo de la receta `base-cos47k5-20k`; este checkpoint corresponde al paso 27500 de su propia ejecucion.

El ajuste se realiza sobre DexJoCo-X con la mano Inspire y tres tareas de manipulacion diestra con acciones de 12 dimensiones. El tamano de lote global es de 128. El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en el entrenamiento (con rutas locales reemplazadas por relativas). La nomenclatura del autor (`{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`) permite comparar esta variante SaND con las lineas base equivalentes de la misma coleccion.

## Capacidades

- Generacion de acciones motoras para manipulacion diestra: produce comandos de 12 dimensiones para un brazo y mano Inspire en tres tareas de DexJoCo-X.
- Politica visuomotora: procesa observaciones del entorno (percepcion) y las traduce en acciones, no en texto.
- Ajuste fino con backbone congelado: permite adaptar el modelo base a una tarea concreta entrenando solo la cabeza de accion, lo que reduce el coste computacional del ajuste.
- Variante experimental SaND: incorpora una cabeza de accion SaND con warp desactivado, pensada para comparar frente al ajuste fino estandar de GR00T-N1.7.
- Reproducibilidad: incluye configuraciones de entrenamiento y estadisticas de normalizacion en el repositorio.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa o modos de pensamiento, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Investigacion en manipulacion diestra: el modelo sirve como checkpoint de referencia para evaluar el efecto de la cabeza SaND frente al ajuste fino base en las tres tareas de DexJoCo-X con mano Inspire.
- Reproduccion de experimentos de robotica: gracias a las configuraciones y estadisticas de normalizacion incluidas, un equipo puede replicar el entrenamiento y comparar resultados con los checkpoints `base-47k5` y `sand-47k5` de la misma coleccion.
- Evaluacion de politicas visuomotoras en simulacion: el modelo puede desplegarse en entornos DexJoCo-X para medir tasas de exito en tareas de manipulacion con acciones de 12 dimensiones.
- Estudio de estrategias de congelacion de backbone: al mantener el backbone fijo y entrenar solo la cabeza, es util para analizar el coste y el rendimiento de ajustes finos ligeros sobre GR00T-N1.7-3B.
- Base para ajustes finos adicionales: el checkpoint completo (backbone + cabeza) puede servir como punto de partida para nuevas tareas o variantes de mano robotica.
- Comparativa de cabezas de accion: permite aislar el impacto de la cabeza SaND con warp desactivado (`tau = s`) frente a otras configuraciones de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6.9 GB en safetensors, pero no se especifica el desglose entre backbone y cabeza ni la precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que el autor indica que se publicara junto con el articulo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-sand-headonly-nowarp-cos-47k5` | No disponible (base GR00T-N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (14 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible (base GR00T-N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face, misma coleccion |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible (base GR00T-N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face, misma coleccion |
| `nvidia/GR00T-N1.7-3B` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

Los tres checkpoints de la coleccion comparten benchmark (DexJoCo-X), mano (Inspire), tareas (3, acciones 12-D) y pasos acumulados (47k5), por lo que la comparacion entre ellos aisla el efecto de la cabeza SaND y de la congelacion del backbone.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero al ser una politica visuomotora puede producir acciones no validas fuera de la distribucion de entrenamiento; no se documentan metricas de robustez.
- Limitaciones de contexto o idioma: no disponible; el modelo no procesa lenguaje.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; es necesario revisar sus terminos para uso comercial y redistribucion.
- Dependencia de codigo externo: cargar las variantes SaND requiere el codigo de la cabeza de accion SaND, que aun no se ha publicado (pendiente del articulo).
- Alcance muy acotado: entrenado solo en tres tareas de DexJoCo-X con mano Inspire y acciones de 12-D; no hay evidencia de generalizacion a otras tareas, manos o entornos.
- Checkpoint intermedio: corresponde al paso 27500 de su propia ejecucion dentro de una programacion de 47.5k pasos acumulados, no necesariamente al mejor punto de la curva.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan validar su eficacia frente a las lineas base.
- Repositorio con muy poca traccion (14 descargas, 0 likes) y sin documentacion adicional sobre datos de entrenamiento o composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-headonly-nowarp-cos-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline base: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline SaND: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
