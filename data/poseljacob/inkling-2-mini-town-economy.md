# poseljacob/Inkling-2-Mini-town-economy

## Resumen

Inkling-2-Mini-town-economy es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (RL) sobre el modelo base Inkling-2-Mini, orientado a la toma de decisiones multiagente dentro de un simulador de economia de pueblo en 3D. Lo desarrolla el usuario poseljacob y se publica en Hugging Face con licencia MIT. El objetivo declarado del autor es evaluar si un modelo pequeno puede superar a un modelo de referencia (Claude Fable 5.2) en una tarea de planificacion economica simulada.

El repositorio no contiene pesos en formato convencional (safetensors o GGUF), sino checkpoints LoRA alojados en la plataforma Tinker, junto con el arnes del simulador (`sim_engine.py`), los scripts de RL y evaluacion, un visor de repeticiones 3D y la metodologia completa. El modelo base es Inkling-2-Mini, del que la informacion disponible no detalla arquitectura ni numero de parametros; la model card menciona un modelo de 3.4B en el contexto del entrenamiento multi-regimen, aunque no se confirma que corresponda al base.

La relevancia del proyecto es metodologica: documenta un ciclo completo de RL online contra un oponente fuerte, con analisis de robustez ante cambios de reglas (rule shifts), intervalos de confianza y tests de estrés de equidad. Es un caso de estudio de especializacion estrecha y de sus limites fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; este repo es un adaptador LoRA) |
| Parametros totales | no disponible (la model card menciona un modelo de 3.4B en el contexto del entrenamiento v4, sin confirmar que sea el base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints LoRA en Tinker (referencias `tinker://`); no se publican safetensors ni GGUF en el repo (tamano 0.0 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre Inkling-2-Mini, entrenado con RL. La model card describe dos vias: por un lado, RL online puro contra Claude Fable 5.2 como oponente, sin profesor ni pistas, que mejoro de 4,3c a 46,3c (unas 10 veces) y logro su primera victoria en duelo en la ronda 6 antes de toparse con el limite de exploracion de construccion de casas (10 pasos). Por otro, una variante v4 entrenada sobre cuatro conjuntos de reglas simultaneamente para mejorar la adaptabilidad.

El entorno de entrenamiento es un simulador deterministico de pueblo en 3D (`sim_engine.py`) con agentes que gestionan una economia basada en moneda (c). Se publican cinco checkpoints: AlphaVoxel v1 (SFT), v2, v3 (mejor especialista estrecho), v4 (especialista adaptativo a cuatro regimenes) y Gen 1 (RL de autojuego puro). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Toma de decisiones economica multiagente en un simulador de pueblo (gestion de recursos, construccion, coordinacion de agentes).
- Planificacion y coordinacion de multiples agentes (6 agentes en los duelos descritos) sin colisiones de parcela: 71 edificios construidos frente a 24 del oponente.
- Generacion de acciones validas en el entorno simulado con una tasa del 99,9 % (frente al 92,3 % del oponente).
- Adaptacion a cambios de reglas dentro de distribucion (variante v4 entrenada sobre cuatro regimenes).
- Capacidad de operar como especialista estrecho de alto rendimiento en la tarea concreta para la que fue entrenado.
- No hay informacion sobre soporte de tool calling, function calling, capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en RL multiagente: usar el arnes `sim_engine.py` y los scripts publicados para reproducir el ciclo de entrenamiento y evaluacion contra un oponente de referencia.
- Estudio de especializacion estrecha: analizar como un modelo pequeno puede superar a uno mayor en una tarea acotada y donde falla al salir de distribucion (documentado en `METHODOLOGY.md`).
- Evaluacion de robustez ante cambios de reglas: emplear las variantes v3 y v4 para comparar rendimiento en regimenes vistos y no vistos (por ejemplo, recorte de efectivo inicial a 25c o caida del precio de la vivienda).
- Benchmarking de agentes economicos: utilizar el dataset de trazas `town-economy-eval-v1` y el visor 3D para inspeccionar partidas y comparar estrategias.
- Docencia y divulgacion: el visor interactivo (`viewer/index.html`) y las graficas permiten explicar conceptos de RL, coordinacion y evaluacion estadistica con intervalos de confianza.
- Pruebas de equidad (fairness): reutilizar los scripts de test de equidad para inyectar la estrategia ganadora en el prompt del oponente y medir si la ventaja persiste.
- Prototipado de agentes para simulacion economica: servir de punto de partida para entornos con reglas similares, aceptando la necesidad de reentrenamiento ante cambios de distribucion.

## Benchmarks y rendimiento

Resultados publicados en la model card (moneda del simulador, c; duelos en 12 pueblos espejados no vistos, 72 duelos de rol):

| Metrica | Inkling-2-Mini-town-economy (v3) | Claude Fable 5.2 |
|---|---|---|
| Victorias en duelos | 10 | 2 |
| Moneda acumulada | 167,48c | 142,64c |
| Diferencia | +24,83c (IC 95 % [+10,74, +38,70], p = 0,0021) | — |
| Velocidad relativa | 3,0x mas rapido | linea base |
| Edificios construidos | 71 | 24 |
| Acciones validas | 99,9 % | 92,3 % |

Pruebas adicionales descritas: con tiempo de razonamiento extra para el oponente, 208,9c frente a 165,9c (4,1x mas rapido); con la estrategia ganadora inyectada en el prompt del oponente, 124,1c frente a 109,2c (el oponente sufrio 12 colisiones de parcela). Limites declarados: con efectivo inicial de 25c o caida del precio de la vivienda, el especialista v3 perdio 37,4c; la variante v4 corrigio el escenario de escasez de efectivo (123,0c frente a 100,8c) pero costo 73,0c en el juego principal y fallo en un pueblo nuevo sin parcelas (53,1c frente a 137,6c).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints se sirven a traves de la plataforma Tinker (referencias `tinker://`); no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta que el modelo es 3,0x mas rapido que el oponente en la simulacion (4,1x con tiempo de razonamiento extra del oponente), pero no se ofrecen cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-town-economy (v3) | no disponible (LoRA sobre Inkling-2-Mini) | no disponible | 10–2 en duelos; 167,48c; 3,0x mas rapido | MIT | Checkpoints LoRA en Tinker |
| Claude Fable 5.2 | no disponible | no disponible | 2–10 en duelos; 142,64c; 92,3 % acciones validas | no disponible | no disponible |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especialista estrecho: el rendimiento cae fuera de distribucion. Con efectivo inicial de 25c o precios de vivienda a la baja, la variante v3 perdio 37,4c frente al oponente, que se adapto en el primer turno.
- La variante v4, entrenada sobre cuatro regimenes, mejoro el escenario de escasez de efectivo pero perdio 73,0c en el juego principal y fallo en un pueblo nuevo sin parcelas (53,1c frente a 137,6c).
- Muro de exploracion: el RL online puro se estanco en la construccion de casas tras 10 pasos.
- El repositorio no contiene pesos en formatos estandar (safetensors, GGUF); la reproducibilidad depende de la plataforma Tinker.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento conversacional general, ya que el modelo esta orientado a la simulacion.
- Licencia MIT: permite uso comercial, pero el modelo base Inkling-2-Mini puede tener condiciones propias no detalladas en esta informacion.
- Los resultados provienen de un unico entorno deterministico y de un unico oponente de referencia; la generalizacion a otros simuladores no esta demostrada.
- El proyecto tiene 0 descargas y 2 likes en el momento de la consulta; no hay validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/poseljacob/Inkling-2-Mini-town-economy
- Dataset de evaluacion y trazas: https://huggingface.co/datasets/poseljacob/town-economy-eval-v1
- Metodologia completa: https://huggingface.co/poseljacob/Inkling-2-Mini-town-economy/blob/main/METHODOLOGY.md
