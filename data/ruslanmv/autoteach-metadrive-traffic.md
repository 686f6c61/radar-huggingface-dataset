# ruslanmv/autoteach-metadrive-traffic

## Resumen

`autoteach-metadrive-traffic` es un clasificador de imagenes binario desarrollado por el usuario ruslanmv dentro del proyecto BOT-MMORPG-AI. Toma la vista de la camara del coche en el simulador de conduccion MetaDrive y decide entre dos clases: `car_close` (otro vehiculo a menos de 12 m, en el mismo carril o el adyacente) y `road_clear` (nada en 40 m). El modelo se presenta explicitamente como un "mundo de prueba para desarrolladores", destinado a validar el pipeline de entrenamiento AutoTeach, no como un producto final.

Tecnicamente es una MobileNetV3 de vision por computador con entrada RGB de 160x90 y dos clases de salida, entrenada con 4.577 imagenes etiquetadas a partir de las posiciones del simulador (etiquetado automatico, sin anotacion humana). El autor reporta una precision del 93 % (155/167) sobre mapas nuevos no vistos durante el entrenamiento, frente al 67 % de una linea base trivial que siempre predice `car_close`. Su relevancia es metodologica: demuestra un flujo completo de generacion de datos sinteticos, entrenamiento y evaluacion honesta en un dominio de simulacion, con licencia Apache-2.0 y sin dependencias de ficheros del juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional para clasificacion de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas son `car_close` y `road_clear`) |
| Licencia | Apache-2.0 |
| Formato de pesos | pesos PyTorch (`torch.load` con `weights_only=True`), con hash SHA-256 verificado; manifiesto en `student_manifest.json` |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3 adaptada por la factoria de modelos de BOT-MMORPG-AI, con entrada de imagen RGB de 160x90 pixeles y una cabeza de clasificacion de dos clases. No es un modelo de lenguaje ni un transformer: es un clasificador de vision puro, por lo que no hay ventana de contexto, tokenizador ni mecanismos de atencion autoregresiva. El preprocesamiento, las clases y los hashes de los pesos se documentan en `student_manifest.json`.

El conjunto de entrenamiento de la version 2 consta de 4.577 imagenes extraidas de cinco grabaciones de MetaDrive 0.4.3 (trafico ligero, normal y denso, sobre multiples mapas), capturadas con la camara montada en el coche a 320x180 y conducidas por el conductor basado en reglas propio de MetaDrive. Las etiquetas se derivan automaticamente de las posiciones de los vehiculos en el simulador. Se excluyeron deliberadamente las imagenes con el coche mas cercano entre 12 m y 40 m, porque a esas distancias la apariencia visual es ambigua (19 m y 21 m se ven igual). No se menciona uso de RLHF, DPO ni ajuste por refuerzo; el entrenamiento es de clasificacion supervisada con etiquetas sinteticas.

## Capacidades

- Clasificacion binaria de imagen: distingue `car_close` (vehiculo a menos de 12 m, mismo carril o adyacente) de `road_clear` (nada en 40 m).
- Deteccion de proximidad de trafico desde la camara frontal del vehiculo en MetaDrive.
- Inferencia sobre imagenes individuales mediante el CLI de BOT-MMORPG-AI (`predict --bundle autoteach-metadrive-traffic`).
- Carga segura de pesos: `torch.load(weights_only=True)` con verificacion de hash SHA-256.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni vision general fuera del dominio de MetaDrive.
- No tiene modo de pensamiento ni etiquetas think.

## Casos de uso

- Validacion del pipeline AutoTeach: el modelo sirve como caso de prueba de extremo a extremo para comprobar que la factoria de modelos de BOT-MMORPG-AI genera datos, entrena y evalua correctamente en un simulador nuevo antes de aplicarlo a otros juegos.
- Investigacion en conduccion autonoma simulada: permite estudiar como de bien generaliza un clasificador ligero de vision desde mapas de entrenamiento a mapas nuevos, con una metrica honesta (155/167 en mapas no vistos).
- Generacion de etiquetas sinteticas para nuevos datasets: al estar entrenado con etiquetas derivadas del simulador, puede usarse para preetiquetar rapidamente capturas de camara en experimentos de MetaDrive y comparar contra la verdad del simulador.
- Linea base de referencia en benchmarks de simulacion: con 93 % en mapas nuevos frente al 67 % de la linea base trivial, sirve como suelo minimo que cualquier modelo mas complejo (deteccion de objetos, segmentacion) debe superar.
- Prototipado de asistentes de aparcamiento o seguimiento de carril en simulacion: la salida binaria de proximidad puede alimentar una logica sencilla de frenado o alerta en un bucle de control de MetaDrive.
- Docencia y aprendizaje: el repositorio BOT-MMORPG-AI y este bundle permiten a estudiantes reproducir un flujo completo de vision por computador con datos sinteticos, desde la captura hasta la evaluacion en mapas nuevos.
- Analisis de trafico en grabaciones: procesar fotogramas de una grabacion de MetaDrive para contar cuantos instantes hay un coche cerca por delante, util para caracterizar la densidad de trafico de un escenario.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Imagenes reservadas de las conducciones de entrenamiento (960 imagenes) | 97,5 % de acierto, macro-F1 0,975 |
| Mapas nuevos grabados despues (prueba honesta) | 155 / 167 (93 %); la version 1 obtuvo 121 / 167 |
| Conduccion de un minuto en otro mapa nuevo | 467 / 574 (81 %); la version 1 obtuvo 306 / 574 |
| Linea base trivial ("siempre car_close") en mapas nuevos | 112 / 167 (67 %) |
| F1 para deteccion de coche cercano en mapas nuevos | 0,95 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son las unicas reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una MobileNetV3 con entrada de 160x90 pixeles, el requisito es muy bajo y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamano de la red, cualquier GPU con soporte PyTorch (incluidas integradas o CPU) es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta actual; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el bundle se ejecuta con el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-metadrive-traffic my_picture.png`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo es un clasificador binario especifico de MetaDrive, por lo que las alternativas naturales (detectores de objetos como YOLO o clasificadores de vision genericos) no tienen resultados publicados en este mismo benchmark. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgo de dominio: el modelo funciona mejor con la vista de la camara montada en el coche; la camara en tercera persona (chase camera) tiene una apariencia distinta y no esta cubierta por el entrenamiento.
- Falsos positivos en trafico denso: en la conduccion de un minuto con mucho trafico, dijo `car_close` en 43 de 69 imagenes que en realidad estaban despejadas; el autor advierte explicitamente de que no debe usarse en solitario.
- Zona ciega entre 12 m y 40 m: las imagenes con el coche mas cercano en ese rango se excluyeron del entrenamiento por ambiguedad visual, por lo que el modelo no tiene una clase intermedia y puede comportarse de forma impredecible en esa franja.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se manifiesta como falsos positivos o falsos negativos; el autor documenta ambos y no garantiza precision fuera de los mapas evaluados.
- No apto para conduccion real: el propio autor lo declara "not for real driving"; es un mundo de prueba para desarrolladores.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo no incluye ficheros del juego MetaDrive y su uso queda ligado a las condiciones de dicho simulador (tambien Apache-2.0).
- Repositorio vacio en Hugging Face: el tamano del repo figura como 0.0 GB y no hay descargas ni likes, por lo que la disponibilidad de los pesos no esta confirmada en la informacion proporcionada.
- Idiomas: no aplica, pero tampoco hay soporte de texto; las unicas salidas son las dos etiquetas en ingles `car_close` y `road_clear`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-metadrive-traffic
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Video de demostracion (conduccion de un minuto): https://github.com/ruslanmv/BOT-MMORPG-AI/blob/ultimate/docs/videos/metadrive-demo.mp4
- Video de evidencia en Hugging Face: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-metadrive-traffic.mp4
- Simulador MetaDrive: https://github.com/metadriverse/metadrive
- Python 3.11: https://www.python.org/downloads/
