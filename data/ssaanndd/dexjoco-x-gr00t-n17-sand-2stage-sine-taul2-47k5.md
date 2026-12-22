# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-taul2-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-sine-taul2-47k5` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd. Se ha entrenado sobre el conjunto de datos DexJoCo-X con la mano Inspire y tres tareas de manipulacion diestra con acciones de 12 dimensiones, orientado a control de robots mediante el pipeline `robotics` de Hugging Face.

El modelo emplea una receta experimental denominada SaND en dos etapas (`sand-2stage-sine`) con una penalizacion lambda (tau - s)^2 de peso 1.0, y acumula 47.500 pasos de entrenamiento desde el modelo base, siendo este checkpoint el paso 20.000 de su propia ejecucion. El batch global fue de 128 y se publican los pesos completos (backbone + cabeza de accion) en formato safetensors, junto con las configuraciones y estadisticas de normalizacion del procesador.

Su relevancia es metodologica: forma parte de una coleccion de experimentos comparativos que contrastan el ajuste fino estandar de GR00T-N1.7 (`base`) frente a la variante con SaND (`sand`), permitiendo reproducir y comparar resultados en tareas de manipulacion diestra. La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GR00T-N1.7-3B; no se detalla en la model card) |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, dato no verificado en esta ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (modelo de robotica, no orientado a lenguaje natural) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de accion) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; unicamente indica que deriva de NVIDIA GR00T-N1.7-3B y que se publican el backbone y la cabeza de accion. El ajuste fino se realizo sobre DexJoCo-X con la mano Inspire y tres tareas de manipulacion diestra con acciones de 12 dimensiones.

El entrenamiento siguio la receta `sand-2stage-sine` con una penalizacion adicional lambda (tau - s)^2 de lambda igual a 1.0. Se acumularon 47.500 pasos desde GR00T-N1.7-3B, con un batch global de 128; este checkpoint corresponde al paso 20.000 de su propia ejecucion y es el modelo final de la misma. El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas durante el entrenamiento, con las rutas locales sustituidas por relativas. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Control de robots para manipulacion diestra en el entorno DexJoCo-X con la mano Inspire.
- Prediccion de acciones de 12 dimensiones para tres tareas especificas de manipulacion.
- Integracion con el pipeline `robotics` de Hugging Face.
- Carga del modelo completo (backbone y cabeza de accion) en safetensors.
- Las variantes SaND requieren el codigo de la cabeza de accion SaND, que se publicara junto con el articulo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues; se trata de un modelo de robotica.

## Casos de uso

- Evaluacion comparativa de metodos de ajuste fino en robotica: el checkpoint sirve para contrastar la receta SaND frente a los baselines emparejados de la misma coleccion (`ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5`) en las mismas tres tareas.
- Reproduccion de experimentos de manipulacion diestra: al incluir `experiment_cfg/` y `processor/` con las estadisticas de normalizacion, permite reconstruir el pipeline de inferencia con las mismas condiciones de entrenamiento.
- Politica de control para la mano Inspire en tareas de manipulacion: el modelo genera acciones de 12 dimensiones adecuadas a la cinematica de esa mano en el entorno DexJoCo-X.
- Investigacion sobre regularizacion en el entrenamiento de politicas: la penalizacion lambda (tau - s)^2 con lambda 1.0 es un punto de partida reproducible para estudiar su efecto frente a la variante `base`.
- Punto de partida para nuevos ajustes finos: al ser el modelo final de su ejecucion y publicarse los pesos completos, puede reutilizarse como inicializacion en otras tareas de manipulacion.
- Validacion de infraestructura de entrenamiento a escala: los 47.500 pasos acumulados con batch global de 128 permiten calibrar costes y tiempos de ejecucion en pipelines similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 6,9 GB, pero la model card no proporciona datos de precision ni de memoria necesaria; el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; la carga requiere el codigo de la cabeza de accion SaND para las variantes SaND, que se publicara con el articulo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-sand-2stage-sine-taul2-47k5 (este) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (14 descargas) |
| ssaanndd/dexjoco-x-gr00t-n17-base-47k5 | No disponible | No disponible | No disponible | NVIDIA Open Model License (heredada) | Hugging Face, citado en la model card |
| ssaanndd/dexjoco-x-gr00t-n17-sand-47k5 | No disponible | No disponible | No disponible | NVIDIA Open Model License (heredada) | Hugging Face, citado en la model card |
| nvidia/GR00T-N1.7-3B (modelo base) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

Los tres primeros comparten el mismo modelo base y el mismo presupuesto de pasos acumulados (47.500), por lo que constituyen una comparativa controlada entre ajuste fino estandar y variantes SaND.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de robotica, pero no se documenta su comportamiento fuera de las tres tareas de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no esta orientado a lenguaje natural; no se declaran idiomas soportados.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, heredada de GR00T-N1.7-3B; es necesario revisar sus terminos antes de cualquier uso comercial.
- Dependencia de codigo externo: las variantes SaND requieren el codigo de la cabeza de accion SaND, que aun no se ha publicado (pendiente del articulo).
- Especificidad del dominio: entrenado unicamente sobre DexJoCo-X con la mano Inspire y tres tareas de 12 dimensiones; no hay evidencia de generalizacion a otras manos, entornos o tareas.
- Estado del repositorio: 14 descargas y 0 likes en el momento de la consulta; no hay resultados de benchmarks publicados que respalden el rendimiento.
- Parametros no verificados: el recuento de parametros no esta confirmado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-taul2-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
