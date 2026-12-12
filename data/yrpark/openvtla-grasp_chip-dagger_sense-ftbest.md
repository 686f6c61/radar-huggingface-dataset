# yrpark/openvtla-grasp_chip-dagger_sense-ftbest

## Resumen

`openvtla_grasp_chip_dagger_sense-ftbest` es un checkpoint de un modelo de politica visomotora-tactil (vision-language-action, VLA) desarrollado por el usuario de Hugging Face `yrpark` dentro de su proyecto `tactile_base`. El modelo resuelve una tarea concreta de manipulacion robotica: el agarre de una ficha o chip en un entorno tipo simulador, combinando percepcion visual, senal tactil y aprendizaje por imitacion con DAgger. Se construye sobre la base `pi0.5` (familia openpi) y anade una arquitectura de mezcla de expertos (MoE) por sentido, segun se describe en la documentacion `docs/moe.md` del repositorio del autor.

Este checkpoint concreto (`ftbest`) es un ajuste fino de 3000 pasos sobre un modelo ya entrenado con DAgger (`openvtla-grasp_chip-dagger_vdrop_one-r1`, paso 4999), no sobre la base solo con demos. El autor advierte explicitamente de que no es comparable con las ejecuciones de 5000 pasos desde la base, porque el protocolo de entrenamiento difiere. El repositorio pesa 9,7 GB e incluye parametros, estadisticas de normalizacion y estado del optimizador para poder reanudar el entrenamiento.

La relevancia actual del modelo es acotada y de nicho: se trata de un artefacto de investigacion en robotica tactil, con cero descargas y cero likes en el momento de la consulta, y con evaluacion en simulador aun pendiente. No es un modelo de lenguaje generalista ni esta pensado para tareas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) sobre base pi0.5 con MoE por sentido; no se detalla la topologia interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero el autor no publica el reparto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin detallar terminos en la model card) |
| Formato de pesos | no disponible (el repo contiene `params/`, `assets/` y `2999/train_state/`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `pi0.5` (familia openpi) y aplica una variante de mezcla de expertos "por sentido" (`per-sense MoE`), segun la configuracion `openvtla_grasp_chip_dagger_sense` descrita en `docs/moe.md` del repositorio `YuriPark0123/tactile_base`. La idea es separar el procesamiento de modalidades sensoriales (vision, tacto, y potencialmente otras) en expertos distintos, aunque la model card no detalla el numero de expertos, la funcion de enrutamiento ni el reparto de parametros.

El entrenamiento combina aprendizaje por imitacion con DAgger: el checkpoint del que parte (`vdrop_one-r1`, paso 4999) ya habia sido entrenado con DAgger, y este `ftbest` se ajusta durante 3000 pasos adicionales con un schedule coseno de learning rate de 2,5e-5 a 2,5e-6. El autor documenta como reanudar hasta 5000 pasos usando el estado del optimizador guardado en `2999/train_state/`, advirtiendo de que el resultado no sera identico a una ejecucion ininterrumpida de 5000 pasos porque el LR vuelve a subir hasta aproximadamente 1,1e-5 antes de decaer de nuevo. El repositorio incluye `train_log.txt` y, para los modelos `_sense`, un directorio `contribution/` con el script `sense_contribution.py` aplicado a los frames de entrenamiento.

## Capacidades

- Control visomotor para agarre de objetos: el modelo genera acciones de robot a partir de observaciones visuales y tactiles en la tarea de agarre de chip.
- Fusion multimodal con MoE por sentido: procesa senales de vision y tacto mediante expertos separados.
- Aprendizaje por imitacion robustecido con DAgger: entrenado para corregir desviaciones respecto a la politica del demostrador.
- Reanudacion de entrenamiento: el estado del optimizador permite continuar el ajuste fino.
- Analisis de contribucion por sentido: scripts incluidos para medir el peso de cada modalidad en las predicciones.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion en agarre robotico: usar el checkpoint como politica de referencia para experimentos de agarre de chip en simulador, comparando variantes MoE por sentido frente a arquitecturas monoliticas.
- Estudio de fusion sensorial: emplear `contribution/` y `sense_contribution.py` para cuantificar cuanto aporta la senal tactil frente a la visual en cada frame de entrenamiento.
- Punto de partida para ajuste fino: reanudar desde `2999/train_state/` hasta 5000 pasos o reajustar con nuevos datos de demostracion y DAgger sobre una politica ya entrenada.
- Reproducibilidad de experimentos: el `train_log.txt` y los estados guardados permiten reconstruir la curva de entrenamiento y verificar el schedule de LR.
- Benchmark interno de politicas VLA: servir como baseline `ftbest` frente a otros checkpoints del mismo autor (`vdrop_one-r1`, base solo con demos) en la misma tarea.
- Docencia y formacion en robotica tactil: ilustrar un pipeline completo de openpi con DAgger, MoE por sentido y evaluacion en simulador (pendiente de publicar).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Simulator evaluation: pending".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 9,7 GB, lo que da una cota inferior orientativa para cargar pesos en precision original, pero el autor no publica el desglose.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repo sugiere que podria requerir GPUs de gama alta o profesional, pero no hay dato oficial.
- Opciones de despliegue: el flujo documentado usa `scripts/train.py` del repositorio `tactile_base` con `--weight-loader.params-path`; para inferencia solo se necesitan `params/` y `assets/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openvtla_grasp_chip_dagger_sense-ftbest` | no disponible | no disponible | Agarre viso-tactil (VLA) | other | Hugging Face, 0 descargas |
| `yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1` | no disponible | no disponible | Agarre viso-tactil (VLA), base DAgger 4999 pasos | other | Hugging Face |
| `pi0.5` (openpi) | no disponible | no disponible | Politica VLA generalista | no disponible | Repositorio openpi |

La comparacion con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una unica tarea (agarre de chip); no generaliza a otras tareas de manipulacion sin reajuste.
- No comparable con ejecuciones de 5000 pasos desde la base: el protocolo de ajuste difiere en punto de partida y schedule de LR.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea.
- Licencia `other` sin terminos detallados: riesgo legal para uso comercial hasta aclarar condiciones con el autor.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Sin informacion sobre sesgos, alucinacion (concepto poco aplicable a un modelo de accion) ni cobertura idiomatica.
- El repositorio incluye estado de entrenamiento y logs; para produccion solo deben usarse `params/` y `assets/`, y el autor no garantiza el resto como artefacto de inferencia.
- Fecha de creacion futura (2026-12-12) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_sense-ftbest
- Modelo base del ajuste fino: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1
- Repositorio del proyecto: https://github.com/YuriPark0123/tactile_base
- Documentacion MoE por sentido: `docs/moe.md` dentro del repositorio anterior
