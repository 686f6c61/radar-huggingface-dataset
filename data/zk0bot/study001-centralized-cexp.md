# zk0bot/study001-centralized-cexp

## Resumen

`zk0bot/study001-centralized-cexp` es un checkpoint de investigación derivado de SmolVLA, un modelo de visión-lenguaje-acción (VLA) orientado a control robótico, publicado por el usuario zk0bot bajo licencia Apache 2.0. No es un modelo de propósito general ni un producto final: es el brazo "centralizado" del Estudio 001 del proyecto zk0, un experimento diseñado para medir el coste de entrenar de forma federada frente a entrenar con todos los datos agregados en un único lugar. El modelo se entrenó con las demostraciones de cinco tareas agrupadas y un alcance de entrenamiento restringido al experto de acción, durante 15.000 pasos, partiendo de `lerobot/smolvla_base`.

Su relevancia es metodológica más que de uso práctico: sirve como referencia contra la que se calcula la "tasa de federación" (federation tax), definida como la diferencia entre este modelo centralizado y su contraparte federada `zk0bot/study001-fl-round30`. Con 450.046.176 parámetros y un repositorio de 0,9 GB en formato safetensors, el checkpoint se publicó como copia de seguridad de un artefacto de estudio, no como el modelo zk0 distribuido (que es `ivelin/zk0-smolvla-fl`).

Conviene subrayar que el modelo no está pensado para inferencia general ni para tareas de texto: es una política robótica empaquetada con LeRobot, con tokenizador y procesadores asociados, y su ámbito son exclusivamente las cinco tareas del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción sobre `lerobot/smolvla_base`); detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) + `config.json`, `train_config.json`, tokenizador y procesadores LeRobot |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, la base SmolVLA de LeRobot, y se ajustó con un alcance "expert-only": según la model card, se entrenó sobre un subconjunto certificado de 155 tensores correspondientes al experto de acción. El entrenamiento cubrió la unión agrupada de las demostraciones de cinco tareas, durante 15.000 pasos, en una DGX Spark. El checkpoint resultante se guardó en el paso 015000 (`.../checkpoints/015000/pretrained_model`) y se subió como copia de seguridad el 22 de noviembre de 2026.

La model card no detalla la composición del dataset más allá de las cinco tareas, ni indica número de tokens, uso de RLHF/DPO u otras innovaciones de decodificación. El propósito del artefacto es servir de referencia para el cálculo de la tasa de federación Phi = C-exp − FL, comparando este entrenamiento centralizado con el federado sobre los mismos datos mantenidos por separado. Se proporciona el hash SHA-256 del fichero de pesos previo a la subida: `8f6807ed65d997f2820ff68205431c60cf40d5b35f56da1127b8179f65d48379`.

## Capacidades

- Control robótico mediante política visión-lenguaje-acción: genera acciones a partir de observaciones visuales e instrucciones, en el marco de LeRobot.
- Ejecución de las cinco tareas concretas del Estudio 001 para las que fue entrenado.
- Integración con el ecosistema LeRobot: incluye tokenizador y ficheros de procesamiento de la política.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, tool calling, agentes multi-paso, multilingüismo ni modalidades de audio.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Referencia experimental para medir la tasa de federación: comparar las métricas de este checkpoint con `zk0bot/study001-fl-round30` sobre las mismas cinco tareas para cuantificar la pérdida por entrenar de forma federada.
- Reproducibilidad de estudios: el hash SHA-256 y la ruta local del checkpoint permiten verificar la integridad del artefacto en réplicas del experimento.
- Línea base centralizada en investigaciones de aprendizaje federado en robótica: usar este modelo como cota superior de rendimiento cuando todos los datos están disponibles en un solo nodo.
- Evaluación de políticas VLA en LeRobot: cargar el checkpoint con la librería `lerobot` para ejecutar las tareas del estudio en un entorno simulado o real.
- Auditoría de checkpoints: el repositorio sirve como copia de seguridad verificable de un entrenamiento de 15.000 pasos, útil para análisis posteriores de curvas de entrenamiento.
- Estudio de ajuste "expert-only": analizar el efecto de entrenar solo el subconjunto de 155 tensores del experto de acción frente a un ajuste completo, comparando con los modelos especialistas por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el fichero de pesos ocupa 906.712.552 bytes (aproximadamente 0,9 GB), por lo que en FP32 la carga rondaría los 1,8 GB y en FP16 los 0,9 GB, sin contar activaciones ni el codificador visual.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una DGX Spark, pero no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del checkpoint es plausible en GPUs con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: la librería indicada es `lerobot`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política VLA de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/study001-centralized-cexp` | 450.046.176 | no disponible | no disponible | Apache 2.0 | Hugging Face (69 descargas) |
| `zk0bot/study001-fl-round30` (contraparte federada) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `zk0bot/study001-specialist-*` (especialistas por tarea) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `ivelin/zk0-smolvla-fl` (modelo distribuido) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de estudio y copia de seguridad de checkpoint, no el modelo zk0 distribuido; no debe presentarse como producto final.
- Entrenado exclusivamente para las cinco tareas del Estudio 001; no generaliza a otras tareas robóticas ni a dominios fuera del estudio.
- El alcance "expert-only" (155 tensores del experto de acción) limita la adaptación del resto de componentes del modelo.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución; al ser una política de acción, el riesgo principal es la ejecución de acciones incorrectas en entornos reales.
- No hay información sobre idiomas soportados ni sobre el rendimiento multilingüe de las instrucciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo carece de garantías y de documentación de seguridad para despliegues en producción.
- El repositorio no incluye benchmarks ni métricas de éxito por tarea, lo que impide evaluar su calidad sin reproducir el estudio.
- La fecha de creación indicada (2026-11-22) y la de actualización (2026-12-07) deben tratarse con cautela si se contrastan con el calendario real.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/study001-centralized-cexp
- Contraparte federada: https://huggingface.co/zk0bot/study001-fl-round30
- Modelo distribuido zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio LeRobot: https://github.com/huggingface/lerobot
