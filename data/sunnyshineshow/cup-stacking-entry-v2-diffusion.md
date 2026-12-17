# Sunnyshineshow/cup-stacking-entry-v2-diffusion

## Resumen

`cup-stacking-entry-v2-diffusion` es una política de control visuomotor entrenada con Diffusion Policy y publicada en Hugging Face por el usuario Sunnyshineshow dentro del ecosistema LeRobot. No es un modelo de lenguaje: es un checkpoint de robótica que, a partir de observaciones visuales y del estado del robot, genera trayectorias de acción multimodales y suaves para una tarea de apilamiento de vasos (cup stacking). La arquitectura sigue el enfoque Diffusion Policy descrito en el artículo arXiv:2303.04137, que modela el control como un proceso generativo de difusión sobre secuencias de acciones.

El modelo se ha entrenado sobre el dataset `Sunnyshineshow/cup-stacking-entry-v2` y se distribuye en formato safetensors con licencia Apache 2.0. Los metadatos del Hub indican 266.802.560 parámetros totales y un tamaño de repositorio de 1,1 GB, coherente con un modelo de difusión con codificadores visuales y una red de predicción de ruido de tamaño medio. El pipeline declarado es `robotics` y la librería asociada es `lerobot`.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de una política de imitación para manipulación con contacto, y permite a desarrolladores de robótica evaluar el flujo completo de LeRobot (entrenamiento con `lerobot-train` y evaluación con `lerobot-record`) sobre una tarea concreta. No hay descargas ni likes registrados, y el modelo se creó en diciembre de 2026, por lo que debe considerarse un checkpoint experimental de un autor individual más que un artefacto con validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementado en LeRobot |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint implementa Diffusion Policy, un enfoque que trata el control visuomotor como un proceso generativo de difusión. En lugar de predecir una acción única de forma determinista, el modelo aprende a denoizar trayectorias de acción de varios pasos condicionadas por las observaciones (imágenes de cámara y estado propioceptivo del robot). Este diseño produce trayectorias multimodales y suaves, lo que resulta especialmente adecuado para tareas de manipulación con contacto físico, como apilar vasos.

El entrenamiento se ha realizado con LeRobot sobre el dataset `Sunnyshineshow/cup-stacking-entry-v2`, mediante demostraciones de imitación. La model card no detalla el número de episodios, la composición del dataset, la resolución de las cámaras ni si hubo aumentos de datos o fases de ajuste fino. Tampoco se especifica la variante exacta de Diffusion Policy (por ejemplo, CNN o transformer como backbone de la red de ruido) ni el número de pasos de difusión en inferencia. La referencia técnica del método es el artículo arXiv:2303.04137.

## Capacidades

- Generación de trayectorias de acción multimodales para control robótico, condicionadas por observaciones visuales y de estado.
- Ejecución de una tarea de manipulación concreta: apilamiento de vasos (cup stacking).
- Control visuomotor de varios pasos con salidas suaves, adecuado para contacto físico.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- Compatible con robots del ecosistema LeRobot, como el `so100_follower` citado en la model card.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación de políticas de imitación en laboratorio: cargar el checkpoint con `lerobot-record` sobre un robot `so100_follower` y medir la tasa de éxito en episodios de apilamiento de vasos, usando el prefijo `eval_` en el repositorio de evaluación.
- Reproducción de experimentos de Diffusion Policy: servir como referencia reproducible para comparar el rendimiento de políticas de difusión frente a políticas deterministas (por ejemplo, ACT) en una tarea de manipulación con contacto.
- Base para ajuste fino en tareas similares: reentrenar o adaptar el checkpoint a variantes de la tarea (distintos tamaños de vaso, posiciones iniciales) partiendo de los pesos publicados.
- Docencia y formación en robótica de imitación: ilustrar el ciclo completo de un proyecto LeRobot, desde el dataset hasta la inferencia en hardware real.
- Integración en pipelines de investigación de manipulación: usar el modelo como línea base en estudios sobre multimodalidad de trayectorias y suavidad de acciones en tareas de contacto.
- Pruebas de despliegue en robot de bajo coste: validar el flujo de inferencia en un brazo tipo SO-100 antes de escalar a plataformas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 266,8 millones de parámetros en safetensors (1,1 GB de repositorio), la inferencia en precisión completa requiere del orden de 1 a 2 GB de VRAM, más el coste de los codificadores visuales y del bucle de difusión.
- GPU recomendadas: no especificadas por el autor; el ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`. Cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-record` para evaluación e inferencia), con soporte de checkpoints locales o del Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup-stacking-entry-v2-diffusion | 266,8 M | no aplica | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Políticas ACT en LeRobot | no disponible | no aplica | no disponible | según checkpoint | Hub de LeRobot |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | según checkpoint | Hub de LeRobot |

No se dispone de datos comparativos publicados en la información proporcionada. Las alternativas de la misma categoría (políticas de imitación para manipulación en LeRobot, como ACT o variantes de Diffusion Policy) no tienen métricas comparables en este contexto.

## Limitaciones y advertencias

- Modelo experimental de un autor individual, con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de robustez en producción.
- Entrenado para una única tarea (apilamiento de vasos) y un dataset concreto; no se espera generalización a otras tareas sin reentrenamiento.
- No se documentan el número de episodios de entrenamiento, la composición del dataset ni las condiciones de captura, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de sobreajuste al entorno de demostración (iluminación, posición de cámara, tipo de vaso) no cuantificado.
- La model card incluye un ejemplo de entrenamiento con `--policy.type=act`, que no coincide con el tipo `diffusion` del checkpoint; debe revisarse la configuración antes de reentrenar.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- No aplica a tareas de lenguaje, visión general ni agentes conversacionales; cualquier uso fuera de control robótico carece de sentido.

## Enlaces

- Hugging Face: https://huggingface.co/Sunnyshineshow/cup-stacking-entry-v2-diffusion
- Dataset: https://huggingface.co/datasets/Sunnyshineshow/cup-stacking-entry-v2
- Artículo Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
