# nerijs/playmat-ai-checkpoints

## Resumen
Playmat AI es una familia de checkpoints neuronales de código abierto para Magic: The Gathering, desarrollada por el usuario nerijs (repositorio de código en arcanite24/playmat) dentro del proyecto Playmat. A diferencia de los bots clásicos que dependen de heurísticas codificadas a mano o hacen trampa consultando la mano del rival, estos modelos juegan partidas estrictamente con información oculta (`hide=1`), viendo solo su propia mano, las zonas públicas y una distribución de creencia aprendida sobre las cartas no vistas.

El repositorio aloja 157 checkpoints que abarcan desde `loop3` hasta `phase8`, junto con binarios de búsqueda precompilados para Linux `x86_64`, tablas de embeddings de texto de cartas, suites de benchmark y scripts de entrenamiento. Los modelos más recientes son transformers de aproximadamente 40 millones de parámetros (`TxV3`, observaciones `Obs-v6`, 32k de contexto) entrenados mediante autojuego con Gumbel-ISMCTS y destilación de un oráculo de información perfecta.

Es relevante ahora porque demuestra que una red neuronal con información oculta puede superar a las heurísticas omniscientes consideradas más fuertes: el mejor checkpoint (`phase8-txv3-rl3-g6-soup`) obtiene ~1572 de Elo en `constructed-2`, unos +104 puntos por encima del ancla heurística `host@s6` (1464), con licencia MIT y un repositorio de 20,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (generaciones Tx, TxV2 y TxV3); búsqueda Gumbel-ISMCTS |
| Parametros totales | Variable por checkpoint: ~10M (phase6, Obs-v4), 33,81M (phase7, Obs-v5), ~40M (phase8, TxV3, Obs-v6) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32k en los checkpoints Obs-v5 y Obs-v6; 4k en los checkpoints Obs-v4 |
| Tipos de cuantizacion | No disponible (no se documentan formatos cuantizados; pesos neuronales y binarios de búsqueda) |
| Idiomas soportados | No disponible (modelo específico de dominio para Magic: The Gathering) |
| Licencia | MIT |
| Formato de pesos | No disponible (checkpoints propios junto a binarios Linux x86_64 y tablas de embeddings) |

## Arquitectura y entrenamiento
Los modelos combinan una red transformer con una búsqueda Gumbel-ISMCTS (Monte Carlo Tree Search informado) ejecutada sobre un motor de reglas en Rust de alta velocidad. Las versiones de observación han avanzado de `Obs-v4` a `Obs-v6`, y la versión de arquitectura de `Tx` a `TxV3`. El entrenamiento consta de cuatro componentes: autojuego con Gumbel-ISMCTS; destilación de un oráculo de información perfecta que asiste en el entrenamiento de valor y valor-acción pero nunca se usa en test; model soups multibase que combinan checkpoints de varias generaciones para mejorar la generalización fuera de distribución; y embeddings densos de texto de cartas (`BGE-large` más escalares estructurados de MTG) para generalizar a cartas y mazos no vistos.

El dataset de autojuego asociado es `nerijs/playmat-ai-selfplay`. En la fase 8 conviven checkpoints individuales como `r61` y soups de tres generaciones. Las métricas de validación citadas para la mejor receta (`r065`, Recipe L3) son `ce=0.5005` y `val_z=0.4413`, entre otras.

## Capacidades
- Juego de Magic: The Gathering con información oculta estricta (`hide=1`), gestionando mano propia, zonas públicas y distribución de creencia sobre cartas no reveladas.
- Búsqueda basada en árboles (ISMCTS) con binarios nativos de búsqueda para Linux `x86_64`.
- Generalización fuera de distribución a cartas y mazos no vistos gracias a los embeddings de texto (`BGE-large`).
- Evaluación de posición mediante cabezas de valor y valor-acción entrenadas con ayuda de un oráculo en entrenamiento.
- Selección de acción compatible con "model soups" (combinación de checkpoints) para mayor robustez.
- No dispone de capacidades de texto general, visión, audio, tool calling ni agentes fuera del dominio del juego.

## Casos de uso
- Bots de nivel avanzado en partidas de Magic: integrar los checkpoints en el motor de Playmat para ofrecer rivales que respetan la información oculta, superando en fuerza a las heurísticas clásicas.
- Entorno de investigación en RL e ISMCTS: usar los checkpoints y las suites de benchmark para estudiar autojuego, destilación de oráculos y generalización fuera de distribución.
- Duplicado y creación de mazos: evaluar la fuerza relativa de mazos mediante partidas entre checkpoints y anclas heurísticas con un Elo reproducible.
- Juego en red o torneos asíncronos: desplegar los binarios de búsqueda `x86_64` junto con los pesos para servir partidas en servidores Linux.
- Prototipado de agentes con información imperfecta: emplear la formulación de creencias sobre cartas no vistas como referencia para otros juegos de cartas con ocultación.
- Validación de calidad de un motor de reglas: comparar los resultados de `RustAiGameTest` (partidas contra `RandomDriver`) frente a baseline de XMage Java para detectar discrepancias.

## Benchmarks y rendimiento

Ladder `constructed-2` (Random = 1000, 200 repartos, asientos duplicados):

| Entrante | Motor / tipo | Info oculta | Elo | Delta vs host@s6 |
|---|---|---|---:|---:|
| Random | Baseline | Justa | 1000 | -464 |
| rust-quick | Heurística Rust | Omnisciente | 1192 | -272 |
| host@s2 | Alpha-beta Rust | Omnisciente | 1397 | -67 |
| rust-playouts@s4 | Búsqueda Rust | Omnisciente | 1409 | -55 |
| host@s6 | Alpha-beta Rust (ancla) | Omnisciente | 1464 | 0,0 |
| phase6-final-10m-v4-soup @1024 | Tx ~10M | Justa (`hide=1`) | ~1539 | +74,5 |
| phase7-final-28m-v5-soup @1024 | TxV2 33,81M | Justa | ~1563 | +99,0 |
| phase8-txv3-r61 @256 | TxV3 40M | Justa | ~1567 | +102,8 |
| phase8-txv3-rk-g6-soup @256 | TxV3 40M, soup 3 gen | Justa | ~1568 | +104,4 |
| phase8-txv3-rl3-g6-soup @256 | TxV3 40M, soup 3 gen | Justa | ~1572 (vs r61) | no disponible |

Resultados cara a cara destacados: `r61` frente a `host@s6` (240 partidas): 153V-3E-84D (64,4 %). `rk-g6-soup` frente a `host@s6` (240 partidas): 149V-12E-79D (64,6 %). `rl3-g6-soup` frente a `host@s6` (240 partidas): 139V-5E-96D, equivalente a +62,9 Elo. `rl3-g6-soup` frente a `r61`: +26,1 Elo en `400g ood2` (212V-6E-182L, 16-29 = 0,550) y +4,8 Elo en `800g c2` (390V-31E-379L, 16-29 = 0,514); +12,2 Elo frente a `rl3-g3-soup` en `400g c2`. `rk-g6-soup` frente a `rk-g3-soup`: +29,6 Elo en 400g c2; frente a `r61`: +1,7 Elo en 800g c2 y -11,3 Elo en 400g ood2.

Nota metodológica del autor: XMage Java `ComputerPlayer7` (MAD, skill 4) no se ejecuta dentro del motor Rust; en un puente (`RustAiGameTest`, 48 partidas, límite de 20 turnos) obtuvo 37V-9E-2D (86,5 %) frente a 41V-6E-1D (91,7 %) de `rust-playouts@s4`. Los Elos neuronales se inferían a partir de sus resultados cara a cara de 240 partidas contra `host@s6`; todas las heurísticas y XMage ven las cartas ocultas, mientras los checkpoints neuronales juegan justo con `hide=1`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con modelos de 10M a 40M de parámetros más búsqueda ISMCTS, el cuello de botella real es el motor de búsqueda en CPU.
- GPU recomendadas: no disponible; los checkpoints son pequeños y caben en GPU de consumo, pero el repositorio proporciona binarios de búsqueda Linux `x86_64`, lo que sugiere despliegue intensivo en CPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño de pesos (decenas de MB), aunque no hay cifras oficiales de VRAM. La búsqueda ISMCTS puede consumir mucha CPU.
- Opciones de despliegue: binarios de búsqueda Linux `x86_64` del propio repositorio, scripts de entrenamiento y el motor Playmat. No se mencionan vLLM, llama.cpp ni Ollama por no tratarse de un modelo generativo de lenguaje.
- Latencia y throughput: no disponibles; los presupuestos de búsqueda se expresan en nodos/muestras (`@256`, `@1024`) en lugar de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Info oculta | Elo `constructed-2` | Licencia |
|---|---|---:|---|---:|---|
| Playmat phase8-txv3-rl3-g6-soup | ~40M (TxV3) | Obs-v6, 32k | Justa (`hide=1`) | ~1572 | MIT |
| Playmat phase7-final-28m-v5-soup | 33,81M (TxV2) | Obs-v5, 32k | Justa | ~1563 | MIT |
| host@s6 (heurística Rust) | No aplica | Alpha-beta | Omnisciente | 1464 | No disponible |
| XMage ComputerPlayer7 (MAD, skill 4) | No aplica | Alpha-beta Java | Omnisciente | No directamente comparable; 86,5 % vs RandomDriver | No disponible (XMage de código abierto) |

## Limitaciones y advertencias
- Dominio cerrado: es un modelo de IA para un juego concreto, no un modelo de lenguaje general; los idiomas y capacidades textuales no se documentan.
- Elo estimado de forma indirecta: los datos de la fase 8 provienen de partidas de 240g contra `host@s6`, y las cifras de `rl3-g6-soup` se expresan en deltas relativos a `r61`; los números absolutos tienen incertidumbre.
- Ventaja estructural de los baselines: las heurísticas y XMage juegan con información perfecta, lo que hace que la comparación de Elo mezcle fuerza real y acceso a información.
- Sesgo hacia el entorno de entrenamiento: los resultados OOD (`ood2`) varían entre checkpoints (por ejemplo, `rk-g6-soup` pierde 11,3 Elo frente a `r61` en `ood2`), señal de fragilidad fuera de distribución.
- Riesgo de dependencia de la versión de observación: `Obs-v4`, `Obs-v5` y `Obs-v6` no son intercambiables; usar un checkpoint con la versión incorrecta del motor produciría salidas inválidas.
- Licencia MIT: permite uso comercial, pero no se proporcionan garantías ni documentación sobre pesos individuales más allá de la licencia del repositorio.
- No disponible: cuantizaciones, latencia, throughput y requisitos de VRAM explícitos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nerijs/playmat-ai-checkpoints
- Dataset de autojuego: https://huggingface.co/datasets/nerijs/playmat-ai-selfplay
- Código fuente (Playmat): https://github.com/arcanite24/playmat
- Swarm en vivo Mana@Home: https://playmat.deimos.studio/swarm
