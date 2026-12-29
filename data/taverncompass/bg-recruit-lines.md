# TavernCompass/bg-recruit-lines

## Resumen

TavernCompass/bg-recruit-lines es un repositorio de 19 redes neuronales pequenas (aproximadamente 7 millones de parametros cada una) publicadas por el proyecto TavernCompass como registro de lineas de entrenamiento abandonadas o descartadas en el desarrollo de un agente para el modo Battlegrounds de Hearthstone (auto-battler). El objetivo del autor es documentar tambien los experimentos fallidos, incluyendo pesos, configuraciones y registros de entrenamiento, para que otros investigadores no repitan el mismo trabajo o puedan demostrar que se abandono demasiado pronto.

El modelo mas fuerte de la familia es `bg-recruit-18m`, y este repositorio contiene las variantes experimentales derivadas de dos puntos de partida (`mix1` y `long-s`), evaluadas en simulacion propia contra el motor del juego. La relevancia actual es metodologica: publicar pesos de experimentos negativos en un pipeline de reinforcement learning (PPO) aplicado a un juego de cartas por turnos con observaciones parciales.

El proyecto esta orientado a un uso de simulacion y asesoramiento en overlay, no a la creacion de bots de juego, y solo cubre una version concreta de las reglas (26.07.47) e idiomas zh y en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeno (variantes de 256 de ancho y 6 capas; una linea `long-l` usa transformer en bucle) |
| Parametros totales | Aproximadamente 7M por red (19 redes en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizacion publicada) |
| Idiomas soportados | zh, en |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (con config.json y log.jsonl por carpeta) |

## Arquitectura y entrenamiento

Cada red es un transformer pequeno (en la linea `long-s`, 256 de ancho y 6 capas) entrenado con PPO sobre el motor de simulacion propio del proyecto. La linea `long-l` probo un transformer en bucle (dos pasadas por capa); la segunda pasada quedo practicamente sin uso al inicializarse su peso a cero. El punto de partida `mix1` mezcla tablas en las que el modelo juega contra si mismo y contra sus versiones pasadas, y tablas contra asientos que siguen tableros de jugadores reales. Un "round" equivale a 524.288 decisiones.

Las lineas exploran cambios en la recompensa y en la representacion: recompensa extra por primer puesto (`win5`), mas hechos en la entrada como cartas en mano, cartas por venir y resultado del ultimo combate (`facts416`), TD(lambda) con lambda 0.9 (`td9`, adoptada), mezcla de rivales de diversa fuerza (`ladder`), corte de credito al final del turno (`near`), imitacion del objetivo de buffs (`teach`), entrenamiento guiado por una guia escrita con diversas penalizaciones (`guided`, `heed`, `kept`), partidas inicializadas desde posiciones reales (`whole-good`, `whole-even`), eliminacion de la tribu Mechs (`nomech`) y recompensa por duplicar el tablero (`growth`). Todas las lineas comparan contra un control con el mismo numero de rondas; el autor reporta que `td9` fue adoptada y dio inicio a las corridas largas, mientras que la mayoria de las demas no mostraron ganancia o se descartaron.

## Capacidades

- Generacion de recomendaciones de reclutamiento y compra para el modo Battlegrounds de Hearthstone mediante inferencia sobre observaciones de estado del juego.
- Aprendizaje por refuerzo multi-turno con PPO y TD(lambda) segun la linea.
- Juego en simulacion contra tableros generados a partir de partidas reales anonimizadas.
- Capacidad de evaluacion comparativa (`tcai.exam`) entre dos redes.
- Entrenamiento continuo desde un checkpoint concreto (`tcai.ppo --init`).
- Idiomas de documentacion: chino e ingles (el modelo en si opera sobre estados del juego, no sobre texto libre).
- No soporta tool calling, vision, audio ni agentes genericos de texto.

## Casos de uso

- Investigacion en reinforcement learning aplicado a juegos de informacion imperfecta: permite partir de checkpoints reales (por ejemplo `td9` o `long-s`) y comparar politicas con `tcai.exam` sin reproducir cientos de horas de entrenamiento.
- Estudio de experimentos negativos en RL: analizar pesos y logs de lineas como `near`, `guided` o `growth` para entender por que la senal de recompensa o la regularizacion empeoran el rendimiento.
- Desarrollo de overlays de asesoramiento: el modelo esta pensado para leer los logs del juego y ofrecer recomendaciones en tiempo real, no para automatizar jugadas.
- Benchmark interno del proyecto: el control `next416` respecto a `facts416` mide una diferencia de 0.03 plazas, util como referencia de varianza entre entrenamientos con los mismos hiperparametros.
- Extensiones de investigacion sobre diversidad de tribus: la linea `nomech` y las notas del autor identifican el sesgo hacia Mechs como problema abierto, lo que permite disenar lineas correctivas.
- Comparacion de estrategias de recompensa: `win5` (primer puesto) frente a `growth` (duplicar tablero) frente a la recompensa base ofrecen un set controlado para estudiar shaping en RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas en su propio motor de simulacion: `facts416` frente a `next416` se separa en 0.03 plazas, y `nomech` rinde 0.04 mejor sin Mechs pero peor con ellos. No hay resultados de MMLU, HumanEval u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB por red en precisiones habituales, dado que cada red ronda los 7M de parametros.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; no hay datos de soporte para A100/H100 especificos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1 GB de VRAM disponible; tambien en CPU para inferencia.
- Opciones de despliegue: el proyecto se ejecuta mediante sus propios modulos Python (`tcai.hub`, `tcai.exam`, `tcai.ppo`) sobre PyTorch; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TavernCompass/bg-recruit-lines | ~7M por red (19 redes) | No disponible | AGPL-3.0 | Hugging Face |
| TavernCompass/bg-recruit-18m | 18M | No disponible | No disponible en la informacion | Hugging Face |
| Otros agentes de auto-battler publicos | No disponible | No disponible | No disponible | No disponible |

No hay comparativas directas con modelos de la misma categoria disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion: los resultados provienen del motor propio del proyecto, no de partidas reales; el impacto real para un jugador aun no se conoce.
- Solo recomienda, no juega: el autor pide explicitamente no construir bots con estos pesos.
- Cubre una unica version de reglas (26.07.47); un parche nuevo invalida las recomendaciones.
- Sesgo hacia la tribu Mechs y subida de nivel tardia en comparacion con jugadores humanos; reconocido como problema no resuelto.
- Los datos de partidas de jugadores no se incluyen; solo se comparten trazas anonimizadas via nodos comunitarios.
- Licencia AGPL-3.0: obliga a distribuir el codigo fuente en derivados, lo que puede ser restrictivo en produccion.
- Riesgo de alucinacion: no aplica en el sentido de LLM (son redes de politica sobre estados), pero las recomendaciones pueden ser suboptimas fuera de la distribucion del motor.
- Los experimentos fallidos estan documentados solo en chino en EXPERIMENTS.md.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/bg-recruit-lines
- Modelo de referencia de la familia: https://huggingface.co/TavernCompass/bg-recruit-18m
- Repositorio GitHub: https://github.com/lihan3238/TavernCompass
- Motor de simulacion: https://github.com/lihan3238/TavernCompass/tree/main/engine
- Protocolo de trazas: https://github.com/lihan3238/TavernCompass/blob/main/docs/protocol.md
- Documento de experimentos: https://github.com/lihan3238/TavernCompass/blob/main/ai/EXPERIMENTS.md
- Issues: https://github.com/lihan3238/TavernCompass/issues
