# ssaanndd/dexjoco-gr00t-n17-base-actexp-80k

## Resumen
`dexjoco-gr00t-n17-base-actexp-80k` es un ajuste fino del modelo base `nvidia/GR00T-N1.7-3B`, especializado en manipulacion robotica diestra sobre el conjunto de tareas DexJoCo. Lo publica el usuario de Hugging Face `ssaanndd` dentro de una coleccion comparativa de checkpoints (`base` y `sand`), pensada para medir el efecto del ajuste fino adicional sobre el cabezal de accion.

El checkpoint parte de un modelo previo (`base-actexp-50k`) y continua el entrenamiento del cabezal de accion durante 30 000 pasos adicionales con el planificador de tasa de aprendizaje reiniciado, alcanzando 80 000 pasos acumulados desde GR00T-N1.7-3B. La variante es `base`, es decir, sin SaND, lo que permite compararla directamente con las lineas base de la misma coleccion.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de ajuste fino para manipulacion de mano Allegro en tareas de un solo brazo con acciones de 22 dimensiones, y muestra el estado final de una ejecucion con lote global de 128. Es un artefacto de investigacion derivado de un modelo propietario de NVIDIA bajo licencia abierta de NVIDIA, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (backbone mas cabezal de accion); detalles internos no disponibles |
| Parametros totales | 3 144 016 000 (3,14 B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas documentadas) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del backbone de NVIDIA GR00T-N1.7-3B, un modelo de robotica con un backbone generalista y un cabezal de accion dedicado (`action expert`) entrenado sobre el primero. El checkpoint publicado contiene el modelo completo: backbone mas cabezal de accion, con los pesos en formato safetensors y un tamano de repositorio de 12,6 GB.

El entrenamiento consistio en 30 000 pasos adicionales del cabezal de accion partiendo de `base-actexp-50k`, con reinicio del planificador de tasa de aprendizaje y sin SaND, hasta sumar 80 000 pasos acumulados desde el modelo original. El lote global fue de 128. Los datos de ajuste fino corresponden a DexJoCo con mano Allegro: seis tareas de manipulacion con un solo brazo y acciones de 22 dimensiones. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas durante el entrenamiento, con las rutas locales reescritas a rutas relativas. El checkpoint publicado es `checkpoint-30000`, el modelo final de su ejecucion.

## Capacidades
- Generacion de acciones roboticas de 22 dimensiones para manipulacion diestra con mano Allegro.
- Ejecucion de seis tareas de manipulacion de un solo brazo del conjunto DexJoCo.
- Integracion con el pipeline de inferencia de GR00T-N1.7-3B, incluyendo procesado y normalizacion mediante `processor/`.
- Uso como linea base de comparacion frente a las variantes `sand` de la misma coleccion.
- No dispone de capacidades documentadas de generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes o multilingue.

## Casos de uso
- Reproduccion de experimentos de manipulacion diestra: el checkpoint permite replicar exactamente la configuracion de 80 000 pasos acumulados con lote 128 y comparar curvas frente a `base-actexp-50k`.
- Linea base para evaluar SaND: al compartir receta y pasos acumulados con las variantes `sand` de la coleccion, sirve como control para medir si SaND mejora la precision en las seis tareas de DexJoCo.
- Politica de manipulacion para mano Allegro en simulacion: el modelo emite vectores de accion de 22 dimensiones que pueden conectarse al simulador usado en el benchmark para controlar tareas de un brazo.
- Ajuste posterior a nuevas tareas de manipulacion: al conservar backbone y cabezal completos, es un punto de partida razonable para reentrenar el cabezal sobre tareas propias con la misma interfaz de acciones.
- Evaluacion de transferencia sim-to-real: las estadisticas de normalizacion incluidas en `processor/` permiten mantener la misma escala de entradas y salidas al pasar a un entorno real con robot y mano equivalentes.
- Investigacion de calibracion de lotes y tasas de aprendizaje: documenta el efecto de reiniciar el planificador de tasa de aprendizaje en un cabezal de accion tras 50 000 pasos previos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito ni metricas por tarea de DexJoCo. Si se conoce el numero de pasos acumulados (80 000), el tamaño de lote global (128) y la receta comparativa, pero no valores de rendimiento numericos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de peso bruto, los pesos suman 3,14 B parametros y el repositorio ocupa 12,6 GB en safetensors.
- GPU recomendadas: no disponible. No hay recomendaciones del autor.
- Cabeza en GPU de consumo: no determinable con los datos disponibles; no se documentan requisitos ni configuraciones probadas.
- Opciones de despliegue: el modelo no es de texto ni conversacional, por lo que no aplican vLLM, llama.cpp, Ollama ni TGI de forma estandar; requiere el codigo de inferencia de GR00T-N1.7-3B y las configuraciones de `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-base-actexp-80k | 3,14 B | no disponible | no disponible | nvidia-open-model-license | Hugging Face (ssaanndd) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3 B | no disponible | no disponible | nvidia-open-model-license | Hugging Face (NVIDIA) |
| dexjoco-gr00t-n17-base-actexp-50k (checkpoint previo) | no disponible | no disponible | no disponible | nvidia-open-model-license | misma coleccion |
| Variantes `sand` de la coleccion DexJoCo | no disponible | no disponible | no disponible | nvidia-open-model-license | misma coleccion; requiere el codigo del cabezal SaND |

La comparacion relevante es interna a la coleccion: `base` frente a `sand` con los mismos 80 000 pasos acumulados. Los datos de rendimiento comparativo no se han publicado.

## Limitaciones y advertencias
- Es un artefacto de investigacion con 0 descargas y 0 me gusta en el momento de la consulta; no hay evidencia externa de validacion.
- No hay resultados de benchmarks publicados; el rendimiento en las tareas de DexJoCo se desconoce.
- El nombre del checkpoint indica `checkpoint-30000` dentro de su propia ejecucion, no 80 000 pasos aislados: hay que leer la nomenclatura con cuidado al comparar con otros checkpoints de la coleccion.
- Las variantes con SaND necesitan el codigo del cabezal de accion de SaND, que segun el autor se publicara con el articulo; este checkpoint es `base` y evita esa dependencia, pero el resto de la familia no.
- La licencia es la NVIDIA Open Model License, no una licencia de codigo abierto permisiva; el uso comercial requiere revisar los terminos y restricciones del acuerdo enlazado por el autor.
- El modelo deriva de GR00T-N1.7-3B, por lo que hereda cualquier sesgo o limitacion del modelo base, no documentada en la informacion disponible.
- Las rutas de `experiment_cfg/` y `processor/` se han reescrito a relativas; habra que revisar que las estadisticas y configuraciones coinciden con el entorno de despliegue antes de usarlas.
- Alcance muy restringido: seis tareas de manipulacion con mano Allegro en un solo brazo; no hay garantia de generalizacion a otras manos, robots o tareas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-actexp-80k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper, blog, repositorio y demostraciones: no disponibles en la informacion proporcionada.
