# PaytrizzResearch/Arl-2

## Resumen

Arl-2 Pro es un motor de ajedrez neural desarrollado íntegramente desde cero por PayTrizz Research (fundada por Syahril Haryono). Combina un transformer de tipo looped (Adaptive Latent-Depth Looped Chessformer) de 41.615.189 parámetros con un motor nativo en Rust que implementa una búsqueda MCTS híbrida v2.2 con CUDA Graph, Mate-Solver y sondas Syzygy 3-4-5. El modelo opera sobre una representación de tablero de 24 canales y utiliza profundidad latente adaptativa mediante bucles iterativos de atención.

El problema que resuelve es la evaluación y selección de jugadas de nivel competitivo sin depender de una red neuronal externa de gran tamaño: con 41,6 M de parámetros alcanza Elo estimado superior a 3.000 frente a Stockfish 19 con limitación de fuerza en una GPU de consumo (RTX 4060 Laptop). Es relevante porque demuestra que arquitecturas looped compactas, entrenadas con 200,2 M de posiciones curadas, pueden competir con motores de ajedrez clásicos y redes mucho mayores en un presupuesto de cómputo reducido.

El modelo se publica bajo licencia Apache-2.0 con atribución obligatoria mediante NOTICE y se distribuye en formato safetensors (repositorio de 0,2 GB). Su ejecución requiere el paquete Python `arl_chess2` y, para búsqueda acelerada, un entorno con CUDA y compilación del motor en Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (Adaptive Latent-Depth Looped Chessformer) con representación de tablero de 24 canales y búsqueda MCTS híbrida en Rust |
| Parametros totales | 41.615.189 |
| Parametros activos | No es MoE; profundidad latente adaptativa (bucles 2->6 según el modo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la guia de inicio usa BF16) |
| Idiomas soportados | No disponible (dominio especifico: ajedrez) |
| Licencia | Apache-2.0 con atribución obligatoria a PayTrizz Research via NOTICE |
| Formato de pesos | safetensors (`arl-2-pro.safetensors`) y `config.json` |

## Arquitectura y entrenamiento

La red es un transformer looped que aplica un bloque de atención de forma iterativa sobre un estado latente, ajustando el número de bucles entre 2 y 6 según el modo (en la guia de inicio se configuran `root_loops=4` y `leaf_loops=2`). Opera como evaluador de política, valor WDL y repetición de jugadas (reply) para el motor de búsqueda MCTS híbrido v2.2, que añade Mate-Solver, sondas Syzygy 3-4-5 y CUDA Graph con batch fijo de 32. La búsqueda está escrita en Rust de forma nativa, con integración en Python a través de `arl_chess2`.

El entrenamiento utilizó 200,2 M de posiciones de ajedrez curadas de fuentes abiertas: base de evaluaciones Stockfish de Lichess (profundidad >= 22 ampliada a 30), puzzles de Lichess, partidas de alto Elo (>= 2200 y >= 2400) y Stockfish Fishtest. El optimizador fue una combinación híbrida de Muon y AdamW con esquema WSD en BF16. En la fase final de annealing (paso 35.203) se reportaron: `val_loss=4.1588`, `val_policy_loss=1.2751`, `val_reply_loss=1.6976`, `val_wdl_loss=0.7251`, `val_hl_loss=2.5516`, `val_unc_loss=0.0086` y `val_top1_acc=59.92%`.

## Capacidades

- Generación de jugadas de ajedrez mediante política y evaluación WDL entrenada sobre posiciones reales.
- Búsqueda MCTS híbrida multijugada con CUDA Graph (batch 32), Mate-Solver y sondas Syzygy 3-4-5.
- Modos de inferencia variables: `0-Search` (K=4), profundidad adaptativa 2->6, `1-Ply` sin MCTS y búsqueda MCTS completa.
- Evaluación de política, WDL, respuesta esperada, half-life y una cabeza de incertidumbre (`unc`).
- Integración con el ecosistema Python de ajedrez (`python-chess`).
- Ejecución como bot en Lichess (`BOT Arl2Pro`) con búsqueda por presupuesto de tiempo.
- Soporte de BF16 y CUDA Graph para inferencia acelerada.
- No se documentan capacidades multilingües ni de texto fuera del dominio ajedrecístico.

## Casos de uso

- Análisis de partidas para estudio: integrar el evaluador en un analizador que calcule `cp_white` y trayectoria de evaluación con el modo `0-Search`, útil para revisar errores tácticos sin necesitar el consumo de búsqueda MCTS completa.
- Bots en plataformas online: la propia model card verifica su uso como `BOT Arl2Pro` en Lichess en partidas puntuadas (Blitz, 2.639 Elo no provisional), con búsqueda por tiempo y Syzygy para finales.
- Entrenamiento de motores de ajedrez ligeros: usar el modelo como red de referencia en investigaciones de transformers looped o MCTS híbrido dado su tamaño (41,6 M) y código en Rust disponible en GitHub.
- Despliegue en portátiles con GPU de consumo: el modelo fue evaluado en una RTX 4060 Laptop con ~0,46 s/movimiento en modo MCTS v2.2, lo que permite crear aplicaciones de análisis local sin servidor.
- Benchmarking de protocolos de búsqueda: se pueden comparar configuraciones (`0-Search K=4`, `Adaptive 2->6`, `1-Ply`, Hybrid MCTS v2.2) replicando las evaluaciones PGN publicadas contra Stockfish 19 con `UCI_LimitStrength`.
- Generación de puzzles y ejercicios: emplear la cabeza de política en modo `0-Search` para proponer jugadas y filtrar posiciones con `val_unc` como medida de incertidumbre.
- Investigación en decodificación especulativa y profundidad latente: el diseño looped con `root_loops`/`leaf_loops` configurable permite experimentar con coste computacional adaptativo por posición.

## Benchmarks y rendimiento

| Evaluacion | Rival | Resultado | Elo estimado |
|---|---|---:|---:|
| 500 puzzles retenidos (`0-Search K=4`) | Lichess Puzzles | 85,0 % resueltos (90,6 % al primer movimiento) | - |
| Pure `0-Search` (`K=4`, 54,7 ms/movimiento) | Stockfish 19 (2400) | 4V-3T-3D (55,0 %) | 2.434,9 |
| Pure `0-Search` (`Adaptive 2->6`) | Maia3-79M (2600) | 5V-3T-2D (65,0 %) | 2.707,5 (+107,5) |
| `1-Ply` (cero MCTS) | Stockfish 19 (2600) | 5V-4T-1D (70,0 %) | 2.747,2 |
| Hybrid MCTS v2.2 (CUDA Graph B=32) | Stockfish 19 (2800) | 7V-2T-1D (80,0 %) | 3.040,8 |
| Hybrid MCTS v2.2 (CUDA Graph B=32) | Stockfish 19 (3000) | 3V-6T-1D (60,0 %) | 3.070,4 |
| Hybrid MCTS v2.2 (CUDA Graph B=32) | Stockfish 19 (3100) | 1V-7T-2D (45,0 %) | 3.065,1 |
| BOT oficial en Lichess Blitz | 14 partidas puntuadas | no provisional (`rd=106`) | 2.639 |

Validación de entrenamiento en `Stage B Annealing` (paso 35.203): `val_loss=4.1588`, `val_policy_loss=1.2751`, `val_reply_loss=1.6976`, `val_wdl_loss=0.7251`, `val_hl_loss=2.5516`, `val_unc_loss=0.0086`, `val_top1_acc=59.92%`.

La model card advierte que la escala Blitz de bots de Lichess es entre 350 y 450 Elo más estricta que `UCI_LimitStrength` de Stockfish, por lo que los ~3.068 Elo frente a Stockfish 19 no equivalen directamente al 2.639 Elo de Lichess. Las cifras de Elo con muestras de 10 partidas por emparejamiento tienen un intervalo de confianza amplio; la propia model card indica este caveat.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,2 GB y la guía de inicio usa BF16. En BF16 los 41,6 M de parámetros ocupan aproximadamente 83 MB, más el estado de CUDA Graph con batch 32 y el árbol MCTS.
- GPU verificada en la model card: RTX 4060 Laptop (~0,46 s/movimiento con Hybrid MCTS v2.2 y presupuesto de tiempo).
- GPU recomendadas: no disponibles más allá de la verificada; con CUDA Graph el modelo está orientado a GPU NVIDIA con soporte de CUDA. A100, H100 y RTX 4090 no aparecen en la documentación.
- Compatibilidad con GPU de consumo: sí, se ha validado en una RTX 4060 Laptop; es esperable en GPUs NVIDIA con BF16.
- Modos de despliegue: paquete Python `arl_chess2` con `Arl2GPUEvaluator` y `Arl2HybridMCTS`, motor nativo Rust (GitHub Paytrizz-Research/Arl-2) y pesos `arl-2-pro.safetensors` vía `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~54,7 ms/movimiento en `Pure 0-Search (K=4)` y ~0,46 s/movimiento en modo Hybrid MCTS v2.2 sobre RTX 4060 Laptop. Throughput NPS no disponible.
- Presupuesto de búsqueda configurable por tiempo (`time_budget_ms=500`, `max_time_ms=800` en el ejemplo) y por número de simulaciones (`simulations=1200`, `batch_size=32`, `mlh_weight=0.015`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/dominio | Elo reportado | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Arl-2 Pro | 41,6 M | Ajedrez; looped transformer + MCTS híbrido | 2.639 Lichess Blitz; ~3.068 vs Stockfish 19 (LimitStrength) | Apache-2.0 con NOTICE | Hugging Face, GitHub |
| Arl-1 Pro | no disponible | Ajedrez | 2.378 Lichess Blitz | no disponible | Referenciado en la model card |
| Maia3-79M | 79 M | Ajedrez; red de preferencias humanas | 2.600 (cita de la model card) | no disponible en la informacion | no disponible |
| Stockfish 19 | no aplica (motor clásico) | Ajedrez; búsqueda alfa-beta + evaluación | 2.400 / 2.600 / 2.800 / 3.000 / 3.100 con `UCI_LimitStrength` | no disponible en la informacion | no disponible |

Notas: Arl-2 Pro supera a Arl-1 Pro en +261 Elo (2.639 vs 2.378) y a Maia3-79M en +107,5 Elo estimado en `Pure 0-Search` (2.707,5 vs 2.600). No se proporcionan datos de parámetros de Stockfish ni de Maia3-79M más allá del propio nombre del segundo.

## Limitaciones y advertencias

- Las cifras de Elo frente a Stockfish 19 provienen de muestras pequeñas (10 partidas por configuración), por lo que los intervalos de confianza son amplios y no deben tratarse como medidas firmes.
- La propia model card advierte de la discrepancia entre la escala de Lichess (2.639 Elo Blitz en 14 partidas, `rd=106`) y la escala de `UCI_LimitStrength` de Stockfish (~3.068 Elo), con 350-450 Elo de diferencia.
- Sesgos conocidos: no se documentan; el dominio es el ajedrez y las evaluaciones de sesgo de ajedrez no son aplicables en el sentido habitual de LLM.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos de lenguaje, pero la política puede producir jugadas subóptimas; el modo `0-Search` muestra un 85 % de resolución en puzzles retenidos y un 59,92 % de `val_top1_acc`, lo que implica error en una porción significativa de posiciones.
- Licencia Apache-2.0 con atribución obligatoria a PayTrizz Research mediante `NOTICE`; el uso comercial está permitido siempre que se mantenga esa atribución.
- Dependencia de un paquete Python propio (`arl_chess2`) y de un motor Rust para la búsqueda MCTS, lo que añade coste de integración y compilación frente a motores UCI estándar.
- El uso de CUDA Graph y BF16 presupone GPU NVIDIA con CUDA; no se documenta una ruta de inferencia en CPU o en otras plataformas.
- No se documentan cuantizaciones (GGUF, int8, etc.) ni requisitos de contexto en tokens; el modelo no procesa texto general ni otros idiomas.
- La evaluación `Hybrid MCTS v2.2` depende de GPU y CUDA Graph B=32: cambiar el tamaño de batch o desactivar CUDA Graph puede alterar latencia y comportamiento de la búsqueda.
- Los datos de benchmarks contra Stockfish 19 usan `UCI_LimitStrength`, no fuerza completa; el resultado de `60 %` contra Elo 3000 no debe extrapolarse a fuerza plena de Stockfish 19.
- Las sondas Syzygy 3-4-5 cubren finales de hasta 5 piezas; los finales mayores no se resuelven por tabla.

## Enlaces

- Hugging Face: https://huggingface.co/PaytrizzResearch/Arl-2
- GitHub: https://github.com/Paytrizz-Research/Arl-2
- Bot oficial en Lichess: https://lichess.org/@/Arl2Pro
- Web del autor: https://paytrizz.com
- Cita BibTeX (contenido de la model card):
  - `paytrizz2026arl2`, titulo "Arl-2 Pro: Adaptive Latent-Depth Looped Chessformer with Native Rust Hybrid MCTS", autor Syahril Haryono y PayTrizz Research, ano 2026, url https://huggingface.co/PaytrizzResearch/Arl-2
