# ShigaGo9/logi-sanji-50M

## Resumen

Logi-Sanji es un modelo de lenguaje decoder-only de aproximadamente 50 millones de parámetros, desarrollado por ShigaGo9 como parte del proyecto de clase "Small Language Models for Math and Logic" del curso MSML610 (Advanced Machine Learning, University of Maryland, otoño de 2026). Su propósito es resolver problemas aritméticos verbales y razonamiento lógico formal, un dominio donde los modelos por debajo de 100M de parámetros suelen fracasar estrepitosamente. El checkpoint publicado incorpora un pipeline completo de entrenamiento: preentrenamiento desde cero, SFT con correcciones dirigidas, fine-tuning por rejection sampling (RFT) y RL con GRPO y recompensas de coincidencia exacta.

La arquitectura sigue el estilo Qwen2 (RMSNorm, RoPE, SwiGLU, grouped-query attention, sesgo en QKV y embeddings atados), con 576 dimensiones ocultas, 13 capas, 9 cabezas de atención (3 KV) y FFN de 1.728. El contexto es de 2.048 tokens y el tokenizador es un BPE de 32k con dígitos individuales, decisión relevante para el razonamiento aritmético paso a paso. El preentrenamiento consumió 2B tokens, aproximadamente el 90% de datos matemáticos abiertos y un 10% de problemas sintéticos de aritmética y lógica con pasos explícitos.

Su relevancia actual reside en que demuestra que un modelo de ~50M puede superar a alternativas de 135M y 360M en tareas de lógica formal (ProofWriter depth-5: 62,0 frente a 17,2 y 27,2) y acercarse a modelos de 0,5B en problemas aritméticos verbales cuando se entrena con datos matemáticos reales y correcciones dirigidas a fallos observados. Es un caso de estudio útil sobre recetas de entrenamiento eficientes en el régimen de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RMSNorm, RoPE, SwiGLU, GQA, sesgo QKV, embeddings atados) |
| Parametros totales | 69.218.880 (~69M reales; el autor lo denomina "~50M") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32/bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Dimensiones | 576 hidden, 13 capas, 9 cabezas (3 KV), FFN 1.728 |
| Tokenizador | BPE de 32k con dígitos individuales |
| Libreria requerida | transformers >= 5.0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con las innovaciones habituales de la familia Qwen2: normalización RMSNorm, embeddings rotatorios (RoPE), activación SwiGLU, atención con consultas agrupadas (9 cabezas de consulta y 3 de clave/valor) y sesgos en las proyecciones QKV. Los embeddings de entrada y la cabeza de salida están atados, lo que reduce el recuento de parámetros. El tokenizador BPE de 32k trata cada dígito como un token independiente, algo deliberado para tareas aritméticas.

El entrenamiento se realizó desde cero en cuatro etapas. Primero, preentrenamiento con 2B tokens compuestos por aproximadamente un 90% de datos matemáticos abiertos (FineMath, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K, ProofWriter) y un 10% de problemas sintéticos de aritmética y lógica con solución paso a paso. Después, SFT con correcciones dirigidas a dos fallos observados: la tendencia a responder "unknown" en ProofWriter y la pérdida de la expresión restante en aritmética de varios pasos. Le siguieron rejection-sampling fine-tuning (RFT) y GRPO con recompensas de coincidencia exacta. La model card reporta que el SFT apenas mejora GSM8K y que la mayor parte de la ganancia en lógica proviene de las correcciones dirigidas y del RL.

## Capacidades

- Generación de soluciones paso a paso para problemas aritméticos verbales, terminando con el formato `#### <respuesta>`.
- Razonamiento lógico formal sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Aritmética sintética de 1 a 4 pasos con precisión del 88% en greedy y de 5 a 8 pasos con 41%.
- Lógica sintética en inglés con 91,6% en greedy.
- Resolución de problemas de tipo GSM8K, SVAMP y MATH-500 (estos últimos con rendimiento bajo).
- No soporta tool calling ni function calling de forma documentada.
- No se documentan capacidades de agente ni razonamiento multi-paso más allá de la cadena de solución matemática.
- Multilingüe: no, solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Tutor de aritmética para educación primaria: el modelo genera soluciones paso a paso con el formato `#### <respuesta>`, lo que permite integrarlo en un corrector automático que valide el resultado final y muestre el desarrollo al alumno. Es adecuado por su bajo coste de inferencia y su formato de salida estructurado.
- Verificación de razonamiento lógico en pipelines de datos: dado un conjunto de premisas y reglas, el modelo responde yes/no/unknown, útil para filtrar o etiquetar automáticamente bases de conocimiento lógicas pequeñas.
- Generación de problemas sintéticos de aritmética y lógica: con su precisión del 88% en problemas de 1 a 4 pasos, puede emplearse como generador de datos de entrenamiento para modelos mayores o como aumentador de datasets educativos.
- Evaluación comparativa de recetas de entrenamiento: al ser un modelo pequeño entrenado desde cero con una receta documentada por etapas, sirve como referencia reproducible en experimentos académicos sobre SFT, RFT y GRPO.
- Prototipado en dispositivos con recursos muy limitados: con 69M de parámetros y pesos safetensors de ~0,1 GB, cabe en CPU y en GPUs integradas para demos interactivas de razonamiento matemático.
- Investigación sobre tokenización numérica: el tokenizador con dígitos individuales permite estudiar el efecto de la tokenización en el razonamiento aritmético sin el coste de entrenar modelos grandes.
- Filtrado de soluciones en bases de problemas matemáticos: el modelo puede puntuar o validar la coherencia de soluciones generadas por otros sistemas en dominios acotados (aritmética elemental y lógica proposicional).

## Benchmarks y rendimiento

Resultados de la model card (precisión en %, decodificación greedy; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 27,4 | 32,8 | 51,6 |
| SVAMP (300) | 35,3 | 44,0 | 62,0 |
| MATH-500 (500, 1.024 tokens) | 5,8 | 8,6 | 24,6 |
| ProofWriter depth-5 (2.100) | 62,0 | 63,0 | 89,7 |
| Aritmética sintética, 1-4 pasos | 88,0 | 86,5 | 92,5 |
| Aritmética sintética, 5-8 pasos | 41,0 | 43,0 | 53,5 |
| Lógica sintética en inglés | 91,6 | 91,0 | 97,0 |

Variabilidad entre semillas en GSM8K (3 semillas): pass@1 26,7 ± 0,1; majority@8 32,8 ± 0,3; pass@8 52,2 ± 0,2.

Evolución por etapas de entrenamiento (greedy, %):

| Benchmark | Pretrained | SFT + fixes | RFT | GRPO (publicado) |
|---|---|---|---|---|
| GSM8K | 26,8 | 24,9 | 25,8 | 27,4 |
| SVAMP | 35,3 | 39,0 | 42,0 | 35,3 |
| MATH-500 | 5,8 | 6,0 | 8,0 | 5,8 |
| ProofWriter depth-5 | 0,4 | 57,3 | 60,3 | 62,0 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (69M parámetros × 4 bytes ≈ 277 MB) y aproximadamente 140 MB en bf16/fp16. Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. También funciona en CPU y en GPUs integradas.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas las de gama baja y las integradas.
- Opciones de despliegue: transformers >= 5.0 (requisito explícito de la model card), text-generation-inference (el tag `text-generation-inference` está presente) y endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama, por lo que su uso en esos entornos requeriría conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, la inferencia en GPU consumer debería ser de milisegundos por token, pero no se aportan cifras medidas.

## Comparativa con modelos similares

Precisión greedy (%) medida con el scorer del proyecto; los modelos abiertos recibieron ejemplos resueltos en el formato de respuesta (8 para matemáticas, 6 para lógica):

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | no disponible en la información |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | no disponible en la información |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | no disponible en la información |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | no disponible en la información |
| Logi-Sanji (este modelo) | ~69M | 27,4 | 35,3 | 62,0 | cc-by-4.0 |

El modelo supera ampliamente a SmolLM2-135M y SmolLM2-360M en GSM8K y ProofWriter, y se acerca a Qwen2.5-0.5B en GSM8K (27,4 frente a 34,6) con una séptima parte de los parámetros. En ProofWriter depth-5 supera incluso a Qwen2.5-1.5B, aunque la model card advierte que los modelos Logi fueron fine-tuneados sobre el split de entrenamiento de ProofWriter mientras que los modelos abiertos solo vieron 6 ejemplos, por lo que la comparación en esa tarea favorece a los Logi.

## Limitaciones y advertencias

- Rendimiento muy bajo en MATH-500 (5,8% greedy), lo que lo inhabilita para matemáticas de nivel competitivo.
- GSM8K por debajo del 30% en greedy: no es fiable como solucionador autónomo de problemas verbales sin verificación externa.
- Solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para problemas largos o conversaciones multi-turno extensas.
- Riesgo de alucinación en la cadena de solución: puede producir pasos plausibles con un resultado final incorrecto, por lo que conviene validar el `#### <respuesta>` de forma programática.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero el modelo se distribuye como checkpoint de investigación de un proyecto académico, sin garantías de soporte ni mantenimiento.
- Requiere transformers >= 5.0, lo que puede complicar su integración en entornos con versiones anteriores.
- El recuento real de parámetros (69,2M) difiere de la denominación "~50M" del autor; conviene tenerlo en cuenta al planificar recursos.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-sanji-50M
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
- Curso MSML610 (University of Maryland): no disponible en la información proporcionada
- Paper o blog del proyecto: no disponible en la información proporcionada
