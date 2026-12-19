# vedant95/lily-v4-flash

## Resumen

Lily Flash v4 es un modelo transformer especializado en ajedrez desarrollado por vedant95 (Vedant9500) para el motor de ajedrez LiNN. Con solo 742.795 parametros (0,74M), es un transformer encoder-only que resuelve el problema de evaluacion de posiciones y seleccion de jugadas sin busqueda, alcanzando un 74,34% de acierto en el benchmark de 10.000 puzzles de DeepMind y un 96,8% cuando se combina con busqueda PUCT (Mode C). Su relevancia radica en que, segun el autor, es el transformer de ajedrez no weight-shared mas pequeno en superar el 74% en dicho benchmark, con un 21% menos de parametros que el modelo comparable Pawn (0,94M).

El modelo emplea una arquitectura transformer con sesgo de atencion geometrico (GAB-16), 7 bloques, dimension de modelo 96 y 6 cabezas de atencion, junto con 4 think tokens por tablero (68 tokens en total). Los pesos se distribuyen en formato binario propietario `PAWN2` con cuantizacion int8 por fila simetrica (692.736 parametros en int8 y 50.059 en fp32), ocupando 917 KiB en disco. El motor LiNN, escrito en Rust, carga estos pesos y aplica empaquetado int8 VNNI en tiempo de carga.

El modelo esta orientado exclusivamente al dominio del ajedrez como motor de juego, no como modelo de lenguaje general. Su licencia MIT permite uso comercial y modificacion tanto de pesos como de codigo del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only con sesgo de atencion geometrico (GAB-16) |
| Parametros totales | 742.795 (692.736 en int8, 50.059 en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 68 tokens por tablero (64 casillas + 4 think tokens) |
| Tipos de cuantizacion | int8 por fila simetrica (stage-1) y fp32 baseline |
| Idiomas soportados | Ingles (etiqueta de idioma; el modelo opera sobre representacion de tablero, no texto libre) |
| Licencia | MIT |
| Formato de pesos | Binario propietario `PAWN2` (archivo `lily_v4_flash.bin`) |

## Arquitectura y entrenamiento

Lily Flash v4 es un transformer encoder-only disenado especificamente para ajedrez. La configuracion incluye dimension de modelo 96, 7 bloques, 6 cabezas de atencion con dimension de cabeza 16, y MLP SwiGLU con factor de expansion 1,5x. Incorpora un sesgo de atencion geometrico (GAB-16) que codifica relaciones espaciales entre casillas, y 4 think tokens anadidos a las 64 casillas del tablero para un total de 68 tokens por posicion. Las cabezas de salida incluyen una cabeza de politica bilineal (dimension 32) que puntua los 4.096 pares origen-destino de movimientos, una cabeza action-Q de dimension 32, cabezas de valor desacopladas (bins de scale-factor, WDL y cabeza de error), y cabezas `pk_under` y promotion-Q.

El entrenamiento utilizo 151 millones de filas efectivas, compuestas por corpus publicos de ajedrez (HF-110M y chess-av-mates de 40,7M), conjuntos de puzzles (x6) y partidas de self-play (x2). La exportacion se realiza mediante cuantizacion int8 simetrica por fila de las matrices de los bloques (`training/export_v3.py --stage1 --int8`), y el motor Rust empaqueta las lineales de bloque y las cabezas de politica/accion como int8 VNNI en tiempo de carga. El motor incluye rutas AVX-512 VNNI y BF16 para atencion, con fallbacks en fp32.

## Capacidades

- Evaluacion de posiciones de ajedrez y seleccion de jugadas (policy head sobre 4.096 pares origen-destino).
- Prediccion de resultado de partida mediante cabezas WDL (win/draw/loss) y scale-factor bins.
- Resolucion de puzzles de ajedrez sin busqueda (searchless) con 74,34% de acierto top-1.
- Busqueda integrada mediante PUCT/MCTS recursivo (Mode C) en el motor LiNN, con soporte multihilo shared-tree (1-64 threads).
- Inferencia en modo searchless o con busqueda, configurable via opciones UCI.
- No soporta tool calling, function calling, agentes genericos, vision, audio ni generacion de texto libre: es un motor de ajedrez, no un LLM conversacional.
- Capacidad multilingue no aplicable: la entrada es una representacion de tablero, no texto.

## Casos de uso

- Analisis de posiciones en tiempo real: el modelo evalua posiciones con ~0,51 ms por evaluacion en un solo nucleo (batch 1), lo que permite integrarlo en interfaces de analisis de ajedrez que requieren evaluaciones rapidas sin busqueda profunda.
- Resolucion de puzzles tacticos: con 74,34% de acierto searchless y 96,8% con Mode C @400, es adecuado para plataformas de entrenamiento tactico que necesitan verificar soluciones de puzzles de forma automatica.
- Motor de ajedrez embebido en aplicaciones ligeras: al ocupar 917 KiB y requerir solo un binario Rust, puede integrarse en aplicaciones de escritorio, moviles o web (existe demo en navegador) con requisitos de recursos minimos.
- Self-play y generacion de datos sinteticos: su velocidad (~1.950 evals/s en un nucleo, ~7.100 evals/s con Threads=4) permite generar partidas y posiciones etiquetadas para entrenar modelos mayores o construir datasets de ajedrez.
- Benchmarking de tecnicas de cuantizacion: al publicar baseline FP32 (74,56%) y resultado int8 (74,34%), sirve como caso de estudio de perdida de precision por cuantizacion en transformers pequenos.
- Integracion en pipelines UCI: el motor expone opciones UCI (`Net`, `Threads`) que permiten conectarlo a GUIs de ajedrez, herramientas de analisis y orquestadores de torneos automatizados.
- Investigacion en searchless chess: reproduce y compara con el trabajo de DeepMind (arXiv:2402.04494) con un modelo 12x mas pequeno (0,74M frente a 9M), util para estudiar eficiencia de arquitecturas en dominios acotados.

## Benchmarks y rendimiento

| Modelo | Parametros | Searchless (10k) | Con busqueda |
|---|---:|---:|---:|
| Lily Flash v4 | 0,74M (743K) | 74,34% (74,56% FP32) | 96,8% (Mode C @400) |
| Pawn | 0,94M (942K) | 74,6% | 95,0% (PUCT @256) |
| Lily v2 | 3,16M | 80,4% (80,6% FP32) | 97,4% (Mode C @400) |
| DeepMind Searchless | 9M | 85,5% | No disponible |

Rendimiento adicional medido en Ryzen 7 7840HS:

| Metrica | Valor |
|---|---|
| Forward pass, 1 nucleo, batch 1 | ~0,51 ms/eval (~1.950 evals/s) |
| Throughput con Threads=4 | ~7.100 evals/s |
| Puzzles-1000, Mode C @400 | 968/1000 |
| Hard-misses set (263), Mode C @400 | 90/263 |
| Fuerza estimada vs Stockfish 19 | ~2.680 ± 85 Elo (Blitz-equivalent) |
| Paridad vs Lily v3 con Threads=4 | +57 ± 85 Elo (n=32, tier SF2500) |

## Requisitos de hardware

- VRAM estimada: inferior a 1 MiB para los pesos (917 KiB en disco); el modelo cabe en cualquier GPU, CPU o incluso cache L2/L3 de un procesador moderno.
- GPU recomendadas: no requiere GPU. El motor Rust funciona en CPU con rutas AVX-512 VNNI y BF16; cualquier CPU x86-64 moderna es suficiente. GPU no es necesaria ni el motor la aprovecha de forma nativa segun la informacion disponible.
- Cabe en consumer GPU: si, en cualquier GPU consumer, aunque el cuello de botella real es la CPU y la busqueda, no la memoria.
- Opciones de despliegue: motor LiNN (binario Rust, UCI), compilado con `cargo build --release --bin uci`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM estandar.
- Latencia y throughput: ~0,51 ms por evaluacion en un nucleo (batch 1); ~1.950 evals/s en un nucleo; ~7.100 evals/s con Threads=4 en Ryzen 7 7840HS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Searchless 10k | Con busqueda | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Lily Flash v4 | 0,74M | 68 tokens/tablero | 74,34% | 96,8% | MIT | Hugging Face + GitHub |
| Pawn | 0,94M | No disponible | 74,6% | 95,0% | No disponible | GitHub (d3xvn/pawn) |
| Lily v2 | 3,16M | No disponible | 80,4% | 97,4% | MIT | GitHub (LiNN) |
| DeepMind Searchless | 9M | No disponible | 85,5% | No disponible | No disponible | arXiv:2402.04494 |

Lily Flash v4 ofrece la mejor relacion parametros/precision searchless de la comparativa: supera el 74% con un 21% menos de parametros que Pawn y un 77% menos que Lily v2, aunque Lily v2 y DeepMind Searchless mantienen mayor precision absoluta a costa de mayor tamano.

## Limitaciones y advertencias

- Dominio estrictamente acotado al ajedrez: no es un modelo de lenguaje general ni puede usarse para generacion de texto, codigo o conversacion.
- Riesgo de alucinacion en el sentido de jugadas suboptimas: como motor searchless, puede seleccionar jugadas incorrectas en posiciones tacticas complejas; el conjunto hard-misses (263 posiciones) solo se resuelve en 90/263 con Mode C @400.
- La precision searchless (74,34%) es inferior a la de modelos mas grandes (Lily v2: 80,4%; DeepMind: 85,5%), por lo que en escenarios de maxima calidad conviene usar busqueda o modelos mayores.
- Dependencia del motor LiNN: los pesos usan un formato binario propietario `PAWN2` no compatible con frameworks estandar (PyTorch, safetensors, GGUF); requiere compilar el motor Rust para su uso.
- El modelo se distribuye con cuantizacion int8 por defecto (74,34% frente a 74,56% FP32), con una perdida de 0,22 puntos porcentuales respecto al baseline FP32.
- La fuerza estimada (~2.680 ± 85 Elo) esta anclada en Lily v3 (~2.770 Elo) y medida con protocolo propio; no procede de listas oficiales como CCRL o TCEC.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- El idioma declarado es ingles, aunque la entrada real es una representacion de tablero; no hay soporte multilingue en el sentido de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/vedant95/lily-v4-flash
- Motor LiNN (GitHub): https://github.com/Vedant9500/LiNN
- Demo en navegador: https://colossen.com/work/linn/
- Modelo Pawn (comparativa): https://github.com/d3xvn/pawn
- Paper DeepMind Searchless Chess: https://arxiv.org/abs/2402.04494
