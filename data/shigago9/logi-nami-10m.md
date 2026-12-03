# ShigaGo9/logi-nami-10M

## Resumen

Logi-Nami es un modelo de lenguaje decoder-only de aproximadamente 10 millones de parámetros, desarrollado por ShigaGo9 como parte del proyecto de clase MSML610 (Advanced Machine Learning, University of Maryland, otoño de 2026) titulado "Small Language Models for Math and Logic". El modelo está entrenado desde cero con el objetivo específico de resolver problemas matemáticos de enunciado (math word problems) y razonamiento lógico, un dominio donde los modelos pequeños suelen fallar por falta de capacidad de cómputo y de datos especializados.

La arquitectura sigue el estilo Qwen2 (RMSNorm, RoPE, SwiGLU, atención con query agrupadas, sesgo QKV y embeddings atados), con 320 dimensiones ocultas, 8 capas, 5 cabezas de atención (1 para clave/valor) y una FFN de 1.040 dimensiones. El contexto es de 2.048 tokens y el tokenizador es un BPE de 32k con dígitos individuales, lo que facilita el razonamiento aritmético paso a paso.

Su relevancia radica en que demuestra que un modelo de escala muy reducida, entrenado con un pipeline cuidadoso (pretraining sobre datos matemáticos abiertos, SFT con correcciones dirigidas, rejection-sampling fine-tuning y GRPO con recompensas de coincidencia exacta), puede superar a modelos mucho mayores en tareas de lógica formal como ProofWriter, aunque queda lejos en matemáticas de nivel escolar como GSM8K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RMSNorm, RoPE, SwiGLU, GQA, QKV bias, tied embeddings) |
| Parámetros totales | 20.446.464 (≈20M reales; la model card indica ~10M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con 320 dimensiones ocultas, 5 cabezas de atención (1 cabeza KV, es decir, GQA con ratio 5:1), FFN de 1.040 dimensiones y embeddings atados entre entrada y salida. Usa RMSNorm, RoPE para posiciones, SwiGLU como activación y sesgo en las proyecciones QKV, siguiendo la receta de Qwen2. El tokenizador es un BPE de 32.000 tokens con dígitos individuales, lo que evita que los números se fragmenten en subtokens y facilita el cálculo paso a paso.

El entrenamiento consta de cuatro etapas: (1) pretraining sobre 1.000 millones de tokens, con aproximadamente un 90% de datos matemáticos abiertos (FineMath, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K, ProofWriter) y un 10% de problemas sintéticos de aritmética y lógica paso a paso; (2) SFT con correcciones dirigidas a fallos observados (respuestas "unknown" en ProofWriter y pérdida de seguimiento de la expresión restante en aritmética larga); (3) rejection-sampling fine-tuning (RFT); y (4) GRPO con recompensas de coincidencia exacta. La model card reporta que el SFT con correcciones fue el salto más grande en ProofWriter (de 2,7 a 55,5 en depth-5), mientras que GRPO aportó la mayor mejora en GSM8K (+4,8 puntos sobre RFT).

## Capacidades

- Generación de texto especializada en problemas matemáticos de enunciado, con solución paso a paso y respuesta final en formato `#### <respuesta>`.
- Razonamiento lógico formal sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Aritmética de varios pasos (hasta 8 pasos en los datos sintéticos de evaluación).
- Razonamiento multi-paso con formato de solución trabajada.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de modo thinking explícito.
- No dispone de visión ni audio.

## Casos de uso

- Tutoría automática de matemáticas de primaria: el modelo puede recibir un enunciado y devolver una solución paso a paso con la respuesta final delimitada por `####`, lo que permite integrarlo en una interfaz educativa que extraiga y valide la respuesta de forma programática.
- Verificación de razonamiento lógico en entornos controlados: con el formato `Premises`/`Question`, puede responder consultas de lógica proposicional y de profundidad 5, útil para sistemas de validación de reglas de negocio expresadas formalmente.
- Generación de datos sintéticos de entrenamiento: dado su bajo coste de inferencia, puede producir soluciones aritméticas y lógicas paso a paso para aumentar datasets de modelos mayores, filtrando después por coincidencia exacta.
- Evaluación comparativa de pipelines de entrenamiento: al ser un modelo de escala mínima con receta reproducible, sirve como banco de pruebas para estudiar el efecto de SFT, RFT y GRPO antes de escalar a modelos mayores.
- Clasificación de enunciados matemáticos por dificultad: su capacidad de generar soluciones permite medir la longitud y el número de pasos necesarios, lo que puede usarse para etiquetar problemas por complejidad.
- Prototipado educativo en hardware muy limitado: con 20M parámetros reales, puede ejecutarse en CPU o en GPU de gama baja para demostraciones docentes de razonamiento simbólico sin infraestructura dedicada.
- Investigación sobre razonamiento formal en modelos pequeños: su rendimiento en ProofWriter depth-5 (58,0% greedy) lo hace adecuado para estudiar cómo emergen capacidades lógicas con pocos parámetros y datos especializados.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión en %, decodificación greedy salvo indicación):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 17,3 | 18,1 | 30,5 |
| SVAMP (300) | 30,3 | 31,7 | 45,7 |
| MATH-500 (500, 1.024 tokens) | 3,2 | 2,8 | 13,6 |
| ProofWriter depth-5 (2.100) | 58,0 | 59,3 | 86,0 |
| Aritmética sintética, 1-4 pasos | 68,8 | 67,5 | 76,0 |
| Aritmética sintética, 5-8 pasos | 15,8 | 20,5 | 29,0 |
| Lógica sintética en inglés | 77,8 | 82,0 | 95,5 |

Evolución por etapa de entrenamiento (greedy, %):

| Benchmark | Pretrained | SFT + fixes | RFT | GRPO (publicado) |
|---|---|---|---|---|
| GSM8K | 13,4 | 11,0 | 12,4 | 17,3 |
| SVAMP | 23,3 | 22,3 | 24,0 | 30,3 |
| MATH-500 | 0,8 | 1,2 | 2,8 | 3,2 |
| ProofWriter depth-5 | 2,7 | 55,5 | 58,3 | 58,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (20,4M parámetros × 4 bytes ≈ 82 MB), y aproximadamente 40-50 MB en fp16/bf16. Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o una GTX 1650 son igualmente válidas para este tamaño.
- Cabe en GPU consumer: sí, en todas las GPU modernas e integradas; también en Raspberry Pi y entornos CPU-only.
- Opciones de despliegue: transformers (requiere `transformers >= 5.0` según la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte explícito de llama.cpp, Ollama o vLLM, aunque al ser safetensors estándar podría convertirse a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera latencia de milisegundos por token en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

Comparativa publicada en la model card (precisión greedy en %, medida con el scorer del proyecto; los modelos abiertos recibieron ejemplos trabajados en el formato de respuesta):

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | Apache-2.0 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | Apache-2.0 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | Apache-2.0 |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 | Apache-2.0 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | Apache-2.0 |
| Logi-Nami (este modelo) | ~20M reales | 17,3 | 30,3 | 58,0 | CC-BY-4.0 |

Logi-Nami supera a SmolLM2-135M y SmolLM2-360M en ProofWriter depth-5 (58,0 frente a 17,2 y 27,2) y queda por debajo de Qwen2.5-0.5B en GSM8K y SVAMP, aunque por encima en ProofWriter. La model card advierte que ProofWriter favorece a los modelos Logi porque fueron fine-tuneados sobre su split de entrenamiento, mientras que los modelos abiertos solo vieron 6 ejemplos.

## Limitaciones y advertencias

- Rendimiento bajo en matemáticas de nivel escolar: 17,3% en GSM8K y 3,2% en MATH-500, insuficiente para uso en producción como resolutor matemático general.
- Sesgo de dominio: entrenado casi exclusivamente con datos matemáticos y lógicos en inglés; su comportamiento fuera de ese dominio no está evaluado y probablemente sea pobre.
- Riesgo de alucinación en pasos intermedios: aunque el formato `#### <respuesta>` permite extraer la respuesta, los pasos de la solución pueden contener errores de cálculo o de bookkeeping.
- Limitación de idioma: solo inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Contexto corto: 2.048 tokens, insuficiente para problemas con enunciados largos o cadenas de razonamiento extensas.
- Dependencia de versión: requiere `transformers >= 5.0`, lo que puede limitar la compatibilidad con entornos con versiones anteriores.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan garantías ni soporte.
- Origen académico: es un checkpoint de proyecto de clase, sin garantías de mantenimiento ni de robustez en producción.
- Discrepancia de tamaño: la model card indica ~10M parámetros, pero el recuento real de safetensors es de 20.446.464 parámetros; conviene verificar el tamaño efectivo antes de planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-nami-10M
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
