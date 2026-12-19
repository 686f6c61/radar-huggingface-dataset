# victornascribeiro/Internship

## Resumen

El repositorio `victornascribeiro/Internship` no contiene un modelo de lenguaje, sino un paquete de código, datos, checkpoints y resultados de un experimento de asimilación de datos y predicción con redes neuronales sobre el sistema caótico Lorenz-63 (L63). El material corresponde a la rama `victor/l63` del proyecto `4dvarnet-fm-opencode` y documenta un experimento de generalización entre casos (cross-case): se entrena con dos configuraciones distintas del sistema verdadero (S0, caso de modelo perfecto, y S1, caso con parámetros sesgados) y se evalúa en ambos.

El contenido incluye 13 modelos neuronales entrenados sobre 2 casos (26 ejecuciones en total, con semilla 42 y 1200 épocas), junto con métodos clásicos de asimilación de datos (ETKF, EnKF, ETKS, 4D-Var fuerte y débil) usados como línea base. Se reportan métricas RMSE, EV y CRPSS en `L63_NEURAL_MODELS.md` y en los ficheros JSON de evaluación.

El repositorio tiene un tamaño de 1,4 GB, usa Git LFS para checkpoints, cachés y arrays, y fija el entorno en Python 3.11 con torch 2.8.0+cu126 y monai 1.6.0. No se trata de un modelo preentrenado listo para inferencia general, sino de un artefacto de investigación reproducible para experimentos de asimilación de datos con redes neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de asimilación de datos para Lorenz-63 (familias `directunet`, `sda2`, ICTM y modelos híbridos; detalles en `L63_NEURAL_MODELS.md`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de observación de 50 pasos en la evaluación `obs50`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.ckpt`), arrays `.npz`, JSON de resultados, ficheros LFS |

## Arquitectura y entrenamiento

El paquete incluye 13 modelos neuronales evaluados en dos casos de entrenamiento (`s0` y `s1t`), lo que da 26 ejecuciones. Las familias mencionadas son `directunet` (compartida por D-Unet y los híbridos), `sda2` (compartida por SDA2, ICTM y los híbridos), ICTM y modelos híbridos. Cada ejecución guarda `checkpoints/stage1_best.ckpt`, `resolved_config.yaml`, `results.json` y `trajectories_*.npz` en directorios `experiments/L63X_<model>_<s0|s1t>_seed42/`.

El entrenamiento se realiza con `train.py --config-name experiment/L63X_<model>_<s0|s1t>` durante 1200 épocas con semilla 42, y existe un lanzador para dos máquinas (`scripts/launch_l63_cross.sh`). La evaluación se hace con `eval_cross_l63.py` en tres familias: `neural`, `da` (ETKF, EnKF, ETKS) y `da4dvar` (4D-Var fuerte y débil). Las ventanas de entrenamiento, validación y test están en `dataset_cache/` y las estadísticas de normalización z-score en `experiments/l63_norm_stats.pt`. No se especifica en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Asimilación de datos y predicción sobre el sistema caótico Lorenz-63.
- Entrenamiento y evaluación en dos configuraciones del sistema verdadero (S0 con modelo perfecto y S1 con parámetros sesgados).
- Evaluación comparativa frente a métodos clásicos: ETKF, EnKF, ETKS, 4D-Var fuerte y 4D-Var débil.
- Métricas reportadas: RMSE, EV (error variance) y CRPSS.
- Reproducibilidad mediante configuración fijada (Python 3.11, torch 2.8.0+cu126, monai 1.6.0, semilla 42).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- Investigación en asimilación de datos: usar los checkpoints y el script `eval_cross_l63.py --family neural` para reproducir las tablas de RMSE, EV y CRPSS del experimento cross-case sobre Lorenz-63.
- Comparación de métodos neuronales frente a filtros clásicos: ejecutar `eval_cross_l63.py --family da` y `--family da4dvar` para obtener las líneas base ETKF, EnKF, ETKS y 4D-Var y contrastarlas con los modelos neuronales.
- Estudio de generalización entre casos: entrenar con `s0` y evaluar en `s1t` (o viceversa) para medir la degradación cuando el sistema verdadero tiene parámetros sesgados.
- Reproducción de experimentos: clonar con Git LFS, instalar `requirements-lock.txt` más `hydra-core`, `omegaconf`, `pytorch-lightning`, `pandas` y `tqdm`, y relanzar el entrenamiento con `train.py --config-name experiment/L63X_<model>_<s0|s1t>`.
- Desarrollo de nuevos modelos híbridos: reutilizar las familias `directunet` y `sda2` como base para probar variantes de D-Unet, SDA2, ICTM o híbridos bajo el mismo protocolo de evaluación.
- Docencia y formación: usar el paquete como ejemplo reproducible de asimilación de datos con redes neuronales sobre un sistema caótico de baja dimensión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las tablas de resultados (RMSE, EV, CRPSS) están en `L63_NEURAL_MODELS.md` y en `experiments/l63_cross/cross_table_final.json`, pero sus valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el entorno fijado usa torch 2.8.0+cu126, lo que implica soporte CUDA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución directa con PyTorch mediante `eval_cross_l63.py` y `train.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 1,4 GB y requiere Git LFS para checkpoints, cachés y arrays.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `victornascribeiro/Internship` | Paquete de experimentos de asimilación de datos (Lorenz-63) | no disponible | no disponible | Tablas RMSE/EV/CRPSS en `L63_NEURAL_MODELS.md` (valores no disponibles) | no disponible | Hugging Face |
| ETKF / EnKF / ETKS | Filtros de asimilación de datos clásicos | no aplica | no aplica | Incluidos como línea base en `eval/cross_da_obs50.json` | no disponible | Incluidos en el repositorio |
| 4D-Var fuerte / débil | Métodos variacionales de asimilación | no aplica | no aplica | Incluidos como línea base en `eval/cross_da4dvar_obs50.json` | no disponible | Incluidos en el repositorio |

No se dispone de información sobre otros paquetes comparables de asimilación de datos con redes neuronales sobre Lorenz-63 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo preentrenado de propósito general: no debe usarse para generación de texto, código, visión ni tareas de NLP.
- El experimento se limita al sistema Lorenz-63; los resultados no son extrapolables directamente a sistemas de mayor dimensión sin validación adicional.
- La licencia no está indicada, por lo que el uso comercial no está claro y debe consultarse con el autor antes de reutilizar el código o los checkpoints.
- El repositorio no incluye los checkpoints y resultados de la tabla principal `shift300` de una versión anterior (permanecen en el historial de git), lo que puede afectar a la reproducibilidad de esos resultados.
- El `requirements.txt` fijado no lista `hydra-core`, `omegaconf`, `pytorch-lightning`, `pandas` ni `tqdm`; es necesario instalarlos aparte para ejecutar el código.
- Es obligatorio `git lfs install` antes de clonar; de lo contrario, checkpoints, cachés y arrays no se descargan correctamente.
- Los valores concretos de RMSE, EV y CRPSS no están disponibles en la información proporcionada; deben consultarse en los ficheros del repositorio.
- No se han documentado sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/victornascribeiro/Internship
- Documentación de modelos y resultados (referenciada en la model card): `L63_NEURAL_MODELS.md` dentro del repositorio
- Script de evaluación (referenciado): `eval_cross_l63.py`
- Script de entrenamiento (referenciado): `train.py`
- Lanzador para dos máquinas (referenciado): `scripts/launch_l63_cross.sh`
- Resultados de evaluación (referenciados): `experiments/l63_cross/cross_table_final.json`, `experiments/l63_cross/eval/cross_da_obs50.json`, `experiments/l63_cross/eval/cross_da4dvar_obs50.json`
