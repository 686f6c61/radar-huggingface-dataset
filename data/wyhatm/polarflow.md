# wyhatm/PolarFlow

## Resumen

PolarFlow es un planificador de un solo paso (*one-step planner*) para conducción autónoma entrenado mediante aprendizaje por refuerzo guiado por un modelo del mundo (*world-guided reinforcement learning*). Lo desarrolla el autor wyhatm, vinculado al repositorio GitHub wyh-autonomy y a una página de proyecto propia, y se publica en el contexto del benchmark NAVSIM, tal como indican las etiquetas `navsim` y `arxiv:2612.50734`.

El modelo aborda el problema de generar una trayectoria de conducción en una sola inferencia, evitando los cuellos de botella de los planificadores que requieren muestreo iterativo o búsqueda explícita. Se distribuye con dos backbones visuales distintos (V-JEPA 2.1 ViT-B y DINOv3 ViT-B/16) y dos fases de entrenamiento (SFT y RL), con checkpoints en formato `.pt` de PyTorch. El repositorio ocupa 3,8 GB.

Su relevancia actual radica en que reporta resultados PDMS y EPDMS por encima de 90 en NAVSIM con checkpoints abiertos, algo que permite reproducir y comparar planificadores de conducción en entornos simulados. La información pública disponible es escasa: no se detalla arquitectura interna, parámetros, contexto, licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone visual ViT-B (V-JEPA 2.1 ViT-B o DINOv3 ViT-B/16) con cabeza planificadora; detalles internos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`): `polarflow_sft.pt`, `polarflow_rl.pt`, `polarflow_dino_sft.pt`, `polarflow_dino_rl.pt` |

## Arquitectura y entrenamiento

PolarFlow se presenta como un planificador de un solo paso: dada la observación, produce la trayectoria de conducción sin un bucle de optimización iterativo. El diseño combina un backbone de representación visual preentrenado con una cabeza planificadora entrenada en NAVSIM. Se ofrecen dos variantes de backbone: V-JEPA 2.1 ViT-B (representación auto-supervisada de vídeo) y DINOv3 ViT-B/16 (representación auto-supervisada de imagen). No se especifica la dimensión de la cabeza, el número de capas, el mecanismo de atención ni el tamaño total de parámetros.

El entrenamiento consta de dos etapas por backbone: una fase supervisada (SFT) y una fase posterior de aprendizaje por refuerzo guiado por un modelo del mundo (*world-guided RL*). No se detallan el número de tokens o frames de entrenamiento, la composición del dataset más allá de NAVSIM, ni si se emplearon técnicas adicionales como RLHF o DPO. La innovación declarada es precisamente la combinación de un planificador de un paso con RL guiado por un modelo del mundo.

## Capacidades

- Planificación de trayectoria de conducción en un solo paso de inferencia sobre escenarios de NAVSIM.
- Procesamiento de observaciones visuales a través de backbones ViT-B (V-JEPA 2.1 y DINOv3).
- Dos modos de ejecución: checkpoints SFT (supervisados) y checkpoints RL (refinados con refuerzo).
- Evaluación con métricas específicas de conducción autónoma: PDMS y EPDMS.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multimodalidad más allá de la entrada visual de conducción.
- Capacidades multilingües: no disponibles (no aplica a un planificador de conducción).

## Casos de uso

- Investigación en planificación para conducción autónoma: servir como línea base reproducible en NAVSIM para comparar planificadores de un paso frente a métodos de muestreo o búsqueda.
- Evaluación de backbones visuales: comparar directamente V-JEPA 2.1 ViT-B frente a DINOv3 ViT-B/16 con el mismo pipeline de entrenamiento y las mismas métricas PDMS/EPDMS.
- Estudio de RL guiado por modelo del mundo: usar los pares SFT/RL para medir la ganancia de la fase de refuerzo (por ejemplo, de 91,33 a 93,76 en PDMS con V-JEPA 2.1).
- Selección de arquitectura para prototipos: el checkpoint RL con V-JEPA 2.1 ViT-B es la configuración de mayor PDMS reportada (93,76) y puede usarse como referencia en experimentos de destilación o compresión.
- Análisis de robustez en simulación: integrar el planificador en pipelines de evaluación NAVSIM para estudiar fallos en escenarios concretos (cruces, incorporaciones, peatones) mediante los checkpoints abiertos.
- Docencia y formación: material práctico para cursos de conducción autónoma que necesiten un planificador entrenado y evaluable sin reentrenar desde cero.

## Benchmarks y rendimiento

| Backbone | Checkpoint | PDMS ↑ | EPDMS ↑ |
|:---|:---|---:|---:|
| V-JEPA 2.1 ViT-B | SFT | 91,33 | 91,66 |
| V-JEPA 2.1 ViT-B | RL | 93,76 | 93,00 |
| DINOv3 ViT-B/16 | SFT | 90,76 | 91,04 |
| DINOv3 ViT-B/16 | RL | 92,57 | 92,32 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K), que no son aplicables a este tipo de modelo. Tampoco se ofrecen comparaciones numéricas con otros planificadores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 3,8 GB e incluye cuatro checkpoints, por lo que cada checkpoint individual sería previsiblemente inferior a ese tamaño, pero no se confirma.
- GPU recomendadas: no disponibles. Al tratarse de un backbone ViT-B, cabría esperar ejecución en GPU de gama media o alta, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos son `.pt` de PyTorch y el código asociado está en el repositorio GitHub del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros planificadores de conducción autónoma con los que comparar parámetros, contexto, licencia o disponibilidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Evaluación limitada a NAVSIM: los resultados PDMS/EPDMS corresponden a un entorno simulado y no garantizan comportamiento en conducción real.
- Información técnica incompleta: no se publican número de parámetros, arquitectura interna, datos de entrenamiento ni requisitos de cómputo.
- Idiomas no disponibles: no aplica a un planificador de conducción, pero no se documenta el formato de entrada/salida ni las convenciones de datos.
- Riesgo de sobreajuste al benchmark: los checkpoints están entrenados y evaluados en NAVSIM; el rendimiento fuera de esa distribución no está medido.
- Sin soporte comunitario: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación externa independiente.
- No se documentan sesgos conocidos; al ser un modelo de percepción y planificación, hereda los sesgos de los datos de entrenamiento y del backbone preentrenado, que no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/wyhatm/PolarFlow
- Página del proyecto: https://polarflow-drive.github.io/
- Repositorio GitHub: https://github.com/wyh-autonomy/PolarFlow
- Artículo (arXiv): https://arxiv.org/abs/2612.50734
- Checkpoint SFT (V-JEPA 2.1 ViT-B): https://huggingface.co/wyhatm/PolarFlow/resolve/main/polarflow_sft.pt
- Checkpoint RL (V-JEPA 2.1 ViT-B): https://huggingface.co/wyhatm/PolarFlow/resolve/main/polarflow_rl.pt
- Checkpoint SFT (DINOv3 ViT-B/16): https://huggingface.co/wyhatm/PolarFlow/resolve/main/polarflow_dino_sft.pt
- Checkpoint RL (DINOv3 ViT-B/16): https://huggingface.co/wyhatm/PolarFlow/resolve/main/polarflow_dino_rl.pt
