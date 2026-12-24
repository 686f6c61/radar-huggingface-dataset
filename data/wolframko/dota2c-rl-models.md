# wolframko/dota2c-rl-models

## Resumen

`wolframko/dota2c-rl-models` es una coleccion de checkpoints de politicas PPO (Proximal Policy Optimization) entrenadas en `dota2.c`, un simulador de Dota 2 (parche 7.42) escrito en C/C++/CUDA con implementacion propia ("clean-room") y disenado como entorno de aprendizaje por refuerzo con autojuego paralelizado. Lo publica Roman Khomutov (usuario `wolframko`) en Hugging Face, con licencia Apache-2.0.

El repositorio no contiene un modelo de lenguaje: contiene tres ficheros de pesos PyTorch (`.pt`) de aproximadamente 5 MB cada uno, que corresponden a politicas entrenadas para escenarios concretos de Dota 2: un 1v1 Shadow Fiend mid con entrenamiento en liga de autojuego (G4), un 1v1 Shadow Fiend mid con PPO base y un checkpoint macro para partidas 5v5.

Su relevancia actual es acotada pero especifica: demuestra un flujo completo de entrenamiento de agentes por refuerzo sobre un simulador propio que, segun el autor, alcanza mas de 1.000.000 de ticks por segundo en una CPU de 4 nucleos y permite lanzar miles de partidas en paralelo en una sola GPU. Los pesos no incluyen assets ni binarios de Valve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (PPO) en PyTorch; arquitectura de red no detallada en la informacion disponible |
| Parametros totales | No disponible (los ficheros de pesos ocupan entre 5,11 MB y 5,14 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el "contexto" es el estado de observacion del entorno) |
| Tipos de cuantizacion | No disponible (pesos en `.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

Ficheros publicados:

| Fichero | Tamano | Descripcion |
|---|---:|---|
| `dota2c_sf_grandmaster_g4_best.pt` | 5,11 MB | Checkpoint PPO 1v1 Shadow Fiend Mid, entrenamiento en liga de autojuego G4 |
| `dota2c_sf_ppo_best.pt` | 5,11 MB | Checkpoint PPO base 1v1 Shadow Fiend Mid |
| `dota2c_5v5_ppo_best.pt` | 5,14 MB | Checkpoint PPO macro para 5v5 |

## Arquitectura y entrenamiento

Las politicas se entrenan con PPO, un algoritmo de gradiente de politica con recorte de la razon de probabilidades, sobre el entorno `dota2.c`. El autor describe el simulador como un motor de simulacion de Dota 2 (parche 7.42) escrito desde cero en C/C++/CUDA, de codigo unico y con capacidad de ejecutar miles de partidas en paralelo en una GPU y mas de un millon de ticks por segundo en una CPU de cuatro nucleos. Un checkpoint (`dota2c_sf_grandmaster_g4_best.pt`) procede de una liga de autojuego denominada G4, mientras que los otros dos son ejecuciones PPO base o macro.

La informacion disponible no detalla la arquitectura de red (capas, dimensiones, tipo de codificador de estado), el volumen de pasos de entrenamiento, la composicion de recompensas, ni si se aplicaron tecnicas adicionales como curricula, self-play league con poblaciones o regularizacion por imitacion. Tampoco se especifica el numero de tokens, porque no se trata de un modelo de lenguaje preentrenado sobre texto.

## Capacidades

- Control de agentes en un entorno de simulacion de Dota 2 (parche 7.42): el modelo produce acciones de politica para un heroe concreto (Shadow Fiend en el caso 1v1 mid) o politicas macro en 5v5.
- Escenarios especificos: 1v1 Shadow Fiend Mid (con y sin liga de autojuego) y macro 5v5.
- Integracion como politica PyTorch dentro del bucle de simulacion de `dota2.c`.
- No es un modelo generativo de texto: no hay generacion de lenguaje, codigo, matematicas ni vision.
- No hay soporte documentado de tool calling, function calling ni razonamiento multi-paso fuera del propio entorno de simulacion.
- Capacidades multilingues: no disponibles.
- Modo "thinking": no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: usar los checkpoints como linea base reproducible en PPO dentro de un simulador controlado, comparando el checkpoint con liga de autojuego G4 frente al PPO base en 1v1 mid.
- Desarrollo de entornos de simulacion masivos: emplear `dota2.c` junto con los checkpoints para probar pipelines de entrenamiento paralelizado con alto rendimiento de ticks y evaluar escalabilidad en una sola GPU.
- Benchmarking de algoritmos de RL: servir de referencia para medir mejoras de algoritmos alternativos (SAC, IMPALA, MuZero) frente a las politicas PPO ya publicadas en el mismo entorno.
- Demostraciones interactivas: el autor mantiene un cliente web en `dota2c.wolframko.dev` donde las politicas pueden ejecutarse en partidas simuladas para visualizar el comportamiento.
- Docencia y divulgacion: explicar el ciclo completo de autojuego y PPO usando un entorno ligero (simulador C/C++/CUDA) y pesos de 5 MB, faciles de distribuir y reproducir.
- Estudio de politicas macro en 5v5: analizar como una politica entrenada con PPO macro toma decisiones agregadas en partidas de cinco contra cinco, como punto de partida para investigar coordinacion multiagente.
- Base para fine-tuning en escenarios derivados: reutilizar los pesos como inicializacion para variantes del entorno (otros heroes, cambios de parche o recompensas) siempre que se respete la licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de win rate, recompensa media, MMR estimado ni comparaciones numericas entre los tres checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los ficheros de pesos ocupan entre 5,11 MB y 5,14 MB, por lo que la politica cabe holgadamente en cualquier GPU consumer actual. El cuello de botella es el simulador, no la red.
- GPU recomendadas: cualquier GPU con CUDA es suficiente para la inferencia de la politica; el autor menciona ejecucion de miles de partidas paralelas en una sola GPU, sin especificar modelos concretos (A100, H100, RTX 4090, etc.: no disponible).
- Ejecucion en CPU: el autor indica mas de 1.000.000 de ticks por segundo en una CPU de 4 nucleos para el simulador, lo que permite entrenamiento o evaluacion sin GPU, aunque el rendimiento exacto con la politica no esta documentado.
- Opciones de despliegue: bucle de simulacion de `dota2.c` (C/C++/CUDA) cargando los pesos `.pt` en PyTorch; no se documentan servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles para la politica; solo la cifra del simulador en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wolframko/dota2c-rl-models` | Politicas PPO para simulacion Dota 2 | 3 ficheros de ~5 MB | No aplica | No disponible | Apache-2.0 | Hugging Face |
| OpenAI Five (referencia historica) | Agentes RL para Dota 2 | No disponible en la informacion proporcionada | No aplica | No disponible | No disponible | No disponible |
| Otros entornos RL de simulacion (p. ej. MuJoCo, PettingZoo) | Entornos y politicas de proposito general | Variable | No aplica | No disponible | Variable | Publicos |

La informacion disponible no permite una comparacion numerica con alternativas; los checkpoints de este repositorio son especificos de un simulador propio (`dota2.c`) y no hay datos de rendimiento publicados que permitan contrastarlos con agentes como OpenAI Five.

## Limitaciones y advertencias

- Cobertura muy limitada: los checkpoints cubren escenarios concretos (1v1 Shadow Fiend Mid y macro 5v5) en el parche 7.42; no hay garantia de generalizacion a otros heroes, roles o versiones del juego.
- Sin metricas publicadas: no hay win rate, recompensa media ni evaluacion independiente, por lo que el rendimiento real de las politicas es desconocido.
- Arquitectura y detalles de entrenamiento no documentados: no se especifica la red, el numero de pasos, las recompensas ni la composicion del autojuego, lo que dificulta la reproducibilidad.
- Dependencia del simulador: los pesos solo tienen sentido dentro de `dota2.c`; no son reutilizables directamente en otros entornos sin adaptacion.
- Sin soporte de lenguaje, vision ni tool calling: no es un modelo de proposito general; cualquier ficha o uso que asuma capacidades de LLM es incorrecta.
- Riesgo de sobreajuste al simulador: al tratarse de un motor clean-room propio, el comportamiento puede no transferirse a Dota 2 real ni a otros simuladores.
- Licencia y atribucion: Apache-2.0 exige conservar `LICENSE` y `NOTICE` en redistribuciones y derivados (seccion 4(d)); el autor solicita citar a Roman Khomutov (`wolframko`) y enlazar al repositorio de GitHub y de Hugging Face.
- Marcas registradas: Dota 2 y Source 2 son propiedad de Valve Corporation; el proyecto es independiente y no esta afiliado ni patrocinado por Valve. Los assets 3D complementarios se publican bajo condiciones de fan-content/investigacion, no bajo Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/dota2c-rl-models
- Codigo fuente del simulador: https://github.com/Wolframko/dota2.c
- Cliente web en vivo: https://dota2c.wolframko.dev/
- Assets 3D complementarios: https://huggingface.co/datasets/wolframko/dota2c-3d-assets
- World model relacionado: https://huggingface.co/wolframko/dota-world-model
- Coleccion Dota 2 AI: https://huggingface.co/collections/wolframko/dota-2-ai-world-model-dota2c-and-datasets-6b26f0a9a20210a27c7e2438
- Perfil del autor en Hugging Face: https://huggingface.co/wolframko
- Perfil del autor en GitHub: https://github.com/Wolframko
- Ficheros de licencia y citacion citados en la model card: `LICENSE`, `NOTICE` y `CITATION.cff` dentro del repositorio de Hugging Face
