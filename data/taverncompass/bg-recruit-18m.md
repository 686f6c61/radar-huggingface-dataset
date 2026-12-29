# TavernCompass/bg-recruit-18m

## Resumen

`TavernCompass/bg-recruit-18m` es una red neuronal de tipo transformer pequena (384 de ancho, 8 capas, 18,4 millones de parametros) disenada para jugar la fase de reclutamiento de Hearthstone Battlegrounds. Desarrollada por el proyecto TavernCompass, recibe el estado de un jugador en un momento dado, puntua cada accion posible y predice el puesto final de la partida.

El modelo se entrena mediante PPO (optimizacion de politica proximal) dentro de un simulador propio, en una unica tarjeta grafica de consumo, y utiliza exclusivamente el puesto final como senal de recompensa. Es relevante como ejemplo de aplicacion de reinforcement learning con modelos pequenos a dominios de juego estructurados, y como pieza de una herramienta abierta (un overlay denominado TavernCompass).

El repositorio incluye dos lineas de entrenamiento: `long-b` (la red incluida en la primera version publica del overlay, entrenada hasta la ronda 960) y `long-b2` (la mas fuerte de la linea antigua, continuacion de `long-b` con reglas actualizadas y muestras rehechas, entrenada hasta la ronda 2480, con unos 1.300 millones de decisiones acumuladas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (384 de ancho, 8 capas) |
| Parametros totales | 18,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (model.safetensors), con config.json y log.jsonl por linea |

## Arquitectura y entrenamiento

El modelo es un transformer de 384 dimensiones y 8 capas que lee la descripcion textual de las cartas y el estado de la partida, y produce puntuaciones por accion junto con una prediccion del puesto final. La red se entrena con PPO en un simulador propio del proyecto (`engine/`), validado frente a partidas reales, y la unica senal de recompensa es el puesto final obtenido en la partida.

La linea `long-b` parte de `td9` ampliado y se entrena durante 960 rondas; segun el autor, el aumento de tamano no aporto tanto como el entrenamiento prolongado. La linea `long-b2` continua `long-b` con reglas actualizadas y muestras regeneradas hasta la ronda 2480, acumulando aproximadamente 1.300 millones de decisiones. Cada carpeta de linea incluye pesos completos para continuar el entrenamiento, la configuracion de forma y parametros de entrenamiento, y un registro por ronda en `log.jsonl`. El detalle de todos los experimentos, incluidos los fallidos, esta documentado en `EXPERIMENTS.md` (en chino).

## Capacidades

- Evaluacion de acciones en la fase de reclutamiento de Hearthstone Battlegrounds: puntua cada accion disponible a partir del estado de un jugador.
- Prediccion del puesto final de la partida.
- Lectura de la descripcion textual de las cartas.
- Entrenamiento continuado a partir de pesos publicados (`--init`, `--ref` en la herramienta `tcai.ppo`).
- Evaluacion comparativa entre redes (`tcai.exam`).
- Capacidad de integracion con el overlay TavernCompass, que lee los registros del juego para ofrecer sugerencias.
- Soporte de idiomas: chino e ingles (en documentacion y descripcion de cartas).

## Casos de uso

- Sugerencia en tiempo real dentro de un overlay: el modelo puntua las acciones de reclutamiento y la interfaz muestra la recomendacion al jugador, sin automatizar la partida.
- Analisis posterior de partidas: dado un registro de decisiones, se puede comparar la accion tomada con la mejor puntuada por el modelo para identificar errores de reclutamiento.
- Entrenamiento de redes derivadas: los pesos completos y la configuracion permiten continuar el entrenamiento con PPO sobre nuevas reglas o con muestras adicionales.
- Investigacion en reinforcement learning con modelos pequenos: servir como punto de partida reproducible (18,4 M de parametros, entrenamiento en una GPU de consumo) para estudiar PPO en dominios de estado estructurado y recompensa terminal.
- Evaluacion de politicas: usar `tcai.exam` para comparar dos redes sobre el mismo conjunto de partidas simuladas y medir ganancias de puesto medio.
- Integracion en herramientas de analisis de la comunidad: los nodos comunitarios comparten trazas anonimizadas que pueden alimentar procesos de evaluacion o reentrenamiento.
- Prediccion de puesto final como estimador de calidad de posicion: util para estudiar el impacto de decisiones concretas en el resultado global de la partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones proceden unicamente de su simulador propio y que no se conoce todavia cuanto mejora un jugador humano al seguir las recomendaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 18,4 M de parametros en precision de 32 bits los pesos ocupan aproximadamente 74 MB, por lo que la inferencia cabe en cualquier GPU de consumo actual.
- GPU recomendadas: no hay datos especificos; el entrenamiento se realizo en una unica tarjeta grafica de consumo.
- Cabe en GPU de consumo: si, por el tamano del modelo (18,4 M de parametros).
- Opciones de despliegue: libreria PyTorch con las herramientas del propio proyecto (`tcai.hub`, `tcai.exam`, `tcai.ppo`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El modelo pertenece a un dominio muy especifico (fase de reclutamiento de Hearthstone Battlegrounds) y no se han proporcionado referencias a alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Simulacion unicamente: las puntuaciones provienen del motor propio del proyecto, validado frente a partidas reales, pero no se sabe cuanto mejora un jugador humano al seguir las recomendaciones.
- Proporciona consejo, no juega: el overlay solo lee registros del juego; el autor solicita no construir bots con el modelo.
- Una unica version de reglas (26.07.47): un parche nuevo cambia el pool y los identificadores de las cartas, lo que invalida su comportamiento.
- Sesgo de estrategia: juega con Mech en casi todos los lobbies en los que estan disponibles y sube de nivel mas tarde que los humanos; el autor senala que es el principal problema no resuelto de esta linea.
- No incluye partidas de jugadores: esas pertenecen a sus autores y se comparten como trazas anonimizadas mediante nodos comunitarios.
- Licencia AGPL-3.0: lo construido a partir del modelo que se publique o se sirva debe permanecer abierto. Los datos y textos de cartas son propiedad de Blizzard Entertainment; el proyecto no esta afiliado a Blizzard ni a NetEase.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un modelo de politica y no de generacion de texto libre, el modo de fallo es la eleccion de acciones suboptimas, no la generacion de datos inventados.
- No hay datos sobre contexto, cuantizaciones ni benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/bg-recruit-18m
- Repositorio del proyecto: https://github.com/lihan3238/TavernCompass
- Experimentos (en chino): https://github.com/lihan3238/TavernCompass/blob/main/ai/EXPERIMENTS.md
- Motor de simulacion: https://github.com/lihan3238/TavernCompass/tree/main/engine
- Protocolo de trazas comunitarias: https://github.com/lihan3238/TavernCompass/blob/main/docs/protocol.md
- Pagina del autor en Hugging Face (pestana Community): https://huggingface.co/TavernCompass
- Issues del proyecto: https://github.com/lihan3238/TavernCompass/issues
