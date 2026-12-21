# nhmacwan/fanpose_part4_50ep_finetune_r1

## Resumen

`nhmacwan/fanpose_part4_50ep_finetune_r1` es una política robótica de imitación (visión-lenguaje-acción) entrenada con la librería LeRobot de Hugging Face y publicada por el usuario nhmacwan. El modelo se distribuye en formato safetensors y está etiquetado con el pipeline `robotics`, con 90.285.516 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 0,4 GB.

Se trata de un checkpoint de la familia de políticas tipo ACT (Action Chunking Transformer) generado mediante el flujo de entrenamiento de LeRobot, concretamente una etapa de ajuste fino sobre el dataset `lerobot_fanpose_main_part_4_50ep_finetune_dagger_r1`, cuyo nombre sugiere 50 épocas de entrenamiento y recogida de datos con DAgger (Dataset Aggregation) para corregir el desplazamiento de distribución típico de la imitación pura.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para una tarea robótica concreta ("fanpose"). Resulta útil para quien necesite replicar el pipeline de entrenamiento y evaluación de LeRobot, o para inspeccionar cómo se estructura un checkpoint de política ACT en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación robótica tipo ACT (Action Chunking Transformer), según la plantilla de LeRobot; la model card indica "Model type not recognized" |
| Parametros totales | 90.285.516 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de forma explícita: se limita a indicar que la política se ha entrenado y subido al Hub con LeRobot y que el tipo de modelo no ha sido reconocido por la plantilla. El comando de entrenamiento de ejemplo utiliza `--policy.type=act`, lo que apunta a una política ACT con codificador visual y decodificador de trozos de acción (action chunks), aunque no se confirma en la documentación del repositorio que este checkpoint concreto use exactamente esa configuración.

El nombre del repositorio y del dataset asociado indica una fase de ajuste fino de 50 épocas ("50ep_finetune") sobre una partición ("part4") de un conjunto de datos principal, con una ronda de DAgger ("dagger_r1"). No se proporcionan datos sobre número de tokens, composición del dataset, número de episodios, frecuencia de control, dimensiones del espacio de observación o de acción, ni sobre el uso de técnicas como RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Control robótico por imitación: genera comandos de acción a partir de observaciones (previsiblemente imágenes y estado del robot) para ejecutar la tarea "fanpose".
- Aprendizaje por imitación con corrección de errores: el sufijo `dagger_r1` sugiere entrenamiento con DAgger, que agrega trayectorias del experto sobre estados visitados por la política.
- Integración con el ecosistema LeRobot: se puede cargar con `lerobot-record` mediante `--policy.path` y evaluar con el robot `so100_follower`.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües: no es un modelo de lenguaje.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de visión más allá del uso implícito de observaciones visuales propio de una política de imitación.

## Casos de uso

- Evaluación de políticas en robot SO-100: el modelo se puede ejecutar con `lerobot-record --robot.type=so100_follower --policy.path=nhmacwan/fanpose_part4_50ep_finetune_r1 --episodes=10` para medir la tasa de éxito de la tarea fanpose en un brazo robótico de bajo coste.
- Reproducción de experimentos de imitación: sirve como referencia para comparar el efecto de 50 épocas de ajuste fino frente a otros checkpoints de la misma serie (`part4`, `finetune_r1`).
- Estudio de DAgger en robótica de bajo coste: al haberse entrenado con una ronda de agregación de datos, es útil para analizar cuánto mejora la robustez frente a políticas entrenadas solo con demostraciones.
- Punto de partida para ajuste fino adicional: al estar en safetensors y con licencia Apache 2.0, se puede reentrenar sobre nuevos episodios del mismo robot con `lerobot-train --policy.path=...`.
- Docencia y formación en LeRobot: el repositorio incluye los comandos exactos de entrenamiento e inferencia, lo que facilita usarlo como ejemplo práctico en talleres de aprendizaje por imitación.
- Integración en pipelines de investigación: permite validar infraestructura de registro de episodios y evaluación automática antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 90,3 millones de parámetros en safetensors (aproximadamente 361 MB en fp32), la inferencia cabe holgadamente en cualquier GPU con 4 GB o más; en fp16 el peso ronda los 180 MB.
- GPU recomendadas: no se especifican. El comando de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA; para inferencia en tiempo real en un robot SO-100 basta una GPU de gama media o incluso CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX con 4 GB o más (RTX 3050, 3060, 4060, 4090), aunque no hay mediciones publicadas.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), y en general el stack de PyTorch/safetensors que use LeRobot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nhmacwan/fanpose_part4_50ep_finetune_r1 | 90.285.516 | No aplica | No disponible | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (referencia) | No disponible | No aplica | No disponible | Apache 2.0 | Hugging Face / GitHub |
| Otros checkpoints de la serie fanpose del mismo autor | No disponible | No aplica | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho: está entrenado para una tarea concreta ("fanpose") y un robot concreto (SO-100 follower en los ejemplos). No generaliza a otras tareas ni a otros robots sin reentrenamiento.
- La model card está sin completar: incluye el aviso "Model type not recognized — please update this template", por lo que faltan detalles de arquitectura, datos y evaluación.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inestables fuera de la distribución de entrenamiento, mitigado parcialmente por el uso de DAgger.
- Sesgos: no documentados. En políticas de imitación, los sesgos provienen de las demostraciones del operador y de las condiciones de iluminación y montaje del dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero no se documentan avisos adicionales sobre seguridad física en robótica.
- Caveat para producción: con 0 descargas y 0 likes, el modelo no tiene validación externa; antes de usarlo en un robot real conviene evaluarlo en un entorno controlado y con límites de par y velocidad.
- No hay información sobre frecuencia de control, espacio de acción ni requisitos de calibración de la cámara, que son críticos para reproducir el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nhmacwan/fanpose_part4_50ep_finetune_r1
- Dataset asociado: https://huggingface.co/datasets/nhmacwan/lerobot_fanpose_main_part_4_50ep_finetune_dagger_r1
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
