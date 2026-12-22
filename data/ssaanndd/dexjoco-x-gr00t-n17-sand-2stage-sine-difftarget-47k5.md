# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-difftarget-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-sine-difftarget-47k5` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo-X, con la mano Inspire y tres tareas de 12 dimensiones de accion (12-D action), por lo que su proposito no es la generacion de texto sino la produccion de acciones motoras para control de robots.

El checkpoint corresponde al paso 20.000 de su propia ejecucion, con 47.500 pasos acumulados desde el modelo base, un batch global de 128 y el modelo completo (backbone mas cabeza de accion) en formato safetensors. La variante `sand` incorpora una cabeza de accion SaND entrenada con una receta de dos etapas, decodificacion seno y objetivo de dificultad (`beta 1.0`, `kappa 0.15`).

Su relevancia es acotada pero concreta: sirve como referencia reproducible para investigacion en manipulacion diestra y como punto de comparacion frente a los baselines emparejados de la misma coleccion (`base-47k5` y `sand-47k5`). El repositorio ocupa 6,9 GB y tiene 18 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de NVIDIA GR00T-N1.7-3B; el nombre del modelo base sugiere 3B, no confirmado en la model card) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de accion) |

Datos adicionales del repositorio: tamano 6,9 GB, pipeline `robotics`, modelo base `nvidia/GR00T-N1.7-3B`, creado el 2026-12-21 y actualizado el 2026-12-21. Incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en entrenamiento (rutas locales reemplazadas por relativas).

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robotica, y se ajusta sobre el benchmark DexJoCo-X con la mano Inspire y tres tareas de 12-D action. La model card no detalla la arquitectura interna del backbone (tipo de transformer, mecanismos de atencion, etc.), por lo que ese dato queda como no disponible.

El entrenamiento emplea la receta `sand-2stage-sine-47k5` con objetivo de dificultad (`beta 1.0`, `kappa 0.15`), batch global de 128 y 47.500 pasos acumulados desde el modelo base; este checkpoint es el paso 20.000 de su propia ejecucion. La nomenclatura del autor distingue `base` (ajuste fino plano de GR00T-N1.7) de `sand` (con SaND), lo que permite comparar ambas variantes con baselines emparejados. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones motoras para manipulacion diestra en robotica (12-D action) sobre el benchmark DexJoCo-X.
- Ejecucion de tres tareas especificas del benchmark con la mano Inspire.
- Control de manipulacion diestra (dexterous manipulation) como dominio declarado en los tags.
- Integracion con el ecosistema GR00T mediante los directorios de configuracion (`experiment_cfg/`) y normalizacion (`processor/`) incluidos en el repo.
- Capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes, multilingue o modos de razonamiento: no disponibles o no aplicables segun la informacion proporcionada.

## Casos de uso

- Investigacion en manipulacion diestra: usar el checkpoint como referencia reproducible en el benchmark DexJoCo-X (mano Inspire, tres tareas, 12-D action) para comparar recetas de ajuste fino frente a los baselines `base-47k5` y `sand-47k5` de la misma coleccion.
- Evaluacion de la receta SaND: cargar la variante `sand` junto con el codigo de la cabeza de accion SaND (pendiente de publicacion con el paper) para medir el efecto de la decodificacion seno y del objetivo de dificultad (`beta 1.0`, `kappa 0.15`) frente al ajuste fino plano.
- Punto de partida para nuevos ajustes finos: reutilizar el modelo completo (backbone + cabeza de accion) y las estadisticas de normalizacion de `processor/` como inicializacion en tareas de manipulacion con la mano Inspire.
- Reproduccion de experimentos: el repositorio incluye `experiment_cfg/` con rutas relativas, lo que facilita replicar la configuracion de entrenamiento en un entorno local.
- Analisis de escalado de pasos: comparar este checkpoint (paso 20.000 de su ejecucion, 47.500 acumulados) con otros checkpoints de la coleccion para estudiar la evolucion del rendimiento con el numero de pasos.
- Control de robot en laboratorio: desplegar el modelo como politica de accion para las tres tareas de DexJoCo-X en un entorno de simulacion o banco de pruebas con mano Inspire, siempre que se disponga del codigo de la cabeza SaND.
- Referencia para la comunidad: servir como baseline publico adicional para trabajos que comparen metodos de ajuste fino de GR00T-N1.7-3B en manipulacion diestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 6,9 GB en safetensors, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se indican en la model card. La carga de las variantes SaND requiere el codigo de la cabeza de accion SaND, que se publicara con el paper; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-difftarget-47k5` (este) | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, 18 descargas |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | no disponible | no disponible | no disponible | no disponible (derivado de GR00T-N1.7-3B) | Hugging Face, citado en la model card |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | no disponible | no disponible | no disponible | no disponible (derivado de GR00T-N1.7-3B) | Hugging Face, citado en la model card |
| `nvidia/GR00T-N1.7-3B` (modelo base) | no disponible (el nombre sugiere 3B, no confirmado) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |

Los tres primeros comparten benchmark (DexJoCo-X), mano (Inspire), tareas (3, 12-D action) y pasos acumulados (47k5); la diferencia declarada es la receta (`base` frente a `sand` y frente a la variante con decodificacion seno y objetivo de dificultad). No hay datos de rendimiento publicados para ninguno en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de accion robotica, pero no hay evaluacion publicada de fiabilidad de las acciones generadas.
- Limitaciones de contexto o idioma: no disponibles; el modelo no declara idiomas soportados.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; es necesario revisar sus terminos antes de cualquier uso comercial.
- Dependencia de codigo externo: cargar las variantes SaND requiere el codigo de la cabeza de accion SaND, que aun no se ha publicado (se liberara con el paper).
- Alcance muy acotado: entrenado solo para DexJoCo-X con mano Inspire y tres tareas de 12-D action; no hay evidencia de generalizacion fuera de ese dominio.
- Repositorio con muy poca traccion (18 descargas, 0 likes) y sin resultados de benchmarks publicados, por lo que su calidad no esta validada por terceros.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir requisitos de memoria a partir del tamano de 6,9 GB.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-difftarget-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
