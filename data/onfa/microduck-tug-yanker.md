# Onfa/microduck-tug-yanker

## Resumen

Onfa/microduck-tug-yanker es un controlador de reinforcement learning para el evento de "tug of war" (tira y afloja) de la Microduck Arena, un entorno de simulacion de robots tipo pato desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje ni de vision: es una politica entrenada con PPO para controlar un microduck en un simulador fisico y arrastrar al oponente hacia una fosa.

El repositorio tiene un tamano de 0.0 GB (esencialmente vacio en el momento de la consulta), no declara licencia, no especifica idiomas y cuenta con 0 descargas y 0 likes. La arquitectura es una unica red neuronal entrenada con PPO durante aproximadamente 10 minutos en CPU de un Mac, en una copia batcheada del simulador de la arena, partiendo del pato de referencia oficial.

Su relevancia es limitada y muy especifica: se trata de un experimento de RL aplicado a robotica simulada, no de un modelo de proposito general. El propio autor advierte explicitamente que solo se ha probado en simulacion y nunca en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal unica entrenada con PPO (no se detalla la topologia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (el autor indica que no reclama ninguna, ya que el fichero base de la arena no declara licencia) |
| Formato de pesos | ONNX (segun los tags del repositorio) |

## Arquitectura y entrenamiento

El modelo es una unica red neuronal entrenada mediante PPO (Proximal Policy Optimization) para aproximadamente 10 minutos en la CPU de un Mac. El entrenamiento se realizo en una copia batcheada del simulador de la Microduck Arena, partiendo del pato de referencia oficial de Pollen Robotics, y siempre contra ese mismo pato de referencia.

La funcion de recompensa premia el terreno ganado por el marcador y, especialmente, la victoria en la fosa; penaliza perder o romper la cuerda. El resultado es una politica de un solo movimiento violento: el pato se lanza hacia atras y habitualmente acaba en el suelo despues de que el oponente ya haya caido en la fosa. El autor describe el entrenamiento como realizado sobre arranques aleatorios en ambos lados, nunca sobre los cinco combates de rating de la arena. No se menciona el numero de tokens, la composicion del dataset ni tecnicas como RLHF o DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Control de un microduck simulado en el evento de tira y afloja de la Microduck Arena.
- Politica de un solo movimiento ("one-shot"): tirar violentamente hacia atras para arrastrar al oponente a la fosa.
- Entrenado sobre arranques aleatorios en ambos lados, no sobre combates de rating.
- Inferencia en formato ONNX.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Evaluacion de politicas de RL en simulacion robotica: el modelo sirve como referencia para comparar estrategias de control entrenadas con PPO en el entorno de la Microduck Arena, midiendo centimetros ganados y victorias en fosa.
- Experimentos de entrenamiento rapido en CPU: al haberse entrenado en unos 10 minutos en CPU de un Mac, sirve como caso de estudio de pipelines de RL de bajo coste en simuladores batcheados.
- Benchmark interno contra el pato de referencia: permite reproducir los resultados declarados (155.4 cm y 5 victorias en fosa sobre 5 en el scorer v0.7.0; 397 victorias en fosa de 400 arranques nuevos contra el pato de referencia, 0.8 s de media, 3 cuerdas rotas y 153.6 cm de media).
- Docencia y demostraciones de PPO: ejemplo minimo de funcion de recompensa con premio al terreno ganado y a la fosa, y penalizacion por perder o romper la cuerda.
- Investigacion sobre transferencia sim-a-real: el modelo puede usarse como punto de partida negativo o de contraste, ya que el autor advierte que no se ha probado en robot real ni incluye la randomizacion necesaria.
- Pruebas de integracion de modelos ONNX en pipelines de robotica simulada: el formato ONNX facilita su carga en runtimes de inferencia estandar para prototipos de control.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Arena scorer v0.7.0, ejecucion local | 155.4 cm, 5 victorias en fosa de 5 |
| 400 arranques nuevos contra el pato de referencia, ambos lados | 397 victorias en fosa en 0.8 s de media, 3 cuerdas rotas (-200 cm cada una), 153.6 cm de media |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor advierte que solo se entreno y probo contra el pato de referencia de la arena, por lo que el rendimiento frente a otros patos sera previsiblemente inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y no se detalla el tamano de la red, por lo que la huella de memoria no puede calcularse.
- GPU recomendadas: no disponible. El entrenamiento se realizo en CPU de un Mac, lo que sugiere que la inferencia es viable en CPU.
- Cabe en GPU consumer: previsiblemente si, dado el coste de entrenamiento (10 minutos en CPU), pero no hay datos confirmados.
- Opciones de despliegue: inferencia en formato ONNX mediante runtimes ONNX estandar; el simulador de la Microduck Arena es el entorno de ejecucion previsto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el unico dato temporal es el tiempo medio hasta la victoria en fosa (0.8 s) en simulacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros controladores de la Microduck Arena ni modelos comparables de la misma categoria con los que establecer una comparativa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo simulacion: el autor advierte explicitamente que nunca se ha probado en un robot real y que se entreno en el simulador de la arena sin la randomizacion que un robot real necesita.
- Rendimiento dependiente del oponente: solo se entreno y probo contra el pato de referencia de la arena, por lo que el rendimiento frente a otros patos sera inferior.
- Politica fragil de un solo movimiento: el pato se lanza hacia atras y suele acabar en el suelo tras la accion; es un movimiento de un solo uso para este evento, no una politica general.
- Licencia no disponible: el fichero base de la arena no declara licencia y el autor no reclama ninguna, por lo que el uso comercial queda sin marco legal claro.
- Sin datos de arquitectura ni de parametros: no se detalla la topologia de la red, lo que dificulta la reproducibilidad y la estimacion de recursos.
- Repositorio practicamente vacio: 0.0 GB de tamano, 0 descargas y 0 likes en el momento de la consulta; no se garantiza la disponibilidad de los pesos.
- Sesgos conocidos: no disponible; no se documentan sesgos, aunque al tratarse de un controlador de simulacion el concepto de sesgo de datos no aplica de forma directa.

## Enlaces

- Hugging Face: https://huggingface.co/Onfa/microduck-tug-yanker
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
