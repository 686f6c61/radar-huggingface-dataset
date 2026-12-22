# yrpark/pi05-robocasa365-prepare-coffee

## Resumen

`pi05-robocasa365-prepare-coffee` es un checkpoint de política robótica basado en pi0.5 (framework openpi) especializado en la tarea `PrepareCoffee` del benchmark RoboCasa365. Lo publica el usuario `yrpark` en Hugging Face y se inicializa desde `pi05_base`, aplicando LoRA sobre el backbone de lenguaje Gemma 2B junto con un experto de acciones de 300M de parámetros. El repositorio ocupa 6,3 GB y contiene los pesos del paso 19.999 junto con las estadísticas de normalización.

El modelo resuelve una única tarea de manipulación robótica: preparar café en un entorno simulado RoboCasa365 con un robot PandaOmron. Recibe tres vistas de cámara (agentview-left como base, eye-in-hand en la muñeca y agentview-right), un vector de estado de 16 dimensiones y un prompt textual con la descripción de la tarea; produce acciones de 12 dimensiones (rellenadas a 32) con un horizonte de 50 pasos.

Su relevancia es acotada: se trata de un checkpoint de investigación para una tarea concreta, sin licencia declarada ni métricas de rendimiento publicadas en la información disponible. Resulta útil como referencia para reproducir el pipeline de entrenamiento de pi0.5 sobre RoboCasa365 y para estudiar el ajuste con LoRA de políticas visión-lenguaje-acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción pi0.5: backbone Gemma 2B con LoRA + experto de acciones de 300M |
| Parametros totales | No disponible (backbone Gemma 2B + experto de acciones de 300M; LoRA adicional no cuantificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompt textual en inglés según la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible explícitamente; estructura `19999/params` y `19999/assets` (norm stats) del framework openpi |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo de lenguaje Gemma 2B como backbone que se ajusta mediante LoRA, acoplado a un experto de acciones de 300M de parámetros que genera las acciones robóticas. La entrada combina tres imágenes (agentview-left, eye-in-hand y agentview-right), un estado de 16 dimensiones y un prompt con la descripción de la tarea; la salida es una acción RoboCasa de 12 dimensiones rellenada a 32, con horizonte de 50 pasos.

El entrenamiento se realizó sobre 514 episodios de demostraciones de la tarea `PrepareCoffee` de RoboCasa365 (robot PandaOmron, formato LeRobot v2.1). Se ejecutaron 20.000 pasos con batch de 64, tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de calentamiento, optimizador AdamW con clipping de 1.0. La configuración asociada es `pi05_robocasa_PrepareCoffee` en `tactile_base` (`src/openpi/training/config.py`). No se indica en la información disponible si hubo RLHF, DPO u otras fases de ajuste posteriores.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones (rellenadas a 32) para la tarea `PrepareCoffee` en RoboCasa365.
- Procesamiento multimodal de entrada: tres vistas de cámara (base, muñeca y lateral) más estado proprioceptivo de 16 dimensiones.
- Condicionamiento por prompt textual con la descripción de la tarea.
- Planificación de horizonte corto: 50 pasos de acción por inferencia.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, código, matemáticas, visión general ni audio.
- Capacidad multilingüe: no disponible; el prompt de tarea se describe en inglés.

## Casos de uso

- Reproducción de experimentos de RoboCasa365: el checkpoint permite replicar la tarea `PrepareCoffee` con la configuración `pi05_robocasa_PrepareCoffee` y comparar curvas de entrenamiento frente a otras inicializaciones.
- Investigación en ajuste eficiente de políticas VLA: sirve como ejemplo de ajuste con LoRA de un backbone Gemma 2B más experto de acciones de 300M sobre 514 episodios, útil para estudiar cuántos datos y pasos bastan para una tarea única.
- Evaluación de generalización en simulación: al estar entrenado solo en `PrepareCoffee`, permite medir la degradación al cambiar de escena, iluminación o posición de objetos dentro de RoboCasa365.
- Línea base para comparativas de políticas: se puede usar como referencia single-task frente a políticas multi-tarea o checkpoints entrenados con más episodios.
- Estudio de fusión de vistas: al recibir tres cámaras (base, muñeca y lateral), permite analizar la contribución de cada vista al éxito de la tarea.
- Integración en pipelines de openpi: el formato `19999/params` y `19999/assets` encaja con el cargador de openpi, por lo que se puede desplegar en el mismo entorno de inferencia que otros checkpoints pi0.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 6,3 GB, lo que da una cota inferior aproximada para cargar los pesos, pero no se especifica el tipo de precisión ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. Por el tamaño del backbone (Gemma 2B) y el experto de acciones (300M), es razonable esperar que quepa en GPU de consumo con suficiente VRAM, pero no hay datos confirmados en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el checkpoint está pensado para el framework openpi (`pi05_robocasa_PrepareCoffee` en `src/openpi/training/config.py`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-prepare-coffee` | Gemma 2B + LoRA + experto 300M | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (openpi) | Gemma 2B + experto de acciones | No disponible | No disponible | No disponible | Referencia de inicialización citada en la model card |
| Otros checkpoints pi0.5 en RoboCasa365 | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de tarea única: entrenado exclusivamente en `PrepareCoffee`; no se espera que generalice a otras tareas de RoboCasa365 sin reentrenamiento.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución, por lo que su uso en producción presenta incertidumbre legal.
- Sin métricas publicadas: no hay tasas de éxito, curvas de entrenamiento ni evaluaciones en el repositorio, lo que impide validar su rendimiento real.
- Dependencia del entorno: las entradas (tres cámaras, estado de 16 dimensiones) y las acciones (12 dimensiones, horizonte 50) están definidas para el robot PandaOmron en RoboCasa365; trasladarlo a otro robot o simulador requiere adaptar la interfaz.
- Riesgo de sobreajuste a las 514 demostraciones: con un único conjunto de episodios y 20.000 pasos, la política puede memorizar posiciones y condiciones de la simulación.
- Idiomas: el prompt de tarea se describe en inglés; no hay información sobre soporte multilingüe.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El formato exacto de pesos y la precisión de almacenamiento no se detallan, lo que complica estimar requisitos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-prepare-coffee
- Framework openpi (referenciado en la model card): no disponible como URL en la información proporcionada
- Configuración `pi05_robocasa_PrepareCoffee` en `tactile_base` (`src/openpi/training/config.py`): no disponible como URL en la información proporcionada
- Benchmark RoboCasa365: no disponible como URL en la información proporcionada
