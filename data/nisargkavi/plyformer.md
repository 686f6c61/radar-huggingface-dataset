# nisargkavi/PlyFormer

## Resumen

PlyFormer es un transformer de ajedrez de 913.545 parámetros entrenado desde cero por el desarrollador independiente nisargkavi para predecir el siguiente movimiento de Stockfish. El modelo se entrenó sobre 19.903.423 posiciones distintas procedentes del export de evaluaciones de Lichess, en un único pase de 45 minutos y 30 segundos sobre un Apple M5 Pro usando MLX, el framework de cómputo de Apple para silicio propio.

La propuesta es deliberadamente minimalista: en lugar de un motor de ajedrez clásico con búsqueda alfa-beta, PlyFormer evalúa movimientos en un solo forward pass y elige el de mayor puntuación entre los legales, sin lookahead. Sobre 10.000 posiciones reservadas, coincide con el movimiento guardado de Stockfish en el 49,39% de los casos (4.939 aciertos), una métrica de acuerdo exacto de movimiento.

Su relevancia es fundamentalmente didáctica y experimental: es un ejemplo compacto de entrenamiento de un transformer específico de dominio en hardware de consumo Apple, con un checkpoint de solo 3,66 MB en Safetensors y licencia MIT. No es un motor de ajedrez competitivo ni un modelo de lenguaje general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (8 capas, anchura 96, 4 cabezas de atención) |
| Parámetros totales | 913.545 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de 64 tokens de casilla más derechos de enroque y captura al paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo específico de ajedrez, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Safetensors (3,66 MB) |

## Arquitectura y entrenamiento

PlyFormer es un transformer encoder de 8 capas con anchura 96 y 4 cabezas de atención. La entrada se tokeniza como 64 tokens, uno por casilla del tablero, más información auxiliar de derechos de enroque y captura al paso. La salida se usa para puntuar movimientos legales y seleccionar el de mayor score en un único forward pass, sin búsqueda ni árbol de juego.

El entrenamiento se realizó desde cero sobre 19.903.423 posiciones distintas del export de evaluaciones de Lichess, en un solo pase de 45 minutos y 30 segundos sobre un Apple M5 Pro con MLX. No se documenta en la model card el uso de RLHF, DPO ni fases de ajuste adicionales, ni la composición detallada del dataset más allá de su origen. El checkpoint tiene SHA-256 `36e527e0d328b6c3d4a5ae6fda078c4da1a7783cb676b430d8260e33a9c4e4a8`.

## Capacidades

- Predicción del siguiente movimiento de ajedrez a partir de una posición dada en formato FEN.
- Puntuación de todos los movimientos legales en un solo forward pass y selección del máximo, sin lookahead.
- Manejo de derechos de enroque y captura al paso como parte de la entrada.
- Interfaz local de juego en `localhost:8765` mediante el comando `serve`.
- Predicción por terminal con el comando `predict` y opción `--fen` para posiciones arbitrarias.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües; es un modelo de dominio específico.

## Casos de uso

- Experimento educativo de entrenamiento de transformers: sirve para estudiar cómo se tokeniza un tablero, se define la pérdida sobre movimientos legales y se entrena un modelo pequeño en hardware Apple.
- Prototipado de motores neuronales ligeros: permite evaluar la viabilidad de sustituir búsqueda por un forward pass en entornos con recursos muy limitados.
- Análisis de imitación de Stockfish: útil para medir hasta qué punto un modelo de 913.545 parámetros puede aproximar las decisiones de un motor fuerte (49,39% de acuerdo exacto).
- Juego casual local en Mac: la interfaz `serve` permite jugar contra el modelo sin infraestructura adicional.
- Pruebas de integración con MLX: referencia práctica para validar pipelines de inferencia en silicio Apple con pesos Safetensors.
- Docencia sobre evaluación de modelos de dominio: la métrica de acuerdo exacto de movimiento es un ejemplo claro de evaluación sin búsqueda ni lookahead.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Acuerdo exacto de movimiento con Stockfish (10.000 posiciones reservadas) | 4.939 / 10.000 (49,39%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el checkpoint pesa 3,66 MB y el modelo tiene 913.545 parámetros, por lo que cabe holgadamente en memoria unificada de cualquier Apple silicon.
- GPU recomendadas: Apple M5 Pro (entorno de entrenamiento documentado); cualquier chip Apple silicon con MLX debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, en Apple silicon; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: MLX con Python 3.12 y macOS 27 (build de MLX fijado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento de un pase sobre 19.903.423 posiciones tardó 45 minutos y 30 segundos en un M5 Pro, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (transformers de ajedrez pequeños entrenados desde cero) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- El 49,39% de acuerdo exacto de movimiento implica que en más de la mitad de las posiciones el modelo no elige el movimiento de Stockfish; no es un motor competitivo.
- No realiza búsqueda ni lookahead, por lo que su calidad de juego está acotada por la imitación de un solo paso.
- Dependencia de hardware y software específicos: MLX, Apple silicon, Python 3.12 y macOS 27; no hay soporte documentado para otras plataformas.
- No es un modelo lingüístico: no procesa texto, no soporta tool calling ni agentes, y los campos de idiomas y cuantización no aplican o no están disponibles.
- Riesgo de sesgo hacia el estilo y la distribución de posiciones del export de evaluaciones de Lichess, que puede no representar otros contextos de juego.
- La licencia MIT permite uso comercial, pero el autor indica que el modelo está pensado para aprendizaje, experimentos locales y juego casual; no hay garantías de rendimiento en producción.
- No se documentan evaluaciones de robustez, calibración ni comportamiento fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nisargkavi/PlyFormer
- Export de evaluaciones de Lichess: https://database.lichess.org/#evals
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Interfaz local (tras ejecutar `serve`): http://127.0.0.1:8765
