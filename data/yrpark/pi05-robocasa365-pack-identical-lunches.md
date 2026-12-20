# yrpark/pi05-robocasa365-pack-identical-lunches

## Resumen

`yrpark/pi05-robocasa365-pack-identical-lunches` es un checkpoint de pi0.5 (familia openpi de Physical Intelligence) especializado en una unica tarea robotica: `PackIdenticalLunches` del benchmark RoboCasa365. Lo publica el usuario yrpark como adaptacion fine-tuned mediante LoRA sobre el modelo base `pi05_base`, que combina un backbone de lenguaje Gemma 2B con un experto de acciones de 300M de parametros.

El modelo resuelve el problema de generar trayectorias de manipulacion (12 dimensiones de accion, horizonte de 50 pasos) a partir de tres vistas de camara (agentview izquierda, eye-in-hand y agentview derecha), un estado de 16 dimensiones y una descripcion textual de la tarea. No es un modelo de proposito general: es un policy de robot de tarea unica entrenado con 501 episodios en formato LeRobot v2.1 sobre un robot PandaOmron.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de fine-tuning de pi0.5 con LoRA para una tarea concreta de RoboCasa365, con el repositorio de pesos (6,3 GB) y la configuracion de entrenamiento (`pi05_robocasa_PackIdenticalLunches` en `src/openpi/training/config.py`) publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): backbone Gemma 2B + experto de acciones de 300M, adaptado con LoRA |
| Parametros totales | no disponible (repo de 6,3 GB; base pi0.5 con Gemma 2B + 300M action expert) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompt = descripcion de tarea, presumiblemente en ingles) |
| Licencia | no disponible |
| Formato de pesos | parametros openpi (`19999/params` y `19999/assets` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo de lenguaje Gemma 2B como backbone de representacion multimodal, acoplado a un experto de acciones de 300M de parametros que produce las acciones continuas del robot. En este checkpoint el ajuste se realiza mediante LoRA sobre el backbone y el experto, partiendo de la inicializacion `pi05_base`.

Las entradas son tres imagenes (agentview izquierda como vista base, camara en la muneca eye-in-hand y agentview derecha), un vector de estado de 16 dimensiones y un prompt textual con la descripcion de la tarea. La salida es una accion de 12 dimensiones de RoboCasa, rellenada a 32, con un horizonte de 50 pasos. El entrenamiento uso 501 episodios de demostraciones de la tarea `PackIdenticalLunches` (robot PandaOmron, formato LeRobot v2.1), durante 20.000 pasos con batch 64, optimizador AdamW con clipping 1.0 y una tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up.

## Capacidades

- Generacion de acciones de manipulacion robotica de 12 dimensiones condicionada por vision y lenguaje.
- Fusion de tres vistas de camara simultaneas (dos vistas de escena y una de muneca).
- Condicionamiento por prompt textual con la descripcion de la tarea.
- Integracion de estado propioceptivo de 16 dimensiones.
- Ejecucion de una unica tarea: `PackIdenticalLunches` de RoboCasa365.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Evaluacion de politicas en RoboCasa365: el checkpoint permite reproducir la tarea `PackIdenticalLunches` y comparar resultados con otras inicializaciones o configuraciones de fine-tuning.
- Linea base para fine-tuning posterior: al estar adaptado con LoRA sobre `pi05_base`, sirve como punto de partida para tareas relacionadas de empaquetado en el mismo entorno.
- Investigacion en aprendizaje por imitacion: los 501 episodios y la receta de entrenamiento documentada permiten estudiar el efecto de LoRA y del numero de pasos en tareas de manipulacion de horizonte largo (50 pasos).
- Pruebas de integracion con openpi: valida el flujo de carga de `19999/params` y `19999/assets` y la configuracion `pi05_robocasa_PackIdenticalLunches` en `src/openpi/training/config.py`.
- Analisis de sensibilidad a vistas de camara: al recibir tres vistas diferenciadas, permite experimentar con ablaciones de entrada en el entorno RoboCasa.
- Demostraciones de robotica simulada: util para generar rollouts en simulacion antes de trasladar politicas a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,3 GB, lo que da una cota inferior del orden de 8-12 GB en funcion de la precision y del overhead de las tres camaras.
- GPU recomendadas: no disponible. Por el tamano del backbone (Gemma 2B) y el experto de 300M, cabria esperar viabilidad en GPU consumer de gama alta, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: openpi (carga de `19999/params` y `19999/assets`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robocasa365-pack-identical-lunches | Gemma 2B + 300M action expert (LoRA) | no disponible | `PackIdenticalLunches` (RoboCasa365) | no disponible | Hugging Face (repo 6,3 GB) |
| `pi05_base` (openpi) | Gemma 2B + 300M action expert | no disponible | Politica generalista pi0.5 | no disponible | openpi |
| Otros checkpoints RoboCasa365 de pi0.5 | no disponible | no disponible | Tareas especificas de RoboCasa365 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de tarea unica: solo esta entrenado para `PackIdenticalLunches`; no generaliza a otras tareas de RoboCasa sin reentrenamiento.
- Licencia no especificada: no se indica la licencia del checkpoint ni la del modelo base, por lo que el uso comercial queda sin aclarar.
- Sin datos de benchmarks: no hay evidencia publicada de tasa de exito ni de robustez en la tarea.
- Dependencia del entorno: requiere exactamente las tres vistas de camara, el estado de 16 dimensiones y el formato de accion de RoboCasa; cualquier desviacion invalida la politica.
- Riesgo de sobreajuste: 501 episodios y 20.000 pasos de LoRA sobre una unica tarea pueden limitar la generalizacion a variaciones de escena o iluminacion.
- Sin informacion sobre sesgos, idiomas soportados ni cuantizaciones disponibles.
- El checkpoint se publica con 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-pack-identical-lunches
- openpi (repositorio del framework): no disponible en la informacion proporcionada
- RoboCasa365: no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
