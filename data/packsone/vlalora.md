# packsone/vlalora

## Resumen

`packsone/vlalora` es un repositorio de artefactos de dos proyectos academicos de Vision-Language-Action (VLA) centrados en el ajuste fino ligero de politicas roboticas sobre el simulador SimplerEnv con el brazo WidowX. No es un modelo fundacional, sino un contenedor de adaptadores LoRA y checkpoints derivados de dos bases distintas: StarVLA Qwen3VL-PI_v3 Bridge-RT-1 (proyecto A) y Octo-Small 1.5 (proyecto B). El tamano del repositorio es de 0,6 GB.

El proyecto A entrena un LoRA de rango 8 sobre las proyecciones de atencion del backbone Qwen3-VL-4B-Instruct, congelando el resto, durante 500 pasos sobre 2.048 episodios de Bridge, tras una fase previa de ajuste de la cabeza de accion y del proyector. El proyecto B entrena un LoRA de rango 8 (alpha 16) sobre las proyecciones query y value del transformer de Octo, con 147.456 parametros entrenables y 5.000 pasos, seleccionando el checkpoint fijo en el paso 5.000 con semilla 42.

La relevancia es metodologica: ambos proyectos documentan de forma reproducible el efecto de adaptadores de bajo rango en politicas VLA, publicando configuraciones, manifiestos, registros de entrenamiento, videos de evaluacion y resultados por episodio. El adaptador final del proyecto A mejora la tasa de exito del modelo base de 94/120 (78,33%) a 97/120 (80,83%) en el conjunto de evaluacion "Later".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre bases VLA: StarVLA (backbone Qwen3-VL-4B-Instruct) en proyecto A; Octo-Small 1.5 en proyecto B |
| Parametros totales | No disponible (depende del modelo base; no se redistribuyen los pesos base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (sujeto a las licencias del modelo base, datos de entrenamiento y dependencias) |
| Formato de pesos | Orbax checkpoint, `lora_adapter.npz`, `steps_500_qwen_lora.pt` |

## Arquitectura y entrenamiento

El proyecto A parte de StarVLA Qwen3VL-PI_v3 Bridge-RT-1 con backbone Qwen3-VL-4B-Instruct. La secuencia de entrenamiento fue: primero 500 pasos actualizando la cabeza de accion y el proyector con Qwen congelado; despues, reiniciando desde la Base publicada, un LoRA de rango 8 sobre la atencion de Qwen durante 500 pasos con 2.048 episodios de Bridge; finalmente, una exploracion de 100 pasos de ajuste por preferencia con flow-loss. El adaptador final elegido es el LoRA de Qwen. El checkpoint de cabeza de accion permanece en el espacio de experimentacion en la nube y solo se publican sus 270 registros de episodios y su configuracion.

El proyecto B aplica LoRA de rango 8 y alpha 16 sobre las proyecciones query y value del transformer de Octo-Small 1.5 (checkpoint base en el paso 300000), con 147.456 parametros entrenables, 5.000 pasos de entrenamiento, semilla 42 y seleccion del checkpoint fijo en el paso 5000. El directorio `checkpoint/task_b_bridge_lora_20261019_201008/` incluye el checkpoint Orbax completo, el `lora_adapter.npz` independiente, estadisticas de normalizacion y del dataset, configuracion de entrenamiento, metadatos LoRA y metricas de entrenamiento.

## Capacidades

- Control roboticode tipo Vision-Language-Action en el simulador SimplerEnv con el brazo WidowX.
- Ejecucion de tareas de manipulacion: `widowx_spoon_on_towel`, `widowx_put_eggplant_in_basket`, tareas de zanahoria y apilamiento (stacking), segun la tabla de evaluacion del proyecto A.
- Aprendizaje por adaptadores de bajo rango (LoRA) que deben cargarse junto con su modelo base correspondiente.
- Evaluacion nativa de SimplerEnv con control a 5 Hz y sin intervencion de acciones.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni multilingues fuera del contexto VLA.

## Casos de uso

- Reproduccion de experimentos academicos de ajuste fino VLA: el repositorio publica configuraciones, manifiestos, registros y resultados por episodio, lo que permite replicar el LoRA de Qwen sobre StarVLA y el LoRA de Octo sobre Octo-Small 1.5 con el codigo asociado.
- Comparacion controlada de estrategias de adaptacion: los datos del proyecto A permiten contrastar el ajuste de cabeza de accion y proyector (77/120, 64,17%) frente al LoRA de atencion de Qwen (97/120, 80,83%) sobre el mismo conjunto de estados iniciales "Later".
- Estudio del efecto del ajuste por preferencia con flow-loss: la exploracion de 100 pasos adicionales no aporto ganancia neta (97/120 antes y despues), lo que sirve como referencia negativa documentada para diseno de experimentos.
- Analisis cualitativo mediante videos emparejados Base/Final: los archivos en `videos/` usan los mismos identificadores de episodio por tarea, lo que facilita la inspeccion visual de aciertos y fallos (por ejemplo, `t2_final_ep008_success.mp4` frente a `t2_base_ep008_failure.mp4`).
- Integracion en pipelines de investigacion sobre SimplerEnv: el adaptador se carga con el checkpoint base correspondiente y el codigo de entrenamiento y evaluacion disponible en el repositorio Gitee enlazado.
- Auditoria de trazabilidad experimental: el repositorio incluye 390 registros de episodios nuevos y 270 anteriores del proyecto A, ademas de listas de estados iniciales y resultados por episodio, utiles para verificar afirmaciones de rendimiento.

## Benchmarks y rendimiento

Resultados del proyecto A (evaluacion nativa de SimplerEnv, 4 tareas con 30 episodios cada una, control a 5 Hz, sin intervencion de acciones):

| Conjunto | Modelo | Spoon | Eggplant | Carrot | Stack | Total |
|---|---|---:|---:|---:|---:|---:|
| Earlier | Base | 26/30 | 29/30 | 13/30 | 21/30 | 89/120 (74,17%) |
| Earlier | Action head + projector, 500 pasos | 23/30 | 16/30 | 20/30 | 18/30 | 77/120 (64,17%) |
| Later | Base | 27/30 | 30/30 | 19/30 | 18/30 | 94/120 (78,33%) |
| Later | Qwen LoRA Final, 500 pasos | 27/30 | 30/30 | 19/30 | 21/30 | 97/120 (80,83%) |
| Later | Flow preference exploration, +100 pasos | 27/30 | 30/30 | 19/30 | 21/30 | 97/120 (80,83%) |

Los modelos dentro de un mismo conjunto comparten estados iniciales; los conjuntos "Earlier" y "Later" usan estados iniciales distintos y no son directamente comparables entre si. La ruta de cabeza de accion perdio 12 exitos respecto a su Base; el LoRA de Qwen gano 3 respecto a su Base, todos en apilamiento; el ajuste por preferencia no anadio ganancia neta.

Para el proyecto B no se han publicado resultados numericos agregados en la informacion disponible; solo se documentan videos representativos con resultado por episodio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base (Qwen3-VL-4B-Instruct en el proyecto A; Octo-Small 1.5 en el proyecto B), cuyos pesos no se redistribuyen en este repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. La carga requiere el checkpoint base correspondiente y el codigo del repositorio Gitee enlazado; el proyecto B usa checkpoints en formato Orbax.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| packsone/vlalora (proyecto A, LoRA sobre StarVLA Qwen3VL-PI_v3) | LoRA rango 8; base Qwen3-VL-4B-Instruct | No disponible | 97/120 (80,83%) en conjunto "Later" | No disponible | Repositorio HF publico; requiere base StarVLA |
| packsone/vlalora (proyecto B, LoRA sobre Octo-Small 1.5) | 147.456 parametros entrenables; LoRA rango 8 | No disponible | Sin resultados agregados publicados | No disponible | Repositorio HF publico; requiere Octo-Small 1.5 paso 300000 |
| StarVLA Qwen3VL-PI_v3 Bridge-RT-1 (base del proyecto A) | No disponible | No disponible | 89/120 (Earlier), 94/120 (Later) | No disponible | Publicado en Hugging Face (StarVLA/Qwen3VL-PI_v3-Bridge-RT_1) |
| Octo-Small 1.5 (base del proyecto B) | No disponible | No disponible | No disponible | No disponible | No redistribuido en este repositorio |

## Limitaciones y advertencias

- El repositorio no contiene pesos base: cualquier uso requiere descargar StarVLA Qwen3VL-PI_v3 Bridge-RT-1 y Qwen3-VL-4B-Instruct (proyecto A) u Octo-Small 1.5 en el paso 300000 (proyecto B).
- Los dos proyectos son independientes y no intercambiables: sus modelos base, ejecuciones de entrenamiento y cohortes de evaluacion son distintos.
- Los conjuntos "Earlier" y "Later" del proyecto A usan estados iniciales diferentes, por lo que sus cifras no deben compararse directamente entre si.
- El ajuste por preferencia con flow-loss no produjo mejora neta, y la ruta de cabeza de accion empeoro el rendimiento frente a su Base en 12 exitos.
- El checkpoint de cabeza de accion del proyecto A no esta publicado en el repositorio, solo sus registros y configuracion.
- La licencia no esta declarada en la informacion disponible; el propio autor indica que el checkpoint queda sujeto a las licencias y condiciones de uso del modelo base, los datos de entrenamiento y las dependencias de software.
- El ambito de evaluacion se limita a SimplerEnv con WidowX y cuatro tareas; no hay evidencia publicada de transferencia a robot real ni a otros entornos.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni requisitos de contexto, al no tratarse de un modelo de lenguaje general.
- El proyecto B no presenta resultados numericos agregados, solo videos representativos de cuatro episodios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/packsone/vlalora
- Modelo base del proyecto A: https://huggingface.co/StarVLA/Qwen3VL-PI_v3-Bridge-RT_1
- Model card del proyecto A: `starvla_a/README.md`
- Resultados del proyecto A: `starvla_a/results/`
- Configuraciones y registros del proyecto A: `starvla_a/training/`
- Videos del proyecto A: `starvla_a/videos/`
- Adaptador exploratorio de flow-preference: `starvla_a/exploration/`
- Codigo de entrenamiento y evaluacion: https://gitee.com/karlshaus/vlalora/tree/master/scripts
- Informe detallado del proyecto A: https://gitee.com/karlshaus/vlalora/blob/master/submission/report/StarVLA_A_Report.md
- Checkpoint del proyecto B: `checkpoint/task_b_bridge_lora_20261019_201008/`
- Videos del proyecto B: `videos/`
