# yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest

## Resumen

`openvtla_gear_assembly_dagger_sel_sense_nodrop-ftbest` es un checkpoint de politica robotica (vision-language-action, VLA) desarrollado por el usuario yrpark, orientado a la tarea concreta de ensamblaje de engranajes (gear assembly) en simulacion. Se construye sobre la familia openpi / pi0.5 y sobre el framework openvitac, e incorpora una arquitectura de mezcla de expertos (MoE) por sentido (per-sense MoE), es decir, con expertos especializados por modalidad sensorial, incluyendo senal tactil. El modelo se ha afinado con DAgger (Dataset Aggregation) sobre un modelo ya entrenado con DAgger, no sobre la base de solo demostraciones.

El checkpoint corresponde a 3000 pasos de entrenamiento con un schedule de learning rate coseno de 2,5e-5 a 2,5e-6, partiendo del modelo `openvtla-gear_assembly-dagger_sel_vdrop_head-r1` en el paso 4999. El autor advierte explicitamente de que no es directamente comparable con ejecuciones de 5000 pasos desde la base, porque el punto de partida y la longitud del entrenamiento difieren del protocolo descrito en `docs/moe.md`.

El repositorio ocupa 9,7 GB e incluye parametros, estadisticas de normalizacion, estado del optimizador (para reanudar el entrenamiento) y artefactos de analisis de contribucion por sentido. La evaluacion en simulador esta pendiente segun la model card, y no hay descargas ni likes registrados. Es un artefacto de investigacion muy especializado, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en openpi / pi0.5 con MoE por sentido (per-sense MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estandar, ver limitaciones) |
| Formato de pesos | parametros en formato nativo de openpi (`params/`, `assets/`, `train_state/`); no se indica safetensors ni GGUF |
| Tamano del repositorio | 9,7 GB |
| Pasos de entrenamiento | 3000 (cosine LR 2,5e-5 a 2,5e-6) |
| Modelo de partida | yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1 (paso 4999) |
| Tarea | Ensamblaje de engranajes (gear assembly) en simulacion |
| Modalidades | Vision, lenguaje, tactil (per-sense) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA de openpi (pi0.5): un backbone vision-language que produce acciones motoras condicionadas por observaciones visuales e instrucciones en lenguaje. Sobre esa base, la variante `_sense` introduce una capa MoE por sentido, de modo que distintas modalidades sensoriales (incluida la tactil) disponen de expertos dedicados. La documentacion de referencia del diseno esta en `docs/moe.md` del repositorio `github.com/YuriPark0123/tactile_base`.

El entrenamiento usa DAgger sobre un modelo previamente entrenado con DAgger (`vdrop_head-r1`, paso 4999), durante 3000 pasos adicionales con decaimiento coseno del learning rate. El autor senala dos desviaciones respecto del protocolo documentado: el punto de partida no es la base de solo demostraciones y la duracion es de 3000 pasos en lugar de 5000. El repositorio conserva el estado del optimizador en `2999/train_state/` para reanudar hasta 5000 pasos, aunque el autor advierte que el resultado no sera identico a una ejecucion ininterrumpida de 5000 pasos porque el LR se reajusta. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robotico viso-motor para tareas de ensamblaje de precision (insercion de engranajes) en simulacion.
- Percepcion multimodal: vision, lenguaje e informacion tactil integradas mediante expertos por sentido.
- Seguimiento de instrucciones en lenguaje para condicionar la politica de accion.
- Aprendizaje por imitacion con DAgger, lo que permite mejorar a partir de correcciones humanas en el bucle.
- Analisis de contribucion por sentido: el repositorio incluye `contribution/` con scripts (`sense_contribution.py`) para medir el peso de cada modalidad.
- No se documentan capacidades de tool calling, agentes multi-paso, generacion de codigo ni thinking mode; es un modelo de accion, no un LLM conversacional.

## Casos de uso

- Investigacion en manipulacion robotica de precision: usar el checkpoint como referencia para estudiar el efecto de un MoE por sentido en tareas de ensamblaje con tolerancias ajustadas.
- Ablacion de modalidad tactil: con `contribution/` y `sense_contribution.py` se puede cuantificar cuanto aporta la senal tactil frente a la vision en el exito de la tarea.
- Reproduccion de experimentos DAgger: el estado del optimizador permite reanudar el entrenamiento y comparar curvas de aprendizaje frente a ejecuciones de 5000 pasos.
- Base para fine-tuning en tareas de ensamblaje analogas: al partir de un modelo ya entrenado con DAgger, sirve como inicializacion para variantes de la misma familia de tareas.
- Evaluacion de arquitecturas MoE por sentido en simulacion: util para comparar el diseno `_sense` frente a variantes `_vdrop` u otras de la misma familia.
- Docencia y divulgacion tecnica: ejemplo concreto de pipeline VLA con DAgger, senal tactil y mezcla de expertos para explicar el estado del arte en robotica aprendida.
- Integracion en pipelines de evaluacion en simulador: el checkpoint puede cargarse con solo `params/` y `assets/` para lanzar rollouts y medir tasas de exito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Simulator evaluation: pending", por lo que no hay tasas de exito ni metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 9,7 GB incluyendo estado del optimizador, por lo que los pesos de inferencia (`params/` + `assets/`) son una fraccion de ese total. Como referencia, un checkpoint de este orden suele requerir entre 16 y 48 GB de VRAM segun precision, pero el dato no esta confirmado en la informacion disponible.
- GPU recomendadas: no disponible. Por el tamano del artefacto, es probable que requiera GPU de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM, pero no se especifica.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el pipeline nativo es openpi (`scripts/train.py`, carga de `params/` y `assets/`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLMs de texto y no a politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest | no disponible | no disponible | Ensamblaje de engranajes (VLA + tactil, MoE por sentido) | other | Hugging Face (0 descargas) |
| yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1 | no disponible | no disponible | Ensamblaje (variante `_vdrop`) | no disponible | Hugging Face (modelo de partida) |
| openpi / pi0.5 (base) | no disponible | no disponible | Politica VLA general | no disponible | Repositorio openpi |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea, por lo que no debe asumirse un rendimiento concreto.
- No comparable con ejecuciones de 5000 pasos desde la base: el autor lo advierte de forma explicita por el punto de partida y la longitud del entrenamiento.
- Especifico de una unica tarea (ensamblaje de engranajes): no es un modelo de proposito general ni un LLM conversacional.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del repositorio y de los proyectos upstream (openpi, openvitac) antes de cualquier despliegue.
- Sin datos de sesgos, alucinacion o cobertura idiomatica: no aplica el marco de un LLM de texto, pero tampoco se documenta el comportamiento fuera de la distribucion de entrenamiento.
- Riesgo de sobreajuste a la simulacion: no se documenta transferencia a robot real (sim-to-real).
- Repositorio de investigacion con 0 descargas y 0 likes: sin validacion externa por parte de la comunidad.
- El estado del optimizador incluido permite reanudar, pero el reajuste del LR al reanudar altera la trayectoria de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_sense_nodrop-ftbest
- Modelo de partida: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1
- Repositorio de referencia (docs/moe.md): https://github.com/YuriPark0123/tactile_base
