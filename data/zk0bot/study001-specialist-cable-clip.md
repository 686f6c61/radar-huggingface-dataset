# zk0bot/study001-specialist-cable-clip

## Resumen

`zk0bot/study001-specialist-cable-clip` es un checkpoint de investigación publicado en Hugging Face por el usuario zk0bot. No es un modelo de lenguaje, sino una política robótica de tarea única (single-task robot policy) basada en SmolVLA, un modelo visión-lenguaje-acción (VLA) de la familia LeRobot. Concretamente, se trata de un ajuste fino completo sobre `lerobot/smolvla_base` para una sola tarea: cortar un cable (cable_clip), entrenado durante 3.000 pasos con 50 demostraciones humanas del conjunto ArmnetBench.

El modelo forma parte del Study 001 (noviembre de 2026) del proyecto zk0, un estudio comparativo en el que los especialistas de tarea única actúan como techo de referencia frente a los modelos multi-tarea y federados. Según la model card, este repositorio es únicamente una copia de seguridad del checkpoint y no el modelo zk0 distribuido oficialmente, que vive en `ivelin/zk0-smolvla-fl`.

Por su naturaleza, no debe evaluarse como un LLM: no genera texto libre ni responde a instrucciones generales, sino que produce acciones motoras a partir de observaciones visuales y una instrucción de tarea. Su interés es acotado: reproducibilidad de experimentos de robótica y comparación de estrategias de entrenamiento (centralizado frente a federado) en manipulación con SmolVLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) sobre LeRobot, ajuste fino completo |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (politica robotica; no aplica idioma de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) |

## Arquitectura y entrenamiento

El modelo es una política VLA de la familia SmolVLA, empaquetada con la librería LeRobot. El repositorio incluye `model.safetensors` con los pesos, `config.json` y `train_config.json` con las configuraciones de modelo y entrenamiento, además de un directorio `tokenizer/` y los ficheros de procesador propios del empaquetado de políticas de LeRobot. El ajuste fino es completo (full fine-tune), no mediante adaptadores, sobre `lerobot/smolvla_base`.

El entrenamiento se realizó durante 3.000 pasos sobre la tarea cable_clip de ArmnetBench, con 50 demostraciones humanas. La model card no detalla la composición del dataset, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; en el contexto de políticas robóticas, el aprendizaje es por imitación supervisada (behavior cloning). El checkpoint se generó en una DGX Spark y se subió el 22 de noviembre de 2026 con el hash sha256 `39c1c2b0e979220f91a70092896ad8369e552c68b4d8d82fcd03699853938033` calculado localmente antes de la subida.

## Capacidades

- Ejecución de una única tarea de manipulación robótica: cortar un cable (cable_clip).
- Procesamiento de observaciones visuales y de una instrucción de tarea como entrada, y emisión de acciones motoras como salida.
- Aprendizaje por imitación a partir de 50 demostraciones humanas.
- No soporta tool calling ni function calling en el sentido de los LLM.
- No soporta razonamiento multi-paso ni comportamiento de agente general.
- Capacidades multilingües: no aplicables; el modelo no está orientado a generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión general ni audio más allá del pipeline VLA.

## Casos de uso

- Referencia de techo en experimentos de robótica: sirve como línea base de especialista de tarea única contra la que medir modelos multi-tarea o federados del Study 001, tal como describe la model card.
- Reproducción de resultados: al incluir `config.json` y `train_config.json`, permite repetir el entrenamiento de 3.000 pasos sobre las 50 demostraciones de cable_clip y verificar la reproducibilidad del pipeline.
- Investigación en aprendizaje por imitación: útil para estudiar cómo se comporta SmolVLA con un dataset pequeño (50 demostraciones) y un presupuesto corto de entrenamiento (3.000 pasos).
- Evaluación de estrategias de entrenamiento federado: comparar este especialista centralizado con las variantes de `zk0bot/study001-centralized-cexp` y `zk0bot/study001-fl-round30` para medir la brecha entre entrenamiento local y federado.
- Auditoría de checkpoints: el hash sha256 documentado y la copia remota permiten verificar la integridad del modelo en procesos de replicación o archivado.
- Docencia y demostraciones de VLA: ejemplo concreto y de tamaño reducido (0,9 GB de repositorio) para ilustrar el empaquetado de políticas LeRobot y el flujo de carga de un modelo SmolVLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito de la tarea, tasas de acierto ni comparaciones numéricas con otros brazos del Study 001.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,8 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no especificadas en la model card; el entrenamiento se realizó en una DGX Spark. Para inferencia, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente, aunque no hay datos oficiales.
- GPU de consumo: previsiblemente compatible con RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño del modelo; no confirmado por el autor.
- Opciones de despliegue: la librería declarada es LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a una política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| study001-specialist-cable-clip | 450 M | no disponible | cable_clip (tarea unica) | apache-2.0 | Hugging Face (zk0bot) |
| lerobot/smolvla_base | no disponible | no disponible | VLA base multi-tarea | no disponible en esta ficha | Hugging Face (lerobot) |
| study001-centralized-cexp | no disponible | no disponible | multi-tarea centralizado (Study 001) | no disponible en esta ficha | Hugging Face (zk0bot) |
| study001-fl-round30 | no disponible | no disponible | federado, ronda 30 (Study 001) | no disponible en esta ficha | Hugging Face (zk0bot) |

Los tres modelos del Study 001 comparten base SmolVLA y difieren en la estrategia de entrenamiento; la model card no aporta cifras comparativas de rendimiento entre ellos.

## Limitaciones y advertencias

- Es un artefacto de estudio y una copia de seguridad de checkpoint, no el modelo zk0 distribuido; no debe presentarse como el modelo oficial.
- Solo sabe ejecutar la tarea cable_clip; no generaliza a otras tareas de manipulación.
- Entrenado con únicamente 50 demostraciones y 3.000 pasos, lo que limita la robustez ante variaciones de entorno, iluminación u objetos.
- No es un modelo de lenguaje: no admite prompts de texto generales ni conversación.
- Sesgos conocidos: no documentados; en robótica por imitación es esperable un sesgo hacia las condiciones de las demostraciones.
- Riesgo de alucinación: no aplica en el sentido textual, pero puede producir acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia apache-2.0, que permite uso comercial; aun así, el autor no ofrece garantías sobre el comportamiento en producción.
- No hay métricas publicadas de éxito de la tarea, por lo que no es posible avalar su rendimiento sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk0bot/study001-specialist-cable-clip
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Brazo centralizado del Study 001: https://huggingface.co/zk0bot/study001-centralized-cexp
- Brazo federado del Study 001: https://huggingface.co/zk0bot/study001-fl-round30
- Modelo zk0 distribuido: https://huggingface.co/ivelin/zk0-smolvla-fl
