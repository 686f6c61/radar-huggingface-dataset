# pinklab-art/pl2m-training

## Resumen

PL-2 M training es el repositorio de codigo de entrenamiento publicado por pinklab-art para reproducir y afinar las politicas de robotica del robot movil bimanual PL-2 M de PinkLab, equipado con dos brazos OpenArm v2 de 7 grados de libertad. No contiene pesos de modelo: es el conjunto de scripts, parches y utilidades que se usaron para entrenar las politicas `pl2m-moving-act`, `pl2m-moving-groot` (y variantes) y `pl2m-moving-pi05`, que viven en repositorios independientes.

El repositorio resuelve un problema practico de reproducibilidad en robotica de imitacion: unifica bajo un unico punto de entrada (`scripts/train.py`) el entrenamiento con tres stacks distintos (ACT via LeRobot, GR00T de NVIDIA Isaac y π0.5 de Physical Intelligence), gestiona los entornos con `uv` y aplica un parche a Isaac-GR00T para permitir el apilado correcto de frames de camara de distinta resolucion (960x600 y 960x540) mediante letterboxing.

Es relevante para desarrolladores e investigadores que trabajen en manipulacion bimanual porque documenta con detalle el pipeline completo: filtrado de episodios invalidos o truncados, conversion a LeRobot v2.1, generacion de `meta/modality.json`, configuracion de embodiment y exportacion de checkpoints con los metadatos del dataset. La licencia del codigo es Apache-2.0, mientras que los pesos derivados conservan sus licencias originales (Gemma para π0.5, NVIDIA Open Model License para GR00T).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de codigo de entrenamiento); entrena politicas ACT, GR00T y π0.5 |
| Parametros totales | No disponible (depende de la politica; GR00T usa el backbone `nvidia/Cosmos-Reason2-2B`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; horizonte de accion GR00T por defecto 40) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo); pesos con licencias propias (Gemma para π0.5, NVIDIA Open Model License para GR00T) |
| Formato de pesos | No aplica (el repositorio no contiene pesos); checkpoints en `~/pl2_models/<policy>_<dataset>/` |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia, sino que orquesta el entrenamiento de tres familias de politicas de imitacion sobre el robot bimanual PL-2 M (dos brazos OpenArm v2 de 7 DoF). ACT se entrena con LeRobot; GR00T con NVIDIA Isaac-GR00T, cuyo backbone es `nvidia/Cosmos-Reason2-2B` (modelo con acceso restringido que requiere aceptar terminos en Hugging Face y autenticarse); y π0.5 con el entrenador nativo de LeRobot partiendo de `lerobot/pi05_base`, con 83.000 pasos y batch size 16. Los entrenamientos usan datasets propios (`pl2m-moving-masked` y `pl2m-sort-v1-raw`) con mascaras de observacion y senales de slot dibujadas en los frames.

El pipeline incluye varias innovaciones de ingenieria: un parche (`isaac-gr00t-letterbox.patch`) que activa letterboxing en Isaac-GR00T para poder apilar frames de 960x600 (gripper) y 960x540 (camara superior); filtrado automatico de episodios con video truncado o marcados invalidos, con registro de cada descarte; renumeracion de episodios y generacion de `meta/modality.json` y configuracion de embodiment; conversion a LeRobot v2.1; y un mecanismo de early stopping por plateau de perdida (desactivado por defecto y solo aplicable a ACT, ya que GR00T aneal el learning rate sobre todo el presupuesto de pasos). Los entornos se construyen con `uv` y ocupan aproximadamente 40 GB, requiriendo `git-lfs`.

## Capacidades

- Entrenamiento de politicas ACT para manipulacion bimanual sobre el robot PL-2 M.
- Entrenamiento de politicas GR00T con backbone Cosmos-Reason2-2B, horizonte de accion configurable (por defecto 40) y soporte multi-GPU.
- Fine-tuning de π0.5 desde `lerobot/pi05_base` mediante `lerobot-train`.
- Filtrado y validacion de datasets: descarte de episodios truncados o invalidos con trazabilidad.
- Conversion de datasets a formato LeRobot v2.1 y generacion de configuracion de modalidad y embodiment.
- Modo `--dry-run` que imprime el plan y los comandos exactos sin ejecutar nada.
- Reanudacion de entrenamientos (`--resume`, `--resume-from-checkpoint`) y early stopping por plateau de perdida.
- Registro de metricas a TensorBoard mediante conversion de logs del entrenador.
- Configuracion por host mediante `config/training.yaml`, con validacion estricta de claves (una clave desconocida es un error).

## Casos de uso

- Reproduccion de experimentos publicados: un investigador puede clonar el repositorio, construir los entornos con `setup.sh` y relanzar el entrenamiento de `pl2m-moving-act` con los mismos hiperparametros documentados en `train_config.json`.
- Desarrollo de nuevas politicas bimanuales: el script `scripts/train.py --policy act|groot` permite afinar sobre nuevos datasets ubicados en `datasets_root`, reutilizando el pipeline de filtrado y conversion.
- Benchmarking interno de stacks de robotica: comparar ACT, GR00T y π0.5 sobre el mismo dataset y robot permite evaluar que familia de politicas rinde mejor en una tarea concreta.
- Integracion en pipelines de investigacion con multiples GPUs: la opcion `--num-gpus` de GR00T facilita el escalado en hosts con varias GPU.
- Auditoria de calidad de datos de robotica: el filtrado automatico de episodios truncados o invalidos sirve como paso previo a cualquier entrenamiento, no solo con estas politicas.
- Formacion y docencia: el repositorio documenta de forma explicita cada decision de configuracion, lo que lo hace util como material de referencia para cursos de aprendizaje por imitacion.
- Estandarizacion de entornos de entrenamiento: el uso de `uv` con commits fijados de los upstreams permite reconstruir entornos identicos en distintos hosts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: aproximadamente 40 GB para los tres entornos de entrenamiento (`~/caring` por defecto).
- Dependencias de sistema: `uv` y `git-lfs`.
- GPU: no se especifican modelos concretos; GR00T admite `--num-gpus N` para entrenamiento multi-GPU.
- VRAM estimada: no disponible.
- Acceso a modelos restringidos: es necesario aceptar los terminos de `nvidia/Cosmos-Reason2-2B` en Hugging Face y autenticarse con `huggingface-cli login` o `HF_TOKEN`.
- Despliegue: el repositorio es de entrenamiento, no de inferencia; no se documentan opciones de servicio (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Politicas soportadas | Multi-GPU | Licencia del codigo | Pesos incluidos |
|---|---|---|---|---|
| pinklab-art/pl2m-training | ACT, GR00T, π0.5 | Si (GR00T) | Apache-2.0 | No |
| LeRobot (Hugging Face) | ACT, Diffusion Policy, π0.5 y otros | Parcial | Apache-2.0 | No |
| NVIDIA Isaac-GR00T | GR00T | Si | Apache-2.0 | Parcial |

La comparativa se limita a los stacks referenciados en la propia model card; no se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es solo codigo de entrenamiento.
- `pl2m-sort-v1-groot` no es reproducible con los datos publicados: se entreno sobre una copia con senales de slot de `pl2m-sort-v1-raw`, y solo se publica la grabacion cruda.
- Los defaults de `scripts/training_config.py` no reproducen todos los modelos por si solos; por ejemplo, ACT usa 300.000 pasos por defecto pero `pl2m-moving-act` se entreno con 200.000.
- El early stopping solo aplica a ACT y esta desactivado por defecto; activarlo con GR00T no tiene sentido porque su learning rate anea sobre todo el presupuesto de pasos.
- El backbone de GR00T (`nvidia/Cosmos-Reason2-2B`) es de acceso restringido y requiere aceptar terminos y autenticacion.
- Las licencias de los pesos derivados difieren de la del codigo: Gemma para π0.5 y NVIDIA Open Model License para GR00T, con posibles restricciones de uso comercial.
- No se documentan sesgos, tasas de alucinacion ni evaluacion de seguridad, al no tratarse de un modelo de lenguaje generativo.
- El parche de letterboxing modifica Isaac-GR00T; cambios futuros en el upstream pueden romper la compatibilidad con los commits fijados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pinklab-art/pl2m-training
- Dataset `pl2m-moving-masked`: https://huggingface.co/datasets/pinklab-art/pl2m-moving-masked
- Dataset `pl2m-sort-v1-raw`: https://huggingface.co/datasets/pinklab-art/pl2m-sort-v1-raw
- Politica `pl2m-moving-act`: https://huggingface.co/pinklab-art/pl2m-moving-act
- Politica `pl2m-moving-groot`: https://huggingface.co/pinklab-art/pl2m-moving-groot
- Politica `pl2m-sort-v1-groot`: https://huggingface.co/pinklab-art/pl2m-sort-v1-groot
- Politica `pl2m-moving-pi05`: https://huggingface.co/pinklab-art/pl2m-moving-pi05
- Modelo base π0.5: https://huggingface.co/lerobot/pi05_base
- Backbone GR00T: https://huggingface.co/nvidia/Cosmos-Reason2-2B
