# ShigaGo9/logi-robin-119M

## Resumen

Logi-Robin es un modelo de lenguaje causal (decoder-only) de aproximadamente 119M parámetros entrenado desde cero por Gokulakannan Sakthivel y Basil Varghese en la Universidad de Maryland para el proyecto de la asignatura MSML610 "Small Language Models for Math and Logic" (otoño de 2026). Su propósito es resolver problemas verbales de matemáticas de nivel escolar, aritmética y lógica deductiva en inglés, generando una solución paso a paso que termina con el formato `#### <respuesta>`.

Arquitectura transformer estilo Qwen2 con RoPE, SwiGLU, RMSNorm, atención con GQA (12 cabezas Q, 4 KV), sesgo en QKV y embeddings de entrada/salida atados. Tiene 18 capas, tamaño oculto 768, FFN de 2.176 y un vocabulario de 32.763 tokens (BPE byte-level con un token por dígito y símbolos lógicos reservados). El contexto es de 2.048 tokens y los pesos están en bfloat16.

Es relevante porque demuestra que un modelo de menos de 150M de parámetros, entrenado con un pipeline completo (pretraining, SFT, RFT y GRPO con recompensa de coincidencia exacta) y ~5B tokens de datos matemáticos, puede superar en tareas específicas de lógica a modelos abiertos mucho mayores como Qwen2.5-0.5B o SmolLM2-1.7B, a costa de un dominio muy estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RoPE, SwiGLU, RMSNorm, GQA, QKV bias, embeddings atados) |
| Parametros totales | 143.768.064 (143,8M); 118,6M sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 18 capas con tamaño oculto 768 y FFN de 2.176, usando Grouped Query Attention con 12 cabezas de consulta y 4 de clave/valor (dimensión de cabeza 64), RoPE para posiciones, SwiGLU en la capa feed-forward, RMSNorm y embeddings de entrada/salida atados. El tokenizador es BPE byte-level con 32.763 tokens, con un token por dígito y símbolos lógicos reservados, lo que facilita la aritmética exacta.

El entrenamiento se realizó desde cero en cuatro etapas: pretraining con 5B tokens (aproximadamente 90% texto y problemas matemáticos abiertos y 10% problemas sintéticos de aritmética y lógica generados paso a paso), SFT con correcciones dirigidas, fine-tuning por rechazo (RFT) y RL con GRPO usando una recompensa de coincidencia exacta. Los conjuntos de datos incluyen FineMath-4+, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K (train), ProofWriter (train, solo SFT y correcciones) y datos sintéticos con etiquetas lógicas verificadas con z3. Todos los test sets fueron descontaminados con n-gramas de 13 tokens contra las fuentes de entrenamiento. Requiere `transformers >= 5.0`.

## Capacidades

- Generación de soluciones paso a paso para problemas verbales de matemáticas de nivel escolar, terminando en `#### <respuesta>`.
- Aritmética multi-paso (hasta 4 pasos con alta fiabilidad; 5-8 pasos con rendimiento degradado).
- Razonamiento lógico deductivo sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Formato de prompt específico: `Problem: ...\nSolution:\n` para matemáticas y `Premises: ...\nQuestion: ...?\nSolution:\n` para lógica.
- Decodificación greedy determinista; también funciona con muestreo a temperatura 0,7 para Majority@8 y Pass@8.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Multilingüismo limitado al inglés.

## Casos de uso

- Tutor automático de matemáticas escolares: el modelo genera soluciones trabajadas paso a paso para problemas de primaria y secundaria, adecuado para integrarse en plataformas educativas que necesiten explicaciones y no solo la respuesta final.
- Corrección automática de ejercicios de aritmética: con su tokenizador de un token por dígito y su precisión del 90,4% en aritmética sintética de 1-4 pasos, puede usarse como verificador de respuestas en pipelines de evaluación.
- Generación de datasets sintéticos matemáticos: dado su bajo coste de inferencia (143,8M de parámetros), sirve para producir pares problema-solución a gran escala para aumentar datos de entrenamiento de modelos mayores.
- Razonamiento lógico sobre bases de conocimiento pequeñas: con un 68,3% de precisión greedy en ProofWriter depth-5, puede emplearse en sistemas de consulta lógica con reglas y hechos en inglés, siempre con validación posterior.
- Despliegue en dispositivos con recursos limitados: al ocupar ~0,3 GB en bfloat16, cabe en CPU, GPUs integradas o dispositivos edge para aplicaciones offline de resolución de problemas.
- Investigación educativa y experimentación con RL: su pipeline documentado (SFT, RFT, GRPO con recompensa exacta) sirve como referencia reproducible para estudiar técnicas de alineación en modelos pequeños.
- Filtrado y clasificación de problemas matemáticos: puede usarse para detectar problemas mal formulados o con datos irrelevantes, dado que el propio modelo es sensible a números irrelevantes y esa sensibilidad puede aprovecharse como señal.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy salvo indicación; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 38,4 | 44,5 | 61,3 |
| SVAMP (300) | 48,3 | 52,3 | 69,0 |
| MATH-500 (500, 1.024 tokens) | 10,0 | 11,4 | 31,0 |
| ProofWriter depth-5 (2.100) | 68,3 | 65,0 | 90,0 |
| Aritmética sintética, 1-4 pasos | 90,4 | 88,0 | 93,0 |
| Aritmética sintética, 5-8 pasos | 49,6 | 51,0 | 63,5 |
| Lógica sintética en inglés | 96,2 | 95,5 | 97,5 |

Desglose de ProofWriter por profundidad de prueba (greedy, %, 350 preguntas por nivel):

| Depth 0 | Depth 1 | Depth 2 | Depth 3 | Depth 4 | Depth 5 |
|---|---|---|---|---|---|
| 100 | 83 | 68 | 61 | 59 | 39 |

Variabilidad con semilla en GSM8K (3 semillas): pass@1 36,5 ± 0,2; majority@8 42,9 ± 0,1; pass@8 61,3 ± 0,0.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~0,3 GB de pesos más overhead de activaciones y KV cache; en la práctica menos de 1 GB para contextos de 2.048 tokens.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 4060 o incluso GPUs integradas.
- Cabe en GPU de consumo: sí, en todas las GPU consumer con 2 GB o más; también funciona en CPU.
- Opciones de despliegue: `transformers >= 5.0` (referencia oficial), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles. No se documenta soporte GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera inferencia en tiempo real incluso en CPU para secuencias de hasta 512 tokens nuevos.

## Comparativa con modelos similares

Precisión greedy (%) medida con el scorer del proyecto; los modelos abiertos recibieron 8 ejemplos resueltos para matemáticas y 6 para lógica, mientras que Logi-Robin se usó tal cual:

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | Apache-2.0 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | Apache-2.0 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | Apache-2.0 |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 | Apache-2.0 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | Apache-2.0 |
| Logi-Robin | ~119M | 38,4 | 48,3 | 68,3 | CC-BY-4.0 |

Caveat importante: ProofWriter favorece a Logi-Robin porque fue fine-tuneado con el split de entrenamiento de ProofWriter, mientras que los modelos abiertos solo vieron 6 ejemplos. En GSM8K y SVAMP, Qwen2.5-1.5B supera claramente a Logi-Robin pese a ser 12 veces mayor; Qwen2.5-0.5B es comparable en GSM8K y algo inferior en SVAMP.

## Limitaciones y advertencias

- Solo matemáticas y lógica; no es un modelo de chat ni de propósito general.
- Rendimiento débil en problemas más largos que los vistos en entrenamiento (aritmética de 5-8 pasos baja al 49,6% greedy) y en matemáticas de nivel competición (MATH-500: 10,0% greedy).
- Se deja engañar con facilidad por números irrelevantes en un problema verbal.
- La lógica en inglés se aprendió de ProofWriter: con vocabulario fuera de ese conjunto puede citar mal las reglas y responder `unknown`.
- Puede dar respuestas incorrectas con alta confianza; es necesario revisar los pasos intermedios.
- Solo inglés y contexto de 2.048 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las licencias de los datasets de entrenamiento (FineMath ODC-By 1.0, OpenMathInstruct-2 CC-BY-4.0, ProofWriter CC-BY-4.0, resto MIT).
- Requiere `transformers >= 5.0`, lo que puede limitar la compatibilidad con stacks antiguos.
- No se documentan sesgos específicos más allá de los derivados de los datos matemáticos en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-robin-119M
- Dataset FineMath-4+: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
