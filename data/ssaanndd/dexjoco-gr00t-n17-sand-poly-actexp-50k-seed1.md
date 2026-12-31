# ssaanndd/dexjoco-gr00t-n17-sand-poly-actexp-50k-seed1

## Resumen

`dexjoco-gr00t-n17-sand-poly-actexp-50k-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robotica `nvidia/GR00T-N1.7-3B` realizado por el usuario `ssaanndd`. El modelo esta especializado en manipulacion diestra de un solo brazo sobre el benchmark DexJoCo, empleando la mano Allegro y un espacio de acciones de 22 dimensiones, y se distribuye como un modelo completo (backbone mas cabeza de accion) en formato safetensors.

La variante "sand" incorpora la tecnica SaND en la cabeza de accion, segun la nomenclatura descrita por el autor, y se ha entrenado con un batch global de 128 durante 50.000 pasos acumulados desde el modelo base (el checkpoint publicado corresponde al paso 30.000 de su propia ejecucion). Se trata de la semilla 1 de una receta identica a la de `sand-poly-actexp-50k`, pensada para comparaciones controladas frente a baselines emparejados.

Su relevancia radica en que documenta una receta reproducible de ajuste fino sobre un modelo fundacional de robotica de NVIDIA, con configuraciones de entrenamiento y estadisticas de normalizacion incluidas en el repositorio. No obstante, el modelo tiene 0 descargas y 0 likes, y requiere codigo adicional (la cabeza SaND) que aun no se ha publicado, por lo que su uso practico inmediato esta limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robotica GR00T-N1.7 (backbone + cabeza de accion); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (etiqueta `other`) |
| Formato de pesos | safetensors (tamano del repo: 12,6 GB) |

## Arquitectura y entrenamiento

El modelo deriva de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robotica de NVIDIA orientado a control y manipulacion. El ajuste fino se ha realizado sobre el benchmark DexJoCo con la mano Allegro en seis tareas de un solo brazo y un espacio de accion de 22 dimensiones. La receta de entrenamiento emplea un batch global de 128 y acumula 50.000 pasos desde el modelo base; el checkpoint publicado es el paso 30.000 de su propia ejecucion.

La variante "sand" aplica la tecnica SaND en la etapa de la cabeza de accion (denominada `actexp`, de action expert). El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas en el entrenamiento, con las rutas locales sustituidas por relativas. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, que no aplican en el mismo sentido a un modelo de robotica.

## Capacidades

- Manipulacion diestra de un solo brazo sobre tareas de DexJoCo con la mano Allegro.
- Generacion de acciones continuas en un espacio de 22 dimensiones.
- Control motor de precision para tareas de agarre y manipulacion fina.
- Integracion con el pipeline de robotica de GR00T (configuraciones y normalizacion incluidas).
- No dispone de capacidades de generacion de texto, vision general, codigo ni matematicas propias de un LLM.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues no aplicables.

## Casos de uso

- Investigacion en manipulacion diestra: el modelo sirve como punto de partida reproducible para experimentar con la mano Allegro en las seis tareas de DexJoCo, gracias a las configuraciones y estadisticas de normalizacion incluidas.
- Comparacion de metodos de ajuste fino: al seguir la misma receta que `sand-poly-actexp-50k` con distinta semilla, permite evaluar la varianza entre semillas en la etapa de action expert.
- Evaluacion de la tecnica SaND: sirve para medir el efecto de SaND en la cabeza de accion frente a los baselines `base` de la misma coleccion.
- Reproduccion de experimentos: el checkpoint final (`checkpoint-30000`) y el detalle de pasos acumulados facilitan replicar resultados en un entorno de laboratorio.
- Desarrollo de politicas de agarre fino: el espacio de accion de 22 dimensiones es adecuado para tareas que requieren control dedo a dedo con la mano Allegro.
- Base para transferencia a nuevas tareas: el modelo ajustado puede servir como inicializacion para otros benchmarks de manipulacion con configuraciones similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 12,6 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos, pero no se confirma el recuento de parametros ni los requisitos exactos.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base pertenece a la familia de 3B, por lo que es plausible su ejecucion en GPUs de gama alta, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponibles. El modelo requiere el codigo de la cabeza SaND (pendiente de publicacion con el paper) para cargar las variantes "sand".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-poly-actexp-50k-seed1 | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License | Publicado en HF, 0 descargas |
| dexjoco-gr00t-n17-sand-poly-actexp-50k | No disponible | No disponible | No disponible | NVIDIA Open Model License | Baseline emparejado de la misma coleccion |
| dexjoco-gr00t-n17-base-poly-actexp-50k | No disponible | No disponible | No disponible | NVIDIA Open Model License | Baseline sin SaND de la misma coleccion |
| nvidia/GR00T-N1.7-3B | 3B (segun nombre, no verificado) | No disponible | No disponible | NVIDIA Open Model License | Modelo base de NVIDIA |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplicable en el sentido de un LLM, pero no se documenta la fiabilidad de las politicas generadas.
- Limitaciones de contexto o idioma: no aplicables; es un modelo de robotica.
- Restricciones de licencia: sujeto a la NVIDIA Open Model License, que impone condiciones para uso comercial y redistribucion; debe revisarse el texto completo antes de produccion.
- Requiere el codigo de la cabeza SaND, aun no publicado, para cargar las variantes "sand"; sin el, el modelo no es directamente utilizable.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Modelo con 0 descargas y 0 likes, sin validacion comunitaria ni benchmarks publicados; no se recomienda su uso en produccion sin evaluacion propia.
- Checkpoint intermedio (paso 30.000 de 50.000), no necesariamente el de mejor rendimiento de la ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-poly-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
