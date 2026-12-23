# xiazaishuo/claws-hero

## Resumen

Claws: H.E.R.O. es un modelo del mundo (world model) para el juego de Atari H.E.R.O., desarrollado por el equipo sailab-ai (Zaishuo Xia, Shawheen Naderi, Weyl Lu y Yubei Chen) y publicado en el artículo *Cloning Atari Worlds: Learning Games in the Weights* (arXiv:2612.13841). Se trata de un Transformer que predice el siguiente estado de memoria del juego a partir del estado actual y de la acción seleccionada, de modo que el juego completo se ejecuta dentro de la red neuronal, fotograma a fotograma.

El modelo es relevante porque demuestra que un world model neuronal puede sustituir al emulador real durante el entrenamiento de agentes de refuerzo: los agentes PPO entrenados dentro de Claws alcanzan una puntuación de 15.495 ± 961 en el H.E.R.O. real, frente a 14.291 ± 332 de los entrenados directamente en Atari, con 10 millones de pasos y 3 semillas. El repositorio ocupa 0,2 GB e incluye los pesos del world model y tres agentes PPO entrenados en su interior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (world model autoregresivo sobre el estado de memoria del juego) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Claws: H.E.R.O. es un Transformer que modela la dinámica del juego de Atari H.E.R.O. a nivel de estado de memoria: dado el estado actual y una acción, predice el siguiente estado. El modelo opera sobre sus propias predicciones (rollout autoregresivo) y además lee unos pocos bytes de registros hardware en cada fotograma, lo que le permite mantener la coherencia exacta del estado del juego a lo largo del tiempo.

El entrenamiento se realiza a partir de datos del juego real (no se especifica el número de tokens ni la composición exacta del dataset en la información disponible). Sobre el world model se entrenan agentes PPO mediante `claws.rl.ppo` con 10 millones de pasos y 3 semillas; los agentes resultantes se evalúan en el emulador real de Atari con 64 partidas completas por semilla. No se menciona el uso de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Predicción del siguiente estado de memoria del juego H.E.R.O. a partir del estado actual y la acción.
- Ejecución completa del juego dentro de la red neuronal (rollout autoregresivo sobre predicciones propias).
- Lectura de bytes de registros hardware por fotograma para mantener la exactitud del estado.
- Entrenamiento de agentes de refuerzo (PPO) dentro del world model.
- Evaluación de agentes entrenados en el world model contra el emulador real de Atari.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión ni tool calling.

## Casos de uso

- Entrenamiento de agentes de refuerzo sin emulador: el world model sustituye al emulador de Atari durante el entrenamiento PPO, reduciendo la dependencia de la emulación en tiempo real y permitiendo entrenar con el comando `python -m claws.rl.ppo --game hero --env wm`.
- Evaluación de transferencia sim-to-real: los agentes entrenados dentro de Claws se puntúan en el H.E.R.O. real con `claws.rl.evaluate`, lo que permite medir la fidelidad del world model como entorno de entrenamiento.
- Investigación en modelado de dinámicas: el modelo sirve como banco de pruebas para estudiar cómo de exacto puede ser un Transformer al predecir la evolución de un estado de memoria de un videojuego.
- Reproducción de experimentos: el repositorio incluye tres agentes PPO (s0.pt, s1.pt, s2.pt) y el world model (ema_only.pt), lo que facilita replicar los resultados del artículo.
- Desarrollo de entornos neuronales para RL: el código `claws` permite adaptar el pipeline a otros juegos de Atari si se dispone de datos de entrenamiento equivalentes.
- Demostración interactiva: el proyecto ofrece una versión jugable en navegador en sailab.ai, útil para validar cualitativamente la fidelidad del world model.

## Benchmarks y rendimiento

| Modelo / agente | Puntuación en H.E.R.O. real |
|---|---:|
| Agente entrenado en Claws | 15.495 ± 961 |
| Agente entrenado en Atari real | 14.291 ± 332 |

Medición: 10 millones de pasos de agente, 3 semillas, 64 partidas completas por semilla, media ± error estándar. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,2 GB, lo que sugiere que los pesos caben en GPU consumer, pero no se especifica).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: PyTorch (instalación con `pip install -e '.[torch]'`), descarga de pesos con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables de world models de Atari en la información suministrada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el juego H.E.R.O. de Atari; no generaliza a otros juegos ni tareas.
- No es un modelo de lenguaje: no soporta generación de texto, código ni capacidades multilingües.
- La licencia GPL-2.0 impone obligaciones de copyleft: cualquier distribución de obras derivadas debe publicarse bajo la misma licencia, lo que puede condicionar el uso comercial.
- El modelo depende de la lectura de bytes de registros hardware por fotograma, por lo que su funcionamiento está ligado a la implementación concreta del entorno.
- No se especifican sesgos, tasas de alucinación ni límites de contexto en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/xiazaishuo/claws-hero
- Paper (Hugging Face): https://huggingface.co/papers/2612.13841
- arXiv: https://arxiv.org/abs/2612.13841
- Código: https://github.com/sailab-ai/claws
- Documentación de evaluación: https://github.com/sailab-ai/claws/blob/main/docs/evaluation.md
- Página del proyecto: https://sailab.ai/cloning-atari-worlds/
- Demo jugable: https://sailab.ai/cloning-atari-worlds/play/
