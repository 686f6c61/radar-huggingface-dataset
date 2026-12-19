# ruslanmv/autoteach-highway-lanes

## Resumen

AutoTeach · Highway lanes es un clasificador de imágenes desarrollado por ruslanmv que determina en qué de los cuatro carriles (`lane_1` a `lane_4`) circula el coche verde del usuario en el simulador de conducción open source highway-env, a partir de una vista cenital (top-down) de la escena. El modelo se entrenó con el pipeline Premium AutoTeach del proyecto BOT-MMORPG-AI, una herramienta orientada a la creación automatizada de bots para videojuegos.

Se trata de un modelo pequeño basado en MobileNetV3 con entrada RGB de 320×80 píxeles y 4 clases de salida, pensado como demostración de que el pipeline de AutoTeach funciona en un tercer juego distinto de los originales. El autor lo presenta explícitamente como una tarea de clasificación sencilla (los carriles son líneas claras en la imagen) cuya relevancia radica en validar la metodología de entrenamiento, no en la dificultad del problema.

El modelo se publica bajo licencia MIT, con pesos en formato PyTorch y sin datos de idioma ni benchmarks estándar de NLP asociados. Su uso previsto es la investigación y el aprendizaje en highway-env.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (visión por computador, clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, hash verificado) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3, una red convolucional ligera de la familia MobileNet diseñada para inferencia eficiente en CPU. La entrada es una imagen RGB de 320×80 píxeles con vista cenital de highway-env, y la salida es una clasificación en 4 clases correspondientes a los carriles `lane_1` (superior) a `lane_4` (inferior). El autor reporta un coste de inferencia de aproximadamente 5 ms por imagen en CPU.

El entrenamiento se realizó con el pipeline Premium AutoTeach de BOT-MMORPG-AI sobre 800 imágenes top-down generadas en highway-env 1.12 (4 carriles, 30 coches), conducidas por un piloto aleatorio que realiza cambios de carril. Las etiquetas provienen directamente de los números de carril del propio simulador, lo que evita anotación manual. No se detalla en la información disponible el número de épocas, la función de pérdida ni si hubo aumento de datos.

## Capacidades

- Clasificación de imágenes top-down en 4 clases (carriles 1 a 4).
- Reconocimiento de la posición del coche verde del jugador dentro de la escena de highway-env.
- Inferencia rápida en CPU (~5 ms por imagen).
- Integración con el CLI de BOT-MMORPG-AI mediante el comando `predict --bundle autoteach-highway-lanes`.
- Carga segura de pesos con `torch.load(weights_only=True)` y verificación de hash.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Automatización de bots en highway-env: el modelo permite que un agente externo conozca en tiempo real el carril ocupado para decidir maniobras de cambio de carril o mantenimiento de trayectoria.
- Validación de pipelines AutoTeach: sirve como caso de prueba reproducible para verificar que el pipeline de entrenamiento de BOT-MMORPG-AI funciona en un simulador nuevo sin anotación manual.
- Investigación en conducción autónoma simulada: como módulo de percepción simplificado que alimenta políticas de control en entornos de investigación con highway-env.
- Docencia y aprendizaje: ejemplo didáctico de clasificación de imágenes con etiquetas generadas por simulador, útil para enseñar el ciclo datos-entrenamiento-evaluación.
- Generación de datasets etiquetados: el modelo puede preetiquetar capturas de highway-env para construir conjuntos de datos de mayor tamaño.
- Integración en demos interactivas: junto con la grabación de vídeo publicada, permite mostrar el funcionamiento del bot en partidas no vistas durante el entrenamiento.
- Prototipado de bots para otros juegos: el mismo pipeline y arquitectura pueden reutilizarse como plantilla para tareas de clasificación similares en otros simuladores.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Imágenes reservadas de las partidas de entrenamiento | 150 / 150 |
| Partidas nuevas grabadas con otras semillas | 300 / 300 |
| Línea base: adivinar siempre el carril más común | 107 / 300 |

El autor advierte que se trata de una tarea de imagen sencilla (los carriles son líneas claras) y que el resultado demuestra que el pipeline funciona en un tercer juego. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo es MobileNetV3 con entrada 320×80, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. El autor reporta ~5 ms por imagen en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=True`) o mediante el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-highway-lanes my_picture.png`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: ~5 ms por imagen en CPU según el autor.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de un clasificador específico de un simulador concreto (highway-env) y un pipeline propietario del autor (BOT-MMORPG-AI), sin alternativas públicas equivalentes documentadas en la ficha.

## Limitaciones y advertencias

- Tarea intrínsecamente sencilla: el propio autor reconoce que los carriles son líneas claras y que el problema es fácil; el rendimiento perfecto no debe extrapolarse a escenarios más complejos.
- Dominio muy restringido: solo funciona con imágenes top-down de highway-env 1.12 con 4 carriles y 30 coches; no se garantiza su comportamiento con otras configuraciones, resoluciones o simuladores.
- Dependencia del simulador: las etiquetas provienen de los números de carril del simulador, por lo que el modelo está acoplado a la representación visual de highway-env.
- Sin información sobre sesgos, robustez ante oclusiones, cambios de iluminación o variaciones de renderizado.
- Licencia MIT: permite uso comercial, pero el autor restringe el uso previsto a investigación y aprendizaje en highway-env.
- No incluye archivos del juego; el usuario debe instalar highway-env por separado.
- Sin datos de idioma ni capacidades de texto: no es adecuado para tareas de NLP.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-highway-lanes
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- highway-env (Farama Foundation): https://github.com/Farama-Foundation/HighwayEnv
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-highway-lanes.mp4
