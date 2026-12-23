# nickzltk/barlo

## Resumen

Barlo es un agente de refuerzo para el juego de cartas Balatro, publicado por el usuario de Hugging Face nickzltk bajo licencia GPL-3.0. El repositorio contiene los pesos de tres modelos: barlo-general (entrenado para todas las barajas y niveles de apuesta), barlo-blue (baraja azul, nivel Gold) y barlo-green (baraja verde, nivel Gold). El agente es una política transformer de 16,4 millones de parametros que recibe como entrada el estado completo del juego (mano, comodines, tienda, mazo, ciegas, vales, etc.) y produce una de 152 acciones posibles, ademas de hasta 5 cartas para jugar, descartar o seleccionar.

El modelo se entrena mediante PPO (Proximal Policy Optimization) y juega de forma codiciosa: sin busqueda, sin informacion oculta de las cartas y deteniendose en la victoria del ante 8. La baraja y el nivel de apuesta se codifican como embeddings de entrada, de modo que una unica arquitectura cubre todas las combinaciones; los modelos afinados son fine-tunes por baraja del modelo general. Es relevante porque demuestra que una politica de 16,4 M de parametros puede alcanzar tasas de victoria altas en Balatro sin busqueda, con un coste computacional bajo y un formato de pesos ligero (0,7 GB en total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (politica de 16,4 M de parametros) |
| Parametros totales | 16,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`model.pt` con `state_dict` y config embebida) |

## Arquitectura y entrenamiento

Barlo es una politica transformer de 16,4 millones de parametros disenada para el juego Balatro. La entrada es el estado del juego (mano, comodines, tienda, mazo, ciegas, vales, etc.) y la salida es una de 152 acciones mas hasta 5 cartas para jugar, descartar o seleccionar. La baraja y el nivel de apuesta se incorporan como embeddings de entrada, lo que permite que una misma arquitectura cubra todas las barajas y niveles; los modelos afinados (barlo-blue, barlo-green) son fine-tunes por baraja del modelo general.

El entrenamiento se realiza con PPO (Proximal Policy Optimization). La inferencia es codiciosa: no hay busqueda, no se utiliza informacion oculta de las cartas y la partida se detiene en la victoria del ante 8. La arquitectura de red, el simulador y el diseno de observacion/accion provienen de AnteZero (MIT); barlo-blue y barlo-general usan el checkpoint base AnteZero run95, mientras que barlo-green es un fine-tune de Barlo. No se dispone de datos sobre el numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Juego de Balatro: selecciona acciones (152 posibles) y hasta 5 cartas para jugar, descartar o seleccionar en cada turno.
- Generalizacion entre barajas y niveles de apuesta mediante embeddings de entrada.
- Politica codiciosa sin busqueda ni informacion oculta de cartas.
- Evaluacion reproducible con semillas numericas y paneles de semillas frescas.
- Reproduccion de partidas en HTML independiente mediante `barlo watch`.
- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del entorno del juego.
- Capacidades multilingues: no aplica.

## Casos de uso

- Evaluacion de agentes de refuerzo en juegos de cartas: usar `barlo eval` con semillas numericas y paneles frescos para medir tasas de victoria por baraja y nivel de apuesta, comparando el modelo general con los fine-tunes.
- Investigacion en PPO para entornos de decision secuencial: el modelo sirve como referencia reproducible de una politica transformer de 16,4 M de parametros entrenada con PPO en un juego con estado complejo.
- Generacion de replays y analisis de partidas: `barlo watch` produce un HTML independiente que permite inspeccionar decisiones del agente en semillas concretas.
- Benchmarking de generalizacion entre barajas y niveles: la tabla de tasas de victoria por baraja y apuesta permite estudiar como decae el rendimiento al aumentar la dificultad (por ejemplo, del 94 % en White al 27 % en Gold en todas las barajas).
- Desarrollo de agentes de juego con simulador: el backend de simulador instalado desde el repositorio de GitHub permite integrar Barlo en pipelines de evaluacion automatizada.
- Fine-tuning por baraja: el modelo general sirve como base para entrenar variantes especializadas (como barlo-green para Green/Gold) con PPO.
- Educacion y divulgacion: el modelo y sus resultados sirven para explicar conceptos de RL, embeddings de contexto y evaluacion con semillas en un entorno de juego accesible.

## Benchmarks y rendimiento

Tasas de victoria (%) con politica codiciosa, sin busqueda, cartas ocultas enmascaradas y parada en la victoria del ante 8. Barlo General: 30 semillas literales por celda (base de semillas 50000000). Fine-tuned: paneles de semillas frescas verificadas. N/A = no hay modelo afinado para esa baraja/nivel.

### Barlo General

| Baraja | White | Red | Green | Black | Blue | Purple | Orange | Gold |
|---|---|---|---|---|---|---|---|---|
| Red | 97% | 90% | 77% | 63% | 67% | 30% | 37% | 20% |
| Blue | 90% | 93% | 83% | 83% | 70% | 50% | 50% | 43% |
| Yellow | 97% | 93% | 87% | 80% | 83% | 50% | 60% | 47% |
| Green | 97% | 90% | 80% | 73% | 67% | 20% | 20% | 27% |
| Black | 80% | 73% | 40% | 33% | 17% | 13% | 0% | 13% |
| Magic | 93% | 83% | 70% | 73% | 63% | 43% | 37% | 37% |
| Nebula | 83% | 80% | 53% | 50% | 43% | 23% | 27% | 23% |
| Ghost | 93% | 90% | 83% | 80% | 77% | 43% | 47% | 37% |
| Abandoned | 100% | 93% | 60% | 67% | 50% | 43% | 27% | 23% |
| Checkered | 97% | 97% | 87% | 73% | 67% | 50% | 47% | 27% |
| Zodiac | 100% | 100% | 83% | 73% | 53% | 50% | 40% | 33% |
| Painted | 97% | 87% | 77% | 70% | 60% | 43% | 23% | 20% |
| Anaglyph | 97% | 83% | 67% | 63% | 43% | 40% | 37% | 33% |
| Plasma | 97% | 97% | 67% | 60% | 60% | 27% | 20% | 10% |
| Erratic | 93% | 90% | 67% | 70% | 40% | 27% | 27% | 17% |
| **All decks** | 94% | 89% | 72% | 68% | 57% | 37% | 33% | 27% |

### Fine-tuned models

| Baraja | White | Red | Green | Black | Blue | Purple | Orange | Gold |
|---|---|---|---|---|---|---|---|---|
| Red | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Blue | N/A | N/A | N/A | N/A | N/A | N/A | N/A | 51% |
| Yellow | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Green | N/A | N/A | N/A | N/A | N/A | N/A | N/A | 36% |
| Black | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Magic | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Nebula | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Ghost | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Abandoned | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Checkered | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Zodiac | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Painted | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Anaglyph | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Plasma | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| Erratic | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| **All decks** | — | — | — | — | — | — | — | — |

Barlo Blue comparte actualmente los mismos pesos que Barlo General; Barlo Green es el fine-tune para Green/Gold.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 16,4 M de parametros y pesos en `model.pt` (el repositorio completo ocupa 0,7 GB), la inferencia es muy ligera y cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamano del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, dado el tamano de 16,4 M de parametros.
- Opciones de despliegue: el paquete `barlo` (instalable desde `git+https://github.com/nickzltk/barlo.git`) con comandos `barlo download`, `barlo play`, `barlo watch` y `barlo eval`; requiere el backend de simulador instalado por `scripts/setup_antezero_master.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barlo (nickzltk) | 16,4 M | no disponible | 94 % White / 27 % Gold en todas las barajas (Barlo General) | GPL-3.0 | Hugging Face, repo GitHub |
| AnteZero (namecallfilter) | no disponible | no disponible | checkpoint base run95 usado por Barlo | MIT | GitHub |
| Otros agentes de Balatro | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros agentes de Balatro comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica como modelo de lenguaje, pero la politica es codiciosa y sin busqueda, por lo que puede tomar decisiones suboptimas en estados complejos.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre el estado del juego, no sobre texto.
- Restricciones de licencia: GPL-3.0, lo que implica obligaciones de copyleft para uso comercial y distribucion de obras derivadas.
- Caveats para produccion: el modelo depende del simulador AnteZero y de scripts de instalacion especificos; barlo-blue comparte pesos con barlo-general; los fine-tunes solo cubren Green/Gold y Blue/Gold; el rendimiento cae de forma marcada en niveles de apuesta altos (por ejemplo, 0 % en Black/Orange para Barlo General); no se han publicado datos de cuantizacion ni de latencia.
- Balatro es propiedad de LocalThunk / Playstack; el proyecto no esta afiliado.

## Enlaces

- Hugging Face: https://huggingface.co/nickzltk/barlo
- Repositorio GitHub de Barlo: https://github.com/nickzltk/barlo
- AnteZero (simulador y arquitectura base): https://github.com/namecallfilter/antezero
