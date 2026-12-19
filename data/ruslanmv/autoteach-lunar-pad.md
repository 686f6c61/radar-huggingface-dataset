# ruslanmv/autoteach-lunar-pad

## Resumen

`ruslanmv/autoteach-lunar-pad` es un clasificador de imagenes basado en MobileNetV3, entrenado por el autor ruslanmv dentro del proyecto BOT-MMORPG-AI, que predice la posicion relativa de la plataforma de aterrizaje respecto a la nave en el entorno LunarLander-v3 de Gymnasium. El modelo recibe una imagen RGB de 192x128 pixeles y devuelve una de tres clases: `pad_left`, `pad_below` o `pad_right`.

Se trata de un "mundo de prueba para desarrolladores": el propio autor lo describe como una tarea facil de vision por computador (formas claras sobre fondo uniforme) pensada para validar y ajustar el pipeline de entrenamiento de BOT-MMORPG-AI, no como un modelo para jugar ni para produccion. Su relevancia es metodologica: demuestra la cadena completa de generacion de datos etiquetados desde la fisica del juego, fabrica de modelos (`factory.py make lunar`) y evaluacion con vuelos nuevos de semilla distinta.

El repo ocupa 0.0 GB, no registra descargas ni likes, y la model card reporta un acierto de 630/630 en imagenes reservadas de los vuelos de entrenamiento y 1704/1705 en vuelos nuevos, frente a un 811/1705 (48 %) de la linea base que siempre predice la clase mayoritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red convolucional de clasificacion de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 192x128 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pesos PyTorch (`torch.load(weights_only=True)`, con hash de pesos verificado) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3 configurada para clasificacion de imagenes con entrada de 192x128 pixeles en RGB y 3 clases de salida. No hay informacion sobre el numero de parametros, el numero de tokens de entrenamiento (no aplica) ni la composicion exacta del dataset mas alla de lo indicado en la model card.

Los datos provienen de LunarLander-v3 (Gymnasium 1.4). Los vuelos se inician sobre una posicion aleatoria del cielo y combinan el piloto automatico del juego con empujes aleatorios. Las etiquetas se derivan de la fisica del juego y se descartaron las posiciones fuera de pantalla y las cercanas a los bordes. El modelo se genero con la fabrica de modelos de BOT-MMORPG-AI mediante el comando `factory.py make lunar`. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, lo cual es coherente con un clasificador supervisado.

## Capacidades

- Clasificacion de imagenes en tres clases: `pad_left`, `pad_below` y `pad_right`.
- Entrada de imagen RGB de 192x128 pixeles.
- Prediccion de la posicion relativa de la plataforma de aterrizaje respecto a la nave en LunarLander-v3.
- Carga segura de pesos con `torch.load(weights_only=True)` y verificacion de hash.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Validacion del pipeline de entrenamiento de BOT-MMORPG-AI: el modelo sirve como test world para comprobar que la generacion de datos desde la fisica del juego, el etiquetado y la fabrica de modelos producen un clasificador funcional antes de escalar a juegos mas complejos.
- Prueba de regresion de la fabrica de modelos: al ejecutar `factory.py make lunar` se puede comparar el acierto en vuelos nuevos (1704/1705) con el valor de referencia y detectar roturas en el pipeline.
- Generacion de datos sinteticos etiquetados: el flujo de vuelos con piloto automatico y empujes aleatorios puede reutilizarse para crear datasets de vision con etiquetas derivadas de la fisica en otros entornos de Gymnasium.
- Investigacion en aprendizaje por imitacion de bajo coste: el modelo ilustra como un clasificador pequeno (MobileNetV3) resuelve una subtarea de control a partir de imagenes, util como linea base en experimentos de imitacion.
- Docencia y demostraciones: por su tamano reducido y su tarea acotada, es adecuado para explicar el ciclo completo de un proyecto de IA para juegos (entorno, datos, etiquetas, entrenamiento, evaluacion).
- Integracion como modulo auxiliar en un bot de LunarLander: el clasificador podria alimentar una politica de control que decida hacia donde empujar segun la posicion de la plataforma, aunque el autor advierte que el modelo esta pensado para desarrolladores y no para jugar.

## Benchmarks y rendimiento

| Test | Acierto |
|---|---|
| Imagenes reservadas de los vuelos de entrenamiento | 630 / 630 |
| Vuelos nuevos, grabados despues con otra semilla | 1704 / 1705 |
| Linea base (siempre la clase mas comun) | 811 / 1705 (48 %) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor senala que la tarea es facil porque la plataforma y la nave son formas claras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por tratarse de una MobileNetV3 con entrada de 192x128, es esperable que quepa en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: si, por el tipo de arquitectura, aunque no se especifica el modelo concreto.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(weights_only=True)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia de clasificadores de vision basados en MobileNetV3 para tareas acotadas de juegos, pero no se dispone de datos de alternativas concretas.

## Limitaciones y advertencias

- Es un "mundo de prueba para desarrolladores": el propio autor indica que esta hecho para ajustar el entrenamiento de BOT-MMORPG-AI, no para jugar.
- La tarea es facil (formas claras sobre fondo uniforme); el acierto elevado no es representativo de tareas de vision mas complejas.
- Se descartaron las posiciones fuera de pantalla y las cercanas a los bordes, por lo que el modelo puede fallar en esos casos.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de la distribucion de LunarLander-v3.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni agentes.
- Licencia MIT, sin restricciones conocidas para uso comercial; no se incluyen ficheros del juego.
- El repo no registra descargas ni likes, lo que sugiere un uso muy limitado y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-lunar-pad
- Video de demostracion: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-lunar-pad.mp4
- Entorno LunarLander de Gymnasium: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Instalacion del entorno: `pip install "gymnasium[box2d]"`
