# ShiniChien/gears-ai-driver

## Resumen

`ShiniChien/gears-ai-driver` es un agente de reinforcement learning (RL) entrenado con PPO mediante Stable-Baselines3 para controlar un vehiculo 2D de dos ruedas en el entorno "Gears" (Xưởng Gears), un juego de fisica 2D con mapas generados proceduralmente de dificultad 1 a 8. El modelo no es un LLM: es una politica MLP pequena (dos capas ocultas de 64 neuronas con activacion tanh) que observa 39 variables del estado del vehiculo y emite 2 acciones continuas en [-1, 1] correspondientes a la velocidad objetivo de los motores de cada rueda.

Su relevancia radica en el despliegue: al ser una red de apenas unos miles de parametros, los pesos se exportan a JSON (`driver.json`) y se ejecutan en el navegador mediante WebAssembly sin necesidad de servidor, ademas de una implementacion en Rust (`gears_env::Mlp`) que reproduce las acciones de PyTorch con un error maximo de 3e-7. El repositorio esta practicamente vacio en cuanto a traccion (0 descargas, 0 likes) y la model card esta redactada en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) con dos capas ocultas de 64 neuronas y activacion tanh; salida lineal de 2 dimensiones |
| Parametros totales | no disponible (no se indica el recuento exacto; por la estructura 39-64-64-2 serian del orden de 6.800, calculo no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; la politica es Markoviana sobre 39 observaciones por paso) |
| Tipos de cuantizacion | no disponible (los pesos se serializan en JSON y en `model.zip` de Stable-Baselines3; no se documentan formatos cuantizados) |
| Idiomas soportados | vietnamita (etiqueta `vi` en los metadatos; la model card esta en vietnamita) |
| Licencia | no disponible |
| Formato de pesos | `driver.json` (formato propio `gears-mlp-1` con capas `w` y `b`), `model.zip` (Stable-Baselines3 PPO con `MlpPolicy`), `config.json`, `machine.json` |

## Arquitectura y entrenamiento

La politica es una MLP de dos capas ocultas de 64 unidades con activacion tanh y una capa de salida lineal que representa la media de la distribucion de acciones, posteriormente recortada al intervalo [-1, 1]. Se entreno con PPO (Proximal Policy Optimization) a traves de Stable-Baselines3 usando `MlpPolicy`. El entorno de simulacion es un motor de fisica 2D escrito desde cero en Rust, con mapas de dificultad 1 a 8 generados automaticamente.

El espacio de observacion tiene 39 dimensiones: postura y velocidad de la carroceria, velocidad y comando previo de cada motor, posicion del objetivo, tiempo restante, 16 rayos de altura del terreno, 4 rayos en abanico frontal y 4 valores sobre la ruta del mapa (direccion hacia los dos puntos siguientes). El espacio de acciones es continuo de 2 dimensiones: velocidad objetivo de cada motor, con -1 indicando marcha hacia la derecha. La red decide una accion 15 veces por segundo y la mantiene durante 4 pasos de simulacion de 1/60 s. La funcion de recompensa combina shaping por potencial (distancia recorrida y tiempo dentro de la zona objetivo) mas una bonificacion de 10 por victoria; volcar el vehiculo supone derrota inmediata. No se documenta el numero de tokens, episodios ni iteraciones de entrenamiento, ni el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Control continuo de un vehiculo 2D de dos ruedas con motores independientes.
- Navegacion por mapas generados proceduralmente con rutas que pueden requerir giros de 180 grados y caidas a pisos inferiores.
- Percepcion del terreno mediante 16 rayos verticales y 4 rayos frontales en abanico.
- Seguimiento de ruta usando los 4 valores de direccion hacia los dos puntos siguientes del camino.
- Inferencia en navegador mediante WebAssembly a partir de `driver.json`, sin servidor.
- Implementacion en Rust (`gears_env::Mlp`) con paridad numerica frente a PyTorch (error maximo 3e-7).
- No soporta tool calling, function calling, agentes multi-paso, vision real, audio ni modo de razonamiento: es una politica de control, no un modelo generativo.

## Casos de uso

- Demo interactiva en navegador: la pagina de Xưởng Gears carga `driver.json` y ejecuta la politica en WebAssembly, permitiendo probar el agente sin backend ni GPU.
- Prototipado de entornos de RL en Rust: el par `gears_env` + `gears-mlp-1` sirve como referencia para validar que una implementacion nativa reproduce las acciones de un modelo Stable-Baselines3.
- Benchmark de control en fisica 2D: util para comparar algoritmos de RL (PPO frente a SAC, TD3, etc.) en un entorno ligero con recompensa shaping bien definida.
- Ensenanza de RL aplicado: el modelo es lo bastante pequeno para inspeccionar sus pesos en JSON y entender como una MLP mapea 39 observaciones a 2 acciones.
- Generacion de datos de comportamiento: la politica puede usarse como "conductor base" para grabar trayectorias y entrenar politicas mas capaces por imitacion.
- Pruebas de robustez de mapas: al conocer su tasa de exito por dificultad (30/30 en nivel 1, 0/30 en niveles 7 y 8), sirve como linea base para evaluar mejoras en el generador de mapas o en el vehiculo.
- Validacion de portabilidad de pesos: el formato JSON `gears-mlp-1` permite comprobar la fidelidad de una implementacion propia frente a PyTorch con los datos de `check` incluidos en `driver.json`.

## Benchmarks y rendimiento

Tasa de exito sobre mapas de evaluacion (semilla >= 2^32, no usados en entrenamiento), 30 mapas por nivel de dificultad:

| Dificultad | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Victorias | 30/30 | 22/30 | 10/30 | 3/30 | 3/30 | 1/30 | 0/30 | 0/30 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la red tiene del orden de miles de parametros y cabe en cualquier dispositivo, incluido un navegador con WebAssembly.
- GPU recomendadas: ninguna en particular; el modelo puede ejecutarse en CPU sin penalizacion apreciable.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en entornos sin GPU (CPU, movil, navegador).
- Opciones de despliegue: Rust nativo (`gears_env::Mlp`), WebAssembly en navegador, Python con Stable-Baselines3 cargando `model.zip` (requiere `stable-baselines3` y `torch`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card solo indica que la red decide 15 veces por segundo y mantiene la accion durante 4 pasos de simulacion de 1/60 s.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la informacion recibida. Como referencia cualitativa, cualquier politica PPO de Stable-Baselines3 para entornos de control continuo (por ejemplo, las usadas en Gymnasium) seria del mismo orden de magnitud en parametros, pero no se dispone de datos de rendimiento de esas alternativas en el entorno Gears.

## Limitaciones y advertencias

- Rendimiento muy degradado en dificultades altas: 0/30 victorias en niveles 7 y 8, y 1/30 en nivel 6. El autor atribuye esta limitacion a que el vehiculo de muestra es demasiado simple (caidas altas, paredes, huecos anchos) y requeriria una maquina mejor, no solo un conductor mejor.
- La model card esta redactada en vietnamita; no hay documentacion en castellano ni en ingles.
- Licencia no disponible: no se puede asumir uso comercial libre ni redistribucion sin consultar al autor.
- Traccion practicamente nula (0 descargas, 0 likes) y fecha de creacion futura en los metadatos (2026-12-15), lo que sugiere un repositorio de reciente publicacion o experimental; no hay evidencia de mantenimiento.
- Al ser una politica de control entrenada para un entorno concreto (mapas y vehiculo de Gears), no generaliza fuera de ese dominio: no es un modelo de lenguaje ni soporta tareas de texto, codigo o vision.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de robustez fuera de la distribucion de mapas de entrenamiento, salvo la evaluacion con semillas >= 2^32.
- El error de paridad numerica entre Rust y PyTorch (3e-7) se reporta sobre muestras de `driver.json` -> `check`; no se especifica el tamano de esa muestra.

## Enlaces

- Hugging Face: https://huggingface.co/ShiniChien/gears-ai-driver
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
