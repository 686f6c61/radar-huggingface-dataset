# TavernCompass/TavernCompass-BG1-Ablations

## Resumen

TavernCompass-BG1-Ablations es un conjunto de 18 redes neuronales de aproximadamente 7 millones de parametros cada una, publicadas por TavernCompass como material de ablacion de sus experimentos de aprendizaje por refuerzo (PPO) para jugar a Battlegrounds, el modo auto-battler de Hearthstone. El repositorio recoge tanto las variantes que funcionaron (cambio de lambda a 0.9, bonificacion por primer puesto, hechos extra en la entrada) como los controles y los intentos fallidos, algo poco habitual en la literatura de RL, donde los resultados negativos rara vez se publican.

El modelo no es un LLM generativo: es una red de politica y valor entrenada con PPO para tomar decisiones por paso dentro del motor del juego. El repositorio ocupa 1,0 GB e incluye pesos en safetensors, configuraciones y registros de entrenamiento por variante. Es relevante para investigadores de RL aplicado a juegos por su caracter de referencia reproducible: cada red parte de un punto documentado (mixed-opponents o TavernCompass-BG1-7M v1.0) y se evalua con un protocolo de examenes comun, con una variacion de hasta 0,03 puestos entre dos entrenamientos identicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica/valor para RL (transformer; una variante con capas en bucle o "looped transformer") |
| Parametros totales | ~7M por red (18 redes en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (decisiones por paso sobre el estado del tablero) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (documentacion e identificadores de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mas config.json y training_log.jsonl por variante) |

## Arquitectura y entrenamiento

Las redes son politicas y funciones de valor entrenadas con PPO en el entorno de Battlegrounds, con observaciones estructuradas del tablero y del estado de la partida. La model card remite a la ficha de TavernCompass-BG1-7M para la descripcion completa de entradas y entrenamiento. Cada variante parte de un punto de control concreto: la mayoria de `mixed-opponents` (ronda 416) durante 576 rondas, o de TavernCompass-BG1-7M v1.0 durante 160 rondas adicionales. Una ronda equivale a 524.288 decisiones.

Las ablaciones cubren tres frentes. En recompensa y senal: lambda de 0.9 frente a 0.99 por decision (adoptada, mejor en los cuatro examenes), bonificacion del 50% por primer puesto, descuento por turno (senal 1,6 veces mas clara pero degradacion con el entrenamiento) y recompensa por crecimiento del tablero (tableros 40-50% mayores, peores puestos). En oponentes y guias: mezcla de oponentes de distinta fuerza, profesor para elegir objetivo de buff, y tres esquemas de guia escrita (por puesto, recompensa fija y recompensa adaptativa), todos descartados. En arquitectura y practica: capas recorridas dos veces (la segunda pasada, inicializada a cero, quedo practicamente sin uso), practica forzada de familias de cartas, y rejugado de posiciones dificiles o arbitrarias de partidas reales, sin ganancia.

## Capacidades

- Toma de decisiones por paso en Battlegrounds de Hearthstone (auto-battler) mediante politica entrenada con PPO.
- Estimacion de valor de estado para guiar el entrenamiento y la evaluacion.
- Evaluacion estandarizada mediante el comando `tcai.exam`, que compara variantes en un mismo protocolo de examenes.
- Entrenamiento incremental: cualquier red puede usarse como punto de partida (`--init`) y como referencia (`--ref`) para PPO.
- Estrategia con y sin texto de cartas segun la variante (la linea de capas en bucle se entreno con texto de cartas).
- Gestion de tribus: existen variantes contra tableros que siguen tableros de jugadores reales y una ablacion sin la tribu Mechs.
- Idiomas: documentacion en ingles y chino; el modelo en si no procesa lenguaje natural como un LLM.
- No soporta tool calling, agentes de texto, vision ni audio.

## Casos de uso

- Investigacion en RL con resultados negativos: usar las variantes descartadas como linea base documentada para no repetir experimentos costosos, con registros de entrenamiento por red.
- Reproduccion de ablaciones de PPO: el par `baseline` frente a `lambda-0.9` permite medir el efecto de lambda con un control ya entrenado y una varianza conocida (hasta 0,03 puestos).
- Desarrollo de agentes para auto-battlers: partir de `lambda-0.9` o `mixed-opponents` como inicializacion y continuar el entrenamiento con `tcai.ppo --init`.
- Evaluacion de tecnicas de arquitectura: la variante `looped-layers` sirve para estudiar por que una segunda pasada inicializada a cero no se activa.
- Estudio de recompensas mal alineadas: `board-growth-reward` y las tres variantes de guia ilustran casos donde optimizar una senal intermedia empeora el puesto final.
- Docencia y formacion en RL: el repositorio ofrece 18 puntos de control con configuraciones y registros para practicar analisis de curvas de entrenamiento y diseno de controles.
- Comparacion de politicas por tribu: `no-mechs` cuantifica la dependencia de la tribu Mechs (mejora de 0,04 sin ellas, empeoramiento equivalente o mayor con ellas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta diferencias cualitativas y algunas cifras relativas: `lambda-0.9` mejor en los cuatro examenes, variacion de hasta 0,03 puestos entre entrenamientos identicos, senal 1,6 veces mas clara con descuento por turno, tableros 40-50% mayores con `board-growth-reward` y variaciones de 0,04 puestos en `no-mechs`. No hay tablas numericas de examenes por variante.

## Requisitos de hardware

- Inferencia en CPU: viable para redes de ~7M de parametros; no se especifican latencias.
- VRAM estimada: no disponible; por tamano de pesos (decenas de MB por red en FP32), cabe en cualquier GPU de consumo.
- GPU recomendadas: no disponible; no se requieren GPU de datacenter. Para entrenamiento PPO a gran escala (524.288 decisiones por ronda) se recomienda GPU con memoria suficiente para el entorno y los pesos, pero no hay datos concretos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un LLM). El flujo oficial usa el repositorio TavernCompass (`tcai.hub`, `tcai.exam`, `tcai.ppo`) y `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TavernCompass-BG1-Ablations | ~7M por red (18 redes) | No disponible | Ablaciones cualitativas; sin tabla numerica publicada | Apache 2.0 | Hugging Face |
| TavernCompass-BG1-7M | ~7M | No disponible | Linea base de la que parten varias variantes | Apache 2.0 | Hugging Face |
| TavernCompass-BG1-18M | ~18M | No disponible | Version mayor de la misma familia | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; solo actua como politica dentro del entorno de Battlegrounds.
- Resultados de ablacion mayoritariamente negativos o sin ganancia; no debe asumirse mejora sobre TavernCompass-BG1-7M salvo en `lambda-0.9`.
- Los resultados se evaluan en el protocolo de examenes del repositorio; no hay comparacion con agentes externos publicada.
- La varianza entre entrenamientos identicos es de hasta 0,03 puestos, por lo que diferencias menores no son concluyentes.
- Dependencia del entorno: se necesita el motor de simulacion (`ARENA` y el codigo de TavernCompass) para ejecutar o entrenar.
- Idiomas limitados a en y zh en la documentacion; no hay soporte multilingue adicional.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no hay restricciones especificas adicionales indicadas.
- Dos variantes (`mixed-opponents` y `first-place-bonus`) no incluyen `training_log.jsonl`.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations
- Modelo base de la familia: https://huggingface.co/TavernCompass/TavernCompass-BG1-7M
- Modelo de 18M: https://huggingface.co/TavernCompass/TavernCompass-BG1-18M
- Repositorio de codigo: https://github.com/lihan3238/TavernCompass
- Issues: https://github.com/lihan3238/TavernCompass/issues
