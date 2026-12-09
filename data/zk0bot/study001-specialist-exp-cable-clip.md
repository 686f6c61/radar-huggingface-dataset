# zk0bot/study001-specialist-exp-cable-clip

## Resumen

`zk0bot/study001-specialist-exp-cable-clip` es un checkpoint de investigación publicado por el usuario zk0bot dentro del proyecto zk0 (Study 001). Se trata de una variante "expert-only" del especialista en la tarea de robótica `cable_clip` (cortar un cable), derivada de `lerobot/smolvla_base` mediante un ajuste fino de 3.000 pasos sobre 50 demostraciones del conjunto ArmnetBench. El modelo solo entrena las capas de "action expert" (un ámbito de 155 tensores), no la totalidad de los pesos, y se adoptó como línea base "justa" de referencia para comparar contra las variantes centralizada y federada del mismo estudio.

Con 450.046.176 parámetros y un repositorio de 0,9 GB en formato safetensors, es un modelo de política visuomotora (vision-language-action) empaquetado con el formato de LeRobot, no un modelo de lenguaje generativo. Su relevancia es acotada: es un artefacto de estudio y respaldo de checkpoint, no el modelo que se distribuye en producción, que según la propia model card es `ivelin/zk0-smolvla-fl`.

La información pública es escasa: no hay pipeline declarado, ni idiomas, ni resultados de benchmarks, ni detalles sobre la composición del dataset más allá de las 50 demostraciones mencionadas. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `lerobot/smolvla_base`; política VLA con capas de action expert) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `config.json`, `train_config.json`, `tokenizer/` y ficheros de procesador de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una política visuomotora del ecosistema LeRobot orientada a control robótico a partir de instrucciones en lenguaje natural e imágenes. La variante publicada aquí aplica un ajuste fino "expert-only": se entrenan únicamente las capas de action expert, un ámbito de 155 tensores, dejando el resto de los pesos congelados. El entrenamiento consistió en 3.000 pasos sobre 50 demostraciones de la tarea `cable_clip` del conjunto ArmnetBench, con una pérdida final de entrenamiento de 0,142.

No se documentan en la información disponible ni el número de tokens, ni la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (poco probables en un modelo de política robótica). La decisión de adoptar esta configuración como línea base "fair" se fecha el 2026-11-22, y el objetivo declarado es servir de referencia de techo medida bajo el mismo ámbito de entrenamiento que las variantes centralizada y federada del estudio.

## Capacidades

- Ejecución de una única tarea robótica de manipulación: `cable_clip` (cortar un cable).
- Política visuomotora: procesa observaciones visuales e instrucciones para producir acciones de control.
- Empaquetado compatible con LeRobot (tokenizer y ficheros de procesador incluidos).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se menciona ningún modo especial (thinking, audio, etc.).

## Casos de uso

- Línea base de comparación en estudios de aprendizaje federado: sirve como referencia de techo para medir la brecha de las variantes centralizada y federada del Study 001 sobre la misma tarea y el mismo ámbito de entrenamiento.
- Reproducción de experimentos de ajuste fino selectivo: permite estudiar el efecto de entrenar solo las capas de action expert (155 tensores) frente al ajuste completo del especialista `zk0bot/study001-specialist-cable-clip`.
- Evaluación de políticas VLA en manipulación de precisión: la tarea de corte de cable exige control fino, por lo que el checkpoint es útil para analizar el comportamiento de SmolVLA en tareas delicadas.
- Punto de partida para ajustes posteriores: al conservar el empaquetado LeRobot, puede reutilizarse como inicialización en nuevos entrenamientos sobre ArmnetBench.
- Auditoría de checkpoints de investigación: el repositorio incluye configuraciones de modelo y de entrenamiento, lo que facilita verificar hiperparámetros y ámbito de pesos entrenados.
- Docencia y divulgación sobre pipelines de robótica con LeRobot: un checkpoint pequeño (0,9 GB) y de licencia permisiva es adecuado para demostrar el flujo completo de entrenamiento e inferencia de una política VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida final de entrenamiento de 0,142 tras 3.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM, aunque esta cifra es una estimación y no un dato publicado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: por tamaño, previsiblemente cabe en GPUs de consumo con suficiente VRAM, pero no se confirma en la documentación.
- Opciones de despliegue: el empaquetado es de LeRobot (tokenizer y procesador incluidos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno natural para una política VLA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `zk0bot/study001-specialist-exp-cable-clip` | 450.046.176 | no disponible | `cable_clip` (expert-only) | Apache 2.0 | Artefacto de estudio |
| `zk0bot/study001-specialist-cable-clip` | no disponible | no disponible | `cable_clip` (ajuste completo) | no disponible | Especialista de referencia (techo) |
| `ivelin/zk0-smolvla-fl` | no disponible | no disponible | no disponible | no disponible | Modelo distribuido en producción |
| `lerobot/smolvla_base` | no disponible | no disponible | Política VLA base | no disponible | Modelo base de partida |

## Limitaciones y advertencias

- Es un artefacto de estudio y respaldo de checkpoint; no es el modelo que se distribuye en producción (`ivelin/zk0-smolvla-fl`).
- Especializado en una sola tarea (`cable_clip`); no debe esperarse generalización a otras tareas de manipulación.
- El ajuste solo cubre las capas de action expert (155 tensores); el resto de los pesos permanece en el estado del modelo base.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de robustez; al ser una política robótica, el riesgo relevante es de ejecución física incorrecta, no de generación de texto.
- No hay información sobre idiomas soportados ni sobre el rendimiento fuera del conjunto de entrenamiento.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluación independiente desaconseja su uso en producción sin validación propia.
- El repositorio tiene un uso muy bajo (56 descargas, 0 likes) y no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk0bot/study001-specialist-exp-cable-clip
- Especialista de ajuste completo: https://huggingface.co/zk0bot/study001-specialist-cable-clip
- Modelo distribuido en producción: https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base
