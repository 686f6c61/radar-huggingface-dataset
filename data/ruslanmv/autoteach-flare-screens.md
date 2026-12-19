# ruslanmv/autoteach-flare-screens

## Resumen

`ruslanmv/autoteach-flare-screens` es un clasificador de imágenes basado en MobileNetV3 que identifica qué pantalla está abierta en el videojuego libre Flare (RPG de código abierto, versión 1.14 Empyrean Campaign). Distingue seis clases: `walking`, `inventory`, `character`, `powers`, `log` y `game_menu`. Lo desarrolla el autor ruslanmv como demostración del pipeline AutoTeach integrado en su proyecto BOT-MMORPG-AI, orientado a la creación de bots para videojuegos.

El modelo resuelve un problema concreto de automatización de agentes en videojuegos: dado un frame de pantalla, determinar el estado de la interfaz para que un bot pueda decidir la siguiente acción. Se entrenó con 240 capturas etiquetadas de forma determinista (un script abría cada panel), lo que elimina el ruido de etiquetado habitual en datasets de gameplay. El autor reporta 48/48 aciertos sobre capturas no vistas y 90/90 en una sesión de juego nueva, frente a 8/48 de acierto aleatorio.

Es relevante como ejemplo reproducible y ligero (entrada de 160×120 RGB) de cómo entrenar un clasificador de estado de UI para agentes de juego, con verificación de integridad de pesos y una puerta de evaluación que exige superar el azar antes de aceptar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red convolucional para clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 160×120 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetas de clase en inglés: walking, inventory, character, powers, log, game_menu) |
| Licencia | CC-BY-SA 3.0 |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`), con manifiesto `student_manifest.json` y SHA-256 de los pesos |

## Arquitectura y entrenamiento

El modelo es un MobileNetV3 de clasificación de imágenes con entrada de 160×120 píxeles en RGB y 6 clases de salida. El manifiesto `student_manifest.json` del bundle documenta las clases, el preprocesado, las puntuaciones y el hash SHA-256 de los pesos. La carga se realiza con `torch.load(weights_only=True)` y verificación de hash, lo que reduce el riesgo de ejecución de código arbitrario al cargar el checkpoint.

El entrenamiento forma parte del pipeline Premium AutoTeach de BOT-MMORPG-AI. El dataset consta de 240 capturas de Flare 1.14 (Empyrean Campaign) obtenidas en modo offline sobre una máquina de pruebas. Las etiquetas se generaron de forma determinista: un script abría cada panel antes de capturar, de modo que la clase es conocida con certeza y no depende de anotación manual. La evaluación se hizo sobre dos sesiones de juego completas reservadas (48 capturas) y sobre una sesión nueva posterior (90 capturas). No se especifican hiperparámetros, número de épocas, función de pérdida ni técnica de aumento de datos.

## Capacidades

- Clasificación de imágenes en 6 clases de estado de pantalla de Flare: `walking`, `inventory`, `character`, `powers`, `log`, `game_menu`.
- Entrada de baja resolución (160×120 RGB), adecuada para inferencia rápida sobre capturas de pantalla de gameplay.
- Integración con el CLI de BOT-MMORPG-AI mediante `python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-flare-screens <imagen>`.
- Carga segura de pesos con `weights_only=True` y comprobación de hash SHA-256.
- No soporta tool calling, agentes multi-paso, razonamiento textual, visión general fuera del dominio de Flare ni capacidades multilingües.

## Casos de uso

- Automatización de bots en Flare en modo offline: el clasificador determina el estado de la UI en cada frame para que un agente decida si debe cerrar un menú, abrir el inventario o continuar caminando. Es adecuado porque las seis clases cubren los paneles principales del juego y la entrada de 160×120 mantiene el coste de inferencia bajo.
- Investigación sobre pipelines de etiquetado determinista: sirve como referencia de cómo generar etiquetas fiables abriendo cada panel con un script en lugar de anotar manualmente, y cómo validar el modelo con una puerta de evaluación que exige superar el azar.
- Docencia en visión por computador aplicada a videojuegos: ejemplo completo y reproducible de clasificación de imágenes con MobileNetV3, manifiesto de bundle y verificación de integridad de pesos.
- Detección de estado para grabación y análisis de sesiones: clasificar automáticamente capturas de una partida para segmentar el tiempo dedicado a inventario, registro de misiones o menús.
- Base para modelos de mayor alcance en BOT-MMORPG-AI: el bundle sirve de plantilla para entrenar clasificadores equivalentes en otros juegos o para otras clases de UI siguiendo el mismo pipeline AutoTeach.
- Control de calidad de capturas de entrenamiento: usar el clasificador para verificar que un lote de capturas corresponde a la clase esperada antes de incorporarlo a un dataset mayor.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Capturas nunca vistas (48) | 48 / 48 |
| Sesión de juego nueva grabada después (90) | 90 / 90 |
| Azar (referencia) | 8 / 48 |

El propio autor advierte de que las pantallas de Flare son visualmente muy distintas entre sí, por lo que la tarea es fácil y los resultados demuestran que el pipeline AutoTeach funciona de extremo a extremo, no que el modelo tenga una capacidad de discriminación especialmente alta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0.0 GB) y la arquitectura MobileNetV3 con entrada de 160×120, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch es suficiente, incluida CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer y también en CPU, dado el tamaño reducido del bundle.
- Opciones de despliegue: inferencia directa con PyTorch a través del CLI de BOT-MMORPG-AI (`bot_mmorpg.plugins.ai_training.cli predict`). No se documentan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Como referencia cualitativa, el propio pipeline BOT-MMORPG-AI permite entrenar clasificadores equivalentes para otros juegos o conjuntos de clases, pero no se dispone de datos públicos de esos modelos para establecer una comparativa con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica capturas de Flare 1.14 (Empyrean Campaign) en modo offline; no es un modelo de visión general ni funciona fuera de ese juego o de esa versión.
- Tarea fácil: el autor reconoce que las pantallas son muy distintas entre sí, por lo que los resultados altos no deben interpretarse como evidencia de robustez ante variaciones de resolución, escalado de UI, mods o cambios de versión.
- Sin datos de sesgo, calibración ni comportamiento ante entradas fuera de distribución (capturas corruptas, pantallas de otros juegos, menús no contemplados).
- Uso previsto limitado a investigación y aprendizaje en Flare en modo un jugador y offline; el autor indica explícitamente que no es para juegos en línea.
- Licencia CC-BY-SA 3.0: permite uso comercial con atribución y obligación de compartir obras derivadas bajo la misma licencia; hay que revisar el cumplimiento si se integra en productos propietarios.
- El modelo aprendió de arte de Flare (arte CC-BY-SA 3.0, motor GPL-3.0), por lo que las obligaciones de atribución y compartición se heredan; no se incluyen archivos del juego.
- No se publican parámetros totales, hiperparámetros de entrenamiento ni detalles de preprocesado más allá de lo indicado en el manifiesto del bundle.
- Riesgo de alucinación en el sentido de clasificación errónea cuando la UI no coincide con ninguna de las seis clases; no hay clase de rechazo documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-flare-screens
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-flare-screens.mp4
- Sitio oficial de Flare: https://flarerpg.org/
- Dataset de vídeos (contexto): https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos
