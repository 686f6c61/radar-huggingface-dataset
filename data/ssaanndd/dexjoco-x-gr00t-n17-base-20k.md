# ssaanndd/dexjoco-x-gr00t-n17-base-20k

## Resumen

`dexjoco-x-gr00t-n17-base-20k` es un ajuste fino completo (*full fine-tune*) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo-X, con la mano Inspire y tres tareas de manipulacion que producen acciones de 12 dimensiones (12-D action). El entrenamiento consistio en 20 000 pasos con tasa de aprendizaje coseno y un tamano de lote global de 128.

La relevancia de esta publicacion es metodologica: forma parte de una coleccion de checkpoints disenados para comparar el ajuste fino estandar de GR00T-N1.7 (`base`) frente a una variante con SaND (`sand`), lo que permite evaluar el impacto de esa tecnica en tareas de manipulacion diestra. El checkpoint publicado corresponde al paso 20 000 de su propia ejecucion y contiene el modelo completo (backbone mas cabeza de accion) en formato safetensors.

Al tratarse de un derivado de GR00T-N1.7-3B, hereda la arquitectura y el regimen de licencia del modelo base de NVIDIA. La informacion disponible en la model card es limitada en cuanto a detalles de arquitectura interna, datos de entrenamiento y resultados de evaluacion, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7-3B (modelo fundacional de robotica con backbone y cabeza de accion); detalles internos no disponibles |
| Parametros totales | No disponible (el identificador del modelo base indica 3B, pero no se confirma en la model card) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors |
| Tamano del repo | 6.9 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pasos de entrenamiento | 20 000 (checkpoint-20000) |
| Batch size global | 128 |
| Accion | 12-D action |
| Tareas | 3 tareas de DexJoCo-X con mano Inspire |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de NVIDIA GR00T-N1.7-3B, un modelo fundacional orientado a robotica y manipulacion. La model card no describe la arquitectura interna del backbone ni de la cabeza de accion, por lo que no es posible detallar si se trata de un transformer puro, un modelo multimodal vision-lenguaje-accion o una variante hibrida. Lo que si se indica es que el checkpoint incluye el modelo completo: backbone mas cabeza de accion, ambos en safetensors.

El procedimiento de entrenamiento fue un *full fine-tune* durante 20 000 pasos con un schedule de tasa de aprendizaje coseno y un batch size global de 128. El dataset utilizado es DexJoCo-X, con la mano Inspire y tres tareas de manipulacion diestra que generan acciones de 12 dimensiones. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion empleadas durante el entrenamiento, con las rutas locales reemplazadas por rutas relativas. No se proporciona informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La nomenclatura del checkpoint sigue el patron `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, donde `base` indica ajuste fino estandar de GR00T-N1.7 y `sand` indica la variante con SaND. Este checkpoint concreto es una variante `base` de 20 000 pasos, pensada para compararse con los baselines emparejados de la misma coleccion, como `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5`.

## Capacidades

- Manipulacion diestra robotica: genera acciones de 12 dimensiones para la mano Inspire en el benchmark DexJoCo-X.
- Ejecucion de politicas de control: el modelo produce comandos de accion a partir de observaciones, orientado a tareas de manipulacion.
- Especializacion en tres tareas concretas de DexJoCo-X, no en un dominio general.
- Carga de configuracion y normalizacion: el repositorio incluye `experiment_cfg/` y `processor/` listos para usar con el pipeline de GR00T.
- Compatibilidad con el ecosistema GR00T-N1.7: al ser un fine-tune del modelo base, se espera compatibilidad con las herramientas de inferencia de NVIDIA para GR00T, aunque no se documenta explicitamente.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de tecnicas de ajuste fino: el checkpoint sirve como baseline `base` a 20 000 pasos para medir el efecto de SaND frente al ajuste fino estandar en las mismas tareas de DexJoCo-X y con el mismo presupuesto de entrenamiento.
- Investigacion en manipulacion diestra: permite reproducir y extender experimentos de control con la mano Inspire y acciones de 12 dimensiones sobre las tres tareas del benchmark.
- Desarrollo de politicas de robot para tareas de destreza: el modelo puede integrarse en pipelines de control robotico que requieran generar comandos de accion de 12-D a partir de observaciones, usando las estadisticas de normalizacion incluidas en `processor/`.
- Punto de partida para nuevos fine-tunes: al ser un checkpoint completo en safetensors, puede reutilizarse como inicializacion para ajustes posteriores en tareas de manipulacion relacionadas.
- Reproducibilidad de experimentos: junto con los checkpoints emparejados de la coleccion (`base-47k5`, `sand-47k5`), permite trazar curvas de rendimiento frente a pasos de entrenamiento.
- Validacion de configuraciones de entrenamiento: las configuraciones y normalizaciones incluidas en `experiment_cfg/` y `processor/` sirven para verificar que un pipeline de inferencia o de reentrenamiento reproduce las condiciones originales.
- Benchmarking de infraestructura de inferencia robotica: util para medir latencia y throughput de GR00T-N1.7 en hardware concreto antes de desplegar variantes mas entrenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 6.9 GB en safetensors, pero la model card no confirma el numero de parametros ni el regimen de precision, y se advierte explicitamente de no inferir tamano de pesos ni VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI). Al ser un modelo de robotica derivado de GR00T-N1.7, se espera que requiera el stack de inferencia de NVIDIA para GR00T, pero no se confirma en la model card.
- Latencia y throughput estimados: no disponible.
- Nota: las variantes `sand` requieren el codigo de la cabeza de accion de SaND, que se publicara junto con el paper; este checkpoint es `base` y no deberia necesitarlo, aunque no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-base-20k | No disponible (base 3B segun identificador) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, 18 descargas |
| ssaanndd/dexjoco-x-gr00t-n17-base-47k5 | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face, misma coleccion |
| ssaanndd/dexjoco-x-gr00t-n17-sand-47k5 | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face, misma coleccion; requiere codigo SaND |
| nvidia/GR00T-N1.7-3B | 3B (segun identificador) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, modelo base |

La comparativa se limita a los miembros de la misma coleccion y al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un fine-tune sobre un dataset robotico especifico (DexJoCo-X, mano Inspire, tres tareas), el modelo estara sesgado hacia esas tareas y ese hardware de mano.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero si existe riesgo de generalizacion pobre fuera de las tres tareas de entrenamiento.
- Limitaciones de contexto o idioma: no disponible; el modelo no es de lenguaje natural, sino de robotica.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, que impone condiciones adicionales respecto a licencias permisivas estandar; es necesario revisar el texto completo antes de uso comercial.
- El checkpoint es el paso 20 000 de una ejecucion propia; los baselines emparejados de la coleccion estan a 47 500 pasos, por lo que las comparaciones deben hacerse con presupuestos de entrenamiento equivalentes.
- Las variantes `sand` requieren codigo de cabeza de accion aun no publicado (se liberara con el paper); este checkpoint es `base` y no deberia requerirlo, pero no se detalla.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM ni tamano de pesos.
- No se documentan resultados de evaluacion, por lo que no es posible validar el rendimiento real del checkpoint a partir de la informacion publicada.
- El modelo tiene un uso muy limitado (18 descargas, 0 likes) y no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-20k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline emparejado (base, 47k5): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante SaND (47k5): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
