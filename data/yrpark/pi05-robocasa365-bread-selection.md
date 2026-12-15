# yrpark/pi05-robocasa365-bread-selection

## Resumen

`pi05-robocasa365-bread-selection` es un modelo de política robótica (vision-language-action) derivado de pi0.5 (openpi) y ajustado mediante LoRA sobre una tarea concreta de RoboCasa365: `BreadSelection`. Lo publica el usuario `yrpark` en Hugging Face y se inicializa desde `pi05_base`, combinando un backbone Gemma 2B con un experto de acciones de 300M parámetros. El modelo toma observaciones multimodales (vista cenital izquierda, cámara en muñeca y vista cenital derecha), un estado de 16 dimensiones y una descripción textual de la tarea para emitir acciones robóticas de 12 dimensiones (rellenadas a 32) con un horizonte de 50 pasos.

Es relevante porque ilustra el patrón actual de adaptación eficiente de modelos fundacionales de robótica a tareas específicas: en lugar de entrenar desde cero, se aplica LoRA sobre un modelo base preentrenado y se ajusta con 503 episodios de demostraciones en formato LeRobot v2.1. El repositorio ocupa 6,3 GB e incluye los pesos finales (paso 19999) junto con las estadísticas de normalización de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5): backbone Gemma 2B con LoRA + experto de acciones de 300M |
| Parametros totales | No disponible (backbone de 2B + 300M de experto; el ajuste LoRA añade parámetros adicionales no cuantificados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en el formato nativo de openpi) |
| Idiomas soportados | No disponible (entrada textual en inglés como prompt de tarea) |
| Licencia | No disponible |
| Formato de pesos | Formato nativo de openpi (`19999/params` + `19999/assets` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un backbone de lenguaje/visión Gemma 2B adaptado con LoRA y acoplado a un experto de acciones de 300M parámetros que genera secuencias de acciones. Las entradas son tres cámaras (`agentview-left`, `eye-in-hand` y `agentview-right`), un vector de estado de 16 dimensiones y un prompt textual con la descripción de la tarea. Las salidas son acciones de 12 dimensiones del espacio de RoboCasa, rellenadas a 32, con un horizonte de predicción de 50 pasos.

El ajuste se realizó sobre 503 episodios de demostraciones de la tarea `BreadSelection` de RoboCasa365 (robot PandaOmron, formato LeRobot v2.1). El entrenamiento duró 20.000 pasos con batch de 64, tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de calentamiento, optimizador AdamW con recorte de gradiente de 1.0. La configuración asociada es `pi05_robocasa_BreadSelection` en `tactile_base` (`src/openpi/training/config.py`).

## Capacidades

- Generación de acciones robóticas de 12 dimensiones (espacio de acción de RoboCasa) a partir de observaciones visuales y estado proprioceptivo.
- Política multimodal: procesa tres vistas de cámara simultáneas (cenital izquierda, muñeca y cenital derecha).
- Condicionamiento por prompt textual: la tarea se especifica mediante descripción en lenguaje natural.
- Predicción con horizonte de 50 pasos (planificación de trayectoria a corto plazo).
- Especialización en la tarea `BreadSelection` de RoboCasa365 (selección de pan).
- No se documentan capacidades de tool calling, agentes multi-paso ni otras tareas fuera del dominio de manipulación entrenado.

## Casos de uso

- Selección de pan en un entorno de cocina simulado: el modelo ejecuta la política entrenada para localizar y seleccionar el pan en RoboCasa365 usando las tres vistas de cámara y el estado del robot.
- Evaluación de políticas fundacionales en robótica: sirve como referencia de ajuste LoRA de pi0.5 sobre una tarea concreta, útil para comparar métodos de adaptación eficiente.
- Investigación en imitación robótica: los 503 episodios y la configuración de entrenamiento permiten reproducir el pipeline de ajuste sobre RoboCasa365.
- Prototipado de control visual-motor: el modelo demuestra cómo combinar vistas cenitales y de muñeca para tareas de manipulación con el robot PandaOmron.
- Base para ajuste adicional: al partir de `pi05_base` con LoRA, puede servir como punto de partida para otras tareas de RoboCasa365.
- Validación de pipelines openpi/LeRobot: el repositorio incluye pesos y estadísticas de normalización en el formato esperado por openpi, útil para probar el flujo de despliegue de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 6,3 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precisión nativa.
- GPU recomendadas: no disponible. Por el tamaño del backbone (Gemma 2B + experto de 300M) y las tres cámaras de entrada, se espera una GPU con al menos 16-24 GB de VRAM para inferencia cómoda, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente en GPUs de 24 GB (por ejemplo, RTX 4090) si el formato de pesos lo permite, aunque no está confirmado.
- Opciones de despliegue: openpi (formato nativo `params` + `assets`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robocasa365-bread-selection | Gemma 2B + experto 300M (con LoRA) | No disponible | Selección de pan (RoboCasa365) | No disponible | Hugging Face (`yrpark`) |
| pi0.5 base (openpi) | Gemma 2B + experto 300M | No disponible | Política generalista VLA | No disponible | openpi (repo público) |
| Otras políticas RoboCasa365 | No disponible | No disponible | Tareas específicas de RoboCasa365 | No disponible | No disponible |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado únicamente a la tarea `BreadSelection`; no se espera buen rendimiento en otras tareas sin reentrenamiento.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin claridad legal.
- Sin benchmarks publicados: no hay métricas de éxito de la tarea ni comparativas con otras políticas.
- Dependencia del entorno: las entradas (tres cámaras, estado de 16 dimensiones) y las acciones (12 dimensiones, horizonte 50) están ligadas a la configuración de RoboCasa365 y del robot PandaOmron.
- Riesgo de sobreajuste: 503 episodios y 20.000 pasos de entrenamiento sobre una sola tarea pueden limitar la generalización a variaciones de escena no vistas.
- Sin documentación de sesgos ni de robustez ante cambios de iluminación, oclusiones o posiciones iniciales distintas.
- Formato de pesos específico de openpi: no es directamente compatible con herramientas estándar de inferencia de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-bread-selection
- openpi (repositorio base de pi0.5): no disponible en la información proporcionada
- RoboCasa365: no disponible en la información proporcionada
