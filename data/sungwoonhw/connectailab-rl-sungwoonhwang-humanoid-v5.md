# SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v5

## Resumen

connectailab-rl-SUNGWOONHWANG-humanoid-v5 es un modelo de aprendizaje por refuerzo (RL) entrenado con PPO sobre el entorno MuJoCo `Humanoid-v5` de Gymnasium. No es un modelo de lenguaje: es una política neuronal que controla un humanoide simulado de 17 articulaciones a partir de observaciones de 348 dimensiones, produciendo comandos de par continuo. Lo desarrolla SUNGWOON HWANG en el marco del programa educativo Connect AI Lab, y se publica como checkpoint de Stable-Baselines3.

El interés técnico está en su receta de entrenamiento: una currícula de seis fases (2,5 millones de pasos en total aproximado entre fases de 1M, 1M, 500K, 1M, 1M y 500K) que empieza bloqueando la parte superior del cuerpo para forzar un patrón de marcha con la cadera y las piernas, y termina con un ajuste fino sobre datos de captura de movimiento (MoCap) humano. El autor reporta una recompensa de evaluación máxima de 3.251,60 puntos, un desplazamiento máximo de 3,63 m por episodio y una velocidad punta de 2,26 m/s.

Es relevante ahora como ejemplo reproducible de cómo una currícula progresiva más un ajuste fino biomimético mejora sustancialmente sobre el PPO estándar en control continuo de locomoción, un dominio donde la exploración ingenua suele estancarse. No obstante, se trata de un artefacto educativo con 65 descargas, sin licencia declarada y sin benchmarks frente a políticas de referencia publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de política y valor (actor-crítico) con capas 512 x 512 y activación Tanh, entrenada con PPO (Stable-Baselines3) |
| Parametros totales | no disponible (red 512x512 sobre 348 entradas y 17 salidas; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de RL markoviana; observación de 348 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (pesos de PyTorch; no se documentan conversiones a GGUF u ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de Stable-Baselines3 (PyTorch, `.zip` del modelo PPO); el repositorio ocupa 0.0 GB según Hugging Face |

## Arquitectura y entrenamiento

La política es una red neuronal densa de dos capas de 512 unidades con Tanh, con cabezas separadas de política y valor en un esquema actor-crítico. El algoritmo es PPO con `clip_range` 0.2, `n_steps` 1024, `batch_size` 256, 10 épocas por actualización, coeficiente de entropía 0,0004 y 16 entornos paralelos mediante `SubprocVecEnv`. El entorno es `Humanoid-v5` de Gymnasium sobre MuJoCo, con observaciones de 348 dimensiones y 17 acciones de par continuo.

El entrenamiento se organiza en seis fases. En la fase 1 (1M pasos) se bloquea la parte superior del cuerpo (`lock_upper_body=True`) para impedir que el balanceo de brazos compense la inestabilidad y forzar un patrón de zancada basado en cadera y rodillas. La fase 2 (1M pasos) libera las 17 articulaciones e induce el contrabalanceo brazo-pierna. La fase 3 (500K pasos) estabiliza el momento angular entre tronco y piernas. La fase 4 (1M pasos) relaja el criterio de terminación hasta un margen biomecánico de 26 grados para aprender recuperación dinámica. La fase 5 (1M pasos) acelera hasta 1,5 m/s de velocidad objetivo. La fase 6 (500K pasos) hace ajuste fino con recompensa de seguimiento de MoCap (`+3,0 * r_mocap`), frecuencia de zancada de 1,0 Hz y tasa de aprendizaje de 8,0e-5 con decaimiento lineal, partiendo del cerebro de la fase 5.

## Capacidades

- Control continuo de locomoción bípeda en MuJoCo `Humanoid-v5`: genera pares articulares para las 17 articulaciones a partir de observaciones de 348 dimensiones.
- Marcha dinámica hacia delante con velocidad objetivo de 1,3 m/s y picos registrados de 2,26 m/s.
- Contrabalanceo brazo-pierna coordinado tras la fase 2 de la currícula.
- Recuperación dinámica ante perturbaciones dentro de un margen de inclinación de 26 grados (fase 4).
- Seguimiento de trayectorias biomecánicas humanas gracias al ajuste fino con MoCap (fase 6).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, agentes basados en lenguaje, visión, audio ni capacidades multilingües: es exclusivamente una política de control motor.

## Casos de uso

- Investigación en locomoción bípeda simulada: servir de línea base reproducible para comparar currículas de entrenamiento PPO sobre `Humanoid-v5`, dado que el autor documenta fases, hiperparámetros y curvas de aprendizaje.
- Docencia de aprendizaje por refuerzo: el modelo ilustra de forma concreta el efecto del bloqueo de articulaciones y del ajuste fino con recompensas auxiliares, útil en cursos de RL aplicado como el de Connect AI Lab.
- Estudio de imitación biomecánica: la fase 6 permite analizar cómo una recompensa de seguimiento de MoCap modifica la cinemática de la marcha sin degradar la estabilidad, un patrón trasladable a otros entornos de control.
- Pruebas de recuperación ante perturbaciones: el margen de 26 grados y la recuperación dinámica lo hacen adecuado para experimentos de robustez con fuerzas externas en simulación.
- Generación de datos sintéticos de marcha: las trayectorias resultantes pueden alimentar pipelines de aprendizaje por imitación o de análisis cinemático en robótica.
- Prototipado de controladores para robótica humanoide: aunque entrenado en MuJoCo, el diseño de recompensas y la currícula sirven de referencia para transferir políticas a plataformas físicas con ajuste sim-a-real.
- Visualización y divulgación: el repositorio incluye un vídeo de repetición (`replay.mp4`) que facilita demostraciones del comportamiento aprendido.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de evaluación del propio entorno, no comparaciones con otros modelos:

| Metrica | Valor reportado |
|---|---|
| Recompensa de evaluación máxima | 3.251,60 |
| Distancia máxima por episodio | 3,63 m (frente a 2,04 m del mejor anterior, +78%) |
| Pasos de supervivencia medios por episodio | 357,0 (aprox. 7,5-8 s) |
| Velocidad punta | 2,26 m/s |
| Longitud máxima de zancada | 50,9 cm |
| Ángulo de la columna superior | 9,43 grados |
| Anchura de zancada de pelvis | 21,6 cm |

No se han publicado resultados de benchmarks frente a políticas de referencia (por ejemplo, PPO estándar de Stable-Baselines3 o implementaciones de RLlib) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB; la red 512x512 sobre 348 entradas ocupa unos pocos megabytes en FP32.
- GPU recomendadas: cualquiera con soporte CUDA es suficiente; una RTX 3060 o superior basta para inferencia y para réplicas de entrenamiento a pequeña escala.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia individual.
- Opciones de despliegue: Stable-Baselines3 (`PPO.load`) sobre Python, con MuJoCo y Gymnasium como dependencias; exportación a ONNX o TorchScript posible pero no documentada por el autor.
- Latencia y throughput estimados: no disponibles; al tratarse de una política de control a frecuencia de simulación, la latencia vendrá dominada por el paso de MuJoCo más que por la red.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-SUNGWOONHWANG-humanoid-v5 | PPO + currícula + MoCap | MuJoCo Humanoid-v5 | 3.251,60 | no disponible | Hugging Face |
| PPO de referencia de Stable-Baselines3 (RL Zoo) | PPO estándar | MuJoCo Humanoid-v5 | no disponible en esta ficha | MIT (SB3) | GitHub |
| Políticas de referencia de MuJoCo Gymnasium | PPO/SAC de referencia | MuJoCo Humanoid-v5 | no disponible en esta ficha | MIT | Repositorio oficial |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; las cifras del autor no son directamente comparables con las de otros repositorios sin verificar la misma configuración de evaluación.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal: no procesa texto, imágenes ni audio, y no admite tool calling ni razonamiento simbólico.
- Entrenado exclusivamente en `Humanoid-v5` de MuJoCo; no hay evidencia de transferencia a hardware físico ni a otros entornos.
- Las métricas son autoinformadas por el autor y no han sido replicadas de forma independiente; la recompensa de 3.251,60 depende de la configuración de evaluación concreta.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Repositorio con 65 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni soporte.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero la política hereda los sesgos del dataset de MoCap empleado en la fase 6, que no se especifica.
- Riesgo de sobreajuste a la recompensa de seguimiento de MoCap: el comportamiento puede ser menos robusto ante condiciones no vistas (terrenos irregulares, empujes fuertes) que las evaluadas.
- El repositorio aparece con tamaño de 0.0 GB en Hugging Face, lo que puede indicar que los pesos no están subidos o que el tamaño es inferior a la unidad de redondeo; conviene verificar los archivos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v5
- Vídeo de repetición de la marcha: https://huggingface.co/SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v5/resolve/main/replay.mp4
- Curva de aprendizaje: https://huggingface.co/SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v5/resolve/main/learning_curve.png
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium (entorno Humanoid-v5): https://gymnasium.farama.org/environments/mujoco/humanoid/
- MuJoCo: https://mujoco.org/
