# yrpark/openvtla-gear_assembly-dagger_sel_sense-ftbest

## Resumen

`yrpark/openvtla-gear_assembly_dagger_sel_sense-ftbest` es un checkpoint de política robótica (visión-lenguaje-acción, VLA) para la tarea de ensamblaje de engranajes, entrenado mediante DAgger (Dataset Aggregation, aprendizaje por imitación interactivo) sobre el framework `openpi`/`pi0.5` y el proyecto `openvitac`. Lo publica el usuario `yrpark` (YuriPark0123) y su rasgo diferencial es el uso de una arquitectura MoE por sentido (`per-sense MoE`), es decir, mezcla de expertos especializada en las distintas modalidades sensoriales, con entrada táctil además de visual.

El modelo no es un LLM de propósito general: es un policy checkpoint de 19,5 GB orientado a control robótico de precisión. Se obtiene por fine-tuning del modelo `yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1` (paso 4999, ya entrenado con DAgger), y no desde la base demo-only, por lo que sus resultados no son directamente comparables con runs de 5 000 pasos desde la base. El repositorio incluye dos checkpoints (`2999/` y `4999/`, este último recomendado) junto con estadísticas de normalización, estado del optimizador y logs de entrenamiento.

Es relevante en el contexto actual de VLA open source porque combina tres líneas activas: políticas fundacionales tipo pi0.5, entrenamiento con DAgger para corregir el sesgo de distribución de la imitación pura, y fusión multimodal con tacto mediante MoE por sentido, un enfoque poco habitual en modelos públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en `pi0.5`/`openpi` con MoE por sentido (`per-sense MoE`, config `openvtla_gear_assembly_dagger_sel_sense`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE, pero sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | checkpoints por paso (`params/`, `assets/`, `norm stats`, `train_state`); formato de serializacion concreto no disponible |
| Tamano del repositorio | 19,5 GB |
| Pasos de entrenamiento | 5 000 (checkpoint recomendado `4999/`); checkpoint intermedio `2999/` |
| Modalidades de entrada | vision y tacto (tag `tactile`, `sel_sense`) |
| Tarea | ensamblaje de engranajes (`gear_assembly`) |

## Arquitectura y entrenamiento

El modelo sigue la familia de políticas VLA de `openpi` (variante `pi0.5`), con una cabecera MoE por sentido que enruta las representaciones de cada modalidad sensorial (visión y tacto) a expertos especializados. La configuración concreta es `openvtla_gear_assembly_dagger_sel_sense`, y el repositorio de referencia del autor (`YuriPark0123/tactile_base`, documento `docs/moe.md`) describe el esquema MoE. No se detalla en la información disponible el número de expertos, el mecanismo de enrutamiento ni la dimensión del backbone.

El entrenamiento es un fine-tuning con DAgger sobre el checkpoint `yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1` en el paso 4999. El run `2999/` se entrenó 3 000 pasos con un schedule coseno de LR de 2,5e-5 a 2,5e-6; después se reanudó durante 2 000 pasos adicionales con `--resume --num-train-steps 5000 --lr-schedule.decay-steps 5000`, lo que hizo subir la LR de nuevo hasta aproximadamente 1,1e-5 en el paso 3000 antes de decaer a 2,5e-6 en el paso 5000. El autor advierte explícitamente que `4999/` no equivale a un run continuo de 5 000 pasos. El repositorio incluye logs (`train_log.txt` para 0-3k y `train_log_5k.txt` para 3k-5k) y directorios de contribución por sentido (`contribution/` y `contribution_5k/`, generados con `scripts/sense_contribution.py` sobre frames de entrenamiento).

## Capacidades

- Generación de acciones de control robótico para la tarea de ensamblaje de engranajes a partir de observaciones visuales y táctiles.
- Fusión multimodal visión + tacto mediante MoE por sentido, con ponderación diferenciada por modalidad.
- Política entrenada con DAgger, lo que incorpora correcciones de un experto sobre estados fuera de la distribución de las demostraciones.
- Checkpoints en dos pasos de entrenamiento (`2999/` y `4999/`) con logs y estadísticas de normalización incluidos.
- Scripts de análisis de contribución por sentido para inspeccionar el peso de cada modalidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es una política de control, no un agente conversacional).
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Ensamblaje robótico de precisión con realimentación táctil: el modelo consume observaciones visuales y táctiles y emite acciones para insertar engranajes; la señal táctil es crítica cuando la oclusión visual impide ver el encaje.
- Investigación en aprendizaje por imitación con DAgger: el checkpoint sirve como punto de partida para experimentos de corrección interactiva, ya que el autor documenta el schedule de LR y los pasos exactos de reanudación.
- Estudio de MoE por modalidad: los directorios `contribution/` y `contribution_5k/` permiten analizar cuánto aporta cada sentido al enrutamiento, útil para diseñar políticas multimodales.
- Benchmark interno de políticas VLA en tareas de montaje: al publicar dos checkpoints (3k y 5k) con logs, se puede medir el efecto del entrenamiento extendido y del schedule de LR.
- Base para fine-tuning en tareas de manipulación análogas: el checkpoint DAgger puede adaptarse a otras tareas de inserción o ensamblaje con datos propios.
- Evaluación de robustez ante distribución desplazada: al estar entrenado con DAgger sobre estados de error, es candidato para probar recuperación de fallos en entornos reales o simulados.
- Integración en pipelines de simulación a robot real: el formato de checkpoint (`params/` + `assets/` para inferencia) permite cargarlo en el stack `openpi` y desplegarlo en un bucle de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Simulator evaluation: pending", es decir, la evaluación en simulador está pendiente. No hay cifras de tasa de éxito, MMLU, HumanEval ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 19,5 GB e incluye checkpoints, estado del optimizador y logs; el tamaño real de los pesos de inferencia (`params/` + `assets/`) no se detalla.
- GPU recomendadas: no disponible. Por el tamaño del repositorio y el stack `openpi`/`pi0.5`, se espera que requiera GPU de datacenter (A100/H100) o, como mínimo, GPU de gama alta con suficiente VRAM para cargar el checkpoint completo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el stack de referencia es `openpi` (inferencia con `params/` y `assets/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `yrpark/openvtla-gear_assembly_dagger_sel_sense-ftbest` | VLA con MoE por sentido, tarea de ensamblaje | no disponible | no disponible | evaluacion en simulador pendiente | other | Hugging Face, 0 descargas, 0 likes |
| `yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1` | Checkpoint padre (DAgger, paso 4999) | no disponible | no disponible | no disponible | other | Hugging Face |
| `openpi` / `pi0.5` (base) | Politica VLA fundacional | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Repositorio openpi |

La comparación con alternativas de la misma categoría (otras políticas VLA open source como OpenVLA u Octo) no está disponible en la información proporcionada, y no se dispone de métricas comunes para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay análisis de sesgo publicado.
- Riesgo de alucinación: no aplica en el sentido habitual de LLM, pero una política puede generar acciones erróneas o inseguras fuera de la distribución de entrenamiento; el autor no documenta tasas de fallo.
- Limitaciones de contexto o idioma: no aplica como LLM; la política está especializada en la tarea `gear_assembly` y no se documenta generalización a otras tareas.
- Restricciones de licencia: la licencia es `other` sin términos detallados en la información disponible; es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- El checkpoint `4999/` no equivale a un entrenamiento continuo de 5 000 pasos: la LR se reinició al reanudar, por lo que la comparación con runs desde la base no es directa (advertencia explícita del autor).
- La evaluación en simulador está pendiente, por lo que no hay evidencia publicada de rendimiento en la tarea.
- El modelo se ha fine-tuneado desde un checkpoint ya entrenado con DAgger, no desde la base demo-only; mezclar resultados con runs de 5k pasos desde la base lleva a conclusiones erróneas.
- El repositorio incluye el estado del optimizador (`train_state`), lo que infla el tamaño a 19,5 GB; para inferencia solo se necesitan `params/` y `assets/`.
- El número de descargas y likes es 0, lo que indica que el modelo no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_sense-ftbest
- Checkpoint padre: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1
- Repositorio del autor con la documentación MoE: https://github.com/YuriPark0123/tactile_base (documento `docs/moe.md`)
- Script de contribución por sentido: `scripts/sense_contribution.py` dentro del repositorio anterior
- Stack de inferencia de referencia: `openpi` (proyecto citado en los tags del modelo)
