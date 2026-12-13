# SeonghoonYu/RACE2_vlabench

## Resumen

RACE2_vlabench es un repositorio de artefactos de investigacion publicado por SeonghoonYu que contiene los checkpoints, datos de entrenamiento y resultados de ablacion del metodo RACE2, un ajuste fino sensible a transiciones aplicado sobre el modelo de robotica pi0.5. El objetivo es mejorar el aprendizaje de politicas visuomotoras en tareas primitivas del benchmark VLABench, dividiendo el entrenamiento segun las fases de ejecucion de cada tarea en lugar de tratar la demostracion como una secuencia homogenea.

El repositorio no es un modelo de lenguaje generativo al uso, sino un conjunto de pesos de politica robotica (pipeline `robotics`) en formato safetensors, con un volumen total de 357,7 GB que incluye multiples ejecuciones: el profesor oficial de pi0.5, la linea base PlainFT con distintos horizontes de accion (H10 a H50), las variantes RACE2 (H10 a H35), una reproduccion de ACoT-VLA y una bateria de ablaciones a H20. Tambien incluye 5.000 demostraciones expertas nuevas con etiquetas de transicion registradas por el generador y etiquetas PELT.

Su relevancia es metodologica: permite reproducir y auditar experimentalmente como afecta el etiquetado de transiciones y el horizonte de accion al rendimiento de un VLA (vision-language-action) en tareas de manipulacion. La licencia es MIT, lo que facilita su reutilizacion en investigacion y en prototipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica visuomotorа VLA basada en pi0.5 (fine-tuning RACE2); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, safetensors) |
| Idiomas soportados | no disponible (modelo de robotica, no conversacional) |
| Licencia | MIT |
| Formato de pesos | safetensors; checkpoints ACoT-VLA en JAX/orbax |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, un VLA que combina un backbone vision-language con una cabeza de accion (action head) para producir trayectorias de control a partir de observaciones visuales e instrucciones de tarea. RACE2 introduce un ajuste fino "transition-aware": el entrenamiento se estructura en funcion de las fronteras de fase de cada episodio, de modo que el modelo distingue transiciones entre subtareas primitivas en lugar de promediarlas. El repositorio documenta dos fuentes de etiquetas: fronteras de fase de referencia registradas por el generador (4,49 por episodio) y etiquetas PELT calculadas sobre los mismos episodios (3,81 por episodio).

Los datos de entrenamiento principales son 5.000 episodios del conjunto `SeonghoonYu/vlabench_primitive_ft_lerobot_224`, complementados con 5.000 demostraciones expertas nuevas (500 por tarea) en formato LeRobot v2.0 con etiquetas de transicion. Las ejecuciones se realizan a 40.000 pasos con horizontes de accion variables (H10 a H50), y se incluyen ablaciones a H20 que aíslan componentes: cabeza de accion, ausencia de jitter, ausencia de etiquetas de transicion, variante de velocidad de checkpoint y cabeza VLM, entre otras. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Control visuomotor para tareas primitivas de manipulacion en VLABench.
- Ejecucion de politicas condicionadas por instruccion de tarea y observacion visual.
- Distincion de fases y transiciones entre subtareas gracias al etiquetado transition-aware.
- Multiples horizontes de accion (H10 a H50) para distintos compromisos entre reactividad y planificacion.
- Checkpoints de referencia (profesor pi0.5) y linea base PlainFT para comparacion controlada.
- Reproduccion de ACoT-VLA como linea comparativa adicional.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en aprendizaje por imitacion: comparar RACE2 frente a PlainFT con el mismo presupuesto de 40.000 pasos para aislar el efecto del etiquetado de transiciones.
- Ablaciones controladas: usar los checkpoints `ablation/abl_*_h20_40k` para medir la contribucion de la cabeza de accion, el jitter o las etiquetas de transicion en el rendimiento final.
- Seleccion de horizonte de accion: evaluar H10, H20, H25 y H30-H35 en tareas con distinta dinamica para elegir el compromiso adecuado en un despliegue simulado.
- Generacion de datos sinteticos de robotica: reutilizar las 5.000 demostraciones nuevas con etiquetas de fase para entrenar otros VLA o para aumentar un dataset existente.
- Reproduccion de resultados: cargar los overlays `h25_support/` y `h30_h35_support/` con openpi para replicar exactamente las condiciones de las ejecuciones publicadas.
- Benchmarking de metodos de segmentacion de fases: contrastar las etiquetas del generador (4,49 por episodio) con las de PELT (3,81 por episodio) y su impacto en la politica aprendida.
- Prototipado en robotica de manipulacion con licencia permisiva: al ser MIT, el codigo y los pesos pueden integrarse en pipelines internos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 357,7 GB; conviene descargar solo las carpetas necesarias mediante `allow_patterns` en `snapshot_download`.
- VRAM estimada para inferencia: no disponible, al no publicarse el numero de parametros del checkpoint.
- GPU recomendadas: no disponibles; por el tipo de carga (VLA con backbone vision-language) se requiere habitualmente una GPU con memoria amplia, pero no hay datos confirmados en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi para los checkpoints con overlay (`h25_support/`, `h30_h35_support/`); los checkpoints ACoT-VLA requieren el stack JAX/orbax descrito en su propio README.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RACE2_vlabench | VLA fine-tune de pi0.5 | no disponible | no disponible | MIT | Hugging Face |
| pi0.5 (profesor oficial) | VLA base | no disponible | no disponible | no disponible en esta ficha | incluido como `teacher_official/` |
| PlainFT (linea base) | VLA fine-tune sin transiciones | no disponible | no disponible | MIT (en este repo) | incluido en este repo |
| ACoT-VLA (reproduccion) | VLA con cadena de accion | no disponible | no disponible | MIT (en este repo) | incluido en este repo |

## Limitaciones y advertencias

- Es un repositorio de artefactos de investigacion, no un modelo listo para produccion: faltan model card detallada, ficha de parametros y guia de uso general.
- El rendimiento esta acotado al dominio de VLABench y a tareas primitivas; no hay evidencia de generalizacion fuera de ese entorno.
- No se publican resultados de benchmarks en la informacion disponible, por lo que no es posible verificar mejoras frente a las lineas base sin ejecutar las evaluaciones.
- La licencia MIT permite uso comercial, pero los pesos derivan de pi0.5; conviene revisar las condiciones del modelo base antes de un despliegue comercial.
- El volumen del repositorio (357,7 GB) impone requisitos de almacenamiento y ancho de banda considerables.
- Riesgo de sobreajuste a las etiquetas de fase del generador; las etiquetas PELT producen un numero distinto de fronteras (3,81 frente a 4,49 por episodio), lo que puede afectar a la reproducibilidad.
- No se documentan sesgos, idiomas ni comportamiento en dominios fuera de la manipulacion robotica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SeonghoonYu/RACE2_vlabench
- Codigo del proyecto: https://github.com/Seonghoon-Yu/VLABench
- Dataset base: https://huggingface.co/SeonghoonYu/vlabench_primitive_ft_lerobot_224
