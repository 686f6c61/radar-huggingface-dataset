# PROJECT-KAZAMI/KAZAMI-1B-v0.1-base-v4

## Resumen

KAZAMI-1B-v0.1-base-v4 es un modelo de lenguaje japonés de tipo base, entrenado desde cero por Project KAZAMI Developers y publicado como parte de la serie preliminar `KAZAMI-1B-Preview`. Combina dos ideas arquitectónicas poco habituales: un transformer con profundidad recurrente ("Sandwich Looped Transformer") y una tabla de memoria condicional de n-gramas al estilo Engram. El resultado es un modelo de aproximadamente 1.000 millones de parámetros totales, de los cuales solo unos 195 millones corresponden al cuerpo computacional y unos 800 millones a la tabla de n-gramas.

El modelo se inicializa desde `KAZAMI-1B-v0.1-base` y se somete a un preentrenamiento continuado sobre texto web japonés filtrado por calidad (top 29,7 % de `fineweb-2` `jpn_Jpan`), acumulando 472 millones de tokens vistos. Su relevancia actual reside en que explora una vía alternativa al escalado convencional: la profundidad recurrente permite aumentar el cómputo efectivo sin aumentar los parámetros físicos, y la tabla Engram permite descargar a RAM de CPU parte de los pesos, reduciendo el consumo de VRAM por debajo de 400 MB.

Se trata de un checkpoint base, sin ajuste por instrucciones ni formato de chat, orientado a experimentación e investigación en arquitecturas recurrentes y memorias externas para lenguas japonesas, no a despliegues de producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sandwich Looped Transformer (Prelude 2 + Core 8×R + Coda 2) con Engram Conditional Memory (tabla de n-gramas) |
| Parametros totales | 994.583.552 (~1,0B) |
| Parametros activos | No es MoE; cuerpo computacional ~194,6M + tabla Engram ~800,0M |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se documenta BF16) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, archivo único de ~1,99 GB) |

Especificaciones adicionales: `hidden_size = 1024`, `intermediate_size = 3456` (SwiGLU), atención GQA con 16 cabezas de consulta y 4 de clave/valor (`head_dim = 64`), RoPE con `theta = 10000` y QK-Norm. Tokenizador propio SentencePiece Unigram de 32.768 tokens con `byte_fallback=True` (unas 2,12 caracteres por token). El repositorio ocupa 2,0 GB.

## Arquitectura y entrenamiento

La arquitectura se divide en tres bloques. El Prelude consta de 2 capas con GQA, RoPE, QK-Norm y SwiGLU; justo después de la segunda capa se inserta la Engram Conditional Memory, formada por tablas de 2-gramas y 3-gramas con 8 cabezas cada una (16 en total, 25.000.112 filas × 32 dimensiones, ~800M parámetros), un mapa de normalización japonés (NFKC, ancho completo/medio, unificación de espacios) empaquetado como buffer interno, una compuerta de contexto α y una Conv1D causal de extensión cero inicializada (kernel=4, dilation=3). El Recurrent Core aplica 8 capas físicas con pesos compartidos que se repiten R veces, con inyección de entrada con compuerta y escalas de normalización específicas por bucle; con R=1 el modelo equivale a 12 capas efectivas, con R=2 a 20 y con R=3 a 28. El Coda añade 2 capas, RMSNorm y una cabeza LM con pesos atados a la entrada.

El entrenamiento parte de `KAZAMI-1B-v0.1-base` (210M tokens vistos) y añade 4.000 pasos con `seq_len=1024` y 65.536 tokens por paso, totalizando 472M tokens acumulados. Los datos proceden de `HuggingFaceFW/fineweb-2` (`jpn_Jpan`), con un filtrado en dos etapas (filtro determinista más un clasificador de regresión japonés ligero) que retiene el 29,7 % superior de 1,709 millones de documentos, es decir, 320 millones de tokens. El optimizador es Hybrid Muon + AdamW para el cuerpo y AdamW por fragmentos de fila para la tabla Engram residente en GPU. El modo de bucle está fijado en R=2 durante todo el entrenamiento.

## Capacidades

- Generación de texto en japonés: continuación de texto libre, finalización de párrafos y generación condicionada por un prompt.
- Modelado de lenguaje puro (checkpoint base): no está ajustado para seguir instrucciones ni para formato conversacional.
- Razonamiento latente mediante profundidad recurrente: el parámetro `num_loops` permite ejecutar el Core con R=1, 2 o 3, aunque el entrenamiento se fijó en R=2.
- Memoria de n-gramas condicional: recuperación de patrones léxicos y de secuencias cortas (2-gramas y 3-gramas) mediante la tabla Engram, con normalización interna de texto japonés.
- Capacidad de descarga de la tabla Engram a RAM de CPU (`engram_offload_to_cpu=True`), lo que permite inferencia en GPU con menos de 400 MB de VRAM.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito con etiquetas think en este checkpoint.
- Capacidades multilingües: limitadas al japonés; no se documenta soporte de otros idiomas.

## Casos de uso

- Investigación en profundidad recurrente: el modelo permite estudiar cómo varía la perplejidad al ejecutar el Core con R=1, 2 o 3 sobre el mismo checkpoint, gracias a los pesos compartidos y a las escalas de normalización por bucle.
- Estudio de memorias externas tipo Engram: sirve para analizar el efecto de una tabla de n-gramas de 800M parámetros sobre la perplejidad en japonés y para experimentar con la descarga a CPU de esa tabla.
- Evaluación de modelos japoneses de escala 1B: como base de comparación para pruebas de gramática (pares mínimos) y de perplejidad sobre corpus web japonés filtrado.
- Prototipado de generación de texto japonés en hardware limitado: con `engram_offload_to_cpu=True` puede ejecutarse en GPUs de consumo con poca VRAM, útil para demos y pruebas de concepto.
- Punto de partida para ajuste fino supervisado en tareas japonesas concretas (clasificación, resumen, extracción), dado que es un checkpoint base con licencia Apache 2.0.
- Experimentación con tokenizadores japoneses: su SentencePiece Unigram de 32.768 tokens con `byte_fallback` permite estudiar la relación entre tokenización y rendimiento en texto japonés.
- Reproducción de pipelines de filtrado de datos: el modelo documenta el proceso de selección de calidad sobre `fineweb-2`, reutilizable como referencia metodológica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad de validación (`public_v3` 32b) | 40,54 (BPC 2,5505); -24,4 % frente a `v0.1-base` (53,65) |
| Perplejidad de validación (`public_v4` val) | 42,81 (BPC 2,6497) |
| Perplejidad de validación (`public_v5` simétrico, `seq=512`) | 55,52 (BPC 2,9398) |
| Escalado por bucle (`public_v3` 32b) | R=1: 194,09 → R=2: 40,54 (-79,1 %) → R=3 (extrapolación): 51,67 |
| Pares mínimos gramaticales japoneses (12 preguntas) | 11/12 (91,7 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16 completa: aproximadamente 2,0 GB.
- VRAM en modo de descarga Engram (`engram_offload_to_cpu=True`): menos de 400 MB, más unos 1,6 GB de RAM de host.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el modo completo (por ejemplo, RTX 3050, RTX 4060, RTX 4090); para el modo descargado basta una GPU con menos de 400 MB libres, aunque el rendimiento dependerá del ancho de banda de la CPU y de la PCIe.
- Cabe en GPU de consumo: sí, en todas las RTX modernas e incluso en iGPU con suficiente RAM de sistema en modo descargado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere torch, transformers, safetensors y sentencepiece); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| KAZAMI-1B-v0.1-base-v4 | ~1,0B (195M cuerpo + 800M Engram) | 2.048 | Japonés | Apache 2.0 | Profundidad recurrente R=2, tabla de n-gramas, checkpoint base |
| KAZAMI-1B-v0.1-base | ~1,0B | 2.048 | Japonés | Apache 2.0 | Etapa previa, 210M tokens, PPL 53,65 |
| KAZAMI-1B-v0.2-base | ~1,0B | 2.048 | Japonés | Apache 2.0 | Etapa posterior, 1,16B tokens, bucles múltiples R=1,2,3 |
| KAZAMI-1B-v0.2-chat | ~1,0B | 2.048 | Japonés | Apache 2.0 | Variante de chat recomendada por el autor |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Modelo en fase de vista previa (`KAZAMI-1B-Preview`) con margen de mejora reconocido por el autor; los modelos mejorados podrían publicarse bajo otra serie.
- Riesgo de alucinación y de inexactitud factual: el autor desaconseja su uso en decisiones médicas, legales, financieras o de seguridad.
- Checkpoint base sin ajuste conversacional: no responde a instrucciones ni mantiene formato de diálogo.
- Entrenado con bucle fijo R=2; ejecutar con R=1 degrada notablemente la precisión (perplejidad 194,09 frente a 40,54). Debe usarse `num_loops=2`.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo japonés: no se documenta soporte de castellano ni de otros idiomas.
- Sesgos: al entrenarse sobre texto web japonés filtrado, puede reflejar sesgos presentes en esa fuente; no se documentan análisis de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el autor incluye una política de protección de nombre y atribución de datos que conviene revisar antes de redistribuir.
- No se documentan cuantizaciones GGUF ni soporte en motores de inferencia de alto rendimiento, lo que limita su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.1-base-v4
- Modelo base: https://huggingface.co/PROJECT-KAZAMI/KAZAMI-1B-v0.1-base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Referencia arXiv 2502.05171: https://arxiv.org/abs/2502.05171
- Referencia arXiv 2601.07372: https://arxiv.org/abs/2601.07372
- Referencia arXiv 2502.16982: https://arxiv.org/abs/2502.16982
- Referencia arXiv 2305.13245: https://arxiv.org/abs/2305.13245
- Referencia arXiv 2104.09864: https://arxiv.org/abs/2104.09864
- Referencia arXiv 2010.04245: https://arxiv.org/abs/2010.04245
- Referencia arXiv 2002.05202: https://arxiv.org/abs/2002.05202
- Referencia arXiv 1910.07467: https://arxiv.org/abs/1910.07467
- Referencia arXiv 1808.06226: https://arxiv.org/abs/1808.06226
