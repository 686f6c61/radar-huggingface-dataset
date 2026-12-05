# OscarSantosMu/chess-qwen2.5-3b-legal-20k-csft-8ep

## Resumen

chess-qwen2.5-3b-legal-20k-csft-8ep es un adaptador LoRA de investigación (PEFT) construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario OscarSantosMu. El adaptador está especializado en una tarea concreta y acotada: la selección de jugadas de ajedrez en formato UCI a partir de una posición dada, entrenado sobre un conjunto de datos derivado de Lichess (chess-move-selection-lichess) con aproximadamente 20.000 ejemplos y 8 épocas de fine-tuning supervisado conversacional (CSFT).

El modelo no incluye los pesos base: el repositorio contiene únicamente los pesos del adaptador (0,1 GB). Su relevancia es estrictamente de investigación: explora hasta qué punto un LLM de 3.000 millones de parámetros puede aprender a generar jugadas legales y razonables en ajedrez mediante ajuste fino ligero. Los resultados reportados son modestos pero informativos: alrededor del 10,5 % de coincidencia exacta en el conjunto held-out (es decir, acierta la jugada de referencia en uno de cada diez casos) y un 100 % de legalidad formal en las jugadas generadas.

La arquitectura subyacente es la de Qwen2.5-3B-Instruct (transformer decoder-only denso), y el adaptador se distribuye en formato safetensors compatible con la librería PEFT. La licencia es qwen-research, lo que restringe el uso a investigación y evaluación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-3B-Instruct) + adaptador LoRA (PEFT) |
| Parámetros totales | 3.000 millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del despliegue del modelo base) |
| Idiomas soportados | No disponible (la tarea es generación de jugadas UCI, no lenguaje natural multilingüe) |
| Licencia | qwen-research (uso no comercial o de evaluación; uso comercial requiere permiso separado) |
| Formato de pesos | safetensors (adaptador LoRA); los pesos base no se incluyen |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con la librería PEFT, lo que permite entrenar un subconjunto reducido de parámetros manteniendo congelados los pesos base. El entrenamiento es de tipo CSFT (fine-tuning supervisado conversacional) sobre un dataset de selección de jugadas de Lichess, con 20.000 ejemplos y 8 épocas, según indica el nombre del modelo.

Se publican tres semillas (42, 43 y 44) con resultados muy consistentes: la coincidencia exacta en desarrollo es de 11,80 % ± 0,09 pp y en held-out de 10,50 % ± 0,15 pp, lo que sugiere un entrenamiento estable y reproducible. La legalidad de las jugadas generadas es del 100 % en todos los seeds, y la validez en formato UCI también del 100 %. La evaluación independiente con Stockfish 19 (búsqueda en raíz, 10.000 nodos) reporta una métrica quality_all de 0,7162 (n=2000) y una pérdida media en centipeones de 386,6 (n=1831) para el seed 42. No se documenta el uso de RLHF ni DPO; el procedimiento es supervisado.

## Capacidades

- Generación de jugadas de ajedrez en notación UCI a partir de una posición dada, con legalidad formal garantizada (100 % en held-out).
- Coincidencia con la jugada de referencia en aproximadamente el 10,5 % de los casos en held-out (selección de jugada óptima limitada).
- Formato de salida UCI consistente (100 % de validez en held-out).
- Fine-tuning conversacional: el adaptador espera el prompt de tarea original y el tokenizador del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no evaluadas ni documentadas para esta tarea.

## Casos de uso

- Investigación en razonamiento de LLMs sobre dominios estructurados: el adaptador sirve como punto de partida para estudiar si modelos de 3B pueden aprender reglas de un juego de tablero mediante ajuste fino ligero, comparando la coincidencia exacta entre semillas.
- Generación de candidatos de jugada para pipelines de análisis: dado que garantiza legalidad formal en el 100 % de los casos, puede usarse como generador de jugadas legales que luego un motor (Stockfish) filtre o puntúe.
- Evaluación comparativa de métodos de fine-tuning: al publicar tres semillas con métricas y SHA-256 de pesos, es útil como referencia reproducible en estudios de estabilidad de LoRA.
- Prototipado de asistentes de ajedrez con verificación posterior: el adaptador propone una jugada y un motor valida optimalidad, aprovechando la alta tasa de legalidad para reducir errores de formato.
- Docencia e investigación educativa: permite ilustrar las diferencias entre legalidad sintáctica (100 %) y calidad estratégica (10,5 % de coincidencia exacta) en la evaluación de modelos generativos.
- Análisis de pérdida en centipeones: la métrica de pérdida media (386,6 CP) permite cuantificar la brecha entre la jugada del modelo y la de referencia, útil en estudios de calidad de decisión.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match desarrollo | Exact match held-out | Legalidad held-out | UCI held-out | Stockfish quality_all | Pérdida media (CP) |
|---|---:|---:|---:|---:|---:|---:|---:|
| e045 | 42 | 11,75 % | 10,65 % | 100,00 % | 100,00 % | 0,7162 (n=2000) | 386,6 (n=1831) |
| e045 | 43 | 11,75 % | 10,50 % | 100,00 % | 100,00 % | no disponible | no disponible |
| e045 | 44 | 11,90 % | 10,35 % | 100,00 % | 100,00 % | no disponible | no disponible |

Media ± desviación típica muestral en desarrollo: 11,80 % ± 0,09 pp. Media ± desviación típica muestral en held-out: 10,50 % ± 0,15 pp. Las métricas de Stockfish son evaluaciones independientes de búsqueda en raíz de una sola jugada (Stockfish 19, 10.000 nodos), no fuerza de juego completa ni Elo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,1 GB; el modelo base Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits puede reducirse a unos 2-3 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: A100 o H100 para despliegues de investigación a escala; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16, y en tarjetas con 4-6 GB usando cuantización del modelo base.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base con Transformers; el modelo base puede servirse con vLLM, TGI o llama.cpp (este último requiere convertir el modelo fusionado a GGUF). El adaptador debe fusionarse o cargarse con PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-3b-legal-20k-csft-8ep | 3B (base) + LoRA | no disponible | Selección de jugada UCI | qwen-research (no comercial) | Hugging Face (adaptador) |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | Generación de texto general | qwen-research | Hugging Face |
| Motores de ajedrez clásicos (p. ej. Stockfish) | No aplica (motor) | No aplica | Juego y análisis de ajedrez | GPL | Amplia |

No se dispone de datos de benchmarks comparativos con otros adaptadores de ajedrez en la información proporcionada. La comparación con Stockfish no es equivalente: este adaptador es un modelo generativo de lenguaje, no un motor de búsqueda, y su fuerza de juego no está establecida.

## Limitaciones y advertencias

- La legalidad y la optimalidad de las jugadas no están garantizadas, pese al 100 % de legalidad formal reportado en held-out.
- La coincidencia exacta con la jugada de referencia es baja (10,5 % en held-out), lo que limita su uso como selector de jugada fiable.
- La métrica de calidad con Stockfish es un proxy limitado de búsqueda en raíz; no establece Elo ni fuerza de juego en partida completa.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y de mate.
- Licencia qwen-research: uso no comercial o de evaluación únicamente; el uso comercial requiere permiso separado.
- Los pesos base no se incluyen; es necesario descargar Qwen/Qwen2.5-3B-Instruct por separado y respetar sus términos.
- No se documentan sesgos, comportamiento multilingüe ni robustez fuera del dominio de ajedrez.
- Riesgo de alucinación en posiciones fuera de distribución del dataset de Lichess.
- Es un artefacto de investigación modificado, no una versión oficial de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-3b-legal-20k-csft-8ep
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset (cuando se publique): https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
