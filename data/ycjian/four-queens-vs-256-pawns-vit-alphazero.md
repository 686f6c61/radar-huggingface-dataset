# ycjian/four-queens-vs-256-pawns-vit-alphazero

## Resumen

Four Queens vs 256 Pawns (24×24) es un sistema de dos políticas neuronales independientes entrenadas con Gumbel AlphaZero sobre JAX y la librería `mctx` de DeepMind, desarrollado por el usuario ycjian. El modelo resuelve un juego de ajedrez generalizado sobre un tablero de 24×24 en el que una facción controla entre 1 y 10 damas blancas y la otra entre 6 y 256 peones negros con promoción completa a dama, torre, alfil o caballo. Cada política es una red híbrida Conv-ViT de 9,7 millones de parámetros con atención relativa 2D, sesgo dinámico de rayos y cabeza de política tipo pointer.

El interés técnico radica en que aplica mejoras de KataGo (Playout Cap Randomization, utilidad de material y frente en MCTS, cabezas auxiliares de material, frente y amenaza, y aleatorización de dominio entre configuraciones) a un problema de tablero grande (576 tokens) con dos agentes entrenados por separado mediante self-play y liga histórica dual. El repositorio ocupa 6,9 GB e incluye código JAX completo, checkpoints en formato msgpack, registros de métricas y réplicas de partidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Conv-ViT con Factored Smolgen, atención relativa 2D, sesgo dinámico de rayos y cabeza de política pointer |
| Parametros totales | 9,7 M por política (dos políticas: blanca y negra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tablero de 24×24 = 576 tokens de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de refuerzo para ajedrez, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | msgpack (`params_white_queens.msgpack`, `params_black_pawns.msgpack`) |

## Arquitectura y entrenamiento

Cada política es una red híbrida Conv-ViT de 9,7 M de parámetros que procesa el tablero de 24×24 como 576 tokens, con sesgo de atención relativo 2D y sesgo dinámico de rayos para capturar líneas de movimiento de damas y peones. Incorpora Factored Smolgen (inspirado en Lc0) y una cabeza "Moves Left" para estimar la duración restante de la partida. La política negra añade una cabeza nativa de promoción Q/R/B/N. La búsqueda se realiza con Gumbel AlphaZero de `mctx` en JAX, con Playout Cap Randomization, utilidad de material y frente en MCTS, y cabezas auxiliares de material, frente y amenaza.

El entrenamiento usa aleatorización de dominio: 80 % de formaciones aleatorias entre 1–10 damas contra 6–256 peones (falanges equilibradas, enjambres dispersos, avances multi-flanco con promociones ocasionales y ejercicios de caza de damas) y 20 % de la configuración canónica 4 damas contra 256 peones. Se emplea self-play con liga histórica dual. En la iteración 370 se habían completado 15 563 partidas de self-play y 2 677 913 plies simulados sobre una NVIDIA RTX PRO 6000 Blackwell en bfloat16.

## Capacidades

- Política de juego para ajedrez generalizado en tablero 24×24 con reglas de damas y peones.
- Control de 1–10 damas blancas (política blanca) y de 6–256 peones negros más piezas promovidas Q/R/B/N (política negra).
- Búsqueda MCTS con Gumbel AlphaZero y mejoras de KataGo (PCR, utilidad de material/frente, cabezas auxiliares).
- Promoción completa de peones a dama, torre, alfil o caballo mediante cabeza nativa.
- Evaluación de política cruda a 0 simulaciones y con búsqueda.
- No dispone de generación de texto, tool calling, capacidades multilingües ni visión general fuera del tablero.

## Casos de uso

- Investigación en AlphaZero y MCTS: banco de pruebas para estudiar Gumbel AlphaZero, PCR y utilidad de material en un dominio con tablero grande (576 tokens) y dos agentes asimétricos.
- Estudio de aleatorización de dominio: comparar la política v1 (inicio fijo 4Q vs 256P) con la v3 (dominio aleatorizado 1–10Q vs 6–256P) para medir generalización.
- Experimentos de atención en tableros grandes: evaluar sesgo relativo 2D, sesgo dinámico de rayos y Factored Smolgen en problemas de ajedrez generalizado.
- Análisis de promoción de piezas: usar la cabeza Q/R/B/N de la política negra para estudiar decisiones de promoción en MCTS.
- Reproducción de entrenamiento en JAX: el repositorio incluye motor, modelo y scripts para reentrenar o extender el sistema en hardware Blackwell.
- Evaluación de ligas y self-play dual: analizar los registros `logs/eval_history.json` y `logs/metrics.jsonl` para estudiar dinámicas de liga histórica.
- Generación de réplicas y análisis de partidas: los ficheros en `replays/` permiten inspeccionar trayectorias paso a paso en JSON y ASCII.

## Benchmarks y rendimiento

Evaluación más reciente publicada (política cruda a 0 simulaciones):

| Enfrentamiento | Victoria blanca | Victoria negra | Tablas | Plies medios | Peones negros restantes | Promociones (Q/R/B/N) |
|---|---:|---:|---:|---:|---:|---|
| Canónica 4Q vs 256P: ViT blanca vs heurística negra | 0,0 % | 100,0 % | 0,0 % | 12,4 | 251,7 | Q:0, R:0, B:0, N:0 |
| Canónica 4Q vs 256P: heurística blanca vs ViT negra | 0,0 % | 18,8 % | 81,2 % | 672,0 | 98,5 | Q:12, R:0, B:0, N:0 |
| Canónica 4Q vs 256P: ViT blanca vs ViT negra | 0,0 % | 100,0 % | 0,0 % | 11,8 | 252,1 | Q:0, R:0, B:0, N:0 |
| Aleatoria 1–10Q vs M peones: ViT blanca vs ViT negra | 25,0 % | 62,5 % | 12,5 % | 44,2 | 28,3 | Q:14, R:0, B:0, N:0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 9,7 M de parámetros por política y entrada de 576 tokens, la inferencia es muy ligera (del orden de decenas o pocos cientos de MB en bfloat16, más overhead de JAX).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA RTX PRO 6000 Blackwell; para inferencia basta una GPU consumer moderna con soporte JAX/CUDA.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se han publicado mediciones concretas.
- Opciones de despliegue: JAX + `mctx` (entorno nativo del repositorio); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tablero | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Four Queens vs 256 Pawns (este) | 9,7 M por política | 24×24 (576 tokens) | Ver tabla de benchmarks | MIT | Hugging Face, repo de 6,9 GB |
| KataGo | No disponible en la información | Tablero de Go 19×19 | No disponible | No disponible | No disponible |
| Lc0 | No disponible en la información | Tablero de ajedrez 8×8 | No disponible | No disponible | No disponible |
| AlphaZero (referencia) | No disponible en la información | 8×8 / 19×19 | No disponible | No disponible | No disponible |

No se dispone de cifras comparativas directas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de refuerzo para un juego específico; no tiene capacidades de lenguaje, visión general ni tool calling.
- La política blanca pierde el 100 % de las partidas canónicas 4Q vs 256P frente a la política negra y frente a la heurística negra en evaluación a 0 simulaciones; el equilibrio del juego y la calidad de la política blanca están claramente por debajo de la negra.
- En configuración aleatorizada la política blanca gana solo el 25 % frente a la negra, con un 12,5 % de tablas.
- Las promociones registradas son casi exclusivamente a dama (Q); no hay evidencia de uso efectivo de promociones a R, B o N en las evaluaciones publicadas.
- No se documentan sesgos, riesgos de alucinación ni restricciones de idioma porque el modelo no procesa lenguaje natural.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía ni soporte.
- El repositorio ocupa 6,9 GB; el despliegue requiere JAX y `mctx`, con dependencias menos habituales que los formatos GGUF o safetensors estándar.
- No hay información sobre cuantización, latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ycjian/four-queens-vs-256-pawns-vit-alphazero
- Repositorio del modelo (incluido en Hugging Face): carpetas `code/`, `checkpoints/`, `logs/` y `replays/`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
