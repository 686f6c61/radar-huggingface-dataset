# nisargkavi/PlyFormer

## Resumen

PlyFormer es un modelo transformer de ajedrez de 913.545 parámetros entrenado desde cero por Nisarg Kavi para predecir el siguiente movimiento de Stockfish. El modelo procesa una posición de tablero como 64 tokens (uno por casilla), junto con los derechos de enroque y la casilla de captura al paso, y devuelve un movimiento legal en un único pase de forward sin búsqueda ni lookahead. Se entrenó durante 45 minutos y 30 segundos sobre 19.903.423 posiciones distintas procedentes del export de evaluaciones de Lichess, usando MLX sobre un Apple M5 Pro.

Su relevancia es doble: por un lado, demuestra que un modelo de menos de un millón de parámetros puede aprender a imitar a Stockfish con una tasa de coincidencia del 49,39 % en posiciones held-out; por otro, es un ejemplo reproducible y ligero de entrenamiento e inferencia en Apple Silicon con MLX, con un checkpoint de solo 3,66 MB en Safetensors. Está orientado a experimentación educativa y a jugar partidas localmente, no a competición ni a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 8 capas, anchura 96, 4 cabezas de atención |
| Parametros totales | 913.545 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es una posición fija: 64 tokens de casilla más derechos de enroque y en passant) |
| Tipos de cuantizacion | No disponible (checkpoint en Safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo especializado en ajedrez, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Safetensors (3,66 MB) |

## Arquitectura y entrenamiento

PlyFormer es un transformer encoder de 8 capas con anchura 96 y 4 cabezas de atención. La entrada se construye como una secuencia de 64 tokens correspondientes a las casillas del tablero, complementada con información de derechos de enroque y casilla de captura al paso. La salida es una predicción sobre movimientos legales de la posición, sin búsqueda en árbol ni evaluación explícita de posiciones futuras.

El entrenamiento se realizó desde cero sobre 19.903.423 posiciones distintas extraídas del export de evaluaciones de Lichess, con el objetivo de predecir el siguiente movimiento de Stockfish. Una pasada completa de entrenamiento consumió 45 minutos y 30 segundos en un Apple M5 Pro usando MLX. No se documenta en la información disponible si hubo fases de ajuste adicionales (RLHF, DPO) ni detalles sobre la composición exacta del dataset más allá del origen Lichess.

## Capacidades

- Predicción del siguiente movimiento en posiciones de ajedrez, devolviendo el movimiento legal de mayor puntuación en un único pase de forward.
- Juego interactivo local mediante un servidor web incluido en el repositorio (puerto 8765), permitiendo jugar con blancas o negras.
- Evaluación de posiciones individuales desde línea de comandos mediante `plyformer.py predict`, con soporte para introducir una FEN concreta con `--fen`.
- Benchmark reproducible con `plyformer.py benchmark` sobre posiciones held-out.
- Inferencia optimizada para Apple Silicon mediante MLX.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Aprendizaje y experimentación educativa: el modelo sirve como ejemplo completo y reproducible de entrenamiento de un transformer desde cero en Apple Silicon, con código, checkpoint y benchmark incluidos, adecuado para quienes quieran entender el flujo completo de entrenamiento e inferencia con MLX.
- Juego local de ajedrez: el servidor incluido en `plyformer.py serve` permite jugar partidas contra el modelo desde el navegador en `localhost:8765`, seleccionando color y viendo la lista de movimientos propios y las respuestas de PlyFormer.
- Análisis de posiciones concretas: mediante `plyformer.py predict --fen "<FEN>"` se puede consultar cuál es el movimiento que el modelo considera más probable para una posición dada, útil para comparar con Stockfish en estudios de imitación.
- Investigación sobre modelos pequeños en dominios estructurados: con 913.545 parámetros y 3,66 MB de checkpoint, es un caso de estudio para medir cuánta capacidad de imitación de un motor fuerte cabe en un modelo mínimo.
- Prototipado de pipelines de evaluación de ajedrez: el benchmark de coincidencia exacta sobre 10.000 posiciones held-out sirve como plantilla para montar evaluaciones comparativas entre modelos de ajedrez.
- Integración en demos y talleres: el tamaño reducido y la licencia MIT facilitan incluirlo en talleres, charlas o demos locales sin infraestructura GPU, siempre que se disponga de un Mac con Apple Silicon.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia exacta con el movimiento guardado de Stockfish | 4.939 de 10.000 posiciones held-out (49,39 %) |

El benchmark mide coincidencia exacta de movimiento con el guardado de Stockfish, con el modelo eligiendo el movimiento legal de mayor puntuación en un solo pase de forward y sin lookahead. No se han publicado resultados de benchmarks adicionales (Elo, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint Safetensors ocupa 3,66 MB y el modelo tiene 913.545 parámetros, por lo que cabe holgadamente en cualquier GPU consumer y en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (el autor lo entrenó y ejecuta en un Apple M5 Pro con MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: sí, con enorme margen, aunque la librería declarada es MLX, orientada a Apple Silicon.
- Opciones de despliegue: MLX (librería declarada en el repo), servidor local incluido (`plyformer.py serve`), CLI de predicción y benchmark. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor solo reporta el tiempo de entrenamiento (45 minutos 30 segundos para una pasada sobre 19,903,423 posiciones en un Apple M5 Pro).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de ajedrez basados en redes neuronales clásicas (como las redes de AlphaZero o Leela Chess Zero) no aparecen referenciados en la información disponible, por lo que no se ofrece comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo imita el movimiento de Stockfish sin búsqueda ni lookahead; su tasa de coincidencia exacta es del 49,39 %, por lo que no debe interpretarse como un motor de fuerza competitiva.
- No se documentan sesgos específicos, pero al entrenarse sobre el export de evaluaciones de Lichess hereda la distribución de posiciones y estilos de juego presentes en ese dataset.
- Riesgo de alucinación en el sentido de proponer movimientos subóptimos o poco naturales en posiciones fuera de la distribución de entrenamiento; no se documenta evaluación en posiciones atípicas.
- Limitaciones de contexto e idioma: el modelo no procesa lenguaje natural ni texto multilingüe; su entrada es exclusivamente una representación de posición de ajedrez.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificación siempre que se conserve el aviso de copyright y la licencia.
- Caveats para producción: el despliegue documentado depende de Python 3.12, macOS 27 y Apple Silicon con MLX; no hay soporte documentado para otras plataformas ni para servidores de inferencia estándar. El repositorio aparece con 0 descargas y 0 likes en Hugging Face, y el tamaño del repo es de 0,0 GB, lo que sugiere que el checkpoint podría no estar subido o que el repo está vacío en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/nisargkavi/PlyFormer
- Repositorio GitHub: https://github.com/nisargkavi/PlyFormer
- Demo head-to-head: https://github.com/nisargkavi/PlyFormer#head-to-head-demo
- Web del autor: https://nisargkavi.in
- Export de evaluaciones de Lichess: https://database.lichess.org/#evals
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
