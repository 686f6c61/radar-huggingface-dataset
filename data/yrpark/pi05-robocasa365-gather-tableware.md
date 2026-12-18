# yrpark/pi05-robocasa365-gather-tableware

## Resumen

`yrpark/pi05-robocasa365-gather-tableware` es un checkpoint de política robótica basado en pi0.5 (implementación openpi), especializado en la tarea concreta `GatherTableware` del benchmark RoboCasa365. El modelo parte de la inicialización `pi05_base` y aplica un ajuste fino con LoRA sobre el backbone Gemma 2B más un experto de acciones de 300M de parámetros, entrenado con 509 episodios de demostraciones en formato LeRobot v2.1 sobre un robot PandaOmron.

El modelo resuelve una única tarea de manipulación: recoger y agrupar menaje de mesa en un entorno doméstico simulado. Es relevante porque ejemplifica el patrón habitual de especialización de modelos fundacionales de robótica (visión-lenguaje-acción) mediante LoRA, reduciendo el coste de entrenamiento frente a un ajuste completo y manteniendo el repositorio en un tamaño manejable de 6,3 GB.

La entrada combina tres cámaras (agentview-left como vista base, eye-in-hand en la muñeca y agentview-right), un vector de estado de 16 dimensiones y una descripción textual de la tarea como prompt. La salida es una acción de 12 dimensiones de RoboCasa, rellenada a 32, con un horizonte de ejecución de 50 pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje-acción (VLA) pi0.5: backbone Gemma 2B con LoRA + experto de acciones de 300M |
| Parámetros totales | No disponible (backbone Gemma 2B + experto de 300M; el número exacto tras LoRA no se indica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (el prompt es descripción de tarea en texto) |
| Licencia | No disponible |
| Formato de pesos | Parámetros en directorio `19999/params` (formato no especificado; repo de 6,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un backbone de lenguaje Gemma 2B adaptado con LoRA que procesa las observaciones visuales y el prompt de tarea, acoplado a un experto de acciones de 300M de parámetros que genera las acciones continuas. Las entradas son tres vistas de cámara (agentview-left, eye-in-hand y agentview-right), un estado de 16 dimensiones y el texto de la tarea; la salida es una acción de 12 dimensiones de RoboCasa rellenada a 32, con horizonte de 50.

El entrenamiento se realizó sobre 509 episodios de demostraciones de la tarea `GatherTableware` de RoboCasa365 (robot PandaOmron, LeRobot v2.1), durante 20.000 pasos con batch de 64, optimizador AdamW con clipping 1.0 y una tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up. La configuración se registra como `pi05_robocasa_GatherTableware` en `src/openpi/training/config.py` del repositorio `tactile_base`, y los ficheros publicados corresponden al paso 19999 junto con las estadísticas de normalización en `19999/assets`.

## Capacidades

- Control robótico de manipulación para una única tarea: recoger y agrupar menaje de mesa (`GatherTableware`).
- Política visuomotora que combina tres cámaras (vista base, muñeca y vista derecha) con estado propioceptivo de 16 dimensiones.
- Condicionamiento por prompt textual de descripción de tarea.
- Generación de acciones continuas de 12 dimensiones con horizonte de 50 pasos.
- Ajuste eficiente mediante LoRA sobre el backbone de lenguaje, sin reentrenar todos los pesos.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en robótica doméstica simulada: evaluar políticas VLA especializadas en una tarea concreta de RoboCasa365 para comparar el efecto de LoRA frente a ajuste completo.
- Línea base de referencia para `GatherTableware`: sirve como punto de partida para experimentos de mezcla de datos, aumento de episodios o cambios de configuración de entrenamiento en la misma tarea.
- Recogida de menaje en entornos simulados: el modelo recibe las tres vistas y el estado del robot y emite acciones de 12 dimensiones con horizonte de 50 pasos, adecuado para bucles de control en simulador.
- Estudio de transferencia entre vistas de cámara: al usar agentview-left, eye-in-hand y agentview-right de forma explícita, permite analizar la contribución de cada cámara a la tarea.
- Prototipado de pipelines de evaluación con LeRobot v2.1: el formato de datos y la configuración de openpi permiten integrar el checkpoint en flujos de evaluación reproducibles.
- Comparación de estrategias de ajuste fino en VLA: al estar entrenado sobre `pi05_base` con LoRA, es un caso de estudio para medir coste y rendimiento de adaptaciones de bajo rango en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 6,3 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM de inferencia no está documentada.
- Con un backbone Gemma 2B más un experto de acciones de 300M, la inferencia en precisión completa requiere aproximadamente 5-6 GB de VRAM solo para pesos, más memoria para las tres cámaras y el estado; no hay cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con 8-12 GB en cuantización o precisión reducida, aunque no se confirma en la información.
- Opciones de despliegue: openpi (repositorio de referencia de Physical Intelligence) con la configuración `pi05_robocasa_GatherTableware`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robocasa365-gather-tableware | Gemma 2B + 300M experto (LoRA) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| pi05_base (openpi) | Gemma 2B + experto de acciones | No disponible | No disponible | No disponible | Referencia openpi |
| Otras políticas VLA de manipulación (p. ej. OpenVLA, RT-2) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; las filas de modelos comparables se incluyen solo como referencia estructural y no deben interpretarse como cifras verificadas.

## Limitaciones y advertencias

- Modelo de tarea única: solo está entrenado para `GatherTableware` en RoboCasa365; no generaliza a otras tareas sin reentrenamiento.
- Entrenado únicamente en simulación (RoboCasa365, robot PandaOmron); no hay evidencia de transferencia a robot físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sesgos y alucinaciones: al ser una política de acciones y no un modelo generativo de texto libre, el riesgo principal es de fallo de ejecución en la tarea, no de alucinación textual; aun así, el condicionamiento por prompt puede degradarse fuera de la distribución de entrenamiento.
- Contexto e idiomas no documentados; el prompt de tarea se asume en inglés por el benchmark, pero no se confirma.
- El checkpoint corresponde al paso 19999 de 20.000; no se documenta una selección por validación ni métricas de éxito.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni de reproducibilidad independiente.
- El tamaño de 6,3 GB incluye pesos y assets de normalización; no se especifica el formato exacto de los pesos ni si son compatibles con herramientas de cuantización estándar.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-gather-tableware
- Repositorio openpi (referencia de la arquitectura pi0.5): no disponible en la información proporcionada
- Repositorio `tactile_base` (configuración `pi05_robocasa_GatherTableware`): no disponible en la información proporcionada
- Benchmark RoboCasa365: no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
