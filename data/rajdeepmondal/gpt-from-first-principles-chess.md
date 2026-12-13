# rajdeepmondal/gpt-from-first-principles-chess

## Resumen

El modelo `rajdeepmondal/gpt-from-first-principles-chess` es un conjunto de tres GPT de escala reducida entrenados exclusivamente sobre notación de partidas de ajedrez en texto, sin que el modelo vea nunca un tablero ni las reglas del juego. Lo desarrolla Rajdeep Mondal como parte del curso "GPT from first principles", una serie didáctica que construye un transformer paso a paso. El repositorio agrupa tres variantes: `chess/` (4.488.448 parámetros, entrenado en un portátil M4), `chess_big/` (13.226.880 parámetros, entrenado 91 minutos en una NVIDIA L40S) y `strong/` (76.286.080 parámetros, entrenado 12 horas en una L40S sobre partidas de jugadores con Elo 2.200 o superior).

El interés del modelo es fundamentalmente pedagógico y de investigación: demuestra que un transformer pequeño, entrenado solo con secuencias de movimientos como texto, aprende a generar jugadas legales en el 95% de las posiciones y alcanza un Elo estimado de 1.785 frente a Stockfish 17.1 en la variante `strong/`. No es un motor de ajedrez competitivo, sino una pieza de estudio sobre cómo emerge la comprensión de un dominio formal a partir de datos puramente secuenciales.

La arquitectura es un transformer decoder-only clásico (RMSNorm, SwiGLU, posiciones rotatorias, atención con cabezas que comparten pares clave-valor) con contextos de 256 tokens. La licencia Apache 2.0 y el formato safetensors facilitan su reutilización con fines educativos y de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, SwiGLU, RoPE, GQA con cabezas que comparten K/V) |
| Parametros totales | 4.488.448 (`chess/`), 13.226.880 (`chess_big/`), 76.286.080 (`strong/`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precisión original) |
| Idiomas soportados | No disponible (el dominio es notación de ajedrez, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `shape.json` y `vocab.json` por carpeta |

## Arquitectura y entrenamiento

Los tres modelos comparten el mismo esqueleto: transformer decoder-only con 6, 8 y 16 bloques respectivamente, anchos de 256, 384 y 640, y 8, 12 y 20 cabezas de atención que comparten 4, 6 y 10 conjuntos de claves y valores (atención con query grouping). Usan posiciones rotatorias, RMSNorm y SwiGLU, y una ventana de contexto de 256 tokens. El vocabulario es diminuto: 636 tokens en `chess/` y `chess_big/`, y 6.556 en `strong/`, donde cada movimiento completo es un único token.

Los datos son partidas calificadas de Lichess. `chess/` se entrenó con 741.983 partidas de marzo de 2014 (111.113.359 tokens) durante 10.420 pasos a tasa máxima 0,001 sobre la GPU de un portátil M4. `chess_big/` amplió a cuatro meses (3.256.826 partidas, 488.464.921 tokens) con 69.103 pasos en 16 bits durante 91 minutos en una L40S (coste estimado 2,82 USD). `strong/` filtró quince meses de partidas (junio-septiembre 2024 y noviembre 2024-septiembre 2025) quedándose solo con encuentros entre jugadores de Elo ≥ 2.200, sin bullet y con final normal: 19.219.755 partidas y 1.548.506.981 tokens, con 443.470 pasos de 32 ventanas a tasa 0,0005, equivalentes a 2,3 pasadas sobre los datos, 12 horas de cómputo en una L40S (22,33 USD). Cada línea de `strong/` empieza con tres palabras que codifican el Elo de blancas en centenas, el de negras y el resultado (por ejemplo `W23 B22 1-0`). No se menciona RLHF ni DPO; el entrenamiento es puramente de modelado de lenguaje autorregresivo sobre secuencias de movimientos.

## Capacidades

- Generación de secuencias de movimientos de ajedrez en notación algebraica a partir de un contexto de partida.
- Producción de jugadas legales en el 95% de 1.000 posiciones de partidas no vistas (variante `chess/`), y en el 98,7% en `chess_big/`.
- Representación interna del tablero: una sonda lineal sobre la activación tras el último bloque identifica correctamente el 81,2% de las casillas, frente al 67,3% de una línea base que asigna la pieza más frecuente a cada casilla.
- Juego condicionado por Elo y resultado en la variante `strong/`, gracias a la codificación `Wxx Byy resultado` al inicio de cada partida.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de los LLM generalistas.
- Capacidades multilingües: no aplica; el modelo solo maneja el vocabulario cerrado de movimientos de ajedrez.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Docencia sobre transformers: reproducir el curso "GPT from first principles" y estudiar cómo un modelo pequeño aprende un dominio formal sin reglas explícitas; los checkpoints permiten comparar etapas de entrenamiento (paso 2.500 frente a paso 10.420).
- Investigación en representaciones internas: usar la sonda lineal incluida en `gpt/probe.py` para analizar qué información del tablero codifica cada capa y cómo evoluciona con el tamaño del modelo.
- Generación de partidas sintéticas para aumento de datos: `strong/` puede producir secuencias plausibles condicionadas por Elo, útiles para preentrenar o aumentar datasets de ajedrez en pipelines de investigación.
- Evaluación comparativa de arquitecturas pequeñas: servir como banco de pruebas controlado (mismos datos, distinto número de bloques y ancho) para medir el efecto de la escala en una tarea con reglas verificables.
- Análisis de legalidad y errores: estudiar los patrones de jugadas ilegales (5% en `chess/`, 1,3% en `chess_big/`) para entender qué posiciones resultan más difíciles y por qué.
- Demostraciones educativas de inferencia local: los pesos de `chess/` (4,5 M de parámetros) caben en cualquier portátil y permiten ejecutar el modelo en CPU sin infraestructura, ideal para talleres y clases.
- Experimentos de alineación con Elo: usar la codificación de rating de `strong/` para estudiar cómo el condicionamiento en el prompt afecta al estilo de juego generado.

## Benchmarks y rendimiento

| Medida | `chess/` | `chess_big/` | `strong/` |
|---|---|---|---|
| Pérdida en partidas no vistas | 1,317 nats/token | 1,014 nats/token | 1,447 nats/token (por movimiento) |
| Jugadas legales (1.000 posiciones) | 929 (IC 95%: 0,911-0,944) | 987 (IC 95%: 0,978-0,993) | No disponible |
| Jugadas legales en posiciones fuera de entrenamiento (808) | 737 (IC 95%: 0,890-0,931) | No disponible | No disponible |
| Puntos vs. jugador aleatorio (200 partidas) | 0,92 (0,88-0,95) | 0,94 (0,91-0,96) | No disponible |
| Puntos vs. jugador que mira una jugada (200 partidas) | 0,16 (0,11-0,21) | 0,89 (0,86-0,93) | No disponible |
| Puntos vs. sí mismo en paso 2.500 (200 partidas) | 0,64 (0,60-0,68) | No disponible | No disponible |
| Elo en escala propia (aleatorio = 0) | +421 (378-465) | +775 (714-829) | No disponible |
| Sonda lineal de casillas | 81,2% | No disponible | No disponible |
| Puntos vs. Stockfish 1.320 (100 partidas) | No disponible | 0,23 (0,15-0,31) ≈ Elo 1.110 | No disponible |
| Puntos vs. Stockfish 17.1 a 1.400 / 1.600 / 1.800 / 2.000 / 2.200 / 2.400 / 2.600 (100 partidas cada uno, 0,05 s/jugada) | No disponible | No disponible | 0,80 / 0,56 / 0,36 / 0,41 / 0,19 / 0,09 / 0,06 |
| Elo en escala Stockfish (ajuste sobre 700 partidas) | No disponible | No disponible | 1.785 (1.737-1.836) |
| Puntos vs. Stockfish 1.800 con 0,5 s/jugada | No disponible | No disponible | 0,41 (0,32-0,50) |

## Requisitos de hardware

- `chess/` (4,5 M de parámetros): inferencia en CPU sin problema; los pesos ocupan unos pocos MB en fp32 y caben en cualquier portátil, incluida la GPU integrada de un M4 como la usada para entrenar.
- `chess_big/` (13,2 M de parámetros): también trivial en CPU y en cualquier GPU consumer (RTX 3060 en adelante); entrenado en una L40S durante 91 minutos.
- `strong/` (76,3 M de parámetros): inferencia en CPU viable, aunque conviene una GPU consumer (RTX 4090, RTX 3090) para lotes grandes; el entrenamiento requirió una L40S durante 12 horas.
- VRAM estimada: por debajo de 1 GB en fp32 para los tres modelos; no se han publicado cifras de cuantización.
- Opciones de despliegue: el repositorio no incluye integración con vLLM, llama.cpp, Ollama ni TGI; los scripts del curso (`gpt/games.py`, `gpt/play.py`, `gpt/probe.py`) cargan los safetensors directamente con PyTorch.
- Latencia y throughput: no disponibles; el contexto de 256 tokens y el vocabulario cerrado hacen que la generación sea de milisegundos por movimiento en hardware moderno, pero no se aportan mediciones formales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Elo estimado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rajdeepmondal/gpt-from-first-principles-chess` (`strong/`) | 76,3 M | 256 | 1.785 (escala Stockfish) | Apache 2.0 | Hugging Face |
| `rajdeepmondal/gpt-from-first-principles-chess` (`chess_big/`) | 13,2 M | 256 | ≈1.110 (escala Stockfish) | Apache 2.0 | Hugging Face |
| Maia (variantes pequeñas) | 3-20 M | Tablero | ~1.100-1.900 según variante | AGPL-3.0 | GitHub / Lichess |
| Leela Chess Zero (redes pequeñas) | 1-10 M | Tablero | ~1.500-2.500 según red | GPL-3.0 | lczero.org |

No se dispone de comparaciones publicadas por el autor con otros modelos; los datos de Maia y Leela Chess Zero son referencias de la literatura y no provienen de la información proporcionada, por lo que deben tomarse como orientativas.

## Limitaciones y advertencias

- El modelo no conoce las reglas del ajedrez de forma explícita: genera movimientos como texto y puede producir jugadas ilegales (5% en `chess/`, 1,3% en `chess_big/`).
- El contexto máximo es de 256 tokens, suficiente para una partida corta pero no para partidas largas con anotaciones.
- El vocabulario es cerrado (636 o 6.556 tokens) y específico del dominio; no puede procesar lenguaje natural ni otras tareas.
- El Elo de 1.785 se ha medido con Stockfish limitado a 0,05 s por jugada y en un ajuste sobre 700 partidas; el propio autor advierte que un único rating no describe bien las siete condiciones y que el valor varía entre 1.641 y 2.122 según el rival.
- No hay información sobre sesgos, alucinaciones en el sentido habitual ni comportamiento fuera del dominio; el riesgo principal es la generación de movimientos ilegales o poco plausibles en posiciones raras.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción como motor de ajedrez: su propósito es educativo e investigador.
- No se han publicado datos de cuantización, latencia ni throughput, lo que limita la planificación de despliegues reales.
- El repositorio pesa 0,4 GB e incluye checkpoints intermedios y partidas de validación; conviene revisar qué carpeta se descarga para evitar transferencias innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/rajdeepmondal/gpt-from-first-principles-chess
- Repositorio del curso: https://github.com/rajdeepmondaldotcom/gpt-from-first-principles
- Lichess (fuente de datos): https://lichess.org
- Stockfish 17.1 (referencia de evaluación): https://stockfishchess.org
