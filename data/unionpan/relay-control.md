# unionpan/relay-control

## Resumen

Relay Control es un conjunto de políticas de equipo entrenadas mediante aprendizaje por refuerzo multiagente para un juego de arena original, determinista y 4v4 denominado también Relay Control, desarrollado por el usuario unionpan. El juego no está afiliado a ningún título comercial: ocho jugadores se mueven simultáneamente sobre una rejilla de 13 × 9 durante 32 turnos, cada uno con tres cargas de impulso, y cada equipo puntúa en dos pads de control que se mueven e intercambian valor en el descanso.

El repositorio publica cinco políticas con arquitecturas y reglas distintas: `standard` (red compartida entre los cuatro jugadores, 23.142 parámetros), `central` (red central única para todo el equipo, 30.021 parámetros), `rolecap` y `rolecap-robust` (MAPPO bajo reglas role-cap, 24.018 parámetros) y `pixels` (red wide-joint de 2.135.217 parámetros que juega a partir de fotogramas RGB renderizados). Todas se entrenaron con self-play y PPO/MAPPO.

Su relevancia es metodológica más que de producto: es un banco de pruebas reproducible y de código abierto para investigar self-play, robustez frente a compañeros aleatorios y destilación de observaciones estructuradas a píxeles, con evaluación por pares con intercambio de roles y simulador determinista ejecutable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de política y valor para RL multiagente (shared, central, MAPPO y wide-joint según variante) |
| Parametros totales | 23.142 (`standard`), 30.021 (`central`), 24.018 (`rolecap` y `rolecap-robust`), 2.135.217 (`pixels`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; observación de 35 flotantes por equipo y 32 turnos de horizonte) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (políticas de control; la model card no declara idiomas) |
| Licencia | `mit-and-cc-by-4.0` (campo `license: other` con `license_name: mit-and-cc-by-4.0`) |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Las políticas operan sobre una observación de 35 flotantes por equipo en su propio marco de referencia: posiciones de los ocho jugadores divididas por (6, 4), ocho cargas de impulso divididas por 3, marcador propio y rival dividido por 96, posiciones actuales y de segunda parte de los pads, y el turno dividido por 32. La acción es discreta con 17 opciones por jugador: esperar, mover una celda en ocho direcciones o impulsarse dos celdas en esas direcciones consumiendo 2 de las 3 cargas (con recarga de +1 por turno sin impulso). La salida son log-probabilidades por jugador con forma (batch, 4, 17) más una estimación de valor.

`standard` comparte un único actor entre los cuatro jugadores, aplicado a la vista local de cada uno, con un crítico local; se entrenó durante 2.400 actualizaciones de self-play contra instantáneas históricas muestreadas uniformemente. `central` usa una red central única para todo el equipo y es aproximadamente 1,7 veces más rápida de entrenar y ejecutar. `rolecap` y `rolecap-robust` usan MAPPO bajo reglas role-cap (cada jugador cuenta en un solo pad y como máximo tres por equipo cuentan en un pad), con 1.200 actualizaciones; la variante robusta mezcla spawns aleatorios y congela a un compañero aleatorio durante 8 turnos en la mitad de sus partidas. `pixels` se destiló desde `standard` y se ajustó con PPO desde píxeles, partiendo de dos fotogramas RGB apilados de 80 × 48 y emitiendo 36 estados de controlador por jugador.

## Capacidades

- Control de equipo 4v4 en tiempo real discreto sobre rejilla 13 × 9 con horizonte de 32 turnos.
- Política compartida o centralizada según variante, con salida conjunta por jugador y estimación de valor.
- Juego bajo reglas estándar y bajo reglas role-cap, incluyendo la variante con spawns aleatorios (`role-cap-scatter`).
- Percepción desde píxeles en la variante `pixels`: dos fotogramas RGB de 80 × 48 apilados, sin espejado, con identificación de equipo y carga por color y brillo.
- Conversión de estados de controlador (horizontal, vertical, salto y ataque) a acciones de arena mediante `relay_runtime/visual.py`.
- Reproducción exacta del simulador en CPU con solo PyTorch y safetensors.
- Evaluación por pares con intercambio de roles para neutralizar la ventaja del layout inicial.

## Casos de uso

- Investigación en self-play: usar `standard` como política de referencia y entrenar nuevas variantes contra instantáneas históricas muestreadas, replicando el régimen de 2.400 actualizaciones descrito.
- Estudio de robustez ante compañeros poco fiables: `rolecap-robust` permite analizar el comportamiento cuando un aliado se congela 8 turnos o los spawns son aleatorios, un escenario habitual en entornos multiagente reales.
- Destilación de observaciones estructuradas a píxeles: `pixels` sirve como caso de estudio de destilación desde estado privilegiado a entrada visual y ajuste posterior con PPO.
- Benchmark reproducible de algoritmos MARL: el simulador determinista y las métricas por pares con intercambio de roles permiten comparar PPO, MAPPO y arquitecturas compartidas o centralizadas sin ruido de layout.
- Validación de pipelines de evaluación: `benchmarks.json` y los scripts de `inference.py` permiten reproducir round robins de 16 políticas con 6.144 partidas por par y semillas fijas (9941–9943).
- Docencia y prototipado de RL multiagente: el coste computacional es mínimo (hasta 2,1 millones de parámetros en la variante más grande) y la ejecución en CPU hace viable su uso en aulas y entornos sin GPU.
- Análisis de políticas restringidas de Nash: `rolecap` y `rolecap-robust` permiten estudiar equilibrios bajo restricciones de asignación de roles (tres jugadores en el pad de alto valor y uno en el de bajo valor).

## Benchmarks y rendimiento

Evaluación bajo reglas estándar en round robin retenido de 16 políticas, semillas frescas 9941–9943, 6.144 partidas por par, con pares con intercambio de roles. Un punto de partida vale 1 y un empate ½.

| `standard` contra | Puntos de partida | V / D / E | Margen medio de marcador |
|---|---:|---:|---:|
| Población completa (media) | 0,706 | No disponible | No disponible |
| Peor rival (MAPPO condicionado por rol) | 0,490 [0,485; 0,495] | 2.282 / 2.402 / 1.460 | −0,12 |
| `central` | 0,630 [0,622; 0,638] | 3.362 / 1.765 / 1.017 | +0,83 |
| Campeón anterior (explotador duro) | 0,771 [0,763; 0,780] | 4.325 / 990 / 829 | +2,22 |
| "Mejor checkpoint" previo a la auditoría | 0,986 [0,983; 0,988] | 6.015 / 44 / 85 | No disponible |

No se han publicado resultados de benchmarks para `central`, `rolecap`, `rolecap-robust` o `pixels` en la información disponible, salvo la indicación de que `pixels` es la mejor de tres semillas de ajuste según comprobaciones con semillas de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; la mayor (`pixels`) tiene 2.135.217 parámetros.
- GPU recomendadas: no se requiere GPU; la model card indica que `inference.py` y `relay_runtime/` funcionan en CPU con solo PyTorch y safetensors.
- Cabe en cualquier GPU de consumo e incluso en CPU; el cuello de botella es el número de partidas simuladas, no la memoria.
- Opciones de despliegue: ejecución directa con PyTorch y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de RL).
- Latencia y throughput: no disponibles de forma explícita; la model card señala que `central` es aproximadamente 1,7 veces más rápida de entrenar y ejecutar que `standard`. La evaluación de referencia usa 6.144 partidas por par y semillas 9941–9943.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Reglas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `standard` | 23.142 | shared | standard | mit-and-cc-by-4.0 | Hugging Face |
| `central` | 30.021 | central | standard | mit-and-cc-by-4.0 | Hugging Face |
| `rolecap` | 24.018 | mappo | role-cap | mit-and-cc-by-4.0 | Hugging Face |
| `rolecap-robust` | 24.018 | mappo | role-cap | mit-and-cc-by-4.0 | Hugging Face |
| `pixels` | 2.135.217 | wide-joint | standard | mit-and-cc-by-4.0 | Hugging Face |

No se dispone de comparación con políticas de terceros para este entorno; el round robin de 16 políticas incluye campeones anteriores, scripts y regímenes de entrenamiento propios del autor, pero no se detallan sus parámetros ni licencias.

## Limitaciones y advertencias

- El entorno es un juego original y cerrado: las políticas no son transferibles a otros dominios ni a juegos comerciales, y la model card declara explícitamente que no reproduce ninguno.
- Las acciones se muestrean y los benchmarks también muestrean, por lo que los resultados tienen varianza; los intervalos de confianza del 95 % se calculan sobre pares de layouts.
- La evaluación por pares con intercambio de roles es imprescindible: entre equipos comparables, el layout inicial decide la mayoría de las partidas, de modo que métricas sin intercambio de roles sobreestiman el rendimiento.
- `standard` obtiene 0,490 puntos de partida frente al peor rival (MAPPO condicionado por rol), es decir, no domina a toda la población: el margen medio es de −0,12.
- `pixels` es la mejor de tres semillas de ajuste según comprobaciones con semillas de desarrollo, lo que sugiere sensibilidad a la semilla y riesgo de sobreajuste a la selección.
- La observación de píxeles no se espeja y usa coordenadas de pantalla, lo que puede introducir sesgo posicional si se cambia la disposición visual.
- La licencia es dual (`mit-and-cc-by-4.0`) con el campo `license: other`; conviene revisar `LICENSE.md` antes de uso comercial, ya que la información disponible no detalla las obligaciones de atribución de la parte CC-BY.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa por parte de la comunidad.
- No se declaran idiomas ni datos de sesgo; no aplica como modelo de lenguaje, pero no hay auditoría externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionpan/relay-control
- Licencia: https://huggingface.co/unionpan/relay-control/blob/main/LICENSE.md
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
