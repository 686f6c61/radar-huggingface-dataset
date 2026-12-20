# Tera-Chiang/act-cupstack-widepos

## Resumen

`Tera-Chiang/act-cupstack-widepos` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada en el Hub de Hugging Face dentro del ecosistema LeRobot. El modelo ha sido entrenado sobre el dataset `Tera-Chiang/cupstack-widepos`, presumiblemente una tarea de apilado de vasos con observaciones de posición amplia, y está pensado para controlar un brazo robótico tipo SO100 follower mediante teleoperación aprendida.

ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado y suele lograr tasas de éxito altas en tareas de manipulación con datos de teleoperación. Con 51,67 millones de parámetros y un repositorio de 0,2 GB, es un modelo pequeño orientado a inferencia en tiempo real sobre GPU de consumo o integrada, no un modelo de lenguaje.

Su relevancia radica en que ejemplifica el flujo actual de LeRobot: entrenamiento reproducible con `lerobot-train`, evaluación con `lerobot-record` y pesos en safetensors listos para desplegar en robots de bajo coste. No obstante, es un checkpoint concreto y de nicho (0 descargas, 0 likes en el momento de la consulta), sin benchmarks publicados ni documentación específica de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (típicamente ResNet) con un transformer codificador-decodificador que predice un chunk de acciones futuras a partir de observaciones actuales y un estado latente. La idea central, descrita en el paper arXiv:2304.13705, es predecir varios pasos de acción de forma conjunta para mitigar la varianza de las políticas de imitación y reducir el error de composición.

El entrenamiento se ha realizado con LeRobot sobre el dataset `Tera-Chiang/cupstack-widepos`, que contiene episodios de teleoperación de la tarea de apilado de vasos. No se documentan en la información disponible el número de episodios, el número de tokens o pasos de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF/DPO (no aplica en este tipo de política). Tampoco se detalla la configuración del transformer (capas, dimensiones, tamaño del chunk de acciones).

## Capacidades

- Control robótico por imitación: genera comandos de acción para un brazo manipulador a partir de observaciones visuales y de estado.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de comandos aislados.
- Integración con LeRobot: compatible con `lerobot-train` para reentrenamiento y `lerobot-record` para evaluación en robot real.
- Evaluación con robots SO100 follower: el README muestra un ejemplo de inferencia con `--robot.type=so100_follower`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades multilingües.
- No se documentan capacidades de agentes multi-paso ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Apilado de vasos en laboratorio: el modelo ejecuta la tarea de manipulación para la que fue entrenado (`cupstack-widepos`), sirviendo como referencia reproducible de una política ACT entrenada con LeRobot.
- Evaluación de pipelines de imitación: usar el checkpoint como baseline para comparar configuraciones de entrenamiento (número de episodios, aumentos de datos, variantes de arquitectura) en la misma tarea.
- Prototipado de robots de bajo coste: desplegar sobre un SO100 follower para validar el flujo completo teleoperación → entrenamiento → inferencia sin infraestructura pesada.
- Investigación en action chunking: estudiar el efecto del tamaño del chunk y de la representación de posición amplia (`widepos`) en la tasa de éxito de la tarea.
- Docencia y formación en robótica: ejemplo didáctico de política de imitación con 51,7 M de parámetros y despliegue sencillo en GPU de consumo.
- Integración en cadenas de montaje simples: como componente de control para tareas repetitivas de pick-and-place similares a la de apilado, siempre que el dominio coincida con el dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README no incluye tasas de éxito, curvas de entrenamiento ni comparativas numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (repositorio de 0,2 GB) el modelo cabe holgadamente en GPU de consumo (estimación orientativa por debajo de 1 GB en fp32, sin contar buffers de visión).
- GPU recomendadas: no se especifican; el README usa `--policy.device=cuda` de forma genérica. Por tamaño, cualquier GPU NVIDIA con CUDA es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4090 y similares, así como en GPUs integradas con suficiente memoria.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint concreto ni de comparativas publicadas en la información proporcionada. Como referencia de categoría, ACT se compara habitualmente con políticas de imitación como Diffusion Policy o VQ-BeT, pero no hay números en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tera-Chiang/act-cupstack-widepos | 51.673.736 | no aplica | no disponible | Apache 2.0 | Hugging Face Hub |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face Hub |
| Diffusion Policy | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de nicho: entrenado para una tarea concreta (`cupstack-widepos`); no generaliza a otras tareas ni objetos sin reentrenamiento.
- Sin métricas publicadas: no hay tasas de éxito ni curvas que permitan evaluar su calidad real.
- Sesgos: no disponibles; al ser una política de imitación, hereda los sesgos y limitaciones de los datos de teleoperación (posiciones, iluminación, fondo, morfología del robot).
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas fuera de distribución.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del dataset asociado.
- Caveats para producción: 0 descargas y 0 likes en el momento de la consulta; el repositorio se actualizó por última vez el 2026-12-20 y no hay evidencia de mantenimiento. Verificar compatibilidad de la versión de LeRobot antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Tera-Chiang/act-cupstack-widepos
- Dataset: https://huggingface.co/datasets/Tera-Chiang/cupstack-widepos
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
