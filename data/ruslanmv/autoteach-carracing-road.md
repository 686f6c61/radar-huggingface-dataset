# ruslanmv/autoteach-carracing-road

## Resumen

`autoteach-carracing-road` es un clasificador de imágenes entrenado para el entorno CarRacing de Gymnasium. El modelo, publicado por el usuario ruslanmv, recibe la vista del conductor (una imagen RGB de 96×84 píxeles de la carretera, sin la barra inferior del HUD) y devuelve una de tres clases: `left_turn`, `straight` o `right_turn`. Se enmarca en el proyecto BOT-MMORPG-AI, cuyo módulo AutoTeach permite entrenar clasificadores a partir de etiquetas derivadas automáticamente del propio entorno.

Se trata de un modelo pequeño basado en MobileNetV3 con 3 clases de salida y una latencia de aproximadamente 3 ms por imagen en CPU. Aunque no es un modelo de lenguaje ni un modelo fundacional, resulta relevante como ejemplo de entrenamiento supervisado autoetiquetado en entornos de simulación: las etiquetas se obtienen de la geometría de la pista (la curva en las siguientes 8 baldosas) en lugar de anotaciones manuales, lo que permite generar datasets de forma automática.

El modelo reporta una precisión del 97 % (2880/2959) sobre 12 pistas nuevas grabadas con otra semilla, frente al 57 % de un clasificador trivial que siempre predice `straight`. Está publicado bajo licencia MIT y su uso declarado es la investigación y el aprendizaje en CarRacing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificador de imágenes, 3 clases) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 96×84 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin salida de texto) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (`torch.load` con `weights_only=True`, hash verificado) |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV3, la red convolucional ligera incluida en BOT-MMORPG-AI, adaptada a una entrada de 96×84 píxeles en RGB y a una cabeza de clasificación de 3 clases. La entrada corresponde a la vista del conductor del entorno CarRacing, recortando la barra inferior de la imagen.

El entrenamiento se realizó sobre 40 pistas aleatorias de CarRacing-v3 (Gymnasium 1.4) conducidas por un piloto seguidor de pista sencillo. Las etiquetas no son anotaciones humanas: se derivan de la propia pista, tomando la curvatura en las siguientes 8 baldosas de carretera. Las curvas intermedias entre "recto" y "giro" se excluyeron para que la tarea fuese inequívoca. El conjunto de evaluación incluyó imágenes reservadas de las pistas de entrenamiento (1127/1140 correctas) y 12 pistas nuevas grabadas posteriormente con otra semilla (2880/2959, 97 %).

## Capacidades

- Clasificación de imagen en 3 clases: `left_turn`, `straight`, `right_turn`.
- Inferencia rápida en CPU (aproximadamente 3 ms por imagen).
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash.
- Integración con el pipeline de BOT-MMORPG-AI (`bot_mmorpg.plugins.ai_training.cli`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión de dominio específico.

## Casos de uso

- Piloto automático en CarRacing: el modelo puede actuar como política de alto nivel que, a partir de la vista del conductor, decide si girar a izquierda, seguir recto o girar a derecha, integrándose en un bucle de control del entorno Gymnasium.
- Generación automática de datasets de conducción: al derivar las etiquetas de la geometría de la pista, el modelo puede servir de referencia para etiquetar nuevas grabaciones sin intervención humana.
- Investigación en aprendizaje por imitación: útil como baseline ligero para comparar políticas basadas en visión frente a políticas basadas en estado o en refuerzo.
- Educación y demostraciones: ejemplo didáctico de entrenamiento supervisado autoetiquetado con MobileNetV3 en un entorno de simulación.
- Prototipado de bots para juegos de carreras: el modelo puede embeberse en un agente más amplio que combine la clasificación de la curva con control de velocidad y frenado.
- Evaluación de robustez frente a pistas nuevas: sirve para medir la generalización de clasificadores de visión entrenados con etiquetas derivadas de la simulación.

## Benchmarks y rendimiento

| Test | Aciertos | Precisión |
|---|---|---|
| Imágenes reservadas de las pistas de entrenamiento | 1127 / 1140 | 98,9 % |
| 12 pistas nuevas (otra semilla) | 2880 / 2959 | 97,3 % |
| Baseline trivial ("siempre recto") | 1698 / 2959 | 57,4 % |

El autor señala que el modelo es algo más débil en giros a la derecha (F1 0,96) que en giros a la izquierda y rectas (F1 0,98), porque las pistas de CarRacing contienen menos giros a la derecha.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo es una MobileNetV3 y cabe holgadamente en cualquier GPU consumer. No se publica una cifra exacta de VRAM.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. La inferencia está optimizada para CPU (aproximadamente 3 ms por imagen).
- Cabe en GPU consumer: sí, en cualquier modelo (por ejemplo, RTX 4090, RTX 3060 o inferiores).
- Opciones de despliegue: PyTorch directamente, o el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-carracing-road my_picture.png`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: aproximadamente 3 ms por imagen en CPU según el autor.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna del propio autor, el baseline trivial que siempre predice `straight` obtiene un 57,4 % en las 12 pistas nuevas, frente al 97,3 % del modelo. No se dispone de datos de otros clasificadores de visión para CarRacing en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de clase: el modelo rinde peor en giros a la derecha (F1 0,96) que en giros a la izquierda y rectas (F1 0,98), debido a la menor frecuencia de giros a la derecha en las pistas de CarRacing.
- Dominio muy restringido: entrenado exclusivamente con la vista del conductor de CarRacing-v3 a 96×84 RGB; no es transferible a otras resoluciones, juegos o tareas de visión general.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en curvas ambiguas o en condiciones de imagen distintas a las de entrenamiento.
- Dependencia de la versión del entorno: los datos provienen de CarRacing-v3 con Gymnasium 1.4; cambios en el entorno o en el renderizado pueden degradar el rendimiento.
- Licencia MIT: permite uso comercial, pero el uso declarado por el autor es investigación y aprendizaje en CarRacing.
- No incluye archivos del juego; el usuario debe instalar `gymnasium[box2d]` por separado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-carracing-road
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-carracing-road.mp4
- Entorno CarRacing (Gymnasium): https://gymnasium.farama.org/environments/box2d/car_racing/
