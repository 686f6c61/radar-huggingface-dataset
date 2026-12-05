# OscarSantosMu/chess-qwen2.5-3b-legal-20k-grpo-binary

## Resumen

`chess-qwen2.5-3b-legal-20k-grpo-binary` es un adaptador LoRA de investigación publicado por OscarSantosMu sobre el modelo base Qwen/Qwen2.5-3B-Instruct. El adaptador se ha entrenado para la tarea concreta de seleccionar movimientos legales de ajedrez en notación UCI a partir de una posición dada, empleando un pipeline de ajuste supervisado seguido de optimización con GRPO (Group Relative Policy Optimization) sobre un conjunto de aproximadamente 20.000 ejemplos derivados de Lichess. No se distribuyen los pesos completos: el repositorio contiene únicamente los pesos del adaptador PEFT (0,1 GB) y el modelo base debe descargarse por separado.

La relevancia del artefacto es metodológica más que de rendimiento: documenta de forma explícita la separación entre evaluación de desarrollo y evaluación held-out, reporta tres semillas independientes con desviación estándar y evalúa la calidad de los movimientos con Stockfish 19 como métrica externa. El resultado principal es una tasa de legalidad del 100 % en held-out, pero un exact match frente al movimiento de referencia de solo el 12,87 % de media, lo que sitúa al modelo lejos de un motor de ajedrez funcional y lo enmarca como un experimento de investigación sobre razonamiento estructurado y restricciones de validez.

El contexto de este tipo de adaptadores es el creciente interés por usar modelos de lenguaje como políticas de decisión en dominios con reglas formales (ajedrez, verificación de código, planificación). El adaptador demuestra que es posible forzar la legalidad sintáctica de la salida casi por completo, pero también evidencia la brecha entre validez formal y calidad estratégica, un caveat importante para cualquiera que considere integrar LLM en pipelines de decisión con verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA no reporta recuento propio en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (uso no comercial o de evaluación; uso comercial requiere permiso separado) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); pesos base no incluidos |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El autor no detalla en la model card la configuración del LoRA (rango, alpha, módulos objetivo) ni la composición exacta del dataset de entrenamiento más allá de la referencia al dataset `chess-move-selection-lichess` y del identificador "20k" en el nombre del repositorio, que sugiere unos 20.000 ejemplos. El pipeline combina un ajuste supervisado inicial con una fase de GRPO con recompensa binaria (de ahí "grpo-binary"), presumiblemente premiando la legalidad y el acierto del movimiento frente a la referencia.

La contribución técnica más destacable es el protocolo de evaluación: tres semillas (42, 43, 44) con resultados de desarrollo y held-out separados, cálculo de media y desviación estándar muestral, y evaluación de calidad con Stockfish 19 a 10.000 nodos como búsqueda de raíz de un solo movimiento. El autor advierte explícitamente de que esta métrica no establece Elo ni fuerza de juego en partida completa, y de que las estadísticas de centipeones condicionales excluyen predicciones ilegales y de mate. Cada carpeta de adaptador incluye un `results.json` con registros de evaluación y el SHA-256 de los pesos.

## Capacidades

- Generación de movimientos de ajedrez en notación UCI a partir de una posición, con prompt de tarea específico.
- Legalidad de movimiento: 100 % en held-out en las tres semillas reportadas.
- Validez de notación UCI: 100 % en held-out.
- Ajuste fino específico de tarea sobre un modelo instruct generalista, lo que conserva las capacidades conversacionales del base pero no las garantiza tras el adaptador.
- Soporte de tool calling, agentes, visión o audio: no disponible (no se documenta y el modelo base es texto).
- Capacidades multilingües: no disponible.
- Modo de razonamiento o "thinking mode": no disponible.

## Casos de uso

- Investigación sobre razonamiento estructurado: usar el adaptador como caso de estudio de cómo el ajuste con recompensa binaria puede llevar la validez sintáctica al 100 % mientras la precisión semántica se queda en torno al 13 %; útil para papers sobre verificación y restricciones en LLM.
- Evaluación de pipelines GRPO: el repositorio incluye tres semillas con desviación estándar, lo que permite reproducir y comparar configuraciones de RL con recompensa binaria en un dominio con reglas verificables.
- Generación de candidatos legales en herramientas de análisis: el adaptador puede actuar como generador de movimientos legales que un motor posterior filtre y puntúe, aprovechando su tasa de legalidad del 100 % como capa de saneamiento.
- Benchmark de verificación formal: servir de baseline para medir cuánto mejora un verificador externo (por ejemplo, python-chess) la calidad efectiva de un LLM en ajedrez.
- Estudio de calibración y alucinación en dominios con reglas: comparar la distribución de errores del adaptador con la del modelo base para analizar cómo el ajuste modifica los modos de fallo.
- Docencia y divulgación: ejemplo reproducible de fine-tuning PEFT con evaluación held-out rigurosa para cursos de ML aplicado.

## Benchmarks y rendimiento

| Metrica | Semilla 42 | Semilla 43 | Semilla 44 | Media ± SD |
|---|---:|---:|---:|---:|
| Exact match en desarrollo | 14,10 % | 14,00 % | 13,00 % | 13,70 % ± 0,61 pp |
| Exact match en held-out | 13,10 % | 13,00 % | 12,50 % | 12,87 % ± 0,32 pp |
| Legalidad en held-out | 100,00 % | 100,00 % | 100,00 % | 100,00 % |
| UCI válido en held-out | 100,00 % | 100,00 % | 100,00 % | 100,00 % |
| Calidad Stockfish (quality_all) | 0,7466 (n=2000) | — | — | no disponible |
| Pérdida media en centipeones (legales finitos) | 335,0 (n=1831) | — | — | no disponible |

Las métricas de Stockfish corresponden a búsqueda de raíz de un solo movimiento con Stockfish 19 a 10.000 nodos y no constituyen una estimación de Elo ni de fuerza en partida completa. Los valores ausentes indican que ese endpoint no fue evaluado con motor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa 0,1 GB; el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB, y en cuantización de 4 bits en torno a 2-3 GB (estimación estándar para un modelo de 3B; la model card no publica cifras propias).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 del base; RTX 3060/4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas para un 3B.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en fp16, y en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; vLLM, TGI o llama.cpp/Ollama para el modelo base fusionado con el adaptador (el autor solo documenta la carga vía PEFT con `hf download` y el tokenizer y prompt originales).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Exact match held-out | Licencia |
|---|---|---:|---|---:|---|
| chess-qwen2.5-3b-legal-20k-grpo-binary | 3B + LoRA | no disponible | Movimiento legal UCI | 12,87 % (media 3 semillas) | qwen-research (no comercial) |
| Qwen2.5-3B-Instruct (base sin adaptador) | 3B | no disponible en esta ficha | Instrucción general | no disponible | qwen-research |
| Motores de ajedrez clásicos (Stockfish) | n/a | n/a | Juego completo | n/a | GPL |

No se dispone en la información proporcionada de otros adaptadores de ajedrez comparables con métricas publicadas, por lo que la comparativa cuantitativa frente a alternativas de la misma categoría queda como no disponible. La comparación relevante es cualitativa: el adaptador ofrece legalidad del 100 % pero una precisión de movimiento muy inferior a la de un motor dedicado, y su licencia restringe el uso comercial.

## Limitaciones y advertencias

- El exact match held-out es bajo (12,87 % de media): el modelo rara vez coincide con el movimiento de referencia, y la legalidad del 100 % no implica calidad estratégica.
- La pérdida media en centipeones de 335,0 sobre movimientos legales finitos indica que, cuando acierta la legalidad, la calidad media sigue siendo débil frente a un motor.
- La métrica de Stockfish es una búsqueda de raíz de un solo movimiento y no establece Elo ni fuerza en partida completa; el autor lo advierte explícitamente.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y de mate, lo que sesga la muestra (n=1831 frente a n=2000).
- Licencia qwen-research: uso no comercial o de evaluación únicamente; el uso comercial requiere permiso separado del autor y del upstream.
- Los pesos base no se incluyen; hay que descargar Qwen2.5-3B-Instruct por separado y respetar su licencia.
- El adaptador es un artefacto de investigación modificado, no una release oficial de Qwen; el autor lo declara así.
- Riesgo de alucinación y de generalización limitada: la evaluación se limita a la tarea y al prompt originales, y no se documentan sesgos ni cobertura multilingüe.
- Solo hay evaluación con motor para la semilla 42; las semillas 43 y 44 no tienen métricas de Stockfish.
- El repositorio tiene 4 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-3b-legal-20k-grpo-binary
- Dataset referenciado: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
