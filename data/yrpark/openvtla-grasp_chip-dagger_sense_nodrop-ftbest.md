# yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest

## Resumen

`openvtla_grasp_chip_dagger_sense_nodrop-ftbest` es un checkpoint de política robótica (vision-language-action) publicado por el usuario yrpark, derivado de la familia pi0.5 de Physical Intelligence y adaptado mediante el framework propio `openvitac`/`tactile_base`. El modelo implementa un MoE por sentido ("per-sense MoE") orientado a tareas de agarre (*grasp*) con entrada táctil, y ha sido entrenado con DAgger (*Dataset Aggregation*) sobre un dataset específico de manipulación de chips.

El checkpoint publicado es un *fine-tune* de un modelo ya entrenado con DAgger (`yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1`, paso 4999), no del modelo base demo-only, por lo que los resultados no son directamente comparables con otros runs de 5.000 pasos desde el base. El repositorio ocupa 19,5 GB e incluye dos carpetas de checkpoints (`2999/` y `4999/`), logs de entrenamiento y análisis de contribución por sentido.

Su relevancia radica en que combina señales táctiles con un esquema MoE por sentido para tareas de agarre fino, un área donde los modelos VLA generalistas suelen degradarse. No obstante, se trata de un modelo de investigación sin evaluación en simulador completada ("Simulator evaluation: pending") y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de pi0.5, con MoE por sentido (per-sense MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE; número de expertos y activación no especificados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la model card) |
| Formato de pesos | params + assets (formato propio del framework `openvitac`/`tactile_base`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de la familia pi0.5 (identificada por el tag `pi0.5` y el tag `openpi`) y aplica una modificación descrita en `docs/moe.md` del repositorio `https://github.com/YuriPark0123/tactile_base`: un MoE por sentido (*per-sense MoE*), con configuración `openvtla_grasp_chip_dagger_sense_nodrop`. La entrada incluye modalidad táctil (`tactile`), y el entrenamiento se ha realizado con DAgger sobre un dataset de agarre de chips.

El proceso de entrenamiento consta de dos tramos. El checkpoint `2999/` se entrenó 3.000 pasos con un schedule coseno de learning rate de 2,5e-5 a 2,5e-6. El checkpoint `4999/` (el recomendado para uso) se obtuvo reanudando `2999/` durante 2.000 pasos adicionales con `--resume --num-train-steps 5000 --lr-schedule.decay-steps 5000`. El autor advierte que, al reanudar con `decay-steps 5000`, el LR volvió a subir hasta aproximadamente 1,1e-5 en el paso 3.000 y decayó de nuevo a 2,5e-6 en el 5.000, por lo que `4999/` no equivale a un run continuo de 5.000 pasos. El repositorio incluye además `contribution/` (3k) y `contribution_5k/`, generados con `scripts/sense_contribution.py` sobre los frames de entrenamiento, para analizar la contribución de cada sentido. Para inferencia solo se necesitan `params/` y `assets/`.

## Capacidades

- Control robótico de agarre (*grasp*) a partir de observaciones visuales y táctiles, en el marco de una política VLA.
- Procesamiento multimodal con integración de señal táctil (`tactile`) junto con visión y lenguaje, según los tags del repositorio.
- Esquema MoE por sentido que permite ponderar la contribución de cada modalidad sensorial (analizable mediante los scripts de contribución incluidos).
- Entrenamiento con DAgger, lo que implica capacidad de corregir desviaciones respecto a la política experta en tareas de manipulación.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling ni agentes multi-paso; el modelo está orientado exclusivamente a acción robótica.

## Casos de uso

- Agarre de chips y componentes electrónicos: el modelo está entrenado específicamente para tareas de *grasp* sobre chips, por lo que es adecuado para pinzas o manipuladores que deban recoger piezas pequeñas con retroalimentación táctil.
- Manipulación de precisión con sensores táctiles: la arquitectura per-sense MoE permite explotar la señal táctil cuando la visión es ambigua (por ejemplo, piezas transparentes o con reflejos), un escenario típico en ensamblaje electrónico.
- Investigación en políticas VLA: sirve como punto de partida para estudiar cómo se reparte la contribución entre modalidades sensoriales, usando los scripts `sense_contribution.py` incluidos en el repositorio.
- Evaluación de DAgger en robótica: al publicarse dos checkpoints (`2999/` y `4999/`) con logs de entrenamiento (`train_log.txt`, `train_log_5k.txt`), es útil para analizar la evolución del entrenamiento y el efecto de reanudar con un schedule de LR distinto.
- Base para *fine-tuning* en tareas de agarre relacionadas: al estar ya entrenado con DAgger, puede reutilizarse como inicialización para nuevos objetos o configuraciones de pinza, aunque el autor advierte que no es comparable con runs desde el base.
- Integración en pipelines de simulación: el modelo está pensado para evaluación en simulador (aunque esta está pendiente), por lo que encaja en flujos de validación previa al despliegue en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Simulator evaluation: pending" y no incluye métricas de éxito en tareas de agarre ni comparaciones numéricas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 19,5 GB e incluye pesos, estados de optimizador (`train_state`) y logs; para inferencia solo se requieren `params/` y `assets/`, pero no se especifica el tamaño de esos subdirectorios ni la precisión de los pesos.
- GPU recomendadas: no disponible. No se indica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar si cabe en una RTX 4090 u otras GPU consumer.
- Opciones de despliegue: el modelo usa el formato propio del framework `openvitac`/`tactile_base` (repositorio `YuriPark0123/tactile_base`), no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openvtla_grasp_chip_dagger_sense_nodrop-ftbest` | no disponible | no disponible | sin benchmarks publicados (evaluación en simulador pendiente) | other | Hugging Face (0 descargas, 0 likes) |
| `yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1` (modelo padre) | no disponible | no disponible | no disponible | other | Hugging Face |
| Otros modelos pi0.5 / openpi | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numérica con alternativas de la misma categoría; la única referencia explícita es el modelo padre del que deriva este checkpoint.

## Limitaciones y advertencias

- Evaluación en simulador pendiente: no hay evidencia publicada de éxito en tareas reales ni simuladas.
- No comparable con runs de 5.000 pasos desde el modelo base: el checkpoint parte de un modelo ya entrenado con DAgger y el schedule de LR se reinició al reanudar, lo que introduce diferencias respecto a un entrenamiento continuo.
- Licencia "other" sin condiciones detalladas en la model card: es necesario consultar el repositorio o contactar con el autor antes de cualquier uso comercial.
- Modelo de investigación con 0 descargas y 0 likes: no hay validación externa ni reportes de la comunidad.
- Especialización estrecha: entrenado para agarre de chips con entrada táctil; no se documentan capacidades generales de lenguaje, razonamiento o código.
- Dependencia de un framework propio (`openvitac`/`tactile_base`): el formato de pesos y los scripts de inferencia no son estándar, lo que puede complicar la integración en stacks convencionales.
- No se especifican sesgos, idiomas soportados ni límites de contexto; cualquier despliegue en producción requeriría validación propia.
- El repositorio incluye estados de optimizador (`train_state`) que no son necesarios para inferencia y aumentan el tamaño de descarga (19,5 GB).

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest
- Modelo padre: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1
- Repositorio del framework: https://github.com/YuriPark0123/tactile_base
- Documentación del MoE por sentido: `docs/moe.md` dentro de https://github.com/YuriPark0123/tactile_base
