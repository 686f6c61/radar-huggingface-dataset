# xiazaishuo/claws-kungfumaster

## Resumen

Claws: Kung-Fu Master es un modelo del mundo (world model) neuronal que reproduce el videojuego de Atari *Kung-Fu Master* fotograma a fotograma. Lo desarrolla el equipo de SAILab (Zaishuo Xia, Shawheen Naderi, Weyl Lu y Yubei Chen) y se publica junto al articulo *Cloning Atari Worlds: Learning Games in the Weights* (arXiv:2612.13841). El modelo no es un generador de texto ni un LLM: es un Transformer que predice el siguiente estado de memoria del emulador de Atari a partir del estado actual y de la accion del jugador, de modo que la partida completa se ejecuta dentro de la red neuronal.

Su relevancia practica es que permite entrenar agentes de aprendizaje por refuerzo (PPO) sin instanciar el emulador real, acelerando y simplificando el bucle de entrenamiento. Segun la model card, los agentes entrenados dentro del world model alcanzan 40.983 ± 626 puntos en el juego real, frente a 38.182 ± 2.068 de los entrenados directamente en Atari, con 10 millones de pasos y 3 semillas.

El repositorio ocupa 0,2 GB e incluye el world model (`ema_only.pt`) y tres agentes PPO entrenados en su interior (`s0.pt`, `s1.pt`, `s2.pt`). La licencia es GPL-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo del mundo, predice el siguiente estado de memoria de Atari) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-2.0 |
| Formato de pesos | PyTorch (`.pt`: `ema_only.pt`, `s0.pt`, `s1.pt`, `s2.pt`) |

## Arquitectura y entrenamiento

El modelo es un Transformer que modela la dinamica del emulador de Atari: recibe el estado de memoria actual y la accion y predice el estado siguiente. Ademas de sus propias predicciones, lee unos pocos bytes de registros de hardware en cada fotograma, lo que actua como anclaje para evitar la deriva acumulada a lo largo de la partida. El modelo se ejecuta de forma autorregresiva sobre sus propias salidas, reproduciendo la partida fotograma a fotograma.

Los detalles de entrenamiento (numero de tokens o fotogramas, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica que el modelo se aprende a partir de datos y que el pipeline es de aprendizaje por refuerzo; los agentes PPO incluidos se entrenaron con 10 millones de pasos, 3 semillas y evaluacion sobre 64 partidas completas por semilla. El articulo asociado (arXiv:2612.13841) es la referencia tecnica completa.

## Capacidades

- Prediccion del siguiente estado de memoria de *Kung-Fu Master* en Atari, fotograma a fotograma.
- Ejecucion autorregresiva del juego completo dentro de la red, sin emulador.
- Lectura de bytes de registros de hardware por fotograma para corregir la deriva.
- Entorno de entrenamiento para agentes de RL (PPO) mediante el modulo `claws.rl.ppo`.
- Evaluacion de agentes entrenados en el world model contra el juego real (`claws.rl.evaluate`).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingues ni vision general.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Entrenamiento de agentes de RL sin emulador: usar `python -m claws.rl.ppo --game kungfumaster --env wm --obs state` para entrenar politicas PPO dentro del world model, reduciendo la dependencia del emulador de Atari durante el bucle de entrenamiento.
- Evaluacion de transferencia sim-a-real: entrenar en el world model y validar con `claws.rl.evaluate --no-wm` sobre partidas reales de Atari para medir la brecha entre el entorno aprendido y el juego original.
- Investigacion en world models: estudiar como un Transformer aprende la dinamica exacta de un emulador de memoria y cuanto error acumula en rollouts largos.
- Benchmarking de algoritmos de RL: comparar variantes de PPO u otros algoritmos sobre un entorno reproducible y de bajo coste computacional.
- Reproduccion de resultados del articulo: los tres agentes incluidos (`s0.pt`, `s1.pt`, `s2.pt`) permiten replicar la comparativa de puntuaciones publicada sin reentrenar.
- Demostracion interactiva: la version jugable en navegador publicada en sailab.ai permite inspeccionar visualmente la fidelidad del modelo del mundo frente al juego original.
- Estudio de anclaje por registros de hardware: analizar el efecto de leer bytes de registros en cada fotograma sobre la estabilidad de rollouts largos.

## Benchmarks y rendimiento

| Metodo | Puntuacion en Kung-Fu Master real |
|---|---:|
| Entrenado en Claws (world model) | 40.983 ± 626 |
| Entrenado en Atari real | 38.182 ± 2.068 |

Datos de la model card: 10 millones de pasos de agente, 3 semillas, 64 partidas completas por semilla, media ± error estandar. No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 0,2 GB, lo que sugiere que el modelo cabe con holgura en GPU de consumo, aunque no se confirma el tamano exacto de los pesos.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible ejecutarlo en GPU consumer (por ejemplo, RTX 3060 o superiores), pero no hay datos oficiales.
- Opciones de despliegue: el flujo oficial usa PyTorch (`pip install -e '.[torch]'`) y `huggingface_hub` para descargar los assets; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan otros world models de Atari comparables (por ejemplo, basados en Dreamer o simuladores neuronales de emuladores) con datos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en *Kung-Fu Master* de Atari; no generaliza a otros juegos ni a otras tareas.
- Depende de la lectura de bytes de registros de hardware en cada fotograma; sin ese anclaje, la fidelidad de rollouts largos puede degradarse.
- Riesgo de deriva acumulada al ejecutarse sobre sus propias predicciones durante partidas largas.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, matematicas ni multilingues.
- Licencia GPL-2.0: impone obligaciones de copyleft para obras derivadas y puede restringir su integracion en productos propietarios; revisar compatibilidad antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones independientes fuera del articulo de los autores.

## Enlaces

- Hugging Face: https://huggingface.co/xiazaishuo/claws-kungfumaster
- Articulo (arXiv): https://arxiv.org/abs/2612.13841
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.13841
- Codigo: https://github.com/sailab-ai/claws
- Pagina del proyecto: https://sailab.ai/cloning-atari-worlds/
- Demo jugable en navegador: https://sailab.ai/cloning-atari-worlds/play/
- Documentacion de evaluacion: https://github.com/sailab-ai/claws/blob/main/docs/evaluation.md
