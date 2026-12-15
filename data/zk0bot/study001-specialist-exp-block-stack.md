# zk0bot/study001-specialist-exp-block-stack

## Resumen

`zk0bot/study001-specialist-exp-block-stack` es un checkpoint experimental publicado por el usuario `zk0bot` dentro del "Study 001" de la factoría zk0. Se trata de una variante "expert-only" de un especialista para una única tarea robótica: apilar bloques (`block_stack`). El modelo parte de `lerobot/smolvla_base` y se entrena durante 3.000 pasos sobre 50 demostraciones de ArmnetBench, actualizando únicamente las capas expertas (un ámbito de 155 tensores).

La relevancia de este repositorio es metodológica más que de producto: sirve como línea base "justa" (fair specialist baseline) para comparar, bajo el mismo ámbito de entrenamiento, los brazos centralizado y federado del estudio. No es el modelo que se distribuye en producción (ese es `ivelin/zk0-smolvla-fl`), sino un artefacto de estudio y respaldo de checkpoint.

Los metadatos del Hub indican 450.046.176 parámetros totales, un tamaño de repositorio de 0,9 GB, licencia Apache 2.0 y formato de pesos safetensors. No se declaran idiomas ni pipeline en el Hub, lo cual es coherente con un modelo de política robótica y no de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en `lerobot/smolvla_base` (SmolVLA, LeRobot); detalles de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `train_config.json`, `tokenizer/` y ficheros de procesador de LeRobot |

## Arquitectura y entrenamiento

El modelo es una política de control robótico empaquetada con el formato de LeRobot y derivada de `lerobot/smolvla_base`. No se proporcionan en la información disponible detalles sobre el número de capas, dimensión de los estados de atención, tipo de atención ni composición del dataset de preentrenamiento de la base.

El entrenamiento del especialista se realizó durante 3.000 pasos sobre las 50 demostraciones de la tarea `block_stack` de ArmnetBench, con un ámbito restringido a las capas expertas del modelo (155 tensores). La pérdida final de entrenamiento reportada es 0,100. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa. La decisión de entrenar solo el ámbito experto se adoptó el 22 de noviembre de 2026 como línea base "fair" para comparar contra los brazos centralizado y federado del Study 001; el especialista con fine-tuning completo (`zk0bot/study001-specialist-block-stack`) se mantiene como referencia de techo.

## Capacidades

- Ejecución de una única tarea robótica: apilado de bloques (`block_stack`) a partir de observaciones y demostraciones de ArmnetBench.
- Política de control empaquetada para el ecosistema LeRobot (incluye tokenizador y ficheros de procesador).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Línea base de comparación en estudios de aprendizaje federado: el checkpoint permite medir el rendimiento de un especialista entrenado solo en capas expertas frente a brazos centralizados y federados bajo el mismo presupuesto de 3.000 pasos y 50 demostraciones.
- Reproducción de experimentos de investigación: al incluir `train_config.json` y la configuración completa, se puede replicar el entrenamiento expert-only sobre `lerobot/smolvla_base` para validar resultados del Study 001.
- Evaluación de políticas robóticas en simulación: sirve para medir la tasa de éxito en la tarea `block_stack` de ArmnetBench como referencia de techo intermedio entre un modelo base sin ajustar y un fine-tuning completo.
- Depuración de pipelines de LeRobot: el repositorio incluye tokenizador y procesador, por lo que puede cargarse en el stack de LeRobot para verificar la integración de políticas entrenadas con ámbito restringido de tensores.
- Análisis de eficiencia de entrenamiento: comparar la pérdida final (0,100) y el coste de actualizar 155 tensores frente al fine-tuning completo del especialista homólogo.
- Punto de partida para experimentos de adaptación de dominio: al estar restringido a capas expertas, puede servir como inicialización para nuevos estudios que quieran mantener congelado el resto de la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida final de entrenamiento de 0,100 tras 3.000 pasos; no se proporcionan tasas de éxito en la tarea `block_stack` ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450 millones de parámetros en safetensors (0,9 GB de repositorio), una estimación razonable en fp32 rondaría 1,8 GB de pesos, pero no se confirma el dtype de los pesos ni el overhead de la política.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos sería plausible en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: el empaquetado es de LeRobot (tokenizador y procesador incluidos); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son el runtime natural de una política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zk0bot/study001-specialist-exp-block-stack` | 450.046.176 | No disponible | Pérdida final 0,100 (sin benchmarks) | Apache 2.0 | Hugging Face (62 descargas) |
| `zk0bot/study001-specialist-block-stack` | No disponible | No disponible | No disponible | No disponible | Hugging Face (fine-tuning completo del mismo especialista) |
| `lerobot/smolvla_base` | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base del que parte) |
| `ivelin/zk0-smolvla-fl` | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo distribuido en producción) |

La comparación cuantitativa no es posible con la información disponible: solo se conoce el número de parámetros del modelo objeto de la ficha.

## Limitaciones y advertencias

- Es un artefacto de estudio y respaldo de checkpoint, no un modelo de producción; el modelo distribuido es `ivelin/zk0-smolvla-fl`.
- Especializado en una única tarea (`block_stack`) y entrenado con solo 50 demostraciones, por lo que su generalización fuera de esa distribución no está garantizada.
- El entrenamiento se restringe a 155 tensores (capas expertas); se desconoce el impacto de este ámbito reducido en el rendimiento frente al fine-tuning completo.
- No hay benchmarks publicados ni tasas de éxito en la tarea, por lo que no se puede evaluar su calidad objetiva.
- No se declaran idiomas soportados ni pipeline en el Hub; no debe asumirse capacidad de lenguaje natural.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto; al ser una política de control, estos conceptos no aplican del mismo modo que en modelos de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo y lo etiqueta explícitamente como artefacto de estudio.
- No se documenta el dtype de los pesos ni los requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/study001-specialist-exp-block-stack
- Especialista con fine-tuning completo (referencia de techo): `zk0bot/study001-specialist-block-stack`
- Modelo base: `lerobot/smolvla_base`
- Modelo distribuido en producción: `ivelin/zk0-smolvla-fl`
