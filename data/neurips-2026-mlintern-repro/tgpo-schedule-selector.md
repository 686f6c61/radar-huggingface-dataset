# Neurips-2026-MLIntern-Repro/tgpo-schedule-selector

## Resumen

tgpo-schedule-selector es un artefacto de aprendizaje por refuerzo de tipo bandit contextual publicado por el usuario Neurips-2026-MLIntern-Repro en Hugging Face. No es un modelo de lenguaje: se trata de un selector de politicas con 66 parametros que actua como residuo sobre las puntuaciones estandarizadas del critico congelado de TGPO (arXiv:2510.00225). Su funcion es elegir, dado un contexto de observacion, uno de diez horarios candidatos ya evaluados por el actor original, que despues ejecuta el horario seleccionado en el entorno OpenEnv.

El modelo se entrena offline con retorno disperso y retroalimentacion completa de recompensa, aplicando una regla de gradiente sobre una softmax de diez acciones y una penalizacion L2. El checkpoint publicado, `post-trained.npz`, corresponde a la epoca 10 con tasa de aprendizaje 0.1 y fue seleccionado por validacion; sin embargo, la seleccion primaria de validacion recayo en el residuo base (`base.npz`), con 19/24 frente a 18/24 del mejor candidato entrenado.

La relevancia del artefacto es metodologica y de reproducibilidad: incluye los 300 resumenes de epoca, la rejilla de entrenamiento, comprobaciones de manipulacion de recompensa y un verificador independiente que recalculo las recompensas de los 2.000 candidatos. El propio autor advierte que los datos no establecen mejora de exito ni generalizacion entre poblaciones de tareas, y que la aceptacion del tipo de modelo por parte de los organizadores de NeurIPS esta sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector residual lineal sobre puntuaciones estandarizadas del critico TGPO congelado (bandit contextual) |
| Parametros totales | 66 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la observacion de OpenEnv; sin ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en NumPy, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; opera sobre observaciones estructuradas) |
| Licencia | MIT |
| Formato de pesos | `.npz` de NumPy (`base.npz`, `post-trained.npz`, `selected.npz`) |

## Arquitectura y entrenamiento

El modelo es un selector de 66 parametros que se suma como residuo a las puntuaciones estandarizadas dentro de contexto del critico TGPO congelado. Dada una observacion del entorno OpenEnv, produce una distribucion softmax sobre diez acciones (horarios) previamente evaluadas por el actor original; el actor ejecuta despues el horario elegido en vivo. La regla de aprendizaje diferencia el retorno disperso esperado bajo esa softmax y anade una penalizacion L2, en un regimen de bandit contextual offline con retroalimentacion completa de recompensa.

El entrenamiento se ejecuto durante 300 epocas con una rejilla de hiperparametros; el checkpoint `post-trained.npz` corresponde a la epoca 10 con tasa de aprendizaje 0.1. `base.npz` contiene el residuo nulo y `selected.npz` coincide con el base. La validacion primaria eligio el base (19/24 frente a 18/24 del mejor candidato entrenado). En 32 contextos retenidos, la recompensa de base y post-trained fue identica (0.50 ambas), frente a una expectativa uniforme de 0.275 y un oraculo de candidatos de 0.50; la tarea 15 dio 0/16 en ambos casos con oraculo nulo y la tarea 20 dio 16/16 con oraculo perfecto. El modelo entrenado cambio siete elecciones sin alterar resultados binarios. La robustez media liberada paso de -10.979 a -10.241 en el checkpoint entrenado, con diferencia pareada de +0.738 e intervalo bootstrap de contexto con tarea fija de [+0.010, +1.487], comparacion secundaria y exploratoria segun el autor.

## Capacidades

- Seleccion de horarios factibles entre diez candidatos previamente evaluados por el actor TGPO.
- Aprendizaje por refuerzo offline de tipo bandit contextual con retroalimentacion completa de recompensa.
- Integracion con el entorno OpenEnv mediante `Selector('post-trained.npz')` y `choose(observation)` sobre el diccionario de reset.
- Inferencia local sin red ni servicios de pago, con NumPy 2.5.5 bajo Python 3.12.
- Verificacion de recompensas: verificador independiente que recalculo las recompensas de los 2.000 candidatos.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de NeurIPS: permite replicar la seleccion de horarios del pipeline TGPO usando los checkpoints y la rejilla de entrenamiento incluidos, con verificador independiente de recompensas.
- Evaluacion de bandits contextuales en entornos con acciones discretas: sirve como caso de estudio minimo (66 parametros) para comparar seleccion por softmax con residuo frente a politica base.
- Control de planificacion en entornos OpenEnv: el selector elige un horario factible que el actor ejecuta en vivo, util para experimentar con politicas de control en simulacion.
- Auditoria de integridad de recompensas: el protocolo del servidor (sin aceptar recompensa, traza, inicio ni horario enviados por el cliente) y el verificador permiten construir pipelines de evaluacion reproducible.
- Analisis de robustez entre tareas: los datos liberados (robustez media de -10.979 a -10.241) permiten estudiar la varianza de politicas de seleccion en poblaciones de tareas heterogeneas.
- Docencia en aprendizaje por refuerzo: ejemplo compacto de entrenamiento offline con retorno disperso, softmax sobre acciones evaluadas y penalizacion L2, con curvas de entrenamiento y validacion incluidas.

## Benchmarks y rendimiento

| Metrica | Base | Post-trained | Referencia |
|---|---|---|---|
| Validacion primaria | 19/24 | 18/24 | Mejor candidato entrenado: 18/24 |
| Recompensa en 32 contextos retenidos | 0.50 | 0.50 | Expectativa uniforme: 0.275; oraculo de candidatos: 0.50 |
| Tarea 15 (16 contextos) | 0/16 | 0/16 | Oraculo: 0 |
| Tarea 20 (16 contextos) | 16/16 | 16/16 | Oraculo perfecto |
| Robustez media liberada | -10.979 | -10.241 | Diferencia pareada +0.738; IC bootstrap [+0.010, +1.487] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: practicamente nula; los pesos son ficheros `.npz` de 66 parametros y la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: basta con Python 3.12 y NumPy 2.5.5.
- Opciones de despliegue: script `predict.py` con la clase `Selector`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste dominante sera el del actor TGPO congelado que ejecuta el horario, no el selector.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tgpo-schedule-selector | 66 | no disponible | Selector bandit contextual sobre TGPO | MIT | Hugging Face (repo de 0.0 GB) |
| TGPO (arXiv:2510.00225) | no disponible | no disponible | Metodo de RL con actor y critico | no disponible | Implementacion oficial en GitHub |
| GRPO | no disponible | no disponible | Metodo de RL para LLM | no disponible | Multiples implementaciones publicas |

No se dispone de otros selectores de horarios comparables en la informacion proporcionada; la comparativa con TGPO y GRPO es metodologica, no de rendimiento directo.

## Limitaciones y advertencias

- Los datos no establecen mejora de exito ni generalizacion entre poblaciones de tareas; el autor lo declara explicitamente.
- La seleccion primaria de validacion eligio el residuo base, no el checkpoint entrenado; el modelo entrenado cambio siete elecciones sin alterar resultados binarios.
- La comparacion de robustez es secundaria y exploratoria, con intervalo bootstrap que roza el cero ([+0.010, +1.487]).
- Los contextos publicados pueden ser memorizados por politicas futuras; cualquier afirmacion de transferencia ciega requerira contextos nuevos aislados.
- La aceptacion del tipo de modelo (selector de control, no LLM) por parte de los organizadores de NeurIPS esta sin confirmar.
- La liberacion publica y la validacion en contenedor alojado estan pendientes.
- No procesa lenguaje natural ni soporta tool calling, agentes o vision; su aplicabilidad fuera del entorno OpenEnv de TGPO es limitada.
- Licencia MIT: permite uso comercial, pero el artefacto depende del critico y actor TGPO congelados, cuyas condiciones deben revisarse por separado.
- Riesgo de alucinacion no aplica en el sentido habitual; el riesgo es de seleccion suboptima de horarios con recompensa identica a la politica base.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/tgpo-schedule-selector
- Paper TGPO: https://arxiv.org/abs/2510.00225
- Implementacion oficial TGPO: https://github.com/mengyuest/TGPO
- Dataset OpenEnv asociado: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/tgpo-schedule-selector-openenv (referenciado en la model card como `Neurips-2026-MLIntern-Repro/tgpo-schedule-selector-openenv`)
- Detalles de validacion: `VALIDATION.md` en el repositorio del modelo
- Curvas de entrenamiento y validacion: `training-curves.svg` en el repositorio del modelo
- Comparacion de recompensa en contextos retenidos: `held-out.svg` en el repositorio del modelo
