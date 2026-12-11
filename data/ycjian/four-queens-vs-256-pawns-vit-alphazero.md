# ycjian/four-queens-vs-256-pawns-vit-alphazero

## Resumen

Four Queens vs 256 Pawns es un experimento de investigación en aprendizaje por refuerzo que aplica Gumbel AlphaZero, implementado sobre JAX y la librería `mctx` de DeepMind, a un juego de ajedrez asimétrico sobre un tablero de 24×24. Lo desarrolla el usuario ycjian y consta de dos políticas neuronales independientes: una que controla cuatro damas blancas y otra que controla 256 peones negros con promoción completa a dama, torre, alfil o caballo. El modelo no es un modelo de lenguaje: es un conjunto de pesos de política entrenados para jugar, empaquetados en formato `msgpack` y publicados junto al código del motor y los scripts de entrenamiento.

La relevancia del proyecto es metodológica más que de producto. Sirve como banco de pruebas para arquitecturas híbridas convolucionales y Vision Transformer aplicadas a un espacio de estados grande (576 tokens de tablero), con atención relativa 2D y cabezas de política tipo pointer, además de incorporar mejoras de KataGo como la aleatorización de la profundidad de búsqueda (Playout Cap Randomization), cabezas auxiliares de material, frente y amenaza, entrenamiento con currículo y autojuego con liga histórica dual.

El estado de entrenamiento publicado es muy incipiente: iteración 2, cuatro partidas de autojuego completadas y 2.560 plies simulados en una única GPU Tesla T4 en precisión float16. Por tanto, debe evaluarse como un artefacto de investigación temprano y no como un agente con fuerza de juego consolidada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid Conv-ViT con atención relativa 2D y cabeza de política pointer (dos políticas independientes) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; tablero de 24×24 = 576 tokens por política |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de política para un juego) |
| Licencia | MIT |
| Formato de pesos | msgpack (`params_white_queens.msgpack`, `params_black_pawns.msgpack`) |
| Tamaño del repositorio | 0,1 GB |
| Framework de entrenamiento | JAX + `mctx` (Gumbel AlphaZero) |
| Hardware de entrenamiento | Tesla T4, float16 |
| Estado de entrenamiento | iteración 2, 4 partidas de autojuego, 2.560 plies |

## Arquitectura y entrenamiento

Cada política es una red híbrida que combina capas convolucionales con un Vision Transformer sobre la representación del tablero de 24×24, es decir, 576 tokens de entrada, a los que se añade un sesgo de atención relativa 2D para codificar la geometría del tablero. La salida de política se implementa mediante una cabeza tipo pointer, adecuada para un espacio de acciones variable. La política negra incorpora además una cabeza de promoción nativa para las cuatro piezas posibles (Q, R, B, N).

El entrenamiento sigue el paradigma Gumbel AlphaZero sobre `mctx`, con mejoras inspiradas en KataGo: aleatorización de la profundidad de búsqueda (Playout Cap Randomization), cabezas auxiliares de material, línea de frente y amenaza, promoción de currículo y autojuego con liga histórica dual (dos políticas independientes que se entrenan enfrentándose). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset (al ser autojuego puro no hay dataset externo) ni detalles de la función de pérdida más allá de los registros en `logs/metrics.jsonl`.

## Capacidades

- Generación de movimientos legales para las damas blancas en un tablero de 24×24 mediante búsqueda Gumbel AlphaZero.
- Generación de movimientos legales para los 256 peones negros, incluyendo capturas diagonales y avance de una casilla.
- Promoción completa de peones negros a dama, torre, alfil o caballo mediante cabeza de política dedicada.
- Búsqueda con `mctx` (Gumbel AlphaZero) que combina la política con simulaciones de Monte Carlo.
- Evaluación de posiciones mediante cabezas auxiliares de material, frente y amenaza.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: es un modelo de política para un juego concreto.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Investigación en aprendizaje por refuerzo: sirve como banco de pruebas reproducible para estudiar Gumbel AlphaZero en espacios de acciones grandes y tableros no estándar, con código JAX y `mctx` incluido.
- Estudio de arquitecturas híbridas Conv-ViT: permite analizar cómo se comporta una combinación de convoluciones y atención relativa 2D sobre 576 tokens de tablero frente a alternativas puramente convolucionales.
- Evaluación de mejoras de KataGo: las cabezas auxiliares, la aleatorización de profundidad y el currículo pueden compararse contra configuraciones sin ellas usando los scripts del repositorio.
- Docencia y divulgación: el juego asimétrico de cuatro damas contra 256 peones es un ejemplo didáctico de cómo formular un juego con reglas no convencionales y entrenar agentes con autojuego.
- Reproducción de experimentos: los checkpoints en `msgpack`, los registros `metrics.jsonl` y las repeticiones en `replays/` permiten reproducir y auditar el entrenamiento en una GPU T4.
- Pruebas de motores de búsqueda: el motor JAX y la integración con `mctx` pueden reutilizarse para validar implementaciones de búsqueda en árbol con políticas neuronales.
- Base para extensiones: el diseño de dos políticas independientes facilita experimentos con ligas, currículos y promociones de piezas en otros juegos asimétricos.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones internas del autor sobre la posición inicial canónica de 24×24, no benchmarks estándar:

| Enfrentamiento | Victorias blancas | Victorias negras | Tablas | Plies medios | Promociones (Q/R/B/N) |
|---|---|---|---|---|
| ViT blancas vs negras heurísticas | 0,0 % | 100,0 % | 0,0 % | 37,5 | Q:12, R:0, B:0, N:0 |
| Blancas heurísticas vs ViT negras | 0,0 % | 0,0 % | 100,0 % | 200,0 | 0/0/0/0 |
| ViT blancas vs ViT negras | 0,0 % | 0,0 % | 100,0 % | 200,0 | 0/0/0/0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB y los pesos se distribuyen en dos ficheros `msgpack`, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento declarada: Tesla T4 en float16.
- GPU recomendadas: cualquier GPU compatible con JAX/CUDA; una T4, RTX 3060 o superior es suficiente para inferencia y para reproducir el entrenamiento a pequeña escala.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño del repositorio.
- Opciones de despliegue: JAX con `mctx` y los scripts del directorio `code/`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor solo reporta 2.560 plies simulados en total durante el entrenamiento, sin métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tablero / dominio | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Four Queens vs 256 Pawns (este) | Gumbel AlphaZero + Conv-ViT | 24×24, juego asimétrico | no disponible | MIT | Hugging Face |
| AlphaZero (referencia) | AlphaZero + ResNet | Ajedrez, Go, shogi | no disponible | no disponible | No público |
| KataGo | AlphaZero + mejoras | Go | no disponible | no disponible | Código abierto |
| Leela Chess Zero | AlphaZero + ResNet | Ajedrez | no disponible | no disponible | Código abierto |

La comparación es cualitativa: los tres alternativos son sistemas consolidados con comunidades amplias y fuerza de juego demostrada, mientras que este proyecto es un experimento temprano con cuatro partidas de autojuego. No se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento extremadamente incipiente: solo 2 iteraciones, 4 partidas de autojuego y 2.560 plies; la fuerza de juego es prácticamente nula y las evaluaciones muestran tablas o derrotas frente a heurísticas.
- En la evaluación ViT blancas vs negras heurísticas, las blancas pierden el 100 % de las partidas, lo que indica que la política blanca aún no ha aprendido a explotar su ventaja material.
- Sesgos conocidos: no disponibles; al ser un juego determinista y simétrico en reglas, el riesgo de sesgo social es bajo, pero puede haber sesgos hacia aperturas o patrones concretos por el escaso entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero la política puede generar movimientos legales pero estratégicamente absurdos por falta de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; conviene revisar las licencias de las dependencias (JAX, `mctx`) antes de redistribuir.
- Para producción: no es apto como agente de juego serio; úsese solo como material de investigación y reproducción de experimentos.
- El repositorio es pequeño (0,1 GB) y no incluye documentación sobre hiperparámetros completos ni sobre el número de parámetros de las redes.

## Enlaces

- Hugging Face: https://huggingface.co/ycjian/four-queens-vs-256-pawns-vit-alphazero
- Repositorio de código y checkpoints: incluido en el propio repositorio de Hugging Face (`code/`, `checkpoints/latest/`, `logs/`, `replays/`)
- `mctx` (DeepMind): no disponible en la información proporcionada
- JAX: no disponible en la información proporcionada
- KataGo: no disponible en la información proporcionada
