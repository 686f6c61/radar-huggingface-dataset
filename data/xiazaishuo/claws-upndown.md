# xiazaishuo/claws-upndown

## Resumen

Claws: Up'n Down es un world model neuronal que reproduce de forma exacta el estado de memoria del juego de Atari Up'n Down fotograma a fotograma. Lo desarrolla el equipo de Sailab (Zaishuo Xia, Shawheen Naderi, Weyl Lu y Yubei Chen) dentro del trabajo *Cloning Atari Worlds: Learning Games in the Weights* (arXiv:2612.13841). El modelo es un Transformer que predice el siguiente estado de memoria del juego a partir del estado actual y de la accion seleccionada, y funciona enteramente sobre sus propias predicciones.

Su relevancia radica en que permite entrenar agentes de refuerzo (PPO) dentro de la simulacion neuronal, sin acceso al emulador original, y transferirlos despues a Atari real con resultados casi identicos: 247.451 ± 5.510 puntos frente a 248.931 ± 5.054 para agentes entrenados en el emulador. El repositorio incluye el world model, tres agentes PPO entrenados con tres semillas y un renderizador neuronal que convierte los bytes de memoria en pantallas exactas.

El paquete pesa 0,2 GB y se distribuye bajo licencia GPL-2.0 con pesos en formato PyTorch (`.pt`) y tablas de consulta NumPy (`.npz`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (world model de estados de memoria) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-2.0 |
| Formato de pesos | PyTorch (`.pt`) y NumPy (`.npz`) |

## Arquitectura y entrenamiento

El modelo es un Transformer que modela la dinamica del juego como una transicion de estado: dado el estado de memoria actual y una accion, predice el siguiente estado de memoria. La inferencia es autoregresiva sobre sus propias predicciones, de modo que el juego completo se ejecuta dentro de la red sin consultar el emulador. Un renderizador neuronal independiente (`assets/renderers/upndown.pt`), apoyado en tablas de consulta (`upndown.npz`), traduce los bytes de memoria predichos a pantallas exactas.

El entrenamiento se realiza con datos del juego Up'n Down (observaciones y transiciones), aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los agentes incluidos se entrenaron con PPO durante 10 millones de pasos y tres semillas, usando el world model como entorno (`--env wm`).

## Capacidades

- Prediccion exacta del siguiente estado de memoria de Up'n Down fotograma a fotograma.
- Simulacion completa del juego en modo autoregresivo, sin emulador.
- Renderizado neuronal de memoria a pixeles mediante un modelo auxiliar.
- Entorno de entrenamiento para agentes de refuerzo (PPO) dentro del world model.
- Evaluacion de agentes entrenados en el world model sobre Atari real.
- Visualizacion comparativa (juego original, Claws y pixeles que difieren).
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.

## Casos de uso

- Investigacion en world models: permite estudiar como de fielmente una red Transformer aprende la dinamica completa de un videojuego de Atari, sirviendo de banco de pruebas reproducible para comparar arquitecturas.
- Entrenamiento de agentes de RL sin emulador: el flujo `claws.rl.ppo --env wm` entrena politicas PPO dentro de la red, lo que elimina la dependencia del emulador durante el entrenamiento y reduce el coste de simulacion.
- Transferencia sim-a-real: los agentes entrenados en Claws se evaluan en Atari real con `claws.rl.evaluate --no-wm`, obteniendo puntuaciones practicamente equivalentes (247.451 frente a 248.931), lo que valida el world model como sustituto del entorno.
- Analisis de fidelidad de simulacion: la salida `claws.rl.watch` genera un GIF con el juego original, la prediccion de Claws y los pixeles divergentes, util para diagnosticar deriva acumulada del modelo.
- Reproduccion de experimentos: los tres agentes PPO (`s0.pt`, `s1.pt`, `s2.pt`) permiten replicar las cifras publicadas con tres semillas y 64 partidas completas por semilla.
- Demostracion interactiva: el proyecto ofrece una version jugable en navegador en sailab.ai, util para divulgacion y para validar cualitativamente el comportamiento del modelo.

## Benchmarks y rendimiento

| Metrica | Claws (entrenado en world model) | Atari real |
|---|---:|---:|
| Puntuacion en Up'n Down real | 247.451 ± 5.510 | 248.931 ± 5.054 |

Datos con 10 millones de pasos de agente, 3 semillas y 64 partidas completas por semilla (media ± error estandar). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,2 GB, por lo que el world model y el renderizador caben holgadamente en GPU de consumo.
- GPU recomendadas: no disponibles en la documentacion; el codigo usa PyTorch (`pip install -e '.[torch]'`) y puede ejecutarse en GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio (0,2 GB), aunque no se especifica un modelo concreto.
- Opciones de despliegue: ejecucion directa con PyTorch mediante los modulos `claws.rl.watch`, `claws.rl.ppo` y `claws.rl.evaluate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Claws: Up'n Down | World model Transformer para Atari | no disponible | no disponible | 247.451 ± 5.510 en Up'n Down real | GPL-2.0 | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros world models de Atari en la documentacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo esta especializado en un unico juego (Up'n Down) y no generaliza a otras tareas.
- Riesgo de alucinacion: al ser autoregresivo sobre sus propias predicciones, puede acumular deriva a lo largo de partidas largas; la model card no cuantifica el error a largo plazo.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje y no soporta idiomas ni tareas de texto.
- Restricciones de licencia: GPL-2.0, licencia copyleft que exige distribuir el codigo derivado bajo la misma licencia; conviene revisar implicaciones para uso comercial o integracion en productos propietarios.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente y poco validado por la comunidad; el codigo depende del repositorio `sailab-ai/claws` y de los assets descargados por separado.
- El renderizador neuronal y las tablas de consulta son componentes auxiliares necesarios para obtener pantallas exactas; sin ellos solo se dispone de estados de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiazaishuo/claws-upndown
- Paper: https://huggingface.co/papers/2612.13841
- arXiv: https://arxiv.org/abs/2612.13841
- Codigo: https://github.com/sailab-ai/claws
- Pagina del proyecto: https://sailab.ai/cloning-atari-worlds/
- Demo jugable en navegador: https://sailab.ai/cloning-atari-worlds/play/
- Documentacion de evaluacion: https://github.com/sailab-ai/claws/blob/main/docs/evaluation.md
