# xiazaishuo/claws-qbert

## Resumen

Claws: Q*bert es un world model neuronal del juego de Atari Q*bert, desarrollado por Zaishuo Xia, Shawheen Naderi, Weyl Lu y Yubei Chen (SAILab) y publicado en el articulo *Cloning Atari Worlds: Learning Games in the Weights* (arXiv:2612.13841). Se trata de un Transformer que predice el siguiente estado de memoria del juego a partir del estado actual y de la accion seleccionada, permitiendo simular el juego completo dentro de una red neuronal entrenada a partir de datos.

El modelo no es un modelo de lenguaje: su proposito es servir de entorno o simulador aprendido (world model) para entrenar agentes de reinforcement learning sin necesidad de ejecutar el emulador real de Atari. Ademas de sus propias predicciones, el modelo lee unos pocos bytes de registros hardware en cada frame para mantener la coherencia del estado.

Su relevancia radica en que los agentes PPO entrenados dentro de este world model alcanzan una puntuacion media de 13.816 ± 1.024 en Q*bert real, frente a 14.538 ± 488 de los agentes entrenados directamente en Atari, lo que demuestra que es posible entrenar politicas competitivas en un entorno neuronal clonado. El repositorio ocupa 0,2 GB y contiene el world model y tres agentes PPO entrenados con semillas distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (world model que predice el siguiente estado de memoria del juego) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-2.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un Transformer que opera como world model de Q*bert: recibe el estado actual de la memoria del juego junto con la accion y predice el siguiente estado de memoria. El modelo funciona de forma autorregresiva sobre sus propias predicciones y, ademas, lee unos pocos bytes de registros hardware en cada frame, lo que le permite mantener la fidelidad del estado a lo largo de la partida. La model card lo describe como "un juego de Atari completo ejecutandose dentro de una red neuronal", aprendido a partir de datos y exacto frame a frame.

El entrenamiento se realizo sobre datos del juego Q*bert (no se especifica el numero de tokens ni de frames en la informacion disponible). Los agentes incluidos en el repositorio se entrenaron con PPO dentro del world model durante 10 millones de pasos, con 3 semillas, y se evaluaron con 64 partidas completas por semilla. No se dispone de informacion detallada sobre la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del propio esquema de world model con lectura parcial de registros hardware.

## Capacidades

- Prediccion del siguiente estado de memoria del juego Q*bert a partir del estado actual y la accion.
- Simulacion autorregresiva de partidas completas dentro de la red neuronal.
- Lectura de bytes de registros hardware por frame para mantener la coherencia del estado.
- Sirve como entorno de entrenamiento para agentes de reinforcement learning (PPO).
- Incluye tres agentes PPO preentrenados (s0.pt, s1.pt, s2.pt) entrenados dentro del world model.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- No dispone de tool calling, soporte de agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Entrenamiento de agentes de RL sin emulador: el modelo actua como entorno sustituto de Atari Q*bert, permitiendo entrenar politicas PPO con `python -m claws.rl.ppo --game qbert --env wm --obs state --steps 10000000` sin ejecutar el emulador real.
- Evaluacion de transferencia sim-a-real: los agentes entrenados en el world model se evaluan en Atari real con `python -m claws.rl.evaluate --agent runs/qbert/agent.pt --games 64 --no-wm`, lo que permite medir la brecha entre el entorno aprendido y el juego original.
- Investigacion en world models: el modelo sirve como banco de pruebas para estudiar la fidelidad de simuladores neuronales de juegos de Atari frame a frame.
- Reproduccion de experimentos: el repositorio incluye tres agentes PPO con semillas distintas y los scripts de entrenamiento y evaluacion, lo que facilita la replicacion de los resultados publicados.
- Desarrollo de entornos acelerados en GPU: al ejecutarse integramente en PyTorch, el world model puede aprovechar aceleracion por GPU para generar transiciones de entrenamiento sin depender del emulador.
- Comparacion de metodologias de RL: permite contrastar politicas entrenadas en entorno aprendido frente a politicas entrenadas en Atari real bajo el mismo protocolo de evaluacion (64 partidas completas por semilla).
- Demostracion interactiva: la model card enlaza una version jugable en navegador en `https://sailab.ai/cloning-atari-worlds/play/`, util para inspeccionar cualitativamente la fidelidad del simulador.

## Benchmarks y rendimiento

| Metodo | Puntuacion en Q*bert real |
|---|---:|
| Entrenado en Claws (world model) | 13.816 ± 1.024 |
| Entrenado en Atari real | 14.538 ± 488 |

Datos con 10 millones de pasos de agente, 3 semillas y 64 partidas completas por semilla; se reporta media ± error estandar. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, pero no se especifica el tamano exacto de los pesos ni la VRAM necesaria.
- GPU recomendadas: no disponible. Al ejecutarse en PyTorch, puede usar GPU NVIDIA con CUDA; no se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: presumiblemente si, dado el tamano del repositorio (0,2 GB), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el flujo oficial usa el paquete `claws` instalado con `pip install -e '.[torch]'` y descarga de assets con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a la categoria de world models de videojuegos de Atari entrenados como simuladores neuronales, y no se han incluido alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claws: Q*bert | no disponible | no disponible | 13.816 ± 1.024 en Q*bert real | GPL-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Q*bert; no es un modelo de proposito general ni un modelo de lenguaje.
- La licencia GPL-2.0 impone obligaciones de copyleft: cualquier distribucion de obras derivadas debe publicarse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El rendimiento de los agentes entrenados en el world model (13.816 ± 1.024) es ligeramente inferior al de los entrenados en Atari real (14.538 ± 488), lo que indica una brecha sim-a-real no nula.
- El modelo depende de la lectura de bytes de registros hardware por frame; no se especifica en la informacion disponible que ocurre si esos registros no estan disponibles o son inconsistentes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido habitual (el modelo predice estados, no texto), limitaciones de contexto ni caveats adicionales para produccion.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica que el modelo es reciente y no ha sido ampliamente validado por la comunidad.
- No se especifican los parametros totales ni la longitud de contexto, lo que dificulta estimar requisitos de recursos con precision.

## Enlaces

- Hugging Face: https://huggingface.co/xiazaishuo/claws-qbert
- Paper (arXiv): https://arxiv.org/abs/2612.13841
- Paper en Hugging Face: https://huggingface.co/papers/2612.13841
- Codigo: https://github.com/sailab-ai/claws
- Pagina del proyecto: https://sailab.ai/cloning-atari-worlds/
- Demo jugable en navegador: https://sailab.ai/cloning-atari-worlds/play/
- Documentacion de evaluacion: https://github.com/sailab-ai/claws/blob/main/docs/evaluation.md
