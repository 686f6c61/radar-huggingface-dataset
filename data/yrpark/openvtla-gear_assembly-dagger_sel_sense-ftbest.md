# yrpark/openvtla-gear_assembly-dagger_sel_sense-ftbest

## Resumen

openvtla_gear_assembly_dagger_sel_sense (ftbest) es un modelo de politica visomotora (vision-language-action, VLA) para control de robots, desarrollado por el usuario yrpark y publicado en Hugging Face. Se enmarca en la familia openpi/pi0.5 y en el proyecto Tactile Base del mismo autor, y esta especializado en una tarea concreta de ensamblaje de engranajes (gear assembly) con senal tactil. No es un modelo de lenguaje general: es un checkpoint de politica entrenado para mapear observaciones visuales y tactiles a acciones de robot.

El modelo aplica una arquitectura de mezcla de expertos (MoE) por sentido ("per-sense MoE"), descrita en el documento docs/moe.md del repositorio tactil del autor, y ha sido afinado mediante DAgger (Dataset Aggregation) sobre un modelo ya entrenado con DAgger, partiendo de yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1 (paso 4999). El entrenamiento de este checkpoint cubre 3000 pasos con un decaimiento de learning rate coseno de 2.5e-5 a 2.5e-6.

Es relevante como ejemplo de flujo de trabajo de investigacion en robotica: combina aprendizaje por imitacion con agregacion de datos, incorpora informacion tactil y organiza la capacidad del modelo en expertos por modalidad sensorial. El repositorio ocupa 9.7 GB e incluye parametros, estadisticas de normalizacion, estado del optimizador y registros de entrenamiento. La evaluacion en simulador esta pendiente segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE por sentido (per-sense MoE) sobre base openpi/pi0.5 (vision-language-action) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (repositorio con directorios `2999/` con params, norm stats y train_state; `params/` y `assets/` para inferencia) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia openpi/pi0.5, una arquitectura vision-language-action que combina un backbone de vision-lenguaje con un cabezal de acciones para control robotico. La innovacion especifica de este checkpoint es una organizacion en mezcla de expertos por sentido: la informacion de cada modalidad sensorial (por ejemplo, vision y tactil) se procesa mediante expertos diferenciados, segun se documenta en docs/moe.md del repositorio https://github.com/YuriPark0123/tactile_base. El modelo incorpora senal tactil ademas de la visual, lo que es poco habitual en politicas VLA genericas.

El entrenamiento sigue un regimen de DAgger (Dataset Aggregation), una tecnica de aprendizaje por imitacion iterativo en la que el modelo se entrena con datos recogidos por el propio agente en ejecucion, corrigiendo la distribucion de estados. Este checkpoint concreto es un afinado adicional de 3000 pasos (learning rate coseno de 2.5e-5 a 2.5e-6) sobre el modelo yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1 en el paso 4999, que ya habia sido entrenado con DAgger. La model card advierte explicitamente de que este regimen se desvia del protocolo estandar de docs/moe.md (que parte de la base solo con demos y entrena 5000 pasos), por lo que los resultados no son directamente comparables con ejecuciones de 5000 pasos desde la base. El estado del optimizador se conserva en `2999/train_state/` para permitir reanudar el entrenamiento.

## Capacidades

- Control visomotor para tareas de ensamblaje robotico: el modelo genera acciones a partir de observaciones visuales y tactiles en el dominio de gear assembly.
- Fusion multimodal con senal tactil: integra informacion de contacto fisico, no solo vision, mediante expertos por sentido.
- Aprendizaje por imitacion con DAgger: disenado para corregir errores de politica mediante datos agregados de ejecuciones del propio agente.
- Especializacion en una tarea: no es un modelo generalista; su capacidad esta acotada al entorno y la tarea de entrenamiento.
- Soporte de reanudacion de entrenamiento: el repositorio incluye estado del optimizador y scripts para continuar el ajuste fino.
- Analisis de contribucion por sentido: los modelos `_sense` incluyen el directorio `contribution/` con scripts (sense_contribution.py) para analizar la aportacion de cada modalidad sobre los fotogramas de entrenamiento.
- No se documenta soporte de tool calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento explicitos.

## Casos de uso

- Ensamblaje de engranajes en linea de produccion: el modelo se usaria como politica de control para un brazo robotico que inserta y ajusta engranajes, aprovechando la senal tactil para detectar contactos y encajes que la vision sola no resuelve.
- Investigacion en aprendizaje por imitacion con DAgger: sirve como punto de partida para experimentos de agregacion de datos, ya que incluye estado del optimizador y scripts de reanudacion para extender el entrenamiento de 3000 a 5000 pasos.
- Estudio de fusion sensorial vision-tactil: el directorio `contribution/` permite cuantificar cuanto aporta cada sentido a la politica, util para disenar sensores y arquitecturas en robotica.
- Prototipado de politicas VLA especializadas: el flujo openpi/pi0.5 con MoE por sentido puede replicarse en otras tareas de manipulacion fina (insercion de conectores, montaje de componentes) partiendo de este checkpoint como referencia.
- Benchmark interno de robustez tactil: al estar entrenado con DAgger, es adecuado para evaluar como se recupera la politica ante perturbaciones de contacto en simulador, una vez completada la evaluacion pendiente.
- Docencia y divulgacion tecnica: como ejemplo documentado de pipeline completo (demos, DAgger, MoE por sentido, reanudacion de entrenamiento) para cursos de robotica y aprendizaje por refuerzo/imitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 9.7 GB, pero incluye estado del optimizador y estadisticas de normalizacion ademas de los pesos; el tamano de los parametros de inferencia no se detalla.
- GPU recomendadas: no disponible. Al tratarse de una politica VLA sobre base pi0.5, es previsible que requiera GPU con memoria suficiente para el backbone de vision-lenguaje, pero no hay cifras publicadas.
- Viabilidad en GPU de consumo: no disponible; no se confirma que quepa en tarjetas tipo RTX 4090.
- Opciones de despliegue: el flujo documentado usa scripts de Python del proyecto openpi (`scripts/train.py`) y el repositorio tactil del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica robotica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-gear_assembly_dagger_sel_sense (ftbest) | no disponible | no disponible | Ensamblaje de engranajes con vision y tactil | other | Hugging Face (yrpark) |
| yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1 | no disponible | no disponible | Ensamblaje de engranajes (DAgger, 4999 pasos) | other | Hugging Face (yrpark) |
| openpi / pi0.5 (base) | no disponible | no disponible | Politica VLA general | no disponible | Repositorio openpi |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible: no hay datos publicados de rendimiento ni de parametros para este checkpoint ni para los modelos de referencia citados.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica tarea (gear assembly) y un unico entorno; no generaliza a otras tareas sin reentrenamiento.
- Evaluacion incompleta: la evaluacion en simulador esta pendiente, por lo que no hay evidencia publicada de su rendimiento real.
- No comparable con ejecuciones estandar: el entrenamiento parte de un modelo ya entrenado con DAgger y usa 3000 pasos en lugar de 5000, desviandose del protocolo de docs/moe.md; los resultados no son directamente comparables con las ejecuciones de 5000 pasos desde la base.
- Reanudacion no equivalente: al reanudar con decay-steps 5000, el learning rate vuelve a subir a aproximadamente 1.1e-5 y decae de nuevo, de modo que el resultado no es identico a una ejecucion ininterrumpida de 5000 pasos.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revisar las condiciones del autor antes de cualquier despliegue en produccion.
- Idiomas y contexto: no disponibles; al ser una politica robotica, las capacidades linguisticas no son su proposito.
- Riesgo de sobreajuste al entorno de entrenamiento y a la distribucion de datos DAgger; el comportamiento fuera de esa distribucion no esta caracterizado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de acciones erroneas fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_sense-ftbest
- Modelo de partida: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1
- Repositorio tactil del autor (docs/moe.md): https://github.com/YuriPark0123/tactile_base
