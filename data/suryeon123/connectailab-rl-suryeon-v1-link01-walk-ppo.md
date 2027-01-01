# suryeon123/connectailab-rl-suryeon-v1-link01-walk-ppo

## Resumen

`connectailab-rl-suryeon-v1-link01-walk-ppo` es una politica de aprendizaje por refuerzo entrenada con PPO (Proximal Policy Optimization) para controlar la locomocion bivipe de un robot simulado denominado LINK-01. El modelo lo publica el usuario `suryeon123` en el marco del proyecto CONNECT AI LAB y se distribuye como artefacto de Stable-Baselines3, con el entorno de simulacion `Link01Walk-v0` implementado sobre MuJoCo (paquete `link01-gym`).

El modelo resuelve una tarea concreta de control motor: generar comandos de 14 articulaciones a partir de un vector de observacion de 51 dimensiones para que el robot avance hacia delante sin caerse. Se entrena desde cero con PPO en 2.000.000 de pasos de entorno y 43,55 minutos de computo, con un ratio de clip de 0,2 y una tasa de aprendizaje de 0,0003. Es relevante como ejemplo reproducible y ligero de un pipeline completo de RL para robotica sim2sim, con los artefactos de normalizacion de observaciones y la politica exportada en JSON.

El resultado publicado por el autor es modesto pero estable: 0,865 m recorridos por episodio de 20 s, una velocidad media de 0,0433 m/s y 0 caidas por minuto, frente a un comando objetivo de 0,18 m/s. Es decir, la politica camina de forma fiable pero a menos de una cuarta parte de la velocidad solicitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control de red neuronal entrenada con PPO (Stable-Baselines3); topologia de capas no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (politica de RL con observacion de 51 dimensiones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control motor, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `model.zip` (Stable-Baselines3), `vecnormalize.pkl` (estadisticas de normalizacion) y `actor.json` |

## Arquitectura y entrenamiento

Se trata de una politica de aprendizaje por refuerzo, no de un modelo generativo. El agente recibe una observacion de 51 dimensiones del entorno `Link01Walk-v0` (construido sobre MuJoCo en el paquete `link01-gym`) y emite 14 acciones correspondientes a las 14 articulaciones del robot bivipe LINK-01, con una postura base de ±0,18 rad. El algoritmo de entrenamiento es PPO con los hiperparametros declarados: 2.000.000 de pasos, `lr` de 0,0003 y `clip` de 0,2, completados en 43,55 minutos. La arquitectura interna de la red (numero de capas, unidades y funciones de activacion) no se detalla en la model card.

El pipeline se apoya en Stable-Baselines3 y exporta tanto el checkpoint `model.zip` como el fichero `vecnormalize.pkl`, necesario para reproducir la normalizacion de observaciones durante la inferencia, y `actor.json` con la politica del actor. La evaluacion publicada se realiza con un comando de velocidad de 0,18 m/s sobre 5 episodios de 20 segundos cada uno. No se documenta el dataset de entrenamiento porque no aplica: los datos proceden de la simulacion en linea del entorno. Tampoco se reporta entrenamiento con RLHF, DPO ni tecnicas de decodificacion especulativa, ajenas a este tipo de modelo.

## Capacidades

- Control motor bivipe simulado: genera comandos continuos para las 14 articulaciones de LINK-01 a partir de 51 observaciones.
- Locomocion hacia delante estable dentro del rango de velocidades bajas: 0,0433 m/s de media sin caidas reportadas.
- Politica determinista exportable: el actor se publica en `actor.json`, facil de cargar en runtimes ligeros.
- Compatibilidad con el ecosistema Stable-Baselines3 y Gym/Gymnasium, reusable con `vecnormalize.pkl` para cargar las estadisticas de observacion.
- Reproducibilidad del entorno mediante `link01-gym` sobre MuJoCo.
- No soporta tool calling, function calling, agentes de multiples pasos, vision, audio ni capacidades multilingues, al ser un controlador de robotica y no un modelo de lenguaje.
- No dispone de modo de razonamiento explicito (tipo "thinking") ni de etiquetas think.

## Casos de uso

- Sim2sim de controladores de locomocion: usar la politica como linea base en `Link01Walk-v0` para validar rapidamente nuevas recompensas o variantes morfologicas del robot antes de entrenar desde cero.
- Investigacion educativa en RL: sirve como ejemplo completo de un pipeline PPO con `model.zip`, `vecnormalize.pkl` y export JSON para cursos introductorios de aprendizaje por refuerzo.
- Punto de partida para fine-tuning con PPO: reanudar el entrenamiento con mas pasos o un curriculum de velocidades crecientes (objetivo superior a 0,18 m/s) para reducir la brecha entre velocidad comandada y velocidad real.
- Comparacion de algoritmos: usar esta politica PPO como referencia frente a SAC, TD3 o Dreamer en el mismo entorno, con las tres metricas publicadas (distancia, velocidad, caidas).
- Validacion de recompensas y penalizaciones: comprobar si variaciones de la funcion de recompensa producen politicas mas rapidas que las 0,0433 m/s aqui reportadas.
- Tests de robustez en perturbaciones: aplicar empujes o cambios de friccion en el simulador para medir el margen de estabilidad antes de pasar a hardware real, aunque la velocidad baja indica que conviene reentrenar antes.
- Demostraciones reproducibles: el entorno ligero permite ejecutar episodios de 20 s en CPU/GPU consumer para publicar videos de validacion (el repositorio incluye un `replay.mp4`).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` del repositorio (no verificados):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| Caminar | Link01Walk-v0 | Distancia por 20 s (m) | 0,865 |
| Caminar | Link01Walk-v0 | Velocidad media hacia delante (m/s) | 0,0433 |
| Caminar | Link01Walk-v0 | Caidas por minuto | 0 |

Protocolo: comando de 0,18 m/s, 5 episodios de 20 segundos. La velocidad media lograda es aproximadamente el 24 % del comando objetivo.

## Requisitos de hardware

- No aplica el calculo de VRAM por parametros: es una politica de red pequena de RL; el tamano del repositorio es de 0,0 GB.
- Inferencia viable en CPU: un controlador PPO de estas dimensiones tipicamente ejecuta miles de pasos por segundo en CPU; el throughput exacto no esta disponible.
- GPU recomendadas: no se requieren; cualquier GPU consumer (por ejemplo RTX 3060 o superiores) o incluso una iGPU es suficiente para la fase de inferencia.
- Cabe en una GPU consumer, pero tambien en CPU.
- Despliegue: carga directa con `stable-baselines3` (`PPO.load(...)`) junto con `VecNormalize.load(...)`; los ficheros `actor.json` permiten portar la politica a un runtime custom (por ejemplo, C++ con routing de capas equivalentes). No hay soporte nativo en vLLM, TGI, llama.cpp ni Ollama porque no son formatos de modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion publicada. El entrenamiento completo requirio 43,55 minutos para 2.000.000 de pasos, lo que sugiere un coste bajo por paso en el entorno de simulacion.

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos directamente comparables del mismo autor o del mismo entorno `Link01Walk-v0`. Como referencia generica de controladores de locomocion con PPO en MuJoCo, no hay datos numericos equiparables en esta busqueda. Tabla de referencia con lo unico que se conoce:

| Modelo | Algoritmo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| connectailab-rl-suryeon-v1-link01-walk-ppo | PPO | No disponible | No aplica | 0,865 m / 20 s; 0,0433 m/s; 0 caidas/min | No disponible |
| Otros controladores PPO para bipes en MuJoCo | PPO | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento por debajo del comando: la velocidad media de 0,0433 m/s equivale a menos del 25 % del objetivo de 0,18 m/s; la politica es lenta.
- Entrenamiento y evaluacion limitados: solo 2.000.000 de pasos y 5 episodios de 20 s; no hay estudios de varianza entre semillas ni de robustez.
- Especifico del entorno: la politica depende de la morfologia exacta de LINK-01 y de las 51 observaciones de `Link01Walk-v0`; transferirla a otro robot o a hardware real requiere reentrenamiento o fine-tuning.
- Sin licencia declarada: al no figurar licencia en la model card, el uso comercial no esta autorizado de forma explicita; hay que contactar con el autor.
- Modelo educativo: la propia model card se describe como de un "principiante en aprendizaje por refuerzo"; no hay validacion en un entorno fisico.
- No apto para tareas generales: no procesa lenguaje, imagen ni audio, y no dispone de mecanismos de tool calling.
- Riesgo de sobreajuste al simulador: las metricas no verificadas (`verified: false`) no garantizan comportamiento fuera de `Link01Walk-v0`.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/suryeon123/connectailab-rl-suryeon-v1-link01-walk-ppo
- Video de validacion en el propio repositorio: `replay.mp4` (enlazado en la model card)
- Entorno de simulacion: `link01-gym` sobre MuJoCo (sin URL publicada en la informacion disponible)
- Proyecto marco: CONNECT AI LAB / AI CITY BUILDERS, curso de RL numero 7 (sin URL publicada en la informacion disponible)
