# wolfL/bimanual_reward_classifier

## Resumen

`wolfL/bimanual_reward_classifier` es un clasificador de recompensa (reward classifier) para robótica, entrenado y publicado con la librería LeRobot de Hugging Face. Se trata de una red neuronal convolucional ligera (CNN) que puntúa observaciones o trayectorias para estimar el éxito de una tarea, proporcionando una señal de recompensa aprendida o una evaluación offline cuando no existe una recompensa explícita.

El modelo está orientado a tareas bimanuales, según indica su nombre y el dataset de entrenamiento referenciado (`wolfL/bimanual_classifier`). Con 8.448.065 parámetros, es un modelo pequeño pensado para ejecutarse en el bucle de entrenamiento o evaluación de políticas robóticas, no para generación de texto ni tareas de lenguaje.

Su relevancia radica en que permite construir pipelines de aprendizaje por refuerzo o evaluación de políticas en robótica sin necesidad de definir funciones de recompensa manuales, integrándose directamente en el ecosistema LeRobot. La ficha se publica con metadatos muy escasos: sin licencia declarada, sin idiomas y sin métricas de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) |
| Parametros totales | 8.448.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | wolfL/bimanual_classifier |
| Tamano del repositorio | 0.0 GB (metadato del Hub) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card describe el modelo como una red neuronal ligera que puntúa observaciones o trayectorias para determinar el éxito de una tarea. Los tags del Hub confirman arquitectura CNN, aunque no se detalla el número de capas, los canales, la resolución de entrada ni el tipo de observaciones (imágenes, estados proprioceptivos, etc.).

El entrenamiento se realizó con LeRobot mediante el comando `lerobot-train` con `--reward_model.type=reward_classifier`, usando el dataset `wolfL/bimanual_classifier`. No se especifica el número de tokens, episodios, trayectorias ni si hubo fases de ajuste adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal u otras; el modelo es un clasificador de recompensa estándar dentro del framework LeRobot.

## Capacidades

- Clasificación de éxito/fracaso de tareas robóticas a partir de observaciones o trayectorias.
- Generación de señal de recompensa aprendida para entrenamiento por refuerzo o evaluación offline de políticas.
- Integración nativa con LeRobot mediante `make_reward_model` y `compute_reward`.
- Entrenamiento reproducible desde cero con `lerobot-train`.
- Orientado a tareas bimanuales (según nombre y dataset).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación offline de políticas robóticas: el modelo puntúa trayectorias grabadas del dataset `wolfL/bimanual_classifier` para estimar la tasa de éxito sin necesidad de ejecutar la política en el robot real.
- Aprendizaje por refuerzo con recompensa aprendida: se usa `compute_reward` sobre lotes de observaciones para generar la señal de recompensa en el bucle de entrenamiento de una política bimanual.
- Filtrado de datos de demostración: clasificar episodios exitosos y fallidos en un dataset de teleoperación para depurar el conjunto de entrenamiento antes de imitar políticas.
- Detección de fallos en producción: monitorizar observaciones en tiempo real y activar alertas o paradas cuando el clasificador puntúa una tarea como fallida.
- Reentrenamiento rápido por tarea: al ser un modelo de 8,4 M de parámetros, se puede reentrenar con `lerobot-train` sobre un dataset específico de una nueva tarea bimanual en pocas horas en una GPU de consumo.
- Comparación de políticas: usar la recompensa aprendida como métrica común para comparar distintas políticas entrenadas sobre el mismo conjunto de tareas.
- Anotación automática de recompensas: generar etiquetas de éxito para nuevos episodios y alimentar iterativamente el dataset de entrenamiento del propio clasificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 8,4 M de parámetros en safetensors, el peso en precisión completa ocupa aproximadamente 34 MB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con unos pocos GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot.rewards.make_reward_model`), con soporte de dispositivo `cuda` según el comando de entrenamiento documentado. No se documentan exportaciones a GGUF, ONNX, vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Otros clasificadores de recompensa del ecosistema LeRobot podrían ser alternativas, pero no se han identificado en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wolfL/bimanual_reward_classifier | 8.448.065 | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas: no hay benchmarks ni tasas de acierto que permitan evaluar su fiabilidad antes de desplegarlo.
- Sesgos conocidos: no disponibles; al entrenarse sobre un único dataset (`wolfL/bimanual_classifier`), es probable que generalice mal fuera de la distribución de esa tarea y ese entorno.
- Riesgo de falsos positivos/negativos en la señal de recompensa: un clasificador aprendido puede recompensar comportamientos no deseados si el dataset de entrenamiento contiene etiquetas ruidosas.
- Sin información sobre el tipo de observaciones de entrada (imágenes, estados, etc.), lo que dificulta su reutilización fuera del pipeline LeRobot.
- Modelo de robótica, no de lenguaje: no debe emplearse para tareas de texto, código o razonamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Metadato de tamaño del repositorio en 0.0 GB, posiblemente incompleto; conviene verificar los archivos reales antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/wolfL/bimanual_reward_classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_classifier
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
