# rli14/rsm_rise_code

## Resumen

`rli14/rsm_rise_code` no es un modelo de lenguaje, sino un snapshot de código del pipeline de investigación RSM (successor model) utilizado como función de valor sobre la pila RISE (arXiv 2510.19495). El repositorio, publicado por el usuario `rli14` el 22 de noviembre de 2026, agrupa el código de entrenamiento, los lanzadores de evaluación y las fuentes LaTeX de las tablas del artículo, orientado a robótica y aprendizaje por refuerzo offline.

El paquete incluye el código del entrenador y scorer RSM (`gen_q_rsm/`), snapshots congelados de versiones concretas usadas para generar los resultados del paper, el código de RISE, un fork de robomimic con el mixin de planificador RSM, y líneas base como IFQL, diffusion-forcing y TD-MPC2. Su relevancia radica en que permite reproducir los experimentos del paper sobre robomimic y LIBERO, aunque los pesos entrenados se distribuyen en repositorios separados (`rli14/rsm_rise_sim_checkpoints` y `rli14/rsm_cooking_v5_checkpoints`).

El tamaño del repositorio es de 0,5 GB y contiene únicamente código y documentación; no incluye parámetros de un modelo de lenguaje ni una arquitectura de red neuronal concreta descrita en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de código para RSM sobre RISE; no es un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio contiene código; los checkpoints están en repositorios separados, con ficheros `.pt` según el ejemplo de descarga) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de red neuronal propia, sino la infraestructura de entrenamiento y evaluación de RSM (successor model) como función de valor sobre la pila RISE. Según la model card, el código cubre el pipeline completo, los lanzadores de entrenamiento y evaluación, y las fuentes de las tablas del paper (arXiv 2510.19495). Se incluyen snapshots congelados del código RSM usados para producir las tablas de simulación del artículo (commit `95842af1`), una variante de policy iteration (RSM-pi), y copias del código de RISE, del fork de robomimic con el mixin de planificador RSM, y de las líneas base IFQL, diffusion-forcing y TD-MPC2.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no aplican a un repositorio de código y no están disponibles en la información proporcionada. El repositorio referencia el commit `9719bde3b01a3a1355e026648cdc55a8a552bc1b` de la rama `rsm_rise_data` de `github.com/williamd4112/gen_q` como fuente del entrenador y scorer RSM.

## Capacidades

- Reproducción de experimentos de RL offline en robótica sobre robomimic y LIBERO.
- Entrenamiento y evaluación de successor models (RSM) como función de valor.
- Integración con la pila RISE mediante el pipeline en `rsm_rise/pipeline/`.
- Variante de policy iteration (RSM-pi) incluida en `frozen/rsm_libero_rsmpi/`.
- Lanzadores de cluster y celdas de evaluación en `rsm_rise/scripts/`.
- Construcción de tablas del paper mediante scripts en `rsm_rise/scripts/`.
- Descarga de checkpoints mediante `hf_ckpt.py` y el ejemplo con `hf_hub_download`.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados del paper RISE: el repositorio contiene los snapshots congelados y las fuentes LaTeX necesarias para regenerar las tablas de simulación del artículo, lo que permite verificar los números publicados.
- Investigación en RL offline para robótica: un investigador puede partir del entrenador RSM (`gen_q_rsm/`) para entrenar successor models sobre nuevos datasets de robomimic o LIBERO.
- Evaluación de políticas en simulación: los scripts de evaluación y las celdas de evaluación permiten lanzar experimentos sobre entornos robomimic con checkpoints descargados de `rli14/rsm_rise_sim_checkpoints`.
- Comparación de líneas base: el repositorio incluye copias del código de IFQL, diffusion-forcing y TD-MPC2, lo que facilita reproducir comparativas frente a RSM en las mismas condiciones.
- Experimentos en robot real: la carpeta `scripts/real` contiene lanzadores para la tarea de cocina en robot real, con checkpoints en `rli14/rsm_cooking_v5_checkpoints`.
- Integración con robomimic: el fork con el mixin de planificador RSM permite sustituir el planificador por defecto en pipelines existentes de robomimic.
- Desarrollo de variantes de policy iteration: el snapshot `rsm_libero_rsmpi/` sirve como base para experimentar con RSM-pi sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio contiene las fuentes LaTeX de las tablas del paper, pero los valores numéricos no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del checkpoint concreto y del entorno de simulación; los checkpoints no se describen en detalle).
- GPU recomendadas: no disponible en la información proporcionada; el repositorio menciona lanzadores de cluster, lo que sugiere entrenamiento en GPU de centro de datos, pero no se especifican modelos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como modelo de lenguaje; el código se ejecuta como scripts de Python con dependencias de robomimic, robosuite, mimicgen y diffusion_policy (listadas en `THIRD_PARTY.md`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio es un snapshot de código de investigación, no un modelo con alternativas comparables en el sentido habitual (mismo tamaño o misma tarea de generación). Las líneas base incluidas en el propio repositorio (IFQL, diffusion-forcing, TD-MPC2) son los términos de comparación naturales, pero sus métricas no aparecen en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene código, no pesos entrenados; los checkpoints están en repositorios separados (`rli14/rsm_rise_sim_checkpoints`, `rli14/rsm_cooking_v5_checkpoints`) y en un bucket (`hf://buckets/rsm-bucket/rsm-shared/`).
- La licencia es `other`, sin términos detallados en la información proporcionada; es necesario consultar el repositorio para conocer las restricciones de uso comercial.
- Los secretos (tokens de HF y W&B) fueron excluidos y el árbol se escaneó antes de la subida, pero no se detalla el procedimiento de auditoría.
- El repositorio depende de repositorios externos no vendorizados (RISE, robomimic fork, robosuite, mimicgen, diffusion_policy) listados en `THIRD_PARTY.md`; la reproducibilidad depende de que esos commits sigan disponibles.
- El snapshot está fechado el 22 de noviembre de 2026 y corresponde a una rama concreta (`rsm_rise_data`, commit `9719bde3...`); cambios posteriores en los repositorios upstream pueden romper la reproducibilidad.
- No se proporcionan datos de sesgo, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- No se especifican requisitos de hardware ni tiempos de entrenamiento, lo que dificulta estimar el coste de reproducción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rli14/rsm_rise_code
- Checkpoints de simulación: https://huggingface.co/rli14/rsm_rise_sim_checkpoints
- Checkpoints de cocina en robot real: https://huggingface.co/rli14/rsm_cooking_v5_checkpoints
- Paper RISE (arXiv 2510.19495): https://arxiv.org/abs/2510.19495
- Repositorio fuente gen_q (rama `rsm_rise_data`, commit `9719bde3b01a3a1355e026648cdc55a8a552bc1b`): https://github.com/williamd4112/gen_q
- Bucket de exportaciones v6/v7: `hf://buckets/rsm-bucket/rsm-shared/`
