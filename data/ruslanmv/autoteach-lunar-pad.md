# ruslanmv/autoteach-lunar-pad

## Resumen

AutoTeach Lunar Pad es un clasificador de imágenes muy pequeño desarrollado por ruslanmv como parte del proyecto BOT-MMORPG-AI. Su tarea es concreta: dado un fotograma del entorno LunarLander de Gymnasium, determinar si la plataforma de aterrizaje se encuentra a la izquierda, debajo o a la derecha de la nave. Devuelve una de tres etiquetas (`pad_left`, `pad_below`, `pad_right`).

No se trata de un modelo de lenguaje ni de un agente generalista, sino de un mundo de prueba para desarrolladores. El autor lo describe explícitamente como una herramienta para ajustar y validar el pipeline de entrenamiento de BOT-MMORPG-AI, no como un modelo pensado para jugar ni para uso en producción. Su relevancia es, por tanto, metodológica: sirve como banco de pruebas reproducible para verificar que la fábrica de modelos del proyecto genera clasificadores funcionales.

La arquitectura es MobileNetV3 con entrada RGB de 192×128 píxeles y tres clases de salida. El repositorio de Hugging Face ocupa 0,0 GB, lo que confirma que se trata de un artefacto de pesos muy ligero. La licencia es MIT y el pipeline declarado es `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificador de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3, una red convolucional ligera diseñada para inferencia eficiente en dispositivos con recursos limitados. La entrada es una imagen RGB de 192×128 píxeles y la salida es una clasificación en tres clases. No hay información sobre el número exacto de parámetros ni sobre la variante concreta de MobileNetV3 (Small o Large).

El entrenamiento se realizó sobre datos generados a partir de LunarLander-v3 de Gymnasium 1.4. Los vuelos parten de una posición aleatoria del cielo y combinan el piloto automático del juego con empujes aleatorios. Las etiquetas se derivan directamente de la física del juego, lo que garantiza su corrección objetiva. Se excluyeron las posiciones fuera de pantalla y las cercanas a los bordes. El modelo se generó mediante la fábrica de modelos de BOT-MMORPG-AI con el comando `factory.py make lunar`, y los pesos se cargan con verificación de hash.

## Capacidades

- Clasificación de imágenes en tres clases: `pad_left`, `pad_below` y `pad_right`.
- Procesamiento de fotogramas del entorno LunarLander de Gymnasium.
- Inferencia ligera apta para ejecución en CPU.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con comprobación de hash.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general más allá de la tarea específica.

## Casos de uso

- Validación del pipeline de entrenamiento de BOT-MMORPG-AI: sirve como prueba de humo para comprobar que la fábrica de modelos genera clasificadores correctos antes de abordar tareas más complejas.
- Docencia y experimentación con visión por computadora: un ejemplo mínimo y reproducible de clasificación de imágenes con etiquetas derivadas de un simulador físico.
- Pruebas de integración en entornos de RL: permite verificar que la captura de pantalla y el preprocesado de un agente coinciden con lo esperado.
- Benchmark de referencia para tareas de clasificación simple: el autor reporta una precisión alta que sirve como línea base para comparar otras aproximaciones.
- Desarrollo de bots para juegos: aunque el autor lo desaconseja para juego real, ilustra el patrón de extraer información del estado del juego a partir de píxeles.
- Reproducibilidad de investigación: al estar bajo licencia MIT y depender solo de Gymnasium, cualquier investigador puede regenerar los datos y reentrenar el modelo.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Imágenes reservadas de los vuelos de entrenamiento | 630 / 630 |
| Vuelos nuevos, grabados después con otra semilla | 1704 / 1705 |
| Línea base (siempre la respuesta más común) | 811 / 1705 (48%) |

El autor advierte que se trata de una tarea de imagen fácil, ya que la plataforma y la nave son formas claras y distinguibles. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; al ser un MobileNetV3 con entrada de 192×128, cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior) ofrece latencia despreciable.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: inferencia directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| AutoTeach Lunar Pad | MobileNetV3 | Clasificación de posición de plataforma en LunarLander | MIT | Hugging Face |
| Otros clasificadores de BOT-MMORPG-AI | No disponible | Clasificación de imágenes de juegos | MIT (según el proyecto) | Hugging Face |
| MobileNetV3 preentrenado en ImageNet | MobileNetV3 | Clasificación general de imágenes (1000 clases) | Apache 2.0 (según variante) | TorchVision / Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de prueba para desarrolladores: el propio autor indica que no está pensado para jugar ni para uso en producción.
- Tarea muy restringida: solo distingue tres posiciones relativas de la plataforma; no proporciona información sobre distancia, velocidad ni orientación.
- Sin capacidades de texto, razonamiento ni agentes.
- Posible sesgo derivado de la distribución de los vuelos de entrenamiento (mezcla de piloto automático y empujes aleatorios).
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede fallar en fotogramas atípicos no representados en el entrenamiento.
- Excluye posiciones fuera de pantalla y cercanas a los bordes, por lo que no es fiable en esos casos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías.
- No se incluyen archivos del juego; es necesario instalar Gymnasium con Box2D para reproducir el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-lunar-pad
- Entorno LunarLander de Gymnasium: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Repositorio de Gymnasium (Farama Foundation): https://github.com/Farama-Foundation/Gymnasium
- Proyecto BOT-MMORPG-AI (referenciado por el autor): no disponible como enlace directo en la información proporcionada.
