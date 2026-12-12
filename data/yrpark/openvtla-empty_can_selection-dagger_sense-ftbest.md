# yrpark/openvtla-empty_can_selection-dagger_sense-ftbest

## Resumen

`openvtla_empty_can_selection_dagger_sense-ftbest` es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el usuario yrpark dentro del proyecto openvtla, construido sobre la base de openpi y pi0.5. El modelo está especializado en una tarea concreta de manipulación: la selección de una lata vacía (empty can selection), entrenada mediante DAgger sobre un modelo previamente entrenado con demostraciones. No es un modelo de lenguaje general, sino un controlador visomotor con entrada visual y táctil que produce acciones de robot.

La variante `_sense` implementa una arquitectura de mezcla de expertos (MoE) por modalidad sensorial, según la documentación `docs/moe.md` del repositorio `tactile_base`. El checkpoint `ftbest` corresponde a un ajuste fino de 3000 pasos realizado a partir del modelo `openvtla-empty_can_selection-dagger_vdrop_wrist-r1` (paso 4999), ya entrenado con DAgger, en lugar de partir de la base solo con demostraciones.

El repositorio ocupa 9,7 GB e incluye pesos, estadísticas de normalización, estado del optimizador y scripts de análisis de contribución por sentido. La evaluación en simulador está pendiente según la model card, y no se han publicado resultados de benchmarks. Su relevancia es acotada: sirve como referencia reproducible de un pipeline de ajuste fino VLA con fusión táctil y visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre openpi / pi0.5, con MoE por modalidad sensorial (`_sense`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de texto) |
| Licencia | other |
| Formato de pesos | no disponible (repo con directorios `params/`, `assets/`, `train_state/`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 implementada en openpi, adaptada en el proyecto openvtla para incorporar entrada táctil junto a la visual. La variante `_sense` emplea una mezcla de expertos por sentido, de modo que las representaciones de cada modalidad (por ejemplo, visión de muñeca y señal táctil) se procesan por expertos separados antes de fusionarse. El repositorio incluye un directorio `contribution/` con el resultado de `scripts/sense_contribution.py` sobre fotogramas de entrenamiento, lo que permite inspeccionar el peso relativo de cada sentido.

El entrenamiento combina demostraciones y DAgger: el checkpoint parte de `openvtla-empty_can_selection-dagger_vdrop_wrist-r1` (paso 4999) y se ajusta durante 3000 pasos con un schedule coseno de learning rate de 2,5e-5 a 2,5e-6. La model card advierte explícitamente de que este procedimiento se desvía del protocolo de `docs/moe.md` (que parte de la base solo con demos y entrena 5000 pasos), por lo que los resultados no son directamente comparables con las ejecuciones de 5000 pasos desde la base. El estado del optimizador en `2999/train_state/` permite reanudar hasta 5000 pasos, aunque el LR reiniciado (hasta ~1,1e-5) hace que el resultado no sea idéntico a una ejecución continua.

## Capacidades

- Control visomotor para manipulación robótica: genera acciones a partir de observaciones visuales y táctiles en la tarea de selección de lata vacía.
- Fusión multimodal con MoE por sentido: procesa por separado las señales de cada sensor antes de combinarlas.
- Entrenamiento con DAgger: la política incorpora correcciones de un experto sobre estados visitados por el propio modelo, lo que mejora la robustez ante desviaciones.
- Reanudación de entrenamiento: el estado del optimizador permite continuar el ajuste fino.
- Análisis de contribución por sentido: scripts incluidos para medir la aportación de cada modalidad.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo; es un modelo de acción, no un LLM de propósito general.

## Casos de uso

- Investigación en manipulación con tacto: usar el checkpoint como punto de partida para estudiar cómo la señal táctil mejora la selección de objetos en entornos con oclusión visual, aprovechando el análisis de `contribution/`.
- Reproducción de pipelines DAgger: servir de referencia para validar un flujo de entrenamiento por imitación iterativa con correcciones de experto en robótica de manipulación.
- Ajuste fino sobre tareas específicas: al estar entrenado sobre una política DAgger previa, es un punto de partida razonable para nuevas variantes de la misma tarea (por ejemplo, otros objetos o posiciones de recogida).
- Evaluación de arquitecturas MoE por modalidad: comparar el reparto de expertos por sentido frente a arquitecturas de fusión temprana en tareas de agarre.
- Docencia y divulgación: ejemplo reproducible de un checkpoint VLA con licencia abierta y scripts de análisis incluidos, útil para explicar el ciclo demostración-DAgger-despliegue.
- Reanudación y experimentación con schedules de LR: el estado del optimizador permite estudiar el efecto de reanudar el entrenamiento con un schedule reiniciado frente a una ejecución continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 9,7 GB e incluye pesos, estadísticas y estado del optimizador, pero no se detalla el tamaño de los parámetros ni el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el pipeline de entrenamiento e inferencia es el de openpi (`scripts/train.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de acción.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openvtla-empty_can_selection_dagger_sense-ftbest` | no disponible | no disponible | Selección de lata vacía con visión y tacto | other | Hugging Face (yrpark) |
| `yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1` | no disponible | no disponible | Misma tarea, variante con dropout de muñeca | other | Hugging Face (yrpark) |
| pi0.5 (openpi) | no disponible | no disponible | Política VLA generalista | no disponible | Repositorio openpi |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa entre estos modelos.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para la tarea de selección de lata vacía; no generaliza a otras tareas sin ajuste fino.
- No comparable con ejecuciones de referencia: parte de un modelo ya entrenado con DAgger y usa 3000 pasos en lugar de 5000, por lo que los resultados no son equiparables a los del protocolo de `docs/moe.md`.
- Evaluación pendiente: no hay resultados de simulador ni de robot real publicados, lo que impide valorar su rendimiento real.
- Licencia `other`: no se especifican los términos exactos, por lo que el uso comercial requiere revisar las condiciones del autor y de los componentes subyacentes (openpi, pi0.5).
- Sin datos de sesgos, alucinación o cobertura idiomática: al no ser un modelo de lenguaje, estas categorías no aplican, pero tampoco se documentan limitaciones de dominio (iluminación, materiales, posiciones de la lata).
- Repositorio de gran tamaño: 9,7 GB incluyen estado del optimizador; para inferencia solo se necesitan `params/` y `assets/`, según la model card.
- Riesgo de sobreajuste a la configuración de sensores del entrenamiento: el MoE por sentido depende de que en producción se disponga de las mismas modalidades (visión de muñeca y tacto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_sense-ftbest
- Modelo base del ajuste fino: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop_wrist-r1
- Repositorio del proyecto: https://github.com/YuriPark0123/tactile_base
- Documentación MoE del proyecto: `docs/moe.md` dentro del repositorio anterior
- openpi: no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
