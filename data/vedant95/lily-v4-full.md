# vedant95/lily-v4-full

## Resumen

Lily v4-full (Candidate Net) es una red neuronal experimental para el motor de ajedrez LiNN, desarrollada por vedant95. No es un modelo de lenguaje generalista: es una red tipo transformer de 2.752.620 parámetros exportados en formato INT8 propietario (`PAWN2`) que evalúa posiciones de ajedrez sin búsqueda explícita (*searchless chess*), combinable con MCTS en el motor. La arquitectura declarada es dim 192, 8 capas y 6 cabezas de atención, con un factor MLP de 1,5.

El modelo se presenta como candidato experimental, no como red predeterminada de UCI: Lily v2 sigue siendo la campeona hasta que se superen las pruebas de juego en «Mode C». Según las métricas del propio autor, la red mejora ligeramente a v2 en varias compuertas de búsqueda y evaluación, pero el enfrentamiento directo sin búsqueda está empatado dentro del ruido estadístico a 100 partidas.

Su relevancia es acotada: interesa a desarrolladores de motores de ajedrez que quieran probar arquitecturas transformer pequeñas con cuantización INT8 y evaluación searchless, no a quienes busquen un modelo de propósito general. El repositorio de Hugging Face aparece con 0 descargas, 0 likes y tamaño de 0,0 GB, lo que sugiere que los pesos no están realmente alojados o que la ficha es un esqueleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (dim 192, 8 capas, 6 cabezas, factor MLP 1,5) |
| Parametros totales | 2.752.620 (exportados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (formato propietario PAWN2, Stage-1) |
| Idiomas soportados | inglés (etiqueta de la model card; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `lily_v4.bin` (binario propietario PAWN2, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La red es un transformer de 8 capas con dimensión 192 y 6 cabezas de atención, con MLP de factor 1,5. El autor la describe como una red «searchless»: produce una evaluación de posición que el motor LiNN puede usar directamente o integrar en una búsqueda MCTS. El checkpoint exportado corresponde a un EMA de la cola de cooldown, entrenado sobre una ejecución principal de 250 millones de posiciones más una cola de 10 millones con tasa de aprendizaje descendente hasta cero, fechada el 14 y 15 de diciembre de 2026.

La exportación es Stage-1 a INT8 en el formato `PAWN2`, propio del proyecto LiNN. No se detallan en la información disponible el dataset exacto, la composición de posiciones, ni si hubo fases de ajuste con RL o DPO. El repositorio incluye un `PROVENANCE.txt` con la receta de entrenamiento y las compuertas de validación, y un `SHA256SUMS` con el hash del archivo de pesos.

## Capacidades

- Evaluación de posiciones de ajedrez sin búsqueda explícita (searchless evaluation).
- Integración con búsqueda MCTS dentro del motor LiNN.
- Inferencia en INT8 con el formato propietario PAWN2.
- Uso como red candidata en pruebas de juego del motor (Mode C).
- No procesa lenguaje natural, código ni tareas de visión.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidades multilingües: no aplica; la etiqueta `en` de la ficha no refleja procesamiento de texto.

## Casos de uso

- Evaluación de posiciones en un motor de ajedrez propio: la red sustituye o complementa a la función de evaluación clásica dentro de LiNN, aprovechando su salida searchless para reducir el coste de búsqueda por nodo.
- Experimentación con arquitecturas transformer pequeñas en ajedrez: con 2,75 millones de parámetros y 8 capas, sirve como banco de pruebas para comparar transformers compactos frente a redes convolucionales o evaluaciones heurísticas.
- Pruebas de cuantización INT8 en motores de juego: el formato PAWN2 y la exportación Stage-1 permiten medir el impacto de la cuantización en fuerza de juego y latencia frente a pesos en mayor precisión.
- Integración en pipelines de MCTS: al combinarse con búsqueda en árbol, la red puede usarse como política y valor en motores que exploran variantes, siempre que se validen las compuertas de juego pendientes.
- Investigación sobre evaluación searchless: el modelo permite reproducir las métricas del autor (full-10k, puzzles-1000, hard-misses263, SF-ladder MLE) y comparar contra Lily v2 y v3.
- Validación de motores UCI en Rust: el flujo de compilación con `cargo build --release --bin uci` y la carga del binario permiten probar la red en un motor UCI real sin dependencias de Python.
- Reproducibilidad de experimentos: el hash SHA-256 y el `PROVENANCE.txt` facilitan verificar que los pesos y la receta coinciden con los resultados publicados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (compuertas en Rust, 15 de diciembre de 2026):

| Metrica | Lily v4-full | Lily v2 |
|---|---|---|
| Searchless full-10k | 81,69 % | 80,4 % |
| Mode C puzzles-1000 @400 | 981 | 978 |
| Hard-misses263 @400 | 116 | 110 |
| Searchless SF-ladder MLE | 2157 | 2150 |
| Enfrentamiento directo searchless (100 partidas) | empate dentro del ruido | — |

No se han publicado resultados de benchmarks adicionales en la información disponible. Las comparativas de Mode C contra v2 y v3 están pendientes según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,75 millones de parámetros en INT8 el peso ocupa del orden de unos pocos megabytes. No se proporciona una cifra oficial.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es suficiente, pero no hay datos publicados de latencia por hardware.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte de inferencia INT8; no se especifican modelos concretos.
- Opciones de despliegue: el motor UCI de LiNN en Rust (`cargo build --release --bin uci`), cargando el binario con `--net=nets/lily_v4.bin`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de red.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily v4-full | 2.752.620 | no disponible | 81,69 % full-10k; MLE 2157 | MIT | Hugging Face (0 descargas) |
| Lily v2 | no disponible | no disponible | 80,4 % full-10k; MLE 2150 | no disponible | Referenciada como campeona en LiNN |
| Lily v3 | no disponible | no disponible | no disponible | no disponible | Referenciada en LiNN |

No se dispone de datos suficientes para comparar con redes de ajedrez de terceros (por ejemplo, evaluaciones de Stockfish o redes tipo NNUE); la información proporcionada solo cubre las variantes Lily del proyecto LiNN.

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que no es la red predeterminada de UCI y que Lily v2 sigue siendo campeona hasta superar las compuertas de juego en Mode C.
- Enfrentamiento directo contra v2 empatado dentro del ruido a 100 partidas; la superioridad no está establecida.
- Las comparativas Mode C contra v2 y v3 están pendientes, por lo que el rendimiento en juego real no está cerrado.
- Formato de pesos propietario (`PAWN2`): no es portable a otros motores sin conversión.
- Repositorio con 0 descargas, 0 likes y tamaño de 0,0 GB: los pesos pueden no estar disponibles o la ficha puede estar incompleta.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni agentes; la etiqueta `en` no implica capacidades lingüísticas.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni mantenimiento declarado.
- Alucinación y sesgos: no aplican en el sentido habitual de modelos de lenguaje, pero la evaluación de posiciones puede ser incorrecta en posiciones fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/vedant95/lily-v4-full
- Repositorio LiNN: https://github.com/Vedant9500/LiNN
- Archivo de pesos: https://huggingface.co/vedant95/lily-v4-full/resolve/main/lily_v4.bin
