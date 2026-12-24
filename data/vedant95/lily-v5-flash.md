# vedant95/lily-v5-flash

## Resumen

Lily Flash v5 es un modelo transformer de ajedrez de 740.061 parámetros (0,74M) desarrollado por vedant95 para el motor LiNN, un motor de ajedrez escrito en Rust. Su particularidad es que funciona como una política "searchless": evalúa directamente todas las 4.096 jugadas posibles de un tablero sin construir un árbol de búsqueda, resolviendo el 77,99 % (7.799/10.000) del conjunto de 10.000 puzzles publicado por DeepMind en modo greedy.

Es relevante por su tamaño extremadamente reducido: los pesos cuantizados a INT8 ocupan 917.179 bytes (alrededor de 0,92 MB) en un formato binario propio denominado PAWN2. En partidas directas sin búsqueda, el modelo supera a su antecesor Lily Flash v4 en +51 Elo (1.000 partidas agrupadas) y queda a −36 Elo de TinyPawn David en precisión float bajo el mismo protocolo con historial, lo que lo sitúa cerca de una referencia fuerte del mismo orden de parámetros.

El dato de contexto y el pipeline de la ficha de Hugging Face no están disponibles; el modelo se distribuye con licencia MIT, idioma inglés en la documentación y un repositorio de tamaño 0,0 GB según la API de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only con sesgo de atención geométrico relativo (rel-GAB, geometría desacoplada `los4_att2`) |
| Parámetros totales | 740.061 (182 tensores: 57 INT8 y 125 FP32 en la exportación Stage-1) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el tablero se codifica en 68 tokens (incluye 4 tokens de pensamiento) |
| Tipos de cuantización | INT8 (cuantización simétrica por fila en las matrices de cada bloque; el motor Rust empaqueta además en INT8 VNNI) |
| Idiomas soportados | Inglés (documentación); la tarea es de ajedrez, no lingüística |
| Licencia | MIT |
| Formato de pesos | Binario propio `PAWN2` (`lily_v5_flash.bin`); no se distribuyen safetensors ni GGUF |

Otros hiperparámetros arquitectónicos declarados en la configuración del checkpoint: dimensión del modelo 96, 8 bloques, 6 cabezas (dimensión por cabeza 16), MLP SwiGLU con oculta de 128, máscaras de entrada `pe2` de tipo pinned/escape, cabeza de política bilineal de dimensión 32 sobre los 4.096 pares from-to, cabeza action-Q de dimensión 32 y cabezas de valor desacopladas con `eps_adv=0.05`.

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only aplicado al tablero de ajedrez, con sesgo de atención geométrico relativo (`rel-GAB`) y una geometría desacoplada `los4_att2`. La entrada consta de 68 tokens por tablero, entre ellos 4 tokens de pensamiento y codificaciones de máscara de entrada `pe2` para piezas fijadas o escapes. La salida no es una predicción de token a token sino una cabeza de política bilineal de dimensión 32 que puntúa simultáneamente los 4.096 pares origen-destino, acompañada de una cabeza action-Q y cabezas de valor separadas. La exportación Stage-1 aplica cuantización INT8 simétrica por fila a las matrices de los bloques; el motor Rust empaca posteriormente las capas lineales de los bloques y las cabezas de política/action como INT8 VNNI en tiempo de carga.

El entrenamiento se estructura en dos fases. La base (receta "b1") se entrenó sobre 250 millones de posiciones en la ejecución principal más 10 millones en la cola, con 151 millones de filas efectivas compuestas por HF-110M, chess-av-mates, conjuntos de puzzles multiplicados por 6 y self-play multiplicado por 2. El ajuste fino posterior se limitó al último bloque y a las cabezas, con 512 pasos sobre 341.000 posiciones extraídas de 50.000 partidas de self-play sin búsqueda de la red base, etiquetadas con Stockfish dev-20261213 (MultiPV3 a 20k nodos con reverificación profunda a 100k nodos). Una variante de 2.048 pasos sobreajustó el estilo del self-play y se descartó tras perder 119 Elo frente a David. No se informa de RLHF ni de DPO; las etiquetas provienen de Stockfish.

## Capacidades

- Evaluación de posiciones y selección de jugada en ajedrez mediante puntuación directa de los 4.096 pares origen-destino, sin búsqueda (modo searchless).
- Resolución de puzzles tácticos: 77,99 % de acierto (7.799 de 10.000) en el conjunto de DeepMind en modo greedy con los pesos INT8.
- Tokens de pensamiento (4 por tablero): la red dispone de tokens internos de cómputo dentro de la secuencia de 68 tokens.
- Encodings de geometría y estado: máscaras `pe2` para piezas fijadas y escapes, y sesgo de atención relativo.
- Integración con motor UCI a través del binario `uci` de LiNN, con búsqueda PUCT/MCTS (modo C) y búsqueda multihilo de árbol compartido (`Threads`, 1–64, por defecto 1).
- Capacidades multilingües: no disponible; el modelo no procesa lenguaje natural.
- Herramientas: no dispone de tool calling ni function calling; la interfaz es el protocolo UCI del motor.

## Casos de uso

- Análisis táctico masivo sin búsqueda: usar el modelo para puntuar millones de posiciones y filtrar las jugadas tácticas de interés antes de pasar solo los candidatos al análisis con motor clásico, reduciendo el coste computacional del filtrado.
- Puzzle solving automatizado: el 77,99 % de acierto en el conjunto de 10.000 puzzles de DeepMind lo hace adecuado para validación de posición y para pipelines de generación de ejercicios de entrenamiento.
- Componente de evaluación en motores UCI propios: el formato PAWN2 se carga directamente en LiNN, de modo que sirve como red de política para alimentar la búsqueda PUCT/MCTS del modo C.
- Prototipado de motores en entornos con memoria muy limitada: con 917.179 bytes de pesos, el modelo cabe en dispositivos embebidos, Raspberry Pi u otras plataformas sin GPU y sin margen de VRAM.
- Investigación sobre redes de ajedrez pequeñas y searchless: comparar recetas de entrenamiento (base de 250M posiciones más ajuste de 512 pasos con etiquetas de Stockfish) frente a alternativas del mismo orden de parámetros.
- Generación de datos de entrenamiento por self-play: usar la red para producir partidas etiquetables con Stockfish con un coste de inferencia mínimo.
- Simulaciones y juegos de ajedrez en aplicaciones ligeras: al ser un solo binario Rust con rutas AVX-512 VNNI, BF16 y fallbacks FP32, se integra en herramientas de escritorio y CI para validar posiciones.

## Benchmarks y rendimiento

Resultados declarados por el autor para este archivo exacto:

| Prueba / benchmark | Resultado |
|---|---|
| Puzzles DeepMind 10k (s1, INT8) | 77,99 % (7.799/10.000) |
| Frente a Lily Flash v4 (searchless, 1.000 partidas agrupadas) | +51 Elo (452–242–306) |
| Frente a cola v5 previa al ajuste fino (1.000 partidas agrupadas) | +1 Elo (391–222–387) |
| Frente a TinyPawn David en float, con historial (1.000 partidas agrupadas) | −36 Elo (252–392–356) |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K por tratarse de un modelo de ajedrez. Las puertas de promoción del modo C (búsqueda PUCT) para esta exportación ajustada no se han ejecutado; el valor por defecto del motor UCI sigue siendo `lily_v2`.

## Requisitos de hardware

- Inferencia en CPU: viable con la ruta INT8 VNNI y fallbacks FP32; el binario es Rust de un solo ejecutable.
- Inferencia en GPU: no disponible como ruta oficial; el motor declara rutas AVX-512 VNNI y BF16 para atención, sin backend CUDA documentado.
- Cabida en GPU de consumo: con 917.179 bytes de pesos, el modelo cabe en cualquier GPU de consumo e incluso en memoria de sistema sin GPU dedicada.
- VRAM estimada: no disponible; el tamaño de los pesos (0,92 MB) permite inferir que el cuello de botella no es la memoria sino la latencia de cálculo.
- Latencia y throughput: no disponible; el rendimiento declarado son Elo y porcentaje de puzzles, no tiempos.
- Despliegue: compilación de LiNN (`cargo build --release --bin uci`) y carga con `LINN_NET` o la opción UCI `Net`; paralelismo mediante `Threads` (1–64) con árbol compartido.
- Búsqueda multihilo: sí, en modo C; el modo searchless es de un único paso por posición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / protocolo | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily Flash v5 | 740.061 | 68 tokens por tablero; searchless con historial | 77,99 % puzzles DeepMind; +51 Elo vs v4; −36 Elo vs David | MIT | Hugging Face + GitHub (LiNN) |
| Lily Flash v4 | No disponible | Searchless con historial | −51 Elo frente a v5 | MIT | Hugging Face (`vedant95/lily-v4-flash`) |
| TinyPawn David (float) | No disponible en la información; descrito como referencia de 0,74M | Searchless con historial | +36 Elo frente a Lily Flash v5 | No disponible | No disponible |

No se han documentado otras alternativas comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos de estilo: el ajuste fino de 512 pasos se hizo sobre self-play de la red base; la variante de 2.048 pasos sobreajustó el estilo y perdió 119 Elo frente a David, por lo que la generalización fuera del reparto de entrenamiento es incierta.
- Alucinación: al puntuar directamente jugadas con una cabeza de política, puede producir jugadas ilegales o de baja calidad si no se incrementa la temperatura o no se pasa por la búsqueda; el 22,01 % de fallo en puzzles DeepMind limita su uso como evaluador único.
- Contexto: el modelo no procesa texto ni secuencias largas; la ventana real es de 68 tokens por tablero y no sirve para tareas fuera del ajedrez.
- Idiomas: no aplica; documentos y anotaciones en inglés.
- Licencia: MIT para pesos y código del motor, sin restricción de uso comercial, pero sin garantías ni soporte.
- Estado del arte: −36 Elo frente a TinyPawn David en float y 0 cambios de puerta de promoción para el modo C de búsqueda; el valor por defecto del motor sigue siendo `lily_v2`, no Flash.
- Formato propietario: los pesos solo son consumibles por el motor LiNN; no hay conversión a GGUF ni safetensors, y el formato PAWN2 cambia con la versión del motor.
- Información de repo incompleta: 0 descargas, 0 likes, pipeline no disponible y tamaño de repo 0,0 GB en la API de Hugging Face, lo que sugiere un artefacto recién publicado y poco validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/vedant95/lily-v5-flash
- Modelo anterior (Lily Flash v4): https://huggingface.co/vedant95/lily-v4-flash
- Código fuente del motor LiNN: https://github.com/Vedant9500/LiNN
- Dataset HF-110M (mencionado en el entrenamiento, sin enlace directo en la model card)
- Stockfish (etiquetado del ajuste fino, sin enlace directo en la model card)
- Archivos incluidos en el repo del modelo: `lily_v5_flash.bin`, `PROVENANCE.txt`, `SHA256SUMS` y `LICENSE`
