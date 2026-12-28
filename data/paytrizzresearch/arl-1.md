# PaytrizzResearch/Arl-1

## Resumen

Arl-1 es una familia de motores de ajedrez neuronales desarrollados por PayTrizz Research, construidos desde cero con una arquitectura Chessformer (estilo Lc0 BT4) y sin componentes ResNet ni CNN. La familia comprende tres variantes —Arl-1 Mini, Arl-1 Base y Arl-1 Pro— que combinan una red neuronal de política y valor con búsqueda MCTS/PUCT implementada en Python y en Rust. El modelo resuelve el problema de jugar al ajedrez a nivel de Gran Maestro sin depender de libros de aperturas ni de tablas de finales, usando únicamente la evaluación de la red y la búsqueda.

La relevancia actual de Arl-1 radica en que demuestra que una arquitectura transformer pura, entrenada desde cero, puede alcanzar cotas de rendimiento competitivas frente a Stockfish 19 (Elo 3000): la variante Pro declara un Elo medio de 2938 con MCTS en Rust a 1200 simulaciones, y 2009 sin búsqueda (0-search). El repositorio ocupa 0,2 GB y se distribuye en formato safetensors bajo licencia Apache-2.0, con código fuente y 350 partidas de benchmark publicadas en GitHub.

El modelo no es un modelo de lenguaje general: no procesa texto ni idiomas naturales, sino que opera sobre representaciones de tableros de ajedrez (64 tokens de casilla). Por tanto, las filas de idiomas y de contexto de la tabla siguiente reflejan esa naturaleza específica del dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chessformer (transformer sobre 64 tokens de casilla, sin ResNet/CNN) |
| Parametros totales | Arl-1 Pro: 25,78 M; Base y Mini: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (dominio ajedrez, 64 tokens de casilla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio ajedrez, no de lenguaje natural) |
| Licencia | Apache-2.0 (uso comercial permitido con atribución a PayTrizz Research via NOTICE) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Arl-1 emplea una arquitectura Chessformer con 64 tokens de casilla, Pre-RMSNorm, QK-Norm, FFN con SwiGLU y sesgo de posición relativa 2D de 15×15, complementado con Compact SmolGen / Geometric Attention Bias (GAB). La cabeza de política usa atención origen-destino sobre 1.858 movimientos canónicos más 66 promociones menores, mientras que la cabeza de valor preserva la estructura de casillas y produce una estimación WDL (victoria/empate/derrota). Dispone además de una cabeza Moves-Left (MLH) que estima movimientos restantes.

El entrenamiento se realizó desde cero, sin inicialización desde ResNet ni CNN, y el modelo se combina en inferencia con búsqueda MCTS/PUCT. La implementación de búsqueda existe en dos variantes: Python MCTS (400 simulaciones) y Rust MCTS (1200 simulaciones), esta última responsable de los mejores resultados declarados. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Evaluación de posiciones de ajedrez mediante red de política y valor (policy-value network).
- Generación de movimientos legales sobre 1.858 movimientos canónicos y 66 promociones menores.
- Búsqueda MCTS/PUCT integrada, en implementaciones Python y Rust.
- Estimación de resultado de partida mediante cabeza de valor WDL.
- Estimación de movimientos restantes mediante cabeza MLH (Moves-Left Head).
- Juego sin libro de aperturas y sin tablas de finales (zero book, zero tablebase).
- Operación en modo 0-search (evaluación directa de la red sin búsqueda).
- Integración con Stockfish 19 como referencia de evaluación (UCI_Elo).
- No dispone de capacidades de lenguaje natural, visión, audio ni tool calling.

## Casos de uso

- Motor de ajedrez para bots en plataformas online: Arl-1 Pro puede operar como bot en Lichess (la organización publica el bot Paytrizz con rating Blitz 3+2 de aproximadamente 2472-2496) gracias a su búsqueda MCTS en Rust y a la ausencia de dependencia de libros de aperturas.
- Análisis de posiciones sin búsqueda: el modo 0-search (Elo 2009 en Pro) permite evaluar posiciones de forma rápida con una sola pasada de la red, útil en visores de partidas o análisis masivo de PGNs.
- Entrenamiento de jugadores y estudio de aperturas: la cabeza de política con 51,58 % de Top-1 y 81,31 % de Top-3 en validación sirve para sugerir candidatos de jugada en herramientas de análisis táctico.
- Investigación en aprendizaje por refuerzo y juegos: al ser un Chessformer desde cero con código fuente y 350 PGNs de benchmark en GitHub, es adecuado como base reproducible para experimentos de policy-value networks y MCTS.
- Evaluación comparativa de motores: los benchmarks contra Stockfish 19 con la suite de 10 aperturas balanceadas permiten medir mejoras de una variante a otra (Mini, Base, Pro) en condiciones controladas.
- Despliegue en entornos con recursos limitados: el tamaño del repositorio (0,2 GB) y el formato safetensors facilitan la carga en máquinas modestas para inferencia con la red, reservando la búsqueda Rust para escenarios de mayor exigencia.
- Integración en pipelines de análisis de partidas: la cabeza WDL y la cabeza MLH permiten clasificar posiciones y estimar la duración restante de la partida en herramientas de análisis automático.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Variante | Metrica | Valor |
|---|---|---|
| Arl-1 Pro | Searchless (0-search) Avg Elo vs Stockfish 19 | 2009 |
| Arl-1 Pro | Python MCTS (400 sims) Avg Elo vs Stockfish 19 | 2868 |
| Arl-1 Pro | Rust MCTS (1200 sims) Avg Elo vs Stockfish 19 | 2938 |
| Arl-1 Pro | Validation Policy Top-1 Accuracy | 51,58 % |
| Arl-1 Pro | Validation Policy Top-3 Accuracy | 81,31 % |
| Arl-1 Pro | Validation Value MSE | 0,0174 |
| Arl-1 Base | Searchless (0-search) Avg Elo vs Stockfish 19 | 1731 |
| Arl-1 Base | Python MCTS (400 sims) Elo vs Stockfish 19 (2200) | 2582 |
| Arl-1 Mini | Searchless (0-search) Elo vs Stockfish 19 (1500) | 1393 |
| Arl-1 Mini | Python MCTS (400 sims) Elo vs Stockfish 19 (1500) | 1741 |

La suite de evaluación es la PayTrizz 10-Opening Balanced Suite frente a Stockfish 19, con 350 partidas PGN publicadas en el repositorio de GitHub. La model card muestra además una partida verificada de Arl-1 Pro (25,78 M de parámetros, Rust MCTS 1200 simulaciones) contra Stockfish 19 con UCI_Elo=3000, ganada en 87 movimientos (1-0, Qd7#).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,78 M de parámetros en Arl-1 Pro y pesos safetensors en un repositorio de 0,2 GB, la huella es reducida y compatible con GPU consumer.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, cualquier GPU con unos pocos GB de VRAM es suficiente para la red, siendo la búsqueda MCTS (CPU en Rust o Python) el componente más exigente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros (25,78 M en Pro); no se especifican modelos concretos de GPU consumer.
- Opciones de despliegue: carga mediante PyTorch y safetensors; búsqueda MCTS en Python o en Rust (código en GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; la model card solo indica el número de simulaciones (400 en Python, 1200 en Rust).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arl-1 Pro | 25,78 M | no disponible | 2938 Elo (Rust MCTS 1200 sims vs SF19) | Apache-2.0 | Hugging Face y GitHub |
| Arl-1 Base | no disponible | no disponible | 2582 Elo (Python MCTS 400 sims vs SF19 2200) | Apache-2.0 | Hugging Face y GitHub |
| Arl-1 Mini | no disponible | no disponible | 1741 Elo (Python MCTS 400 sims vs SF19 1500) | Apache-2.0 | Hugging Face y GitHub |
| Stockfish 19 | no disponible | no disponible | Elo 3000 (referencia UCI_Elo) | no disponible en la información | motor UCI externo |
| Lc0 (BT4 style) | no disponible | no disponible | no disponible en la información | no disponible en la información | referencia arquitectónica citada |

La comparativa interna entre variantes muestra una progresión de Elo de Mini (1393 sin búsqueda) a Base (1731) y Pro (2009), y de 1741 a 2582 y 2868 con Python MCTS. Frente a Stockfish 19 (Elo 3000), Arl-1 Pro queda por debajo en Elo medio declarado (2938) pero registra victorias puntuales verificadas. No se dispone de datos comparativos con otros motores neuronales como Leela Chess Zero más allá de la referencia arquitectónica.

## Limitaciones y advertencias

- Los resultados de benchmark están marcados como no verificados (`verified: false`) y proceden del propio autor; deben tratarse como declaraciones del desarrollador, no como mediciones independientes.
- El modelo es de dominio específico (ajedrez): no procesa lenguaje natural, no tiene capacidades multilingües ni de visión, y no admite tool calling.
- No se dispone de información sobre sesgos, datos de entrenamiento, composición del dataset ni número de tokens, lo que limita la reproducibilidad del entrenamiento.
- El rendimiento depende críticamente del componente de búsqueda: la diferencia entre 0-search (2009) y Rust MCTS 1200 sims (2938) es de más de 900 puntos de Elo, por lo que el despliegue sin búsqueda ofrece una calidad muy inferior.
- El uso comercial está permitido bajo Apache-2.0, pero exige atribución a PayTrizz Research (https://paytrizz.com) mediante el archivo NOTICE.
- El modelo juega sin libro de aperturas ni tablas de finales, lo que puede penalizar la precisión en fases iniciales y finales frente a motores que sí las emplean.
- La variante Mini declara resultados solo frente a Stockfish 19 con UCI_Elo=1500, por lo que su comparabilidad con las variantes superiores es limitada.
- No hay datos publicados sobre latencia, throughput ni requisitos de VRAM concretos, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PaytrizzResearch/Arl-1
- GitHub (código fuente, Rust MCTS y 350 PGNs de benchmark): https://github.com/Paytrizz-Research/Arl-1
- Model card y página del modelo: https://paytrizz.com/models/arl-1
- Technical report: https://paytrizz.com/research/arl-1-training-a-super-gm-chessformer-neural-engine-from-scratch-with-native-rust-mcts
- Organización: https://paytrizz.com
- Perfil de Hugging Face de la organización: https://huggingface.co/PaytrizzResearch
- Lichess BOT: https://lichess.org/@/Paytrizz
- Benchmarks PGN: https://github.com/Paytrizz-Research/Arl-1/tree/main/benchmarks
