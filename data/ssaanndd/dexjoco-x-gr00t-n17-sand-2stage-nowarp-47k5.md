# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-nowarp-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-nowarp-47k5` es un ajuste fino (fine-tuning) del modelo de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo-X, con mano Inspire y tres tareas que producen acciones de 12 dimensiones. El pipeline declarado es `robotics`, y el repositorio contiene pesos en formato safetensors junto con los directorios de configuracion (`experiment_cfg/` y `processor/`) empleados durante el entrenamiento.

El checkpoint corresponde al paso 20000 de su propia ejecucion, con un total acumulado de 47k5 pasos desde el modelo base GR00T-N1.7-3B y un tamano de lote global de 128. La receta aplicada es una variante SaND de dos etapas (`2stage`), con warp desactivado (`nowarp`) e inversa desactivada, manteniendo el mismo inicio y numero de pasos que la variante de referencia `sand-2stage-sine-47k5`. El modelo se publica como material de investigacion comparativa frente a las lineas base del mismo autor.

Su relevancia es acotada pero concreta: sirve como punto de comparacion reproducible para evaluar el efecto de la receta SaND en politicas de manipulacion diestra sobre DexJoCo-X, y requiere el codigo del cabezal de accion SaND (pendiente de publicacion con el articulo) para su carga. El repositorio ocupa 6.9 GB y registra 14 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de NVIDIA GR00T-N1.7-3B; el tag de arquitectura es `Gr00tN1d7`) |
| Parametros totales | no disponible (el nombre del modelo base indica 3B, dato no verificado en este repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (modelo completo: backbone + cabezal de accion) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo de robotica de proposito general, y se ajusta de forma supervisada sobre datos de DexJoCo-X con la mano Inspire y tres tareas de manipulacion diestra con espacio de accion de 12 dimensiones. El ajuste emplea un tamano de lote global de 128 y alcanza 47k5 pasos acumulados desde el modelo base; este checkpoint concreto es el paso 20000 de su propia ejecucion.

La innovacion tecnica declarada es la receta SaND de dos etapas, aplicada con warp desactivado e inversa desactivada. El autor indica que las variantes SaND requieren el codigo del cabezal de accion SaND, que se publicara junto con el articulo. No se proporcionan detalles sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de control para manipulacion diestra en robotica, con espacio de accion de 12 dimensiones.
- Ejecucion de politicas especializadas en el benchmark DexJoCo-X con la mano Inspire (tres tareas).
- Carga como modelo completo (backbone + cabezal de accion) en formato safetensors.
- Integracion con las configuraciones y estadisticas de normalizacion de GR00T incluidas en `experiment_cfg/` y `processor/`.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio o modo de pensamiento: no disponible (el modelo es de robotica, no de lenguaje general).

## Casos de uso

- Evaluacion comparativa de recetas de ajuste fino: el checkpoint permite medir el efecto de la receta SaND de dos etapas sin warp frente a las lineas base `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` en las mismas condiciones de pasos y lote.
- Investigacion en manipulacion diestra: sirve como politica de referencia para tareas de DexJoCo-X con mano Inspire y acciones de 12 dimensiones, reproduciendo el entorno de entrenamiento con las estadisticas de normalizacion incluidas.
- Reproduccion de experimentos: los directorios `experiment_cfg/` y `processor/` permiten reconstruir la configuracion y la normalizacion usadas en el entrenamiento, con rutas locales sustituidas por relativas.
- Punto de partida para nuevos ajustes: al ser un modelo completo con backbone y cabezal de accion, puede reutilizarse como inicializacion para fine-tuning adicional sobre otras tareas de manipulacion.
- Analisis de ablaciones: la variante `nowarp` con inversa desactivada permite aislar la contribucion de esos componentes frente a la variante `sand-2stage-sine-47k5`.
- Validacion de pipelines de robotica en investigacion: util para comprobar la integracion del cabezal SaND una vez liberado el codigo asociado al articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6.9 GB en safetensors, pero no se confirma el tamano de pesos ni se debe inferir VRAM a partir del recuento de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el pipeline es `robotics`; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-nowarp-47k5` (este) | no disponible | no disponible | no disponible | nvidia-open-model-license | Hugging Face, 14 descargas |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mencionado por el autor) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mencionado por el autor) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B segun el nombre, no verificado | no disponible | no disponible | nvidia-open-model-license | Hugging Face |

Los tres primeros comparten benchmark (DexJoCo-X), mano (Inspire) y pasos acumulados (47k5), por lo que la comparacion directa entre ellos es la prevista por el autor. No hay datos de rendimiento publicados para ninguno en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de robotica, pero no hay evaluacion de robustez ni de generalizacion fuera de las tres tareas de DexJoCo-X.
- Limitaciones de contexto o idioma: no aplica; el modelo no es de lenguaje. Su alcance se restringe a manipulacion diestra con mano Inspire y acciones de 12 dimensiones.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; el campo de licencia en Hugging Face figura como `other`. Es necesario revisar los terminos para uso comercial.
- Caveat de carga: las variantes SaND requieren el codigo del cabezal de accion SaND, que aun no se ha publicado (pendiente del articulo). Sin ese codigo no se puede cargar el modelo correctamente.
- Caveat de reproducibilidad: las rutas locales de `experiment_cfg/` y `processor/` se han sustituido por rutas relativas; puede ser necesario ajustarlas en el entorno de ejecucion.
- Caveat de alcance: el recuento de parametros no esta verificado y el tamano del modelo base (3B) procede solo del nombre; no se deben inferir requisitos de VRAM a partir de esos datos.
- Advertencia de madurez: el repositorio tiene 14 descargas y 0 likes, y no incluye resultados de evaluacion publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-nowarp-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Articulo SaND y codigo del cabezal de accion: no disponible (pendiente de publicacion segun el autor)
