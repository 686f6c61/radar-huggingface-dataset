# Tayhill1/visual-dqn

## Resumen

Visual DQN es un agente de aprendizaje por refuerzo profundo entrenado con Stable-Baselines3 sobre el entorno SpaceInvadersNoFrameskip-v4 de Atari. Lo publica el usuario Tayhill1 como experimento local del curso de deep RL (Unit 3) de Hugging Face, y no es un modelo de lenguaje: es una red neuronal convolucional que aprende a jugar a Space Invaders a partir de observaciones visuales en escala de grises de 84 píxeles apiladas en grupos de cuatro frames.

El modelo resuelve una tarea concreta de control a partir de píxeles: mapear el estado visual del juego a una de las acciones disponibles para maximizar la recompensa acumulada. Con 1.687.206 parámetros, es un artefacto pequeño, pensado para verificación local y reproducción de resultados, no para despliegue en producción. La arquitectura es una DQN clásica con una red convolucional de entrada que procesa el stack de cuatro observaciones de 84x84.

Su relevancia es principalmente didáctica y de referencia: sirve como ejemplo reproducible de un pipeline DQN completo con cuantización de recompensas, límites por vida y una política greedy evaluada sobre 100 episodios. El autor declara una recompensa media de 802,10 con desviación estándar poblacional de 187,64, aunque advierte que los pesos publicados corresponden al paso 750.000 y no necesariamente al snapshot seleccionado en la revisión de 4 millones de decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DQN con red convolucional (entrada de 4 observaciones de 84x84 en escala de grises) |
| Parametros totales | 1.687.206 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; usa stack de 4 frames) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (red online de inferencia) y archivo SB3 para compatibilidad |

## Arquitectura y entrenamiento

La política es una DQN estándar implementada con Stable-Baselines3. La entrada es un stack de cuatro observaciones de 84 píxeles en escala de grises, procesadas por capas convolucionales hasta una cabeza de valores Q sobre el espacio de acciones del entorno. El entrenamiento usó un buffer de replay de 100.000 transiciones, una actualización muestreada cada cuatro pasos tras el warm-up y un optimizador CUDA de forma fija. Se aplicó recorte de recompensas y límites por vida durante el aprendizaje, mientras que la evaluación conservó las recompensas sin modificar y los episodios completos.

El autor indica que el entrenamiento se interrumpió tras la validación de 4,25 millones de decisiones, aunque el archivo ya había sido seleccionado y congelado en la revisión de 4 millones. Los pesos publicados provienen del paso 750.000, y la validación usó los mismos 12 episodios cada 250.000 decisiones, maximizando la diferencia entre media y desviación estándar. El experimento tiene una sola semilla de entrenamiento, por lo que no establece con qué frecuencia una ejecución nueva aprendería esta política. El paquete incluye métricas, parámetros, el digest del archivo seleccionado y una prueba de paridad de red con 64 entradas; no se distribuyen datos del emulador, imágenes de episodios, trazas de acciones ni estado privado de reinicio.

## Capacidades

- Control a partir de píxeles en el entorno SpaceInvadersNoFrameskip-v4: selecciona acciones greedy a partir del stack de cuatro observaciones.
- Aprendizaje por refuerzo profundo con DQN: estima valores Q para las acciones del entorno.
- Inferencia directa desde `model.safetensors` sin necesidad del entrenador original ni de CUDA.
- Verificación local mediante `visual_policy.py`, que compara retornos y duraciones sobre semillas concretas.
- Compatibilidad con el ecosistema Stable-Baselines3 a través del archivo SB3 incluido.
- No soporta tool calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modos de razonamiento: su alcance se limita a la tarea de Atari para la que fue entrenado.

## Casos de uso

- Reproducción de experimentos docentes: sirve para verificar el pipeline de la Unit 3 del curso de deep RL de Hugging Face, ejecutando `visual_policy.py --episodes 2` en un entorno limpio con Python 3.12 y las dependencias de `requirements.txt`.
- Referencia de implementación DQN: útil como ejemplo funcional de recorte de recompensas, límites por vida, buffer de replay y evaluación greedy sobre episodios completos.
- Pruebas de paridad de red: el paquete incluye una prueba de paridad de 64 entradas que permite comprobar que la carga de pesos safetensors produce las mismas salidas que el checkpoint original.
- Comparación de políticas en Atari: el agente puede usarse como línea base para contrastar variantes de DQN o de preprocesado de observaciones en Space Invaders.
- Validación de herramientas de inferencia: al ser un modelo pequeño con pesos safetensors, sirve para probar cargadores, verificación de digests y scripts de evaluación sin depender de GPU.
- Material de auditoría de artefactos RL: el autor documenta digest del archivo, métricas e historial, lo que permite estudiar prácticas de trazabilidad en modelos de refuerzo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| DQN on SpaceInvadersNoFrameskip-v4 | Mean reward | 802,10 +/- 187,64 (no verificado) |

Los datos proceden del model-index declarado por el autor. La evaluación se realizó sobre 100 episodios completos nuevos con política greedy sin suavizado, en CPU y tras recargar el snapshot. La diferencia indicada respecto a la referencia es de 614,46. El autor señala que la prueba parte de la semilla 319748, que hay 4 retornos de test distintos registrados y que las puntuaciones duplicadas y la dinámica compartida pueden hacer que el panel sea menos variado de lo que su longitud sugiere. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1,69 millones de parámetros en safetensors el modelo ocupa unos pocos megabytes y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; la evaluación documentada se ejecutó en CPU. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo sin problema.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos cientos de MB de memoria libre, e incluso en CPU.
- Opciones de despliegue: script propio `visual_policy.py` con PyTorch y Stable-Baselines3; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La inferencia es por paso de entorno y depende del emulador de Atari, no del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visual DQN (Tayhill1) | 1.687.206 | stack de 4 frames de 84x84 | 802,10 +/- 187,64 en SpaceInvadersNoFrameskip-v4 | no disponible | Hugging Face |
| DQN de referencia del curso de deep RL (Unit 3) | no disponible | stack de 4 frames de 84x84 | no disponible | no disponible | material del curso |
| Otras DQN de Stable-Baselines3 en Atari | variable | stack de 4 frames | no disponible | según autor | Hugging Face |

No se dispone de datos comparativos verificados de otros modelos en la información proporcionada; las alternativas citadas son referencias genéricas de la misma categoría y no se han contrastado sus resultados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo en Space Invaders, la política está especializada en esa dinámica y no generaliza a otros entornos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede tomar decisiones subóptimas fuera de la distribución de estados vista en entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el alcance es un único entorno de Atari con observaciones de 84x84 y stack de cuatro frames.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; el autor pide revisar los términos aplicables y la atribución antes de redistribuir.
- Una sola semilla de entrenamiento: no se puede establecer la robustez del aprendizaje entre ejecuciones distintas.
- Los pesos publicados corresponden al paso 750.000 y no coinciden necesariamente con el snapshot seleccionado en la revisión de 4 millones de decisiones.
- El resultado de 802,10 no está verificado y el propio autor indica que el panel de test puede ser menos variado de lo que sugiere su longitud.
- Solo se distribuye la red online de inferencia en safetensors; no hay datos del emulador, imágenes, trazas ni estado de reinicio, lo que limita la reproducibilidad completa.
- Cargar checkpoints serializados solo desde fuentes de confianza, según advierte el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/visual-dqn
- Curso de deep RL, Unit 3 (hands-on): https://huggingface.co/learn/deep-rl-course/unit3/hands-on
