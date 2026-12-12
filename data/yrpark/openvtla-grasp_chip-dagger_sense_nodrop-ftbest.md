# yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest

## Resumen

`openvtla_grasp_chip_dagger_sense_nodrop-ftbest` es un checkpoint de investigación para robótica manipulativa publicado por el usuario yrpark en Hugging Face. Se trata de un ajuste fino (fine-tuning) de un modelo previo de la familia OpenVLA/pi0.5, entrenado con el algoritmo DAgger sobre datos de demostración y corrección humana para una tarea concreta de agarre (grasp) de una ficha (chip). El modelo incorpora una arquitectura de mezcla de expertos (MoE) por modalidad sensorial ("per-sense MoE"), según la documentación del repositorio `tactile_base` del autor.

El checkpoint parte de `yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1` (paso 4999, ya entrenado con DAgger) y se entrena durante 3000 pasos adicionales con un schedule de learning rate coseno de 2.5e-5 a 2.5e-6. Es, por tanto, un artefacto de experimentación más que un modelo de propósito general: su relevancia está en el estudio de políticas viso-táctiles con MoE y en la reproducibilidad de recetas de entrenamiento con DAgger.

El repositorio ocupa 9.7 GB y contiene parámetros, estadísticas de normalización, estado del optimizador y logs de entrenamiento. No se han publicado resultados de evaluación en simulador (marcados como "pending" por el autor) ni datos de benchmarks, idiomas o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer viso-táctil con mezcla de expertos (MoE) por modalidad sensorial, basada en pi0.5 / OpenVLA (openpi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje general) |
| Licencia | other (ver repositorio para términos) |
| Formato de pesos | no especificado; el repo contiene `params/`, `assets/`, `2999/train_state/` (estado del optimizador) y `train_log.txt` |

## Arquitectura y entrenamiento

El modelo sigue la línea de `openpi` / `pi0.5` con extensión a señales táctiles, según los tags del repositorio. La innovación declarada es una MoE "per-sense": distintos expertos procesan distintas modalidades sensoriales (por ejemplo, visión y tacto), combinando sus salidas en la política final. La configuración concreta es `openvtla_grasp_chip_dagger_sense_nodrop`.

El entrenamiento se realizó mediante DAgger (Dataset Aggregation), un esquema de aprendizaje por imitación interactivo en el que un humano corrige las acciones del modelo y esas correcciones se añaden al conjunto de datos. El checkpoint parte de un modelo ya entrenado con DAgger (`...vdrop_one-r1`, paso 4999) y se ajusta 3000 pasos adicionales con LR coseno de 2.5e-5 a 2.5e-6. El autor advierte explícitamente que este resultado no es directamente comparable con las ejecuciones de 5000 pasos desde la base, y que reanudar el entrenamiento hasta 5000 pasos no reproduce una ejecución ininterrumpida. El repositorio incluye, para modelos `_sense`, un directorio `contribution/` con scripts de análisis de contribución por modalidad sobre los fotogramas de entrenamiento.

## Capacidades

- Control robótico viso-táctil para tareas de agarre (grasp) de una ficha, con política entrenada específicamente para esa tarea.
- Fusión multimodal de percepción visual y táctil mediante MoE por modalidad.
- Aprendizaje por imitación con correcciones humanas (DAgger), adecuado para refinar políticas en entornos reales.
- Análisis de contribución por sentido (scripts en `contribution/`) para interpretar qué modalidad aporta a la acción.
- Reanudación de entrenamiento desde estado del optimizador (`2999/train_state/`).
- No se documentan capacidades de lenguaje general, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Investigación en manipulación robótica: usar el checkpoint como política base para experimentar con agarre de objetos pequeños y evaluar el efecto de la fusión táctil.
- Estudio de MoE por modalidad: comparar la contribución de visión y tacto con los scripts de `contribution/` para entender qué sentido domina en cada fase de la tarea.
- Reproducción de recetas DAgger: reanudar el entrenamiento desde `2999/train_state/` para validar schedules de LR y pasos adicionales.
- Ajuste fino a una nueva tarea de agarre: partir de este checkpoint (ya entrenado con DAgger) en lugar de la base de demostración, reduciendo el número de pasos necesarios.
- Benchmark interno de políticas viso-táctiles: usar el checkpoint como referencia en comparaciones con otras variantes de la familia (`vdrop_one`, `nodrop`, etc.).
- Docencia y divulgación: ilustrar un pipeline completo de imitación con DAgger, desde demostraciones hasta correcciones y evaluación en simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluación en simulador está pendiente ("Simulator evaluation: pending").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 9.7 GB, por lo que los pesos en precisión original probablemente requieran una GPU con al menos 16-24 GB, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repo, una RTX 4090 (24 GB) o A100/H100 son opciones plausibles, pero no verificadas.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 24 GB, sujeto a verificación; no confirmado por el autor.
- Opciones de despliegue: el ecosistema `openpi` (scripts `train.py` del repositorio `tactile_base`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `openvtla_grasp_chip_dagger_sense_nodrop-ftbest` (este) | no disponible | no disponible | Agarre viso-táctil con DAgger y MoE | other | Hugging Face |
| `yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1` | no disponible | no disponible | Agarre viso-táctil con DAgger (modelo base de este fine-tuning) | other | Hugging Face |
| OpenVLA (referencia general) | ~7B (versión publicada) | no disponible | Manipulación visual general | no disponible | Hugging Face / GitHub |
| pi0.5 (referencia general) | no disponible | no disponible | Políticas viso-motoras | no disponible | Repositorio openpi |

La comparación cuantitativa no es posible con la información disponible; el propio autor advierte que este checkpoint no es comparable con ejecuciones de 5000 pasos desde la base.

## Limitaciones y advertencias

- Modelo de investigación altamente especializado: entrenado para una única tarea de agarre de ficha; no generaliza a otras tareas sin ajuste fino.
- Sin evaluación en simulador publicada: el rendimiento real es desconocido.
- El autor advierte que no es directamente comparable con ejecuciones de 5000 pasos desde la base, y que reanudar hasta 5000 pasos no reproduce una ejecución ininterrumpida.
- Licencia "other": es necesario revisar los términos del repositorio antes de cualquier uso comercial.
- Sin datos de sesgos, alucinación o idiomas: al ser un modelo de robótica, estas categorías no aplican directamente, pero tampoco se documentan riesgos de seguridad física en la manipulación.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El estado del optimizador (`2999/train_state/`) es necesario para reanudar el entrenamiento; para inferencia solo se requieren `params/` y `assets/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_sense_nodrop-ftbest
- Modelo base del fine-tuning: https://huggingface.co/yrpark/openvtla-grasp_chip-dagger_vdrop_one-r1
- Repositorio de código y documentación MoE: https://github.com/YuriPark0123/tactile_base
