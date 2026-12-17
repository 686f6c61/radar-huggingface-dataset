# yrpark/pi05-robocasa365-garnish-pancake

## Resumen

`yrpark/pi05-robocasa365-garnish-pancake` es un checkpoint de política robótica basado en pi0.5 (openpi), inicializado desde `pi05_base` y ajustado mediante LoRA sobre Gemma 2B más un experto de acciones de 300 M de parámetros. El modelo resuelve una única tarea de manipulación: la preparación del plato `GarnishPancake` dentro del conjunto de demostraciones RoboCasa365, con robot PandaOmron y 503 episodios en formato LeRobot v2.1.

No es un modelo de lenguaje conversacional, sino un modelo visión-lenguaje-acción (VLA) que consume tres cámaras (agentview-left, eye-in-hand y agentview-right), un vector de estado de 16 dimensiones y un prompt de descripción de tarea, y produce acciones continuas de 12 dimensiones (rellenadas a 32) con horizonte de 50 pasos. Su relevancia es acotada: es un artefacto experimental de ajuste fino con 0 descargas y 0 likes, útil como referencia de reproducción de un pipeline openpi concreto y no como modelo de propósito general.

El repositorio ocupa 6,3 GB e incluye los pesos en `19999/params` junto con las estadísticas de normalización en `19999/assets`. La configuración asociada es `pi05_robocasa_GarnishPancake` dentro de `src/openpi/training/config.py` del proyecto `tactile_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5: backbone Gemma 2B con LoRA + experto de acciones de 300 M |
| Parametros totales | No disponible (Gemma 2B + 300 M de experto de acciones, mas adaptadores LoRA) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt es una descripcion de tarea en texto) |
| Licencia | No disponible |
| Formato de pesos | No disponible (checkpoint openpi en `19999/params` y `19999/assets`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un backbone de lenguaje Gemma 2B adaptado con LoRA que actua como codificador de la observacion multimodal (tres vistas de camara mas estado proprioceptivo de 16 dimensiones) y un experto de acciones de 300 M de parametros que genera las acciones robóticas. La salida es una accion de 12 dimensiones del espacio de RoboCasa, rellenada a 32, con horizonte de prediccion de 50 pasos.

El ajuste se realizo sobre las demostraciones de la tarea compuesta `GarnishPancake` de RoboCasa365 (robot PandaOmron, 503 episodios, LeRobot v2.1). El entrenamiento fue de 20.000 pasos con batch 64, optimizador AdamW con clipping de gradiente 1.0 y tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un ajuste por imitacion supervisada sobre demostraciones, no hay evidencia de tales etapas.

## Capacidades

- Generacion de acciones continuas de 12 dimensiones (rellenadas a 32) para control robótico en RoboCasa, con horizonte de 50 pasos.
- Fusion multimodal de tres camaras: agentview-left (vista base), eye-in-hand (muneca) y agentview-right.
- Condicionamiento por prompt de texto con la descripcion de la tarea.
- Consumo de estado proprioceptivo de 16 dimensiones.
- Ejecucion de una unica tarea de manipulacion: `GarnishPancake`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, modo de razonamiento extendido, vision general, audio ni generacion de texto libre.

## Casos de uso

- Reproduccion de experimentos openpi: el checkpoint permite reproducir el ajuste fino de pi0.5 sobre una tarea de RoboCasa365 con la configuracion `pi05_robocasa_GarnishPancake`, util para validar pipelines de entrenamiento e inferencia.
- Evaluacion de LoRA en VLA: sirve como referencia para medir el efecto de adaptar Gemma 2B con LoRA mas un experto de acciones de 300 M en una tarea de manipulacion concreta.
- Punto de partida para ajuste fino adicional: al estar inicializado desde `pi05_base` y entrenado sobre 503 episodios de una tarea compuesta, puede usarse como inicializacion para tareas relacionadas de RoboCasa365.
- Investigacion en imitacion supervisada robótica: permite analizar el comportamiento de una política entrenada con 20.000 pasos y batch 64 sobre demostraciones LeRobot v2.1.
- Pruebas de integracion de camaras y estado en robótica: el modelo consume explicitamente tres vistas y un vector de estado de 16 dimensiones, por lo que es util para validar el pipeline de observaciones de un robot PandaOmron.
- Benchmarking interno de politicas VLA: puede compararse frente a otros checkpoints de la misma familia pi0.5 sobre la misma tarea `GarnishPancake` para estudiar variabilidad de entrenamiento.
- Docencia y prototipado de VLA: con 6,3 GB de repositorio y una configuracion concreta, sirve como ejemplo reproducible de un ajuste fino de política robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 6,3 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el checkpoint sigue el formato de openpi (`19999/params` y `19999/assets`) y la configuracion `pi05_robocasa_GarnishPancake` de `src/openpi/training/config.py`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yrpark/pi05-robocasa365-garnish-pancake | Gemma 2B + 300 M experto de acciones (mas LoRA) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| pi05_base (openpi) | No disponible | No disponible | No disponible | No disponible | Referenciado como inicializacion |
| Otros checkpoints pi0.5 de RoboCasa365 | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a lo indicado.

## Limitaciones y advertencias

- Es un modelo de tarea unica: solo esta entrenado para `GarnishPancake`; no se documenta generalizacion a otras tareas.
- Repositorio sin traccion: 0 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia de openpi y de Gemma 2B antes de cualquier despliegue.
- Idiomas no disponibles: el prompt es una descripcion de tarea en texto, pero no se documenta el tratamiento multilingue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito de la tarea ni de robustez ante variaciones de iluminacion, posicion de objetos o camaras.
- Dependencia de la configuracion de openpi: la inferencia requiere el codigo y la configuracion `pi05_robocasa_GarnishPancake` de `tactile_base`, lo que limita su portabilidad a otros frameworks.
- Riesgo de sobreajuste a las 503 demostraciones: al ser un ajuste fino sobre un conjunto pequeno y una sola tarea, la generalizacion fuera de la distribucion de entrenamiento no esta garantizada.
- Requisitos de hardware no documentados: no se puede planificar el despliegue sin estimar VRAM a partir del tamano de los pesos y del experto de acciones.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-garnish-pancake
- Repositorio openpi: no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
- Dataset RoboCasa365: no disponible en la informacion proporcionada
