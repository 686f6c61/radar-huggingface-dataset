# RDTvlokip/RDTChess

## Resumen

RDTChess es una familia de redes neuronales para ajedrez desarrollada por el usuario RDTvlokip, publicada en Hugging Face bajo licencia Apache 2.0. A diferencia de los motores clasicos basados en busqueda alfa-beta, se trata de un modelo "searchless": una red de politica y valor que juega sin arbol de busqueda, apoyandose en una arquitectura ResNet con profundidad recurrente, memoria con compuertas, bloques de squeeze-excitation e "imaginacion latente" (look-ahead en el espacio latente mediante un world model). El repositorio incluye tres generaciones de la familia: RDTChess (base, entrenada con clonado de conducta sobre partidas humanas de Lichess), RDTChess2 y RDTChess3.

El modelo resuelve el problema de jugar al ajedrez y predecir movimientos humanos sin recurrir a motores de busqueda, lo que reduce drasticamente el coste computacional por jugada y permite estilos mas humanos. Es relevante ahora porque explora tecnicas de razonamiento interno (recurrent depth, latent look-ahead, self-distillation) aplicadas a un dominio de reglas estrictas y verificables, un banco de pruebas habitual para investigar razonamiento en modelos pequenos.

El tamano del repositorio es de 0,2 GB, lo que sugiere un modelo compacto (el comparable Maia-3 citado en la evaluacion tiene 23M de parametros). No se especifica el numero exacto de parametros de RDTChess en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con profundidad recurrente, memoria con compuertas, squeeze-excitation y world model latente (politica + valor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de tablero, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo opera sobre posiciones de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (libreria pytorch); repo de 0,2 GB |

## Arquitectura y entrenamiento

RDTChess es una red de politica y valor de tipo ResNet entrenada desde cero ("from-scratch"). Incorpora profundidad recurrente (recurrent depth), memoria con compuertas (gated memory), bloques de squeeze-excitation, un world model latente que habilita "imaginacion latente" y "look-ahead latente", y una fase de self-distillation. El objetivo es que el modelo razone sobre la posicion internamente en lugar de delegar en un arbol de busqueda externo.

El entrenamiento de la generacion base RDTChess emplea clonado de conducta (behavioral cloning) sobre partidas humanas de Lichess (partidas estandar de julio de 2026, ambos jugadores con 1800+ Elo, con split de validacion reservado). Las generaciones posteriores (RDTChess2 y RDTChess3) se evaluan mediante duelos de autojuego y partidas contra otros motores, con aperturas reservadas para evitar fuga de informacion. No se dispone del numero de tokens, composicion exacta del dataset ni detalles de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Prediccion de movimientos en ajedrez a partir de una posicion (red de politica).
- Evaluacion de posicion mediante red de valor.
- Juego sin busqueda ("searchless"): una unica pasada hacia delante produce la jugada.
- Razonamiento interno mediante profundidad recurrente y look-ahead latente sobre un world model.
- Imitacion de estilo humano (clonado de conducta sobre partidas de jugadores 1800+ Elo).
- Resolucion de puzzles tacticos de Lichess (primer movimiento y linea completa).
- Autojuego y self-distillation para mejora iterativa.
- No soporta tool calling, agentes genericos, vision ni audio; es un modelo especifico de dominio ajedrez.

## Casos de uso

- Analisis de posiciones sin motor de busqueda: el modelo evalua y propone jugadas en una sola pasada, util en entornos con presupuesto de computo muy limitado o latencia estricta.
- Entrenamiento de jugadores humanos: al imitar el estilo de jugadores 1800+ Elo, sirve como sparring o generador de sugerencias mas "humanas" que un motor clasico.
- Investigacion en razonamiento latente: el world model y el look-ahead latente permiten estudiar como un modelo pequeno aprende a "pensar" sin arbol de busqueda explicito.
- Generacion de datos de entrenamiento: el autojuego y la self-distillation producen partidas y etiquetas para entrenar o destilar otros modelos de ajedrez.
- Evaluacion de tactica: se puede usar para medir la capacidad de resolver puzzles de Lichess por bandas de rating, como banco de pruebas reproducible.
- Integracion en aplicaciones de ajedrez educativas: al ser Apache 2.0 y compacto (repo de 0,2 GB), puede desplegarse en local para analisis de partidas y explicaciones de jugadas.
- Comparativa de arquitecturas: sirve como referencia para comparar ResNet recurrente con memoria frente a arquitecturas planas en un dominio de reglas deterministas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Tarea / evaluacion | Dataset | Metrica | Valor |
|---|---|---|---|---|
| RDTChess3 | Duelos emparejados vs RDTChess2, sin busqueda | 4000 aperturas reservadas (12000-15999), 8000 partidas, una ejecucion | Score vs RDTChess2 (win-rate) | 63,96 |
| RDTChess3 | Partidas vs Maia-3 (23M), ajuste 1900, sin busqueda | 1000 partidas, ambos colores | Score vs Maia-3 1900 (win-rate) | 51,2 |
| RDTChess3 | Puzzles tacticos, solucion completa | Lichess puzzles, 5000 puzzles (1000 por banda de rating) | Linea completa (accuracy) | 46,52 |
| RDTChess2 | Puzzles tacticos, una pasada, sin busqueda | Lichess puzzles, 23845 puzzles, semilla 123 | Primer movimiento (accuracy) | 61,5 |
| RDTChess2 | Puzzles tacticos, una pasada, sin busqueda | Lichess puzzles, 23845 puzzles, semilla 123 | Linea completa (accuracy) | 42,5 |
| RDTChess2 | Juego vs minimax alfa-beta | 300 partidas, semilla 4242, limite 300 movimientos | Score vs minimax profundidad 2 (win-rate) | 60,8 |
| RDTChess2 | Round-robin completo vs 13 checkpoints, sin busqueda | 91 pares, 27300 partidas, semilla 123 | Etapas por delante de la arquitectura plana (conteo) | 7 |
| RDTChess | Prediccion de movimientos humanos (clonado de conducta) | Lichess julio 2026, ambos 1800+ Elo, split reservado | Top-1 (accuracy) | 51,7 |
| RDTChess | Puzzles tacticos, una pasada, sin busqueda | Lichess puzzles, 23845 puzzles | Primer movimiento (accuracy) | 57,8 |
| RDTChess | Puzzles tacticos, una pasada, sin busqueda | Lichess puzzles, 23845 puzzles | Linea completa (accuracy) | 38,3 |
| RDTChess | Puzzles tacticos, una pasada, sin busqueda | Lichess puzzles, 23845 puzzles | Movimiento de entrada tranquilo, rating 2400+ (accuracy) | 32,8 |
| RDTChess | Juego vs minimax alfa-beta | 300 partidas por oponente, semilla 4242, limite 300 movimientos | Score vs minimax profundidad 1 (win-rate) | 88,7 |
| RDTChess | Juego vs minimax alfa-beta | 300 partidas por oponente, semilla 4242, limite 300 movimientos | Score vs minimax profundidad 2 (win-rate) | 59,5 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,2 GB, por lo que la inferencia en FP32 cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no disponible; por tamano del repo, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier RTX o equivalente reciente, dado el tamano del repositorio.
- Opciones de despliegue: pesos PyTorch (libreria `pytorch`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de ajedrez de dominio especifico).
- Latencia y throughput estimados: no disponible; al ser "searchless", cada jugada requiere una unica pasada hacia delante, lo que reduce la latencia frente a motores con busqueda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RDTChess3 | no disponible | no disponible | 51,2% vs Maia-3 1900 sin busqueda; 46,52% linea completa en puzzles | Apache 2.0 | Hugging Face (RDTvlokip/RDTChess) |
| Maia-3 | 23M | no disponible | Referencia en imitacion humana; ajuste 1900 citado | no disponible en la informacion | no disponible en la informacion |
| Minimax alfa-beta (profundidad 2) | no aplica | no disponible | RDTChess2 puntua 60,8% contra el | no aplica | Implementacion clasica |

No se dispone de datos suficientes para comparar con otros motores neuronales de ajedrez (por ejemplo, Leela Chess Zero o Stockfish) en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- El modelo es de dominio especifico (ajedrez); no es un modelo de lenguaje general y no soporta tareas de texto, vision ni audio.
- La evaluacion se realiza sin busqueda; el rendimiento frente a motores con busqueda profunda no se reporta y probablemente sea inferior.
- La precision en puzzles tacticos es moderada (46,52% de linea completa en RDTChess3), lo que limita su uso como sustituto de un motor de analisis.
- Sesgos conocidos: al entrenarse con clonado de conducta sobre partidas humanas 1800+ Elo, hereda el estilo y los errores de esa poblacion; no se reportan analisis de sesgo adicionales.
- No se especifica el numero de parametros ni los requisitos de hardware exactos, lo que dificulta planificar despliegues.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (partidas de Lichess).
- El idioma declarado es `en`, aunque el modelo opera sobre notacion de ajedrez y no genera texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/RDTvlokip/RDTChess
- Miniatura: https://huggingface.co/RDTvlokip/RDTChess/resolve/main/thumbnail.png
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
