# ssaanndd/dexjoco-gr00t-n17-molmoact2-actexp-50k-seed1

## Resumen

`dexjoco-gr00t-n17-molmoact2-actexp-50k-seed1` es un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo, empleando la mano Allegro y seis tareas de un solo brazo con acciones de 22 dimensiones. Se trata de un checkpoint derivado de un experimento comparativo de recetas de entrenamiento (variante `molmoact2`, semilla 1) tras 50.000 pasos acumulados desde el modelo base.

El interes de este checkpoint es metodologico: forma parte de una coleccion de experimentos controlados que comparan recetas de ajuste fino (GR00T base, SaND, MolmoAct2, variantes "faster") sobre el mismo backbone de 3.150.152.386 parametros. El modelo es multimodal (vision-lenguaje-accion), con un backbone congelado o parcialmente ajustado y una cabeza de accion entrenada durante 30.000 pasos propios. Su licencia es la NVIDIA Open Model License, lo que condiciona su uso comercial.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni el esquema de cuantizacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (vision-lenguaje-accion; detalles internos no disponibles) |
| Parametros totales | 3.150.152.386 (backbone + cabeza de accion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica del tipo vision-lenguaje-accion (VLA) disenado para control de robots a partir de observaciones visuales e instrucciones en lenguaje natural. La ficha del autor no detalla la arquitectura interna (tipo de transformer, atencion, capas), por lo que esos datos figuran como no disponibles.

El ajuste fino se realizo sobre el benchmark DexJoCo con la mano Allegro en seis tareas de manipulacion de un solo brazo, con un espacio de accion de 22 dimensiones. El entrenamiento siguio la misma receta que el experimento `molmoact2-actexp-50k`, con semilla 1 para la etapa de cabeza de accion de 30.000 pasos. El checkpoint publicado corresponde al paso 30.000 de su propia ejecucion, lo que suma 50.000 pasos acumulados desde GR00T-N1.7-3B. El tamano de lote global fue de 128. El repositorio incluye las configuraciones `experiment_cfg/` y `processor/` con las estadisticas de normalizacion usadas en entrenamiento (rutas locales sustituidas por relativas). No se indica si hubo RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones de control robotico de 22 dimensiones para manipulacion diestra con mano Allegro.
- Ejecucion de seis tareas de manipulacion de un solo brazo del benchmark DexJoCo.
- Procesamiento multimodal: observaciones visuales combinadas con instrucciones de tarea (VLA).
- Integracion con el ecosistema GR00T (configuraciones y procesadores incluidos en el repositorio).
- No se documentan capacidades de generacion de texto general, razonamiento simbolico, codigo, matematicas ni tool calling en la informacion disponible.
- No se documenta soporte de agentes, modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Investigacion comparativa de recetas de fine-tuning: este checkpoint sirve como punto de comparacion frente a las variantes `base` (GR00T-N1.7 sin SaND) y `faster` de la misma coleccion, permitiendo aislar el efecto de la receta MolmoAct2 con semilla fija.
- Manipulacion diestra en simulacion: ejecutar las seis tareas de DexJoCo con la mano Allegro para validar politicas de 22-D antes de transferir a hardware real.
- Reproducibilidad de experimentos: el repositorio incluye `experiment_cfg/` y `processor/` con estadisticas de normalizacion, lo que facilita reproducir el pipeline de entrenamiento con rutas relativas.
- Desarrollo de politicas de agarre y reorientacion de objetos: la mano Allegro de multiples dedos exige acciones de alta dimension, y este modelo esta entrenado especificamente en ese espacio de 22-D.
- Linea base para ablation studies: al existir variantes con y sin SaND y con distintas semillas, se puede medir la varianza entre semillas y el impacto de cada componente.
- Prototipado de pipelines VLA en robotica de investigacion: el formato safetensors y la integracion con GR00T permiten cargar el modelo en frameworks de robotica sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito por tarea en DexJoCo ni comparativas numericas con las variantes de la coleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 3.150 millones de parametros en fp16 requiere aproximadamente 6,3 GB solo para pesos, mas memoria para activaciones y buffers de vision; en cuantizacion de 8 bits rondaria los 3,2 GB, pero el autor no documenta cuantizaciones disponibles.
- GPU recomendadas: no disponibles. El modelo base GR00T-N1.7-3B esta orientado a entrenamiento e inferencia en GPU de NVIDIA, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el repositorio sigue el formato GR00T (incluye `experiment_cfg/` y `processor/`), por lo que el despliegue esperado es mediante el stack GR00T de NVIDIA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-molmoact2-actexp-50k-seed1 | 3.150.152.386 | no disponible | Manipulacion diestra DexJoCo (22-D) | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| nvidia/GR00T-N1.7-3B (base) | no disponible en la informacion | no disponible | Modelo fundacional VLA para robotica | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Variantes de la misma coleccion (`base`, `sand`, `faster`, otras semillas) | 3.150.152.386 (mismo backbone) | no disponible | Manipulacion diestra DexJoCo | NVIDIA Open Model License | Hugging Face (ssaanndd) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de robotica entrenado en simulacion, cabe esperar una brecha sim-a-real no cuantificada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre, pero no se documenta la robustez de las politicas ante observaciones fuera de distribucion.
- Limitaciones de contexto e idioma: no disponibles; el modelo no esta orientado a tareas de lenguaje general.
- Restricciones de licencia: la NVIDIA Open Model License impone condiciones para uso comercial y redistribucion; es necesario revisar el acuerdo completo antes de desplegar en produccion.
- Caveat importante: las variantes SaND requieren el codigo de la cabeza de accion SaND, que segun el autor se publicara junto con el paper; este checkpoint concreto es de la variante MolmoAct2, pero conviene verificar la compatibilidad del codigo de carga.
- El checkpoint corresponde al paso 30.000 de su propia ejecucion (50.000 acumulados), no al final de un entrenamiento mas largo; el rendimiento puede no ser el optimo de la receta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-molmoact2-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
