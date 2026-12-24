# sdhaos/aber-lm

## Resumen

Aber (v0.1, early) es un modelo de ajedrez de muy pequeño tamaño (856 472 parámetros) desarrollado por sdhaos, que elige jugada sin búsqueda: una única pasada hacia delante de un transformer pequeño sobre las 64 casillas del tablero. Está escrito desde cero en MLX para Apple Silicon y se publica como checkpoint temprano para compartir código, scripts de entrenamiento y el bucle de auto-juego disponibles en GitHub.

El modelo se entrenó de forma supervisada con aproximadamente 32 millones de posiciones procedentes de evaluaciones de Lichess (líneas de Stockfish), durante unas 10 horas en un MacBook Pro M3 Pro con MLX. Su validación top-1 es del 15,6 % con T=4 y del 14,9 % con T=1 (frecuencia con la que la jugada coincide con la mejor de Stockfish en 4 096 posiciones reservadas, medida sobre todas las jugadas de origen a destino, legales o no).

Es relevante por su propuesta arquitectónica, más que por su fuerza: un transformer con bloques reciclados en bucle (2 bloques fijos más 2 bloques reutilizados T veces, con T entre 1 y 6), una cabeza de parada que decide la profundidad adaptativa y sesgos de atención relativos 2D aprendidos por desplazamiento de fila y columna, lo que permite aplicarlo a tableros rectangulares. El autor advierte explícitamente de que juega mal el ajedrez y de que el checkpoint se publica para comparar futuras versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de bloques reutilizados (2 bloques fijos + 2 reutilizados T veces, T=1..6), cabeza de parada adaptativa y sesgos de atencion relativos 2D |
| Parametros totales | 856 472 (0,86 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (opera sobre las 64 casillas del tablero, no hay contexto de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; libreria MLX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `meta.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer pequeño que procesa las 64 casillas en una única pasada hacia delante y predice la jugada sin búsqueda de árbol (searchless chess). Dos bloques se ejecutan una vez y otros dos se reutilizan T veces (T de 1 a 6), permitiendo que los mismos pesos "piensen" más tiempo en una posición; una cabeza de parada (halt head) permite al modelo decidir por sí mismo cuándo ha pensado suficiente, implementando profundidad adaptativa. Además, emplea un sesgo de atención relativo 2D consistente en un valor aprendido por par (desplazamiento de fila, desplazamiento de columna) para cada cabeza, lo que le permite operar en cualquier tablero rectangular y no solo en ajedrez.

El entrenamiento es exclusivamente supervisado, con aproximadamente 32 millones de posiciones extraídas de las evaluaciones de Lichess (líneas de Stockfish), transmitidas en streaming, y unas 10 horas de cómputo en un MacBook Pro M3 Pro con MLX. El autor menciona en el código, aunque no se utilizó para este checkpoint, un bucle de auto-juego revisado: el modelo juega, cada jugada recibe una etiqueta al estilo de chess.com (Best ... Blunder), se entrena sobre la revisión y reproduce las posiciones donde cometió errores graves.

## Capacidades

- Selección de jugada de ajedrez en una sola pasada hacia delante, sin búsqueda ni árbol de variantes.
- Predicción de jugadas origen-destino sobre las 64 casillas; el checkpoint no filtra legalidad por sí mismo en la métrica reportada, aunque las versiones futuras miden solo sobre jugadas legales.
- Profundidad adaptativa: la cabeza de parada determina internamente el número de iteraciones del bucle.
- Modo no adaptativo con T fijo (T=1..6), con mayor precisión observada a T=4 que a T=1 en todas las comprobaciones de validación.
- Sesgos de atención relativos 2D generalizables a tableros rectangulares distintos del ajedrez.
- No dispone de capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni multilingüismo; no es un modelo de lenguaje.

## Casos de uso

- Investigación en modelos de ajedrez sin búsqueda: permite reproducir el entrenamiento y comparar arquitecturas de bloques reciclados frente a transformers sin bucle, usando el código publicado en GitHub.
- Estudio de profundidad adaptativa: la cabeza de parada y el parámetro T permiten experimentar con el número de iteraciones y analizar el compromiso entre latencia y precisión top-1.
- Base para auto-juego y entrenamiento por revisión: el daemon de auto-juego con etiquetado Best/Blunder y repetición de posiciones erróneas se puede aplicar como línea base para futuras iteraciones.
- Validación de infraestructura MLX en Apple Silicon: al ser un modelo de 0,86 M de parámetros y librería MLX, sirve como prueba ligera de flujos de entrenamiento y descarga de checkpoints en un MacBook Pro M3 Pro.
- Aplicación a variantes o tableros rectangulares: los sesgos de atención relativos 2D permiten reutilizar el diseño con tableros de dimensiones no cuadradas.
- Referencia de línea base en benchmarks ajedrecísticos triviales: su top-1 de 15,6 % sobre 4 096 posiciones sirve como umbral mínimo de comparación para nuevos checkpoints.
- Demo interactiva local: el script `scripts/gui.py` con opción `--adaptive` permite ejecutar partidas y observaciones del comportamiento del modelo sin dependencias de nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion top-1 (T=4) | 15,6 % |
| Validacion top-1 (T=1) | 14,9 % |
| Elo | No medido |
| Tamano de la evaluacion | 4 096 posiciones reservadas; jugadas origen-destino legales o no |

El top-1 mide con cuánta frecuencia la jugada del modelo coincide con la mejor jugada de Stockfish. El autor señala que más bucles (T=4) resultaron mejores que uno (T=1) en todas las comprobaciones de validación, pero que todavía no se ha comparado con un modelo sin bucle entrenado durante el mismo tiempo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no son aplicables a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en pesos (856 472 parámetros) y muy reducida en ejecución; cabe en cualquier Apple Silicon moderno y en GPU de gama baja, aunque la librería MLX está orientada a chips Apple.
- GPU recomendadas: MacBook Pro M3 Pro (entorno reportado para el entrenamiento y la inferencia); no hay requisitos de NVIDIA documentados.
- Cabe en GPU de consumo: sí; en Apple Silicon (M1/M2/M3/M4 y equivalentes) es trivial por tamaño; en GPU consumer con CUDA no está soportado de forma nativa porque la librería es MLX.
- Opciones de despliegue: la ruta documentada es clonar el repositorio de GitHub, instalar con `uv sync --extra gui`, descargar el checkpoint con `hf download` y ejecutar `scripts/gui.py --ckpt runs/aber-v0.1 --adaptive`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una pasada hacia delante de un transformer de 0,86 M de parámetros con T iteraciones del bucle, se espera latencia baja en Apple Silicon, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de ajedrez sin búsqueda ni con motores alternativos (por ejemplo, redes de AlphaZero o de Leela Chess Zero). Como referencia interna, el propio autor compara T=1 frente a T=4 dentro del mismo checkpoint (14,9 % frente a 15,6 % de top-1), pero no con modelos independientes.

## Limitaciones y advertencias

- Modelo débil: el autor indica explícitamente que juega mal el ajedrez y que no debe usarse como motor fuerte; se publica para compartir código y como referencia de futuras versiones.
- Métrica sin filtrado estricto: el top-1 reportado de 15,6 % se mide sobre todas las jugadas origen-destino de las 4 096 posiciones reservadas, legales o no; versiones posteriores restringen la medición a jugadas legales, por lo que la comparación con futuros checkpoints no será directa.
- Elo no medido: no existe estimación de fuerza en partidas; no hay datos para situarlo en una escala de fuerza práctica.
- Sin evaluación frente a un modelo sin bucle entrenado el mismo tiempo: la ventaja del bucle de bloques a T=4 frente a T=1 es dentro del mismo modelo, no se ha aislado el efecto frente a arquitectura alternativa.
- Bucle de auto-juego mencionado pero no aplicado: el entrenamiento por revisión de partidas propias está en el código, pero no se usó para este checkpoint.
- Alcance limitado: no es un modelo de lenguaje natural ni atiende capacidades generales; no tiene soporte de prompts, diálogo, herramientas ni multilingüismo.
- Restricción de licencia: MIT permite uso comercial, modificación y redistribución sin condiciones más allá de mantener el aviso de licencia; no se identifican cláusulas restrictivas.
- Datos de entrenamiento: provienen de Lichess/chess-position-evaluations; el autor indica que se transmiten en streaming y que el modelo se entrenó con supervisión, pero no detalla filtros de calidad, posibles sesgos de jugadores recolectados ni distribución de fases de partida.
- Ecosistema: la dependencia de MLX limita su ejecución a Apple Silicon o entornos MLX; en Linux con CUDA no hay ruta de despliegue documentada en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sdhaos/aber-lm
- Repositorio de código, scripts de entrenamiento y bucle de auto-juego: https://github.com/SDH4114/aber-lm
- Dataset de evaluaciones de ajedrez de Lichess: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Archivos del checkpoint: `model.safetensors`, `config.json`, `meta.json` en el repositorio de Hugging Face
