# YuDinging/FlowPilot

## Resumen

FlowPilot es un modelo world-action para navegación autónoma de UAV (drones) en tiempo real, desarrollado por YuDinging y publicado en Hugging Face bajo licencia Apache 2.0. El modelo combina un enfoque de flow matching con una arquitectura de doble flujo (dual-stream MoT) que modela conjuntamente latentes de vídeo y tokens de acción, lo que le permite predecir tanto el futuro visual como las trayectorias de vuelo a partir de observaciones de profundidad y estado/goal.

La relevancia del modelo radica en su enfoque de "world model" aplicado a robótica aérea: en lugar de una política reactiva clásica, FlowPilot aprende una representación conjunta del entorno y de la dinámica de control, generando waypoints a 30 Hz parametrizados mediante un polinomio de Bernstein de séptimo orden con 8 puntos de control (3 fijos por el estado inicial y 5 predichos por la red), lo que produce 48 waypoints por inferencia.

El repositorio ocupa 4.0 GB e incluye el checkpoint de evaluación de fase 2 (651 MB), un checkpoint opcional de fase 1 (539 MB), estadísticas de normalización y el VAE de profundidad Wan2.2 (unos 2.8 GB) necesario para la evaluación. El modelo está pensado exclusivamente para investigación en simulación (Flightmare) e inferencia a bordo, no para vuelo certificado en entornos safety-critical.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-stream MoT (Mixture of Transformers) con flow matching; modela latentes de vídeo y tokens de acción |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en punto flotante PyTorch, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` / `.pth` (state dict), no safetensors ni GGUF |

## Arquitectura y entrenamiento

FlowPilot emplea una arquitectura de doble flujo basada en Mixture of Transformers (MoT) que procesa en paralelo latentes de vídeo (codificados mediante el VAE de profundidad Wan2.2) y tokens de acción. El paradigma de flow matching se usa para aprender la distribución conjunta de futuros visuales y acciones de control, en lugar de una regresión directa. Las acciones se parametrizan como un polinomio de Bernstein de séptimo orden con 8 puntos de control (3 fijados por el estado inicial y 5 predichos por la red), generando 48 waypoints a 30 Hz.

El entrenamiento se organiza en dos fases: una fase 1 de preentrenamiento de vídeo (checkpoint opcional de 539 MB, no usado en evaluación) y una fase 2 que entrena conjuntamente el modelo vídeo/acción (checkpoint de 651 MB, el usado para control y predicción de vídeo futuro). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de robótica). El entorno de evaluación es Flightmare, un simulador de drones, y la inferencia se realiza a bordo con observaciones de profundidad en escala de grises.

## Capacidades

- Predicción de trayectorias de vuelo para UAV: genera 48 waypoints a 30 Hz a partir del estado actual y el goal.
- Predicción de vídeo futuro: genera fotogramas futuros de profundidad (8 fotogramas a intervalos de 0,2 s, cubriendo 0 a 1,6 s) condicionados por la observación actual.
- Navegación autónoma basada en profundidad: usa mapas de profundidad en escala de grises como entrada visual.
- Modelado conjunto mundo-acción: el mismo modelo sirve tanto para control como para simulación predictiva del entorno.
- Inferencia en tiempo real a bordo (orientada a hardware embarcado en drones).
- No soporta tool calling, function calling, agentes multi-step ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión RGB, audio ni otras capacidades multimodales generales.

## Casos de uso

- Navegación autónoma en simulación: el modelo se integra en Flightmare para recolectar trayectorias y evaluar políticas de vuelo, gracias a su capacidad de generar waypoints a 30 Hz condicionados por profundidad y goal.
- Predicción de vídeo futuro para planificación: los 8 fotogramas de profundidad generados (0 a 1,6 s) permiten anticipar obstáculos y validar la coherencia del world model antes de ejecutar una maniobra.
- Investigación en world models para robótica: sirve como banco de pruebas para estudiar el acoplamiento entre representaciones visuales y acciones motoras mediante flow matching.
- Evaluación de políticas de control en entornos controlados: el script `collect_phase2_trajectory.py` permite generar datasets de estados, goals, waypoints y profundidad para comparar políticas.
- Desarrollo de sistemas de evitación de obstáculos basados en profundidad: el uso exclusivo de mapas de profundidad en escala de grises reduce los requisitos de sensores frente a enfoques RGB.
- Inferencia a bordo en drones experimentales: el checkpoint de 651 MB y el VAE de 2,8 GB son manejables en plataformas con GPU embarcada para experimentos de investigación, no para certificación.
- Reproducción de experimentos académicos: la separación clara entre checkpoint de fase 2, VAE y estadísticas de normalización facilita la reproducibilidad de resultados en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe el protocolo de evaluación en Flightmare (recolección de trayectoria y comparación de vídeo futuro con `comparison.png` de dos filas y nueve columnas), sin cifras numéricas de MMLU, HumanEval, GSM8K ni métricas de control como error de trayectoria o éxito de navegación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint de evaluación pesa 651 MB y el VAE Wan2.2 unos 2,8 GB, por lo que se requiere al menos ~4 GB solo para pesos, más memoria para activaciones y renderizado de Flightmare.
- GPU recomendadas: no especificadas; el contenedor Docker expone todas las GPUs y Flightmare usa renderizado NVIDIA, por lo que se recomienda una GPU NVIDIA dedicada (gama A100, H100 o RTX 4090 para experimentos de investigación).
- Cabe en GPU de consumo: probablemente sí en términos de pesos (RTX 3060 12 GB o superior), aunque no se confirma en la documentación.
- Opciones de despliegue: contenedor Docker propio (`docker/docker.py`), scripts de evaluación en Python/PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el modelo está diseñado para inferencia en tiempo real a bordo, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world-action models para UAV con flow matching). Se podría comparar conceptualmente con políticas de navegación basadas en aprendizaje por refuerzo o con world models de vídeo genéricos, pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas en la documentación.

## Limitaciones y advertencias

- No certificado para vuelo safety-critical: la model card indica explícitamente que los pesos son solo para investigación en simulación e inferencia a bordo experimental.
- Entrada limitada a profundidad en escala de grises: no usa RGB, lo que puede limitar la robustez en escenarios con poca textura o iluminación variable.
- Dependencia del VAE Wan2.2: requiere descargar un componente externo de 2,8 GB del repositorio de Alibaba Wan Team, lo que añade complejidad y dependencia de terceros.
- Evaluación restringida a Flightmare: no hay evidencia de generalización a otros simuladores o al mundo real.
- Sin datos de sesgos, alucinación o multilingüismo: al no ser un modelo de lenguaje, estas categorías no aplican, pero tampoco se documentan sesgos de simulación.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de certificación y de benchmarks dificulta su adopción en producción.
- Riesgo de sobreajuste al simulador: el entrenamiento y evaluación en Flightmare puede no transferir a condiciones reales de vuelo.
- Repositorio con 0 descargas y 2 likes: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/YuDinging/FlowPilot
- Repositorio de código: https://github.com/flyingbitac/FlowPilot
- VAE Wan2.2 (Alibaba Wan Team): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
