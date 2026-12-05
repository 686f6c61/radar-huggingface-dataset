# OscarSantosMu/chess-chessgpt-2.8b-experiments

## Resumen

`chess-chessgpt-2.8b-experiments` es una colección de adaptadores LoRA de investigación (PEFT) sobre el modelo base `Waterhorse/chessgpt-chat-v1`, un transformer de aproximadamente 2.800 millones de parámetros especializado en ajedrez. El repositorio lo publica el usuario OscarSantosMu y no contiene los pesos base, solo los adaptadores entrenados para la tarea de selección de jugadas (move selection) en notación UCI. Cada adaptador corresponde a un experimento identificado con un código (e016, e017, e022, etc.) y una semilla fija (42 en todos los casos publicados).

El objetivo declarado es la investigación reproducible sobre ajuste fino eficiente en el dominio del ajedrez: predecir la jugada correcta dado un contexto de partida. El modelo base sobre el que se apoya es un transformer decoder-only de tipo GPT con unos 2,8B de parámetros, ajustado previamente para conversación ajedrecística. Los adaptadores añaden una capa de especialización mediante LoRA, manteniendo el grueso de los pesos congelados, lo que reduce el coste de entrenamiento y el tamaño de los artefactos (el repositorio completo ocupa unos 0,5 GB).

La relevancia es acotada y de carácter experimental: no es un modelo listo para producción ni un motor de ajedrez competitivo. Su interés está en el protocolo de evaluación (exact match, legalidad de jugadas, UCI válidas y calidad medida con Stockfish) y en la comparación entre variantes de entrenamiento. Los resultados publicados muestran exact match en desarrollo de entre el 9,95% y el 24,35%, con una variante destacada (e022) que alcanza el 23,45% en held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base GPT-like); adaptadores LoRA (PEFT) |
| Parametros totales | ~2,8 mil millones (modelo base); adaptadores LoRA de tamaño reducido (repo total 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (dominio principal: notacion UCI de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo base `Waterhorse/chessgpt-chat-v1` es un transformer decoder-only de aproximadamente 2,8B de parámetros orientado a conversación y razonamiento sobre ajedrez. Sobre él se aplican adaptadores LoRA (Low-Rank Adaptation) mediante la librería PEFT, que congelan los pesos originales e introducen matrices de bajo rango entrenables. Cada carpeta `experiments/<id>/s42` contiene un adaptador independiente con su `results.json`, que incluye registros de evaluación y el SHA-256 de los pesos.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset (aunque se enlaza un dataset de selección de jugadas de Lichess), ni si se emplearon técnicas de RLHF o DPO. El protocolo de evaluación sí está descrito: se separan resultados de desarrollo y de held-out, se mide exact match (jugada predicha idéntica a la de referencia), legalidad de la jugada, validez en notación UCI y una métrica de calidad independiente calculada con Stockfish 19 a 10.000 nodos (búsqueda de raíz de una sola jugada), además de la pérdida media en centipeones sobre jugadas legales finitas.

## Capacidades

- Predicción de la siguiente jugada en ajedrez a partir de un contexto de partida, en notación UCI.
- Generación de movimientos legales en un porcentaje alto de casos (hasta 99,60% en desarrollo según el experimento e022).
- Evaluación de calidad de jugada mediante proxy con Stockfish (búsqueda de raíz limitada).
- Ajuste fino eficiente mediante LoRA, lo que permite entrenar variantes con bajo coste computacional.
- Capacidades conversacionales heredadas del modelo base `chessgpt-chat-v1` (no verificadas de forma independiente en esta ficha).
- No se documentan soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre ajuste fino eficiente en dominios especializados: usar los adaptadores como referencia para comparar configuraciones de LoRA en una tarea acotada (selección de jugada) con métricas reproducibles.
- Evaluación comparativa de checkpoints: el repositorio incluye 16 experimentos con el mismo seed y protocolo, lo que permite analizar qué variantes mejoran el exact match sin necesidad de reentrenar.
- Análisis de legalidad y validez de notación: los adaptadores con legalidad superior al 99% (e022, e016, e043) sirven para estudiar cómo el ajuste afecta a la generación de jugadas UCI válidas.
- Prototipado de asistentes de análisis ajedrecístico: integrados sobre el modelo base, pueden sugerir jugadas candidatas en un pipeline de análisis, siempre con validación externa (motor de ajedrez) antes de su uso.
- Docencia e investigación en IA aplicada al ajedrez: el conjunto de experimentos y sus métricas (exact match, legalidad, pérdida en centipeones) constituye un material didáctico sobre evaluación de modelos generativos en dominios con reglas estrictas.
- Reproducibilidad de experimentos: el SHA-256 de pesos y los `results.json` permiten verificar artefactos y replicar evaluaciones en entornos de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card (seed 42). Se muestran los experimentos con evaluación held-out completa; el resto solo tiene métricas de desarrollo.

| Experimento | Exact match desarrollo | Exact match held-out | Legalidad held-out | UCI held-out | Calidad Stockfish (quality_all) | Pérdida media en centipeones |
|---|---:|---:|---:|---:|---:|---:|
| e022 | 24,35% | 23,45% | 99,45% | 100,00% | 0,8367 (n=2000) | 189,5 (n=1831) |
| e016 | 21,35% | 19,70% | 99,10% | 100,00% | 0,8066 (n=2000) | 225,4 (n=1820) |
| e034 | 21,55% | 20,30% | 97,40% | 100,00% | 0,7902 (n=2000) | 238,1 (n=1795) |
| e026 | 20,70% | 20,55% | 92,95% | 100,00% | 0,7642 (n=2000) | 221,3 (n=1745) |

El resto de experimentos (e017, e023, e027, e029, e031, e035, e037, e038, e040, e041, e042, e043) solo dispone de exact match en desarrollo, entre el 9,95% (e037) y el 20,85% (e043), sin evaluación held-out ni métricas de motor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base (~2,8B parámetros). En FP16, en torno a 6 GB solo para pesos, más overhead de activaciones y contexto; en cuantización de 8 bits, aproximadamente 3-4 GB; en 4 bits, alrededor de 2 GB. Los adaptadores LoRA añaden una huella mínima.
- GPU recomendadas: para FP16, una RTX 3090/4090 (24 GB) o A10/A100; para cuantización 4-8 bits, una RTX 3060 (12 GB) o superior puede ser suficiente.
- Cabe en GPU de consumo: sí, especialmente con cuantización del modelo base (GGUF/AWQ/GPTQ) y carga de adaptadores PEFT.
- Opciones de despliegue: PEFT + Transformers (carga de adaptadores), llama.cpp/Ollama si se convierte el modelo base y se fusionan los adaptadores, vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| chess-chessgpt-2.8b-experiments (este) | ~2,8B (base) + LoRA | no disponible | Selección de jugada vía LoRA sobre ChessGPT | Apache 2.0 | Hugging Face (adaptadores) |
| Waterhorse/chessgpt-chat-v1 | ~2,8B | no disponible | Chat ajedrecístico (modelo base) | Apache 2.0 | Hugging Face |
| chessgpt (variantes previas del mismo autor base) | ~2,8B | no disponible | Modelos de lenguaje para ajedrez | Apache 2.0 | Hugging Face |
| Motores de ajedrez clásicos (Stockfish) | no aplica (motor) | no aplica | Búsqueda alfa-beta | GPL | Uso generalizado |

La comparación directa con modelos de propósito general no es significativa: este artefacto es un conjunto de adaptadores de investigación para una tarea concreta (predicción de jugada), no un modelo conversacional generalista. Frente a Stockfish, la diferencia es de categoría: un motor de búsqueda supera ampliamente a un modelo generativo en fuerza de juego, y la propia model card advierte que las métricas no establecen Elo ni fuerza en partida completa.

## Limitaciones y advertencias

- No es un modelo listo para producción: son adaptadores de investigación y los pesos base no se incluyen en el repositorio.
- La legalidad y la optimalidad de las jugadas no están garantizadas; el exact match held-out máximo es del 23,45%.
- La métrica de calidad con Stockfish es un proxy de búsqueda de raíz limitada (10.000 nodos, una sola jugada), no una medida de fuerza en partida completa ni de Elo.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y con valor de mate, lo que puede sesgar la comparación entre experimentos.
- Solo 4 de los 16 experimentos tienen evaluación held-out completa; el resto no debe interpretarse como rendimiento final.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingüe; el dominio es la notación UCI de ajedrez.
- Riesgo de alucinación inherente a los modelos generativos: puede producir jugadas ilegales o notación malformada, por lo que requiere validación externa.
- Licencia Apache 2.0 en el adaptador, pero la model card advierte de que no se localizó un archivo LICENSE/NOTICE independiente del modelo base en la revisión auditada; conviene revisar los términos upstream antes de uso comercial.
- Los adaptadores son artefactos de investigación modificados, no una versión oficial del modelo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OscarSantosMu/chess-chessgpt-2.8b-experiments
- Modelo base: https://huggingface.co/Waterhorse/chessgpt-chat-v1
- Dataset de selección de jugadas (Lichess): https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Librería PEFT: https://github.com/huggingface/peft
- Paper de LoRA: https://arxiv.org/abs/2106.09685
