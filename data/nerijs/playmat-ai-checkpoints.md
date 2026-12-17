# nerijs/playmat-ai-checkpoints

## Resumen

Playmat AI Checkpoints es una colección de pesos de red neuronal, tablas de embeddings de texto de cartas, binarios de búsqueda en Rust para Linux x86_64 y scripts de entrenamiento por refuerzo para Playmat, un agente de Magic: The Gathering con información oculta (modo `hide=1`) desarrollado por el usuario nerijs (repositorio `arcanite24/playmat`). El modelo se entrena mediante self-play con Gumbel-ISMCTS, destilación desde un oráculo de información perfecta y Model Soups multi-basin.

El repositorio agrupa checkpoints de arquitectura transformer (`Tx`, `TxV2` y `TxV3`) con tamaños que van desde 1,3 M hasta 91,9 M de parámetros, todos ellos orientados a la toma de decisiones en partidas de Magic: The Gathering. La relevancia actual reside en que demuestra que un agente de ~28-55 M de parámetros entrenado con self-play y búsqueda puede superar a un baseline heurístico omnisciente (`host@s6`) por hasta +99 Elo en condiciones de información oculta estricta, y compite con LLMs frontera en rematches OOD a coste de API cero.

El repositorio ocupa 13,4 GB e incluye tanto los pesos como el stack de entrenamiento y evaluación (dataset de self-play con 255.800+ partidas y 6,31 M+ decisiones, y una swarm de entrenamiento distribuido llamada Mana@Home).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`Tx`, `TxV2`, `TxV3`); variantes `Oracle TxV2` para destilación |
| Parametros totales | 1,3 M a 91,9 M según checkpoint (destacados: 5 M, 10 M, 28 M/33,81 M, 51 M/55,55 M, 58,1 M, 85,0 M, 91,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre observaciones de estado de juego, no sobre texto libre) |
| Tipos de cuantizacion | No disponible (pesos en formato propietario `.pmnet`; el checkpoint de 1,3 M ocupa < 8 MB) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; procesa texto de cartas mediante embeddings) |
| Licencia | MIT |
| Formato de pesos | `.pmnet` (formato propio); tablas de embeddings en `.npy` (`cardtext_v2_32k.npy`, `cardtext_v3_32k.npy`); binarios de búsqueda Rust para Linux `x86_64` |

## Arquitectura y entrenamiento

El modelo es un transformer de política y valor que consume observaciones estructuradas del estado de juego (`Obs-v4`, `Obs-v5`, `Obs-v6`) junto con embeddings de texto de cartas (`emb_id`, vocabulario de 4k o 32k). El entrenamiento combina tres técnicas: self-play con Gumbel-ISMCTS (búsqueda Monte Carlo en árbol con información imperfecta), destilación desde un oráculo de información perfecta (`oracle-txv2-58m`, que ve la mano oculta del oponente) para las cabezas de valor y `act_q`, y Model Soups multi-basin (hasta 3 basins) para promediar checkpoints y mejorar la generalización OOD.

El dataset de self-play asociado (`nerijs/playmat-ai-selfplay`) contiene 94 rondas compactadas, más de 255.800 partidas y más de 6,31 M de decisiones. La Fase 8 introduce mejoras de motor sin reentrenamiento: `act_q_fpu=1` con centrado en media cero (que pasa de -20 Elo en OOD a +7..+35 Elo), buckets alineados a 16 bytes (`T in {32, 64, 112}`), SDPA fusionado, GradCache y `grad_ckpt=2`, lo que acelera el entrenamiento 2,16x (15,30 min por época de 2 M de decisiones para `txv2-55m`, frente a 33 min en Fase 7). El checkpoint `oracle-txv3-92m` (91,9 M parámetros) cabe en una GPU L4 de 22 GB con `grad_ckpt=2`.

## Capacidades

- Toma de decisiones en Magic: The Gathering bajo reglas de información oculta (`hide=1`, con mulligans).
- Búsqueda en árbol con Gumbel-ISMCTS integrada en los binarios Rust para Linux x86_64.
- Evaluación de política y valor sobre estados de juego (`Obs-v4`/`v5`/`v6`).
- Generalización a mazos no vistos (`constructed-ood@1`), con récord OOD de 1064 BT en `phase7-final-28m-v5-soup@256`.
- Resolución de puzzles tácticos (`tactics@4`: 60/64, 93,8 %) y de decisiones profesionales (`pro-decisions@1`: 52/64, 81,3 %).
- Destilación desde oráculo de información perfecta para mejorar las cabezas de valor y `act_q`.
- No soporta tool calling, agentes multi-paso genéricos, visión, audio ni capacidades multilingües: es un agente de juego especializado.

## Casos de uso

- Entrenamiento de agentes de Magic: The Gathering: usar los checkpoints como inicialización para nuevas rondas de self-play con Gumbel-ISMCTS, aprovechando el stack de entrenamiento de Fase 8 (GradCache, SDPA fusionado, `grad_ckpt=2`) para reducir el coste por época a 15-35 min en GPU L4.
- Evaluación de mazos y estrategias: enfrentar el checkpoint `phase7-final-28m-v5-soup` contra mazos propios en modo `hide=1` para medir su fuerza relativa mediante Elo Bradley-Terry, con la ventaja de que el agente no hace trampas (no ve la mano oculta).
- Investigación en información imperfecta: emplear el par `oracle-txv2-58m` (oráculo omnisciente) y los checkpoints fair como referencia para estudiar la brecha entre información perfecta e imperfecta en juegos de cartas.
- Benchmark de generalización OOD: usar `constructed-ood@1` con mazos no vistos para medir la capacidad de generalización de arquitecturas transformer pequeñas (5-55 M) en dominios combinatorios.
- Distribución de entrenamiento: integrar el checkpoint en la swarm Mana@Home para contribuir cómputo distribuido al entrenamiento de nuevas rondas.
- Desarrollo de motores de juego: los binarios Rust `x86_64` y las tablas `cardtext_v2_32k.npy`/`cardtext_v3_32k.npy` permiten desplegar el agente en servidores Linux sin dependencias de Python para la inferencia de búsqueda.
- Línea base para LLMs en juegos de cartas: el rematch OOD contra `gpt-6-luna` (18-0-14, +46,7 Elo a coste 0 frente a 1,41 USD) sirve como referencia para comparar agentes especializados con LLMs generalistas en tareas de juego.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan Elo Bradley-Terry centrado en 1000 por torneo, con reglas `hide=1` y 0 partidas fallidas.

Deep-Search Showcase (`@1024` iteraciones, 360 partidas fair):

| Puesto | Entrante | `constructed@2` (42 mazos) | `constructed-ood@1` | BT medio | vs `host@s6` |
|---:|---|---:|---:|---:|---:|
| 1 | `phase7-final-28m-v5-soup@1024` | 1029 | 1037 (3/3) | 1033,0 | +99,0 Elo |
| 2 | `phase7-final-51m-v5-soup@1024` | 1023 | 1026 | 1024,5 | +90,5 Elo |
| 3 | `phase6-final-10m-v4-soup@1024` | 1006 | 1011 | 1008,5 | +74,5 Elo |
| 4 | `host@s6` (omnisciente) | 942 | 926 | 934,0 | 0,0 |

Main Gauntlet (`@256` iteraciones, 1.260 partidas fair):

| Puesto | Entrante | `constructed@2` | `constructed-ood@1` | BT medio |
|---:|---|---:|---:|---:|
| 1 | `p7-w2-txv2-51m@256` | 1039 (6/6) | 992 | 1015,5 |
| 2 | `phase7-final-51m-v5-soup@256` | 1013 | 1013 | 1013,0 |
| 3 | `phase7-final-28m-v5-soup@256` | 961 | 1064 (6/6) | 1012,5 |
| 4 | `p6pre-5m-carddrop@256` | 995 | 1002 | 998,5 |
| 5 | `phase6-final-10m-v4-soup@256` | 985 | 981 | 983,0 |
| 6 | `host@s6` (omnisciente) | 987 | 959 | 973,0 |

Otros resultados:

| Benchmark | Resultado | Checkpoint |
|---|---|---|
| Rematch OOD vs LLMs (80 partidas) | 1000,0 BT (18-0-14; +46,7 Elo vs `gpt-6-luna`) | `phase7-final-28m-v5-soup@256` |
| `tactics@4` (64 seeds) | 60/64 (93,8 %) | `p7-r27-txv2-51m-v5-32k` / `phase7-final-28m-v5-soup +act_q_fpu=1` |
| `pro-decisions@1` (64 seeds) | 52/64 (81,3 %) | `p7-r27-txv2-51m-v5-32k` / `phase7-final-28m-v5-soup +act_q_fpu=1` |
| `p7-w2-txv2-51m@256` en motor Fase 8 | 1085 BT en `constructed@2` (+155 vs host), 1034 BT en OOD (+55 vs host) | `p7-w2-txv2-51m` |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para inferencia; el checkpoint más ligero (`phase6-final-1.3m-v4-soup`) ocupa < 8 MB en `.pmnet`, por lo que cabe en CPU. Los checkpoints de 28-55 M son aptos para GPU de consumo.
- GPU recomendadas: L4 de 22 GB para entrenamiento de `oracle-txv3-92m` con `grad_ckpt=2`; para inferencia, cualquier GPU con unos pocos GB de VRAM es suficiente dado el tamaño de los pesos.
- Cabe en GPU de consumo: sí, todos los checkpoints (máximo 91,9 M parámetros) caben holgadamente en GPUs de consumo actuales.
- Opciones de despliegue: binarios Rust `x86_64` incluidos en el repositorio para la búsqueda; scripts de entrenamiento RL en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato `.pmnet`).
- Latencia y throughput: no disponibles. Se conoce el coste de entrenamiento: 15,30 min por época de 2 M de decisiones para `txv2-55m`, 24,23 min para `txv3-85m` y 35,74 min para `oracle-txv3-92m` en L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phase7-final-28m-v5-soup` (Playmat) | 33,81 M | No aplica (estado de juego) | 1033,0 BT @1024; 1064 BT OOD @256 | MIT | Hugging Face |
| `phase7-final-51m-v5-soup` (Playmat) | 55,55 M | No aplica | 1024,5 BT @1024; 1013,0 BT @256 | MIT | Hugging Face |
| `host@s6` (heurístico omnisciente) | No disponible | No aplica | 934,0 BT @1024; 973,0 BT @256 | No disponible | Incluido como baseline |
| `gpt-6-luna` (LLM generalista) | No disponible | No disponible | -46,7 Elo vs `phase7-final-28m-v5-soup` en rematch OOD | No disponible | API de pago (1,41 USD por el rematch) |

No se dispone de otros agentes de Magic: The Gathering comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un agente especializado en Magic: The Gathering; no es un modelo de lenguaje y no debe usarse para generación de texto, código o tareas generales.
- La model card advierte de un bug histórico en la Fase 7 Wave 3 (`32k`): un path `--cardtext cardtext_v2_32k.npy` mal pasado se tragaba silenciosamente, poniendo a cero los buckets legacy `16485..=20579` y reiniciando `emb_id`. Está corregido en Fase 8, pero los checkpoints de esa ola pueden estar afectados.
- Los resultados OOD dependen de la distribución de mazos no vistos; el rendimiento en mazos muy alejados del dataset de self-play no está garantizado.
- El formato de pesos `.pmnet` es propietario y requiere los binarios Rust o los scripts del repositorio para su uso; no hay soporte documentado para runtimes estándar de inferencia.
- El entrenamiento y la evaluación requieren el motor Playmat y las tablas de embeddings correctas (`cardtext_v2_32k.npy` o `cardtext_v3_32k.npy`); mezclar versiones provoca degradación silenciosa.
- La licencia MIT permite uso comercial, pero el repositorio no incluye garantías sobre el comportamiento del agente en producción ni sobre el cumplimiento de las reglas oficiales de Magic: The Gathering.
- No se han publicado datos sobre sesgos, alucinación (no aplica en sentido estricto) ni comportamiento multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/nerijs/playmat-ai-checkpoints
- Dataset de self-play: https://huggingface.co/datasets/nerijs/playmat-ai-selfplay
- Código fuente: https://github.com/arcanite24/playmat
- Swarm de entrenamiento distribuido (Mana@Home): https://playmat.deimos.studio/swarm
