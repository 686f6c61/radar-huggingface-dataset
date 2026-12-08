# station124512/connectailab-rl-seungtaehan-v1-link01-walk-ppo

## Resumen

`connectailab-rl-seungtaehan-v1-link01-walk-ppo` es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) mediante la libreria Stable-Baselines3 para controlar la locomocion de un robot bipedo simulado denominado LINK-01. El modelo ha sido publicado por el usuario `station124512` en el contexto del curso de aprendizaje por refuerzo de AI CITY BUILDERS, con la etiqueta de investigacion conjunta de CONNECT AI LAB. No es un modelo de lenguaje: es una politica neuronal que mapea observaciones de 51 dimensiones a acciones de 14 dimensiones correspondientes a las articulaciones del robot.

El entrenamiento se realizo sobre el entorno `Link01WalkGuided-v0` del paquete `link01-gym`, construido sobre el simulador fisico MuJoCo. La politica fue optimizada durante 200 000 pasos (aproximadamente 8,7 minutos de computo) con una tasa de aprendizaje de 0,0003 y un clip de 0,2, acompanada de un wrapper `VecNormalize` para la normalizacion de observaciones y recompensas. El objetivo de la tarea es que el robot aprenda a caminar hacia delante siguiendo comandos de velocidad.

La relevancia de esta ficha es limitada: se trata de un artefacto educativo de un curso, con un rendimiento muy bajo (0,0062 m/s de velocidad media, es decir, unos 6 mm por segundo frente al comando de 0,18 m/s), sin licencia declarada y sin documentacion tecnica publica. Resulta util como ejemplo reproducible de un pipeline PPO + VecNormalize en MuJoCo, pero no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (PPO, Stable-Baselines3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observacion de 51 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en `model.zip` de Stable-Baselines3) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (SB3), `vecnormalize.pkl`, `actor.json` |

## Arquitectura y entrenamiento

El agente emplea PPO, un algoritmo de gradiente de politica con recorte de la relacion de probabilidades (clip 0,2) y optimizacion sobre rollouts. La red de politica y la de valor son redes densas cuyas dimensiones exactas no se detallan en la informacion disponible. El entorno `Link01WalkGuided-v0` (paquete `link01-gym`, simulador MuJoCo) define un espacio de observacion de 51 dimensiones y un espacio de accion continuo de 14 dimensiones, una por articulacion, con una postura base de mas-menos 0,18 rad. El robot es un bipedo LINK-01.

El entrenamiento se ejecuto durante 200 000 pasos, con una tasa de aprendizaje de 0,0003 y un tiempo de computo de 8,7 minutos. Se aplico `VecNormalize` sobre observaciones y recompensas, cuyos parametros se guardan en `vecnormalize.pkl` y son imprescindibles para reproducir la inferencia. No se documenta el numero de entornos paralelos, la composicion de recompensas, ni si hubo fases de ajuste fino o curriculum. El entorno de evaluacion citado (`Link01Walk-v0`) difiere del de entrenamiento (`Link01WalkGuided-v0`), lo que puede afectar a la transferencia.

## Capacidades

- Locomocion bipeda simulada: genera comandos articulares continuos de 14 dimensiones para mantener el equilibrio y avanzar.
- Seguimiento de comandos de velocidad: entrenado para responder a una consigna de 0,18 m/s, aunque el rendimiento medido es muy inferior.
- Estabilidad sin caidas: en la evaluacion declarada no se registran caidas (0,0 caidas por minuto) en 5 episodios de 20 segundos.
- Integracion con Stable-Baselines3: la politica se carga con `PPO.load` y requiere el `vecnormalize.pkl` asociado.
- Exportacion de la politica del actor: el fichero `actor.json` permite inspeccionar o reutilizar la red de accion.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni vision.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo completo y reproducible de un pipeline PPO con normalizacion vectorizada sobre MuJoCo, util para ilustrar el ciclo entrenamiento-evaluacion en un curso.
- Punto de partida para ajuste fino: dado su bajo rendimiento, puede emplearse como inicializacion para continuar el entrenamiento con mas pasos o con un curriculum de recompensas mas exigente.
- Pruebas de infraestructura de simulacion: permite validar la instalacion de `link01-gym`, MuJoCo y Stable-Baselines3 antes de lanzar experimentos mas costosos.
- Comparacion de algoritmos: constituye una linea base PPO frente a la que contrastar SAC, TD3 o PPO con recompensas densas en la misma tarea de locomocion.
- Investigacion sobre transferencia de entorno: la diferencia entre el entorno de entrenamiento y el de evaluacion permite estudiar la robustez de la politica ante cambios en la guia de recompensa.
- Demostracion de reproduccion de artefactos: los tres ficheros (`model.zip`, `vecnormalize.pkl`, `actor.json`) permiten practicar la carga determinista de un agente y la inspeccion de su actor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el entorno `Link01Walk-v0` (5 episodios de 20 segundos, comando de 0,18 m/s). No estan verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| Distancia por episodio de 20 s (m) | 0,124 |
| Velocidad media de avance (m/s) | 0,0062 |
| Caidas por minuto | 0,0 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: suficiente para ejecutar la politica; el cuello de botella es el paso de fisica de MuJoCo, no la red neuronal.
- VRAM estimada para inferencia: no disponible; por el tamano del artefacto (repo de 0,0 GB) se trata de una red pequena que cabe en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU para inferencia; para reentrenamiento, cualquier GPU con soporte CUDA acelera el paso de entorno.
- Cabe en GPU consumer: si, sin restricciones conocidas (GTX 1060 o superior es mas que suficiente).
- Opciones de despliegue: Stable-Baselines3 (`PPO.load`) con MuJoCo y `link01-gym`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento declaro 200 000 pasos en 8,7 minutos, lo que da una referencia aproximada del coste de simulacion, no de inferencia.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de la categoria, cabria contrastar con politicas PPO de locomocion bipeda entrenadas sobre MuJoCo (por ejemplo, las de los entornos `Humanoid` o `Walker2d` de Gymnasium), pero no se aportan datos de parametros, contexto ni rendimiento de esas alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-seungtaehan-v1-link01-walk-ppo | no disponible | no aplica | 0,0062 m/s | no disponible | Hugging Face |
| Alternativas de locomocion bipeda en MuJoCo | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: la velocidad media (0,0062 m/s) esta dos ordenes de magnitud por debajo del comando de 0,18 m/s, por lo que la politica no cumple el objetivo de la tarea.
- Entrenamiento corto: 200 000 pasos y 8,7 minutos son insuficientes para una locomocion robusta en un bipedo; el agente apenas se desplaza.
- Desajuste de entorno: se entrena en `Link01WalkGuided-v0` y se evalua en `Link01Walk-v0`, lo que introduce incertidumbre sobre la generalizacion.
- Metricas no verificadas: los resultados del model-index tienen `verified: false` y proceden unicamente del autor.
- Sin licencia declarada: no se puede asumir permiso para uso comercial ni para redistribucion; es necesario contactar con el autor.
- Dependencia del `vecnormalize.pkl`: cargar la politica sin las estadisticas de normalizacion producira acciones incorrectas.
- Documentacion escasa: no se detallan dimensiones de las capas, funcion de recompensa, semillas ni numero de entornos paralelos, lo que dificulta la reproducibilidad.
- Ambito restringido: no es un modelo de lenguaje ni un sistema multimodal; no debe evaluarse con criterios de MMLU, HumanEval o similares.
- Riesgo de sobreajuste al simulador: el comportamiento no esta validado en hardware fisico ni en dominios con perturbaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/station124512/connectailab-rl-seungtaehan-v1-link01-walk-ppo
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- MuJoCo: https://mujoco.org
- Paper de PPO (Schulman et al., 2017): https://arxiv.org/abs/1707.06347
- Paquete `link01-gym`: no disponible
- Repositorio o demo de CONNECT AI LAB: no disponible
