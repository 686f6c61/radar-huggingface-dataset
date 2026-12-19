# ruslanmv/autoteach-supertuxkart-karts

## Resumen

`autoteach-supertuxkart-karts` es un clasificador de imágenes entrenado para el videojuego de carreras libre SuperTuxKart. Su tarea es binaria: determinar si hay otro kart cerca por delante (`kart_close`, a menos de 12 metros y prácticamente en la trayectoria) o si la carretera está despejada (`clear`, sin nada en los siguientes 35 metros). Lo desarrolla ruslanmv dentro del proyecto BOT-MMORPG-AI.

El modelo emplea una MobileNetV3 con entrada RGB de 224×126 píxeles y dos clases de salida, con un coste de inferencia de aproximadamente 5 ms por imagen en CPU. Se entrenó con datos generados automáticamente mediante PySuperTuxKart2 (`pystk2`), donde la IA propia del juego conduce con 7 rivales y las etiquetas se derivan de la posición real de los karts. El repositorio en Hugging Face tiene un tamaño de 0,0 GB, sin descargas ni likes registrados.

Su relevancia es acotada: se trata de un modelo de investigación y aprendizaje para un entorno de pruebas ("dev-test-world") dentro del ecosistema AutoTeach, no de un modelo de propósito general. La evaluación honesta en 6 pistas no vistas (72 %, 1283/1782) frente al 90 % en pistas de entrenamiento indica una capacidad de generalización limitada, documentada explícitamente por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224×126 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, hash verificado) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3 configurada para clasificación binaria sobre imágenes RGB de 224×126 píxeles. La salida son dos clases: `kart_close` y `clear`. El entrenamiento se realizó con la factoría de modelos de BOT-MMORPG-AI (Premium AutoTeach), utilizando SuperTuxKart 1.5 a través de PySuperTuxKart2 (`pystk2`). En la generación de datos, la IA del propio juego conduce con 7 rivales y las etiquetas se obtienen de la posición real de los karts en la escena, lo que evita etiquetado manual.

El conjunto de entrenamiento cubre 10 pistas y el conjunto de test honesto cubre 6 pistas nunca vistas (Candela City, Cocoa Temple, Snow Mountain, XR591, Ravenbridge Mansion y Sand Track). Los karts situados entre 12 y 35 metros por delante quedaron excluidos de las métricas. No se documenta el número de tokens, la composición del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de modelo. La carga de pesos se realiza de forma segura con `torch.load(weights_only=True)` y verificación de hash.

## Capacidades

- Clasificación binaria de imágenes de SuperTuxKart en dos clases: `kart_close` y `clear`.
- Detección de proximidad de karts por delante en un rango definido (menos de 12 m para `kart_close`, ausencia de karts en 35 m para `clear`).
- Inferencia rápida: aproximadamente 5 ms por imagen en CPU.
- Integración con el pipeline de BOT-MMORPG-AI mediante el comando `predict --bundle autoteach-supertuxkart-karts`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio o texto.

## Casos de uso

- Investigación en visión por computador para juegos: el modelo sirve como caso de estudio reproducible de clasificación de imágenes generadas automáticamente desde un simulador, con separación explícita entre pistas de entrenamiento y de test.
- Aprendizaje de pipelines AutoTeach: permite practicar la generación de datasets etiquetados a partir de la posición real de entidades en un motor de juego, sin etiquetado manual.
- Prototipado de bots de conducción: como módulo de percepción de proximidad, el modelo puede alimentar una política de conducción sencilla que frene o cambie de carril cuando detecta un kart cercano por delante.
- Evaluación de generalización: las 6 pistas no vistas y la comparación con la línea base "siempre clear" (53 %) ofrecen un banco de pruebas para medir sobreajuste en modelos pequeños de visión.
- Docencia y demostración: el modelo se puede ejecutar en CPU en milisegundos, lo que lo hace adecuado para talleres y demostraciones de IA en videojuegos sin necesidad de GPU.
- Integración en el ecosistema BOT-MMORPG-AI: se carga desde ModelHub y se invoca con el CLI del proyecto, útil para validar el flujo completo de descarga, carga segura de pesos e inferencia.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Imágenes reservadas de las pistas de entrenamiento | 90 % (macro-F1 0,90) |
| 6 pistas nunca vistas (test honesto) | 1283 / 1782 (72 %) |
| Línea base "siempre clear" en esas pistas | 940 / 1782 (53 %) |

El error más frecuente es predecir `kart_close` cuando la carretera está despejada (399 veces), a menudo cuando un kart está justo al lado. Los karts entre 12 y 35 metros por delante quedaron fuera de las métricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de MobileNetV3 y la entrada de 224×126, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU (aproximadamente 5 ms por imagen).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB de VRAM.
- Opciones de despliegue: el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-supertuxkart-karts my_picture.png`) y carga directa con PyTorch (`torch.load(weights_only=True)`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 5 ms por imagen en CPU; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| autoteach-supertuxkart-karts | Clasificación binaria en SuperTuxKart | Imagen 224×126 RGB | GPL-3.0 | Hugging Face (0 descargas) |
| Clasificadores MobileNetV3 genéricos (ImageNet) | Clasificación de imágenes en 1000 clases | Imagen 224×224 RGB | Apache-2.0 / BSD | Amplia |
| Otros bundles AutoTeach de BOT-MMORPG-AI | Clasificación específica por juego | Imagen | GPL-3.0 | Hugging Face |

No se dispone de benchmarks comparativos frente a estos modelos en la información proporcionada. La comparación relevante es interna: 72 % en pistas no vistas frente al 53 % de la línea base trivial.

## Limitaciones y advertencias

- Generalización limitada: cae del 90 % en pistas de entrenamiento al 72 % en pistas no vistas, con 399 falsos positivos de `kart_close`.
- Zona ciega: los karts entre 12 y 35 metros por delante no están cubiertos por ninguna clase y quedan fuera de las métricas.
- Confusión lateral: el error típico se produce cuando un kart está al lado, no delante.
- Alcance restringido: solo válido para SuperTuxKart 1.5 con el pipeline de captura de `pystk2`; no es transferible a otros juegos ni a imágenes reales.
- Licencia GPL-3.0: cualquier uso derivado debe respetar las obligaciones de copyleft de la GPL-3.0; el uso comercial está permitido por la licencia, pero con esas obligaciones.
- Uso declarado: investigación y aprendizaje en SuperTuxKart, carreras offline únicamente.
- El autor indica que está entrenando una versión mejorada, por lo que este modelo debe considerarse una iteración temprana.
- No incluye archivos ni arte del juego; SuperTuxKart es código GPL-3.0 y arte CC-BY-SA.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-supertuxkart-karts
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de demostración (Cocoa Temple): https://github.com/ruslanmv/BOT-MMORPG-AI/blob/ultimate/docs/videos/supertuxkart-demo.mp4
- Vídeo en el dataset: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-supertuxkart-karts.mp4
- SuperTuxKart: https://supertuxkart.net/
