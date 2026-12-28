# rahulcva111/crazyflie-ppo

## Resumen

`rahulcva111/crazyflie-ppo` es un repositorio de Hugging Face que agrupa checkpoints de políticas PPO (Proximal Policy Optimization) para navegación y evitación de obstáculos con un dron Crazyflie 2, entrenadas en el simulador MJLab. No es un modelo de lenguaje: es un artefacto de aprendizaje por refuerzo que contiene pesos de controladores entrenados para alcanzar una pose objetivo (X, Y, Z y yaw) esquivando una pared, junto con el código del simulador, la normalización de observaciones y la lógica de evaluación.

El proyecto compara dos enfoques: una política **Direct** (checkpoint 149), que actúa directamente sobre el espacio de acción, y una política **Residual** (checkpoint 6998), que corrige la salida de un controlador PD subyacente. El repositorio incluye un evaluador emparejado que ejecuta 64 episodios por controlador en los niveles 1, 3 y 10, y scripts de verificación de integridad mediante SHA-256.

Su relevancia es limitada fuera del ámbito de la robótica y el control: es un experimento de investigación reproducible sobre control de bajo nivel en simulación, con un repositorio de 0,2 GB, cero descargas y cero likes en el momento de la consulta. La documentación advierte explícitamente de que las pruebas solo cubren simulación y no establecen aptitud para vuelo en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de aprendizaje por refuerzo PPO; no se especifica si es MLP, red recurrente u otra) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; observaciones de entorno, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch; no se mencionan formatos cuantizados) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de PyTorch (según el flujo de instalación con `torch==2.8.0` y `rsl-rl-lib==5.4.2`) |

Otros datos técnicos del repositorio: tamaño de 0,2 GB, creado el 2026-12-17 y actualizado el 2026-12-28. La model card menciona entornos Python 3.12, CUDA 12.8, GPU NVIDIA y librerías de sistema EGL, OpenGL, GLib y OpenMP.

## Arquitectura y entrenamiento

La documentación describe un entrenamiento con PPO en MJLab 1.6.0 sobre la tarea `Mjlab-Navigation-Obstacle-Crazyflie`. El entorno pide al agente alcanzar una pose objetivo en X, Y, Z y yaw evitando una pared de geometría fija durante la ejecución (0,20 × 1,20 × 1,50 m en la configuración de demostración). El episodio termina por éxito (mantenerse a menos de 20 cm en XYZ y 10° en yaw durante un segundo, con velocidad lineal inferior a 0,22 m/s y angular inferior a 0,30 rad/s), por violación de la distancia de seguridad con la pared, por salir de límites, por altitud fuera del rango de 0,25 a 3,5 m, por inclinación insegura o al agotar 18 segundos.

El entrenamiento se organiza en torno a dos variantes. La política **Direct** aprende la acción completa; la política **Residual** aprende una corrección sobre un controlador subyacente, de modo que necesita que dicho controlador esté presente en la inferencia. La configuración de ejemplo usa 4.096 entornos paralelos, un presupuesto de 250 actualizaciones y semilla 42 para entrenamiento desde inicialización, y un smoke test con 8 entornos y 2 iteraciones PPO. El modo de prueba de reanudación repite la evaluación y reanuda el checkpoint Residual 6998 durante dos actualizaciones con 4.096 entornos paralelos.

No se detalla en la información disponible la arquitectura concreta de la red (capas, tamaño, funciones de activación), el volumen total de pasos de entrenamiento ni el diseño de la función de recompensa.

## Capacidades

- Control de navegación de un dron Crazyflie simulado hacia una pose objetivo XYZ + yaw.
- Evitación de obstáculos: una pared de geometría configurable en X, Y y altura.
- Dos modos de control comparables: política directa y política residual sobre controlador PD.
- Evaluación emparejada de 64 episodios por controlador en los niveles 1, 3 y 10, con generación de CSV de resumen, ficheros de episodios y gráficas de trayectoria.
- Exportación de animación 3D, CSV de trayectoria y JSON de métricas desde la interfaz Gradio del proyecto original.
- Verificación de integridad de pesos mediante SHA-256 antes de la inferencia.
- Ejecución en GPU NVIDIA con CUDA 12.8 y también en CPU mediante `--device cpu` en el evaluador emparejado.
- No es un modelo de lenguaje: no tiene generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- **Comparación reproducible de esquemas de control**: usar el evaluador emparejado para medir la tasa de éxito, el tiempo hasta el objetivo y las violaciones de seguridad de la política directa frente a la residual en los niveles 1, 3 y 10, con los mismos conjuntos de escenas.
- **Investigación en políticas residuales**: emplear el checkpoint Residual 6998 como base para estudiar cómo una corrección aprendida sobre un PD reduce el esfuerzo de diseño del controlador clásico en tareas con obstáculos.
- **Validación de pipelines de entrenamiento por refuerzo**: ejecutar `check.py --resume-test` para comprobar que el ciclo de reanudación con 4.096 entornos paralelos avanza correctamente el checkpoint antes de lanzar experimentos nuevos.
- **Punto de partida para entrenamiento propio**: lanzar `train Mjlab-Navigation-Obstacle-Crazyflie` con un directorio de logs nuevo y un presupuesto de iteraciones propio, cambiando el seed o la geometría de la pared para obtener una política especializada.
- **Generación de material didáctico sobre RL para robótica**: reproducir el episodio de demostración (inicio en 0, 0, 1 m con yaw 0°, objetivo en 3, 0, 1.8 m con yaw 90°, pared en 1.5, 0, 0.75 m) y exportar la animación 3D y las gráficas para ilustrar el comportamiento de una política PPO.
- **Integración en un bucle de simulación a mayor escala**: usar los scripts de evaluación para ejecutar barridos de altitudes objetivo y ángulos de yaw dentro del rango permitido (0,25 a 3,5 m) y detectar regímenes donde la política falla.
- **Preparación de pruebas en hardware real**: aunque no demuestra aptitud de vuelo, el repositorio sirve como referencia de observaciones, normalización y umbrales de seguridad (velocidad, inclinación, distancia a pared) que deben replicarse antes de cualquier experimento físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la comparación CUDA ejecuta 64 episodios por controlador en cada uno de los niveles 1, 3 y 10, y que los resultados se consultan en `evaluation/summary.csv`, sin incluir cifras concretas en el texto.

## Requisitos de hardware

- GPU NVIDIA con driver compatible con CUDA 12.8; el flujo de instalación fija `torch==2.8.0` y `torchvision==0.23.0` desde el índice cu128.
- La model card sugiere una GPU dedicada de tipo L4 o A10G para el entrenamiento completo en un Docker Space; el smoke test funciona en CPU Basic.
- El evaluador emparejado admite ejecución en CPU con `--device cpu`, una vez restaurados los checkpoints de confianza.
- El entrenamiento de referencia emplea 4.096 entornos paralelos; el smoke test, 8 entornos y 2 iteraciones PPO.
- Requiere Python 3.12 y las librerías de sistema Git, EGL, OpenGL, GLib y OpenMP.
- Dependencias Python: `huggingface_hub`, `uv`, `rsl-rl-lib==5.4.2` y el paquete del propio proyecto.
- VRAM estimada, latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otras políticas de navegación para Crazyflie ni a checkpoints comparables en MJLab u otros simuladores.

## Limitaciones y advertencias

- Las comprobaciones solo ejercitan el simulador; la propia model card advierte de que no establecen aptitud de vuelo en hardware físico.
- La política residual depende del controlador subyacente; usarla sin él invalida las observaciones y la acción resultante.
- La geometría de la pared es fija dentro de cada ejecución; cambiar altura o posición exige otra ejecución o una repetición en un conjunto reservado.
- La licencia no está declarada en la ficha de Hugging Face, por lo que no puede asumirse ningún uso comercial.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-17, por lo que no existe validación externa de la comunidad.
- La documentación recomienda cargar solo checkpoints de confianza y separar entornos virtuales porque ambos proyectos instalan el mismo paquete Python.
- Algunos scripts históricos pueden lanzar trabajos de pago o subir resultados; deben revisarse antes de ejecutarse.
- Las figuras históricas solo deben compararse entre conjuntos de escenas equivalentes.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no se trata de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rahulcva111/crazyflie-ppo
- Documentación de Docker Spaces: https://huggingface.co/docs/hub/spaces-sdks-docker
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Hardware para Spaces: https://huggingface.co/docs/hub/spaces-gpus
- Crear un Space: https://huggingface.co/new-space
- Índice de PyTorch con CUDA 12.8: https://download.pytorch.org/whl/cu128
