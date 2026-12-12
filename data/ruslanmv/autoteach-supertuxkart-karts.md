# ruslanmv/autoteach-supertuxkart-karts

## Resumen

AutoTeach · SuperTuxKart: is a kart close ahead? es un clasificador de imágenes desarrollado por ruslanmv que responde a una pregunta binaria muy concreta dentro del videojuego de carreras libre SuperTuxKart: si hay otro kart a menos de 12 metros justo delante del vehículo (`kart_close`) o si la carretera está despejada en los próximos 35 metros (`clear`). No es un modelo de lenguaje ni un sistema de razonamiento general: es un componente perceptivo pensado para alimentar agentes automáticos de conducción dentro del juego.

El modelo se ha entrenado con la herramienta BOT-MMORPG-AI, un framework del mismo autor orientado a crear bots para juegos mediante aprendizaje supervisado a partir de etiquetas generadas por el propio motor del juego. La arquitectura es una MobileNetV3 que recibe imágenes RGB de 224×126 píxeles y produce dos clases, con un coste de inferencia de aproximadamente 5 ms por imagen en CPU, lo que lo hace apto para bucles de decisión en tiempo real.

Su relevancia es acotada pero clara: demuestra un flujo completo de "AutoTeach" (captura de estado del juego, etiquetado automático y entrenamiento de un clasificador ligero) aplicado a un entorno 3D real como SuperTuxKart 1.5 mediante PySuperTuxKart2. El modelo se distribuye con licencia GPL-3.0 y está pensado para investigación y aprendizaje, no para producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional para clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×126 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (carga mediante `torch.load(weights_only=True)` con verificación de hash) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3 adaptada a clasificación binaria. La entrada es una imagen RGB de 224×126 píxeles capturada desde la cámara del jugador en SuperTuxKart, y la salida son dos clases: `kart_close` (otro kart a menos de 12 m, prácticamente en la trayectoria) y `clear` (nada en los 35 m siguientes). La elección de MobileNetV3 responde a la necesidad de inferencia rápida (unos 5 ms por imagen en CPU) para integrarse en un bucle de conducción autónoma dentro del juego.

Los datos de entrenamiento se generaron con SuperTuxKart 1.5 a través de PySuperTuxKart2 (`pystk2`): la IA propia del juego conduce con 7 rivales y las etiquetas se derivan de la posición real de los karts en cada fotograma, no de anotación manual. El conjunto de entrenamiento cubre 10 pistas y el de evaluación 6 pistas no vistas (Candela City, Cocoa Temple, Snow Mountain, XR591, Ravenbridge Mansion y Sand Track). No se especifican el número de tokens (no aplica), el volumen exacto de imágenes ni si hubo ajuste fino adicional; la model card indica que se está entrenando una versión mejorada.

## Capacidades

- Clasificación binaria de imágenes de juego: distingue entre `kart_close` y `clear` a partir de un fotograma RGB.
- Percepción específica de proximidad frontal: detecta karts a menos de 12 m en la trayectoria y considera despejado hasta 35 m.
- Inferencia de baja latencia: aproximadamente 5 ms por imagen en CPU, adecuada para bucles de decisión en tiempo real.
- Integración con el framework BOT-MMORPG-AI mediante el comando `python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-supertuxkart-karts`.
- Carga segura de pesos con `torch.load(weights_only=True)` y verificación de hash.
- No soporta tool calling, agentes multi-paso, texto, visión general, audio ni capacidades multilingües.

## Casos de uso

- Conducción autónoma dentro de SuperTuxKart: el clasificador se consulta en cada fotograma para decidir si el bot debe frenar, esquivar o mantener el acelerador, usando la señal `kart_close` como disparador de una política de evasión.
- Investigación en percepción para videojuegos: sirve como caso de estudio reproducible de un pipeline AutoTeach completo (captura, etiquetado automático desde el motor y entrenamiento de un clasificador ligero) sobre un entorno 3D libre.
- Docencia y aprendizaje de visión por computador: el modelo y su flujo de entrenamiento permiten ilustrar clasificación de imágenes, generación automática de etiquetas y evaluación en pistas no vistas.
- Benchmark de generalización: las 6 pistas de test no vistas permiten medir la transferencia de un clasificador entrenado en 10 escenarios a entornos nuevos, con una línea base clara (siempre "clear" acierta el 53 %).
- Componente de sistemas multiagente en carreras: puede combinarse con otros clasificadores o políticas para construir un piloto completo por etapas (percepción, decisión, control).
- Pruebas de robustez de bots: al conocer su error típico (falsos positivos de `kart_close` cuando un kart está al lado), se puede usar para evaluar la tolerancia de un agente a percepciones imperfectas.
- Desarrollo de demos offline: integrado en BOT-MMORPG-AI ModelHub para descargar y ejecutar el modelo en carreras offline con fines de demostración.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Imágenes reservadas de las pistas de entrenamiento | 90 % de acierto (macro-F1 0,90) |
| 6 pistas no vistas (test honesto) | 1283 / 1782 (72 %) |
| Línea base "siempre clear" en esas pistas | 940 / 1782 (53 %) |

El error habitual del modelo es predecir `kart_close` cuando la carretera está despejada (399 veces), a menudo cuando un kart está justo al lado. Los karts situados entre 12 y 35 m por delante quedaron fuera de la evaluación. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una MobileNetV3 de clasificación binaria con entrada 224×126 cabe holgadamente en cualquier GPU consumer, aunque la model card no publica cifras exactas.
- GPU recomendadas: no es necesario GPU; el modelo está pensado para ejecutarse en CPU (unos 5 ms por imagen). Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaría con latencia despreciable.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: el flujo oficial es BOT-MMORPG-AI (`bot_mmorpg.plugins.ai_training.cli predict`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: aproximadamente 5 ms por imagen en CPU según la model card; el throughput exacto no está disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach · SuperTuxKart (este modelo) | MobileNetV3 | Imagen 224×126 RGB | 2 | GPL-3.0 | Hugging Face |
| Clasificadores genéricos de ImageNet (p. ej. MobileNetV3 preentrenada) | CNN | Imagen RGB | 1000 | variable | Amplia |
| Otros bundles AutoTeach de BOT-MMORPG-AI | CNN específica por juego | Imagen RGB | variable | GPL-3.0 (previsible) | Hugging Face / GitHub |

No se dispone de datos públicos de rendimiento de alternativas equivalentes entrenadas específicamente para SuperTuxKart, por lo que la comparación cuantitativa con modelos de la misma tarea no está disponible.

## Limitaciones y advertencias

- Sesgo de falsos positivos: el error más frecuente es predecir `kart_close` con la carretera despejada (399 casos), especialmente cuando un kart está justo al lado.
- Zona ciega entre 12 y 35 m: los karts en ese rango quedaron fuera de la evaluación, por lo que el comportamiento del modelo en esa franja no está caracterizado.
- Generalización limitada: el 72 % en pistas no vistas frente al 90 % en pistas de entrenamiento indica una caída notable al cambiar de escenario.
- Entrenado solo con la IA del juego y 7 rivales: puede no cubrir situaciones de conducción humana, configuraciones de dificultad distintas u otras versiones de SuperTuxKart.
- No procesa texto ni mantiene contexto conversacional; no sirve para tareas de lenguaje, agentes generales ni tool calling.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial o distribución de derivados; además, el uso declarado es investigación y aprendizaje en carreras offline.
- No incluye archivos ni arte del juego; SuperTuxKart es código GPL-3.0 y arte CC-BY-SA, con créditos al equipo de SuperTuxKart.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de clasificación errónea en condiciones visuales no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-supertuxkart-karts
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Demo en vídeo (Cocoa Temple, pista no vista): https://github.com/ruslanmv/BOT-MMORPG-AI/blob/ultimate/docs/videos/supertuxkart-demo.mp4
- SuperTuxKart: https://supertuxkart.net/
