# WarCollarIndustries/Nanbeige4.3-3B-Chiseled

## Resumen

Nanbeige4.3-3B-Chiseled es un ajuste fino (finetune) del modelo base Nanbeige4.3-3B, desarrollado por WarCollarIndustries y publicado bajo licencia Apache 2.0. El objetivo del ajuste es reducir el consumo excesivo de tokens del modelo base —que promedia 121.000 tokens de salida por tarea en el Artificial Analysis Intelligence Index— eliminando razonamiento redundante, bucles repetitivos y prosa innecesaria, sin sacrificar precisión.

El modelo base emplea una arquitectura Looped Transformer: pasa los estados ocultos recursivamente por las mismas 22 capas físicas dos veces, logrando una profundidad efectiva de 44 capas sin duplicar el número de parámetros. Con 4.169.800.704 parámetros totales, el modelo base obtuvo una puntuación de 15 en el Artificial Analysis Intelligence Index, liderando los modelos open-weight de menos de 20B parámetros en el momento de su evaluación.

Chiseled es relevante porque demuestra que es posible mejorar simultáneamente precisión y eficiencia: en una evaluación de cinco suites con 2.691 ítems, la precisión sube 2,63 puntos porcentuales y el consumo de tokens por respuesta correcta baja un 33,4%. El modelo está orientado a razonamiento, agentes, código y matemáticas, con soporte para inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas físicas, profundidad efectiva de 44 capas) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens (configurado con `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | FP16 (principal); GGUF Q4_K_M y Q6_K disponibles para borradores DFlash2; Q8_0 mencionado en demos |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB); GGUF para borradores de decodificación especulativa |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Looped Transformer de Nanbeige4.3-3B. Los estados ocultos atraviesan las mismas 22 capas físicas en dos pasadas recursivas, generando una profundidad efectiva de 44 capas con el coste paramétrico de 22. Esta técnica permite aumentar la capacidad de razonamiento sin incrementar el número de parámetros ni el tamaño del checkpoint.

El ajuste Chiseled se realizó sobre el modelo base como finetune, orientado a reducir el sobrepensamiento (overthinking). Según la model card, el modelo base consumía una media de 121.000 tokens de salida por tarea en el Artificial Analysis Intelligence Index; Chiseled reduce ese consumo en un 33,4% por respuesta correcta en la evaluación de cinco suites. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO durante el ajuste. El modelo soporta decodificación especulativa mediante el borrador DFlash2 de Nanbeige (método `dflash`, con 7 tokens especulativos en vLLM) y mediante borradores GGUF Q4_K_M y Q6_K en llama.cpp.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante `--reasoning-parser qwen3` en vLLM (etiquetas think).
- Generación de código: HumanEval con 92,7% de precisión en FP16.
- Matemáticas: AIME con 90,0% de precisión en FP16; MATH-500 con mejora de 13 ítems frente al base.
- Capacidades agénticas: soporte para repositorios multi-turno y tareas de terminal (Terminal-Bench ML con 94,4% en FP16).
- Seguimiento de instrucciones: IFEval con 84,0% de precisión en FP16.
- Capacidades multilingües en inglés y chino.
- Compatible con decodificación especulativa (DFlash2) para acelerar la inferencia.
- No se mencionan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Razonamiento matemático en producción: el modelo alcanza un 90% en AIME con un 10,9% menos de tokens que el base, lo que lo hace adecuado para sistemas de resolución de problemas matemáticos donde el coste por consulta importa.
- Generación de código asistida: con un 92,7% en HumanEval y un 28,6% de ahorro de tokens, puede integrarse en pipelines de autocompletado o revisión de código donde la latencia y el coste de inferencia son críticos.
- Agentes multi-turno sobre repositorios: la tasa de acierto en repositorios ML multi-turno pasa del 31,8% al 59,1% (1,86x), lo que lo hace viable para agentes que navegan y modifican código en varios pasos.
- Automatización de tareas de terminal: con un 94,4% en Terminal-Bench ML y un 16,5% menos de tokens, es adecuado para agentes que ejecutan comandos y resuelven tareas de sistema.
- Atención al cliente o asistentes conversacionales en inglés y chino: el contexto de hasta 32.768 tokens permite gestionar conversaciones multi-turno largas con historial extenso.
- Evaluación y filtrado de evidencia científica: el conjunto ML Evidence alcanza un 79,86% de precisión, útil para tareas de verificación de afirmaciones o extracción de evidencia en dominios técnicos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4,17B parámetros con cuantización GGUF disponible, puede ejecutarse en GPUs de consumo para prototipado o inferencia en edge.

## Benchmarks y rendimiento

Resultados en FP16 según la model card (comparativa base vs. Chiseled):

| Suite / Benchmark | Base | Chiseled | Delta |
|---|---:|---:|---:|
| 5-Suite Combined (2.691 ítems) | 82,65% | 85,28% | +2,63 pp |
| Fallos por límite de tokens (2.691) | 270 | 131 | -51,5% |
| Tokens medios de finalización | 2.675,7 | 1.838,5 | -31,3% |
| Tokens por respuesta correcta | 3.237,6 | 2.155,7 | -33,4% |
| Core 8-Bench (1.583) | 83,01% | 85,60% | +41 ítems |
| AIME (60) | 85,00% | 90,00% | +3 |
| GPQA Diamond 16K (198) | 71,72% | 73,23% | +3 (-20,2% TPC) |
| HumanEval (164) | 91,5% | 92,7% | -28,6% tokens |
| ARC-Challenge (319) | 94,4% | 95,9% | -40,2% tokens |
| MMLU-Pro (200) | 67,0% | 70,0% | -36,6% tokens |
| BBH (200) | 84,5% | 87,5% | -49,3% tokens |
| IFEval (200) | 75,0% | 84,0% | -28,1% tokens |
| TruthfulQA (200) | 77,0% | 76,5% | -38,1% tokens |
| ML Single-Turn Hard (102) | 45,1% | 53,9% | -21,8% tokens |
| Multi-Turn Hard ML Repos (22) | 31,8% | 59,1% | 1,86x pass rate |
| Terminal-Bench ML (18) | 88,9% | 94,4% | -16,5% tokens |
| Unseen External (1.028) | 65,37% | 66,73% | +14 |

En el subconjunto emparejado de 1.066 preguntas que ambos modelos respondieron correctamente, Chiseled usó un 34,3% menos de tokens de finalización de media. En TruthfulQA, Chiseled respondió correctamente una pregunta menos de 200. No se han publicado resultados de benchmarks del Artificial Analysis Intelligence Index específicos para la versión Chiseled en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8,4 GB solo para pesos (4,17B parámetros × 2 bytes), más overhead de KV cache y activaciones; con contexto de 32.768 tokens el requisito total supera los 12-16 GB.
- VRAM en cuantización GGUF Q8_0: aproximadamente 4,5-5 GB para pesos; Q4_K_M: aproximadamente 2,5-3 GB.
- GPU recomendadas para FP16 con contexto largo: A100 40GB, H100 80GB o RTX 4090 24GB (esta última con margen ajustado para 32K de contexto).
- GPU de consumo: cabe en RTX 4090 (24GB) en FP16 con contexto moderado; en cuantizaciones GGUF Q4_K_M o Q8_0 cabe en GPUs de 8-12 GB como RTX 3060 12GB o RTX 4070.
- Opciones de despliegue: vLLM (con `--trust-remote-code` y `--reasoning-parser qwen3`), Transformers en Python, llama.cpp con GGUF, y decodificación especulativa con DFlash2 en vLLM o borradores GGUF en llama.cpp.
- Latencia y throughput: en las demos Q8_0, Chiseled resolvió una operación aritmética en 1,33 s frente a 1,94 s del base (mediana de tres ejecuciones en caliente); en una tarea de generación SVG, Chiseled terminó en 5,92 s con 596 tokens frente a 7,19 s y 728 tokens del base. No se proporcionan cifras de throughput en tokens por segundo para FP16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Nanbeige4.3-3B-Chiseled | 4,17B | 32.768 | 85,28% en 5-Suite Combined; 90% AIME | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 4,17B | 32.768 | 82,65% en 5-Suite Combined; 85% AIME | Apache 2.0 | Hugging Face |
| Modelos open-weight <20B (referencia Artificial Analysis) | <20B | no disponible | Puntuación 15 en AA Intelligence Index (base) | variable | Hugging Face |

La información disponible no identifica modelos comparables concretos de otros desarrolladores con especificaciones detalladas; la comparativa se limita al modelo base y a la referencia genérica del Artificial Analysis Intelligence Index. No disponible para alternativas específicas como Qwen, Llama o Gemma en esta búsqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: en TruthfulQA, Chiseled obtiene 76,5% frente al 77,0% del base, una ligera regresión; el modelo puede generar afirmaciones incorrectas en dominios técnicos.
- Limitaciones de contexto o idioma: el contexto máximo documentado es de 32.768 tokens; solo se declaran inglés y chino como idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: requiere `trust_remote_code=True` por el código personalizado (`custom_code`); el rendimiento en tareas de razonamiento de un solo turno en ML Hard es del 53,9%, lo que indica margen de mejora en dominios muy técnicos; el uso de decodificación especulativa requiere modelos borrador adicionales (DFlash2) y configuración específica; la cuantización GGUF puede alterar ligeramente la precisión respecto a FP16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Borrador DFlash2 para decodificación especulativa: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Borradores GGUF DFlash2 (Q4_K_M y Q6_K): https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled-DFlash2-GGUF
- Artículo de Artificial Analysis sobre Nanbeige4.3-3B: https://artificialanalysis.ai/articles/nanbeige4-3-3b-is-the-highest-scoring-open-weights-model-under-20b-total-parameters
