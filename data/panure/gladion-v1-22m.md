# Panure/gladion-v1-22m

## Resumen

Gladion v1 (22M) es un transformer de pequeno tamano desarrollado por Panure que juega combates aleatorios de la novena generacion (`gen9randombattle`) en Pokemon Showdown. A diferencia de los agentes clasicos de aprendizaje por refuerzo que entrenan mediante self-play, Gladion aprende de forma offline a partir de partidas humanas de la escalera: cada replay publico de Showdown contiene el log de entrada de la batalla, de modo que re-simulandolo se reconstruye lo que cada jugador veia, y el modelo aprende las decisiones de jugadores con rating 1500+ mediante clonado conductual ponderado por ventaja (AWBC).

El modelo tiene 22,5 millones de parametros, una red transformer con `d_model` 512, 5 capas, 8 cabezas y una cabeza de valor de 51 bins. Se distribuye en formato ONNX (90 MB) y realiza una inferencia en aproximadamente 7,4 ms por decision en un solo hilo de CPU, lo que lo hace adecuado para despliegues ligeros o integraciones en herramientas de analisis de partidas.

Su relevancia radica en que demuestra que el clonado conductual ponderado por ventaja sobre datos humanos re-simulados supera ampliamente al self-play PPO del mismo tamano (82,3% de victorias en 4.000 partidas pareadas) y alcanza un Elo de 1800+ en la escalera con una busqueda de un turno. Es la primera version de la familia Gladion, ya superada por Gladion v1.1 (59,0% de victorias de esta ultima frente a v1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder), `d_model` 512, 5 capas, 8 cabezas, FFN x4, cabeza de valor de 51 bins |
| Parametros totales | 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la observacion es el turno actual, no una secuencia de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (la entrada es estructurada, no texto libre) |
| Licencia | MIT |
| Formato de pesos | ONNX (`gladion.onnx`, 90 MB) |

## Arquitectura y entrenamiento

La red es un transformer encoder que procesa una observacion estructurada del estado de la batalla: 12 Pokemon (6 propios, 6 del rival) con 4 slots de movimiento cada uno, mas caracteristicas del campo, historial del ultimo turno y efectos de movimientos. La observacion incluye priors calculados a partir de los sets de batalla aleatoria de la novena generacion de Showdown, codificados en `set_priors.json`. La salida son logits sobre 14 acciones (cambio a uno de 6 slots del equipo, uno de 4 movimientos, o uno de 4 movimientos con terastalizacion) y un valor escalar de retorno esperado.

El entrenamiento se realizo mediante AWBC (AWR/CRR) sobre 258.000 batallas humanas de jugadores con rating 1500+, lo que suma 13,05 millones de decisiones de entrenamiento. La funcion de perdida pondera la log-verosimilitud de la accion humana por `min(exp(A / std(A)), 20)`, donde `A` es la ventaja GAE (gamma 0,995, lambda 0,95) calculada con la propia cabeza de valor del modelo. La primera epoca es clonado conductual puro mientras el critico aprende. Se entrenaron 6 epocas con LR coseno desde 3e-4 y minibatch 512 en una sola GPU de 8 GB, conservando la mejor epoca por NLL de validacion (5, val NLL 1,065). El fine-tuning posterior con self-play PPO empeoro el modelo (44,7% de victorias frente a el tras 60 iteraciones).

## Capacidades

- Juego de batallas aleatorias de Pokemon Showdown en formato `gen9randombattle` (singles).
- Seleccion de accion entre 14 opciones legales con mascara de acciones validas.
- Estimacion de valor del estado (retorno esperado con +1 victoria, -1 derrota y +0,1 por Pokemon debilitado).
- Razonamiento de un turno mediante busqueda con lookahead (documentado en los resultados de la escalera).
- Modelado de incertidumbre sobre el equipo rival mediante priors de sets, habilidades y objetos.
- No soporta tool calling, function calling, agentes genericos ni capacidades multilingues: es un modelo especializado de juego.
- No dispone de modo de razonamiento explicito ni etiquetas think; la decision es un forward pass directo.

## Casos de uso

- Analisis de partidas: dado un replay de Showdown, re-simular la batalla y comparar las decisiones del modelo con las del jugador humano para identificar errores o jugadas suboptimas en cada turno.
- Entrenamiento de bots de Showdown: desplegar el modelo en ONNX sobre CPU para jugar partidas en la escalera o en servidores privados con una latencia de 7,4 ms por decision.
- Benchmark de agentes de juego: usar Gladion v1 como linea base reproducible (top-1 59,8%, valor AUC 0,757) frente a nuevos agentes de RL o LLM en el mismo entorno.
- Investigacion en offline RL: servir como referencia de AWBC sobre datos humanos re-simulados, con codigo de entrenamiento y pipeline de datos publicados en el repositorio Elsa-Mina.
- Herramienta educativa de teoria de juegos: visualizar la distribucion de acciones y el valor estimado de estado en cada turno para explicar conceptos de ventaja y politica optima.
- Integracion en pipelines de evaluacion automatizada: ejecutar torneos pareados (ambos ordenes de cada par de equipos) con intervalos de confianza del 95% para medir mejoras entre versiones del modelo.
- Prototipado rapido en entornos con recursos limitados: al caber en 90 MB y ejecutarse en un solo hilo de CPU, permite iterar sin GPU.

## Benchmarks y rendimiento

Resultados sobre un conjunto de batallas retenidas (603.903 decisiones, 466.265 de jugadores 1700+), no vistas durante el entrenamiento:

| Modelo | top-1 (1700+) | NLL (1700+) | top-1 (todas) | valor AUC |
|---|---|---|---|---|
| Self-play PPO, mismo tamano y observacion | 39,8% | 5,28 | 40,2% | 0,723 |
| BC, 103k batallas | 59,4% | 1,079 | 59,2% | 0,752 |
| Gladion v1 | 60,0% | 1,066 | 59,8% | 0,757 |

Resultados en partidas pareadas (ambos ordenes de cada par de equipos, intervalos del 95%):

| Enfrentamiento | Modo | Partidas | Victorias |
|---|---|---|---|
| Gladion v1 vs self-play PPO | greedy | 4.000 (2.000 pares) | 82,3% (81,2-83,4%) |
| Gladion v1 vs Gladion v1.1 | greedy | 4.000 | 41,0% (39,6-42,4%) |
| Gladion v1 vs Gladion v1.1 | lookahead 1 turno | 596 | 45,1% (41,4-48,8%) |

En la escalera de `gen9randombattle` con busqueda de un turno alcanza 1800+ Elo.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ONNX de 90 MB se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (formato nativo), con el encoder Python publicado en el repositorio Elsa-Mina. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: aproximadamente 7,4 ms por decision en un solo hilo de CPU. Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Observacion | top-1 (1700+) | Licencia | Formato |
|---|---|---|---|---|---|
| Gladion v1 | 22,5 M | Turno actual + priors + historial | 60,0% | MIT | ONNX |
| Gladion v1.1 | 22,5 M | Misma observacion, pooling de movimientos sin orden | no disponible en esta ficha (vence a v1 el 59,0%) | MIT | ONNX |
| Self-play PPO (mismo tamano) | 22,5 M | Misma observacion | 39,8% | no disponible | no disponible |
| BC, 103k batallas | no disponible | no disponible | 59,4% | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo especializado exclusivamente en `gen9randombattle`; no generaliza a otros formatos, generaciones ni juegos.
- El rendimiento en la escalera (1800+ Elo) se obtuvo con busqueda de un turno; sin busqueda, el juego greedy es mas debil.
- El fine-tuning con self-play PPO degrada el modelo (44,7% de victorias frente a el), lo que sugiere que el ajuste adicional sobre la politica humana no es trivial.
- La observacion depende de los priors de sets de Showdown (`set_priors.json` con hash sha256 `f05fb3c538a6...`); cambios en los sets oficiales pueden invalidar la calibracion.
- El modelo aprende de jugadores con rating 1500+, por lo que hereda sesgos y estilos de ese segmento de la escalera; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede seleccionar acciones suboptimas en estados poco representados en los datos.
- Licencia MIT permite uso comercial, pero el uso de datos de Showdown y de Pokemon puede estar sujeto a terminos de terceros no cubiertos por la licencia del modelo.
- No se documentan cuantizaciones ni soporte para otros runtimes distintos de ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Panure/gladion-v1-22m
- Gladion v1.1: https://huggingface.co/Panure/gladion-v1.1-22m
- Codigo de entrenamiento y encoder Python: https://github.com/SlimSeb/Elsa-Mina/tree/main/tools/gladion
- Documentacion del modelo: https://github.com/SlimSeb/Elsa-Mina/blob/main/tools/gladion/docs/model.md
- Documentacion de datos: https://github.com/SlimSeb/Elsa-Mina/blob/main/tools/gladion/docs/data.md
- Pokemon Showdown: https://pokemonshowdown.com
- Paper de referencia: arxiv:2504.04395
