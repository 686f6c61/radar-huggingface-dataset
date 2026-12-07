# ShigaGo9/logi-nami-10M

## Resumen

Logi-Nami es un modelo de lenguaje causal (decoder-only) de aproximadamente 10 millones de parámetros no de embedding (20,4 millones totales), entrenado desde cero por Gokulakannan Sakthivel y Basil Varghese en la Universidad de Maryland como proyecto del curso MSML610 (Advanced Machine Learning, otoño de 2026). Su propósito es resolver problemas de matemáticas de primaria y tareas de razonamiento lógico deductivo en inglés, generando soluciones paso a paso que terminan con el formato `#### <respuesta>`.

El modelo sigue una arquitectura Transformer de estilo Qwen2 con 8 capas, tamaño oculto de 320, atención con grouped-query attention (5 cabezas de consulta y 1 de clave/valor), RoPE, SwiGLU, RMSNorm y embeddings de entrada/salida atados. El vocabulario es de 32.763 tokens con BPE a nivel de byte, incluyendo un token por dígito y símbolos lógicos reservados, y la longitud de contexto es de 2.048 tokens. Los pesos están en bfloat16 y la licencia es CC-BY-4.0.

Su relevancia radica en demostrar hasta dónde puede llegar un modelo de escala muy reducida cuando se entrena con un pipeline completo (pretraining, SFT, rejection-sampling fine-tuning y GRPO con recompensa de coincidencia exacta) sobre datos matemáticos y lógicos curados. En ProofWriter depth-5 alcanza un 58,0 % de precisión greedy, superando a modelos de 135M a 1,7B parámetros en esa tarea, aunque queda muy por debajo en GSM8K y SVAMP frente a modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RoPE, SwiGLU, RMSNorm, QKV bias, GQA, embeddings atados) |
| Parametros totales | 20.446.464 (20,4M); 10,0M no de embedding |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 8 capas con tamaño oculto 320 y tamaño de feed-forward 1.040. Usa grouped-query attention con 5 cabezas de consulta y 1 de clave/valor (dimensión de cabeza 64), RoPE para posiciones, SwiGLU en las capas feed-forward, RMSNorm y sesgo en QKV. Los embeddings de entrada y salida están atados, lo que explica la diferencia entre los 20,4M totales y los 10,0M no de embedding. El tokenizador es BPE a nivel de byte con 32.763 tokens, con un token por dígito y símbolos lógicos reservados.

El entrenamiento se realizó desde cero en varias etapas: pretraining sobre 1.000 millones de tokens (aproximadamente 90 % texto y problemas matemáticos abiertos y 10 % problemas aritméticos y lógicos generados paso a paso), seguido de SFT con correcciones dirigidas, rejection-sampling fine-tuning (RFT) y finalmente RL con GRPO usando una recompensa de coincidencia exacta. Las fuentes de datos incluyen FineMath-4+, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, el split de entrenamiento de GSM8K y ProofWriter (solo para SFT y correcciones); los conjuntos de evaluación fueron decontaminados con n-gramas de 13 tokens contra todas las fuentes de entrenamiento. Las etiquetas de lógica sintética se verificaron con z3.

## Capacidades

- Generación de soluciones paso a paso para problemas de matemáticas de primaria, terminando en `#### <respuesta>`.
- Razonamiento lógico deductivo sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Aritmética sintética de 1 a 4 pasos con precisión greedy del 68,8 %.
- Razonamiento lógico sintético en inglés con precisión greedy del 77,8 %.
- Formato de prompt específico: `Problem: ...\nSolution:\n` para matemáticas y `Premises: ...\nQuestion: ...?\nSolution:\n` para lógica.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del formato de solución entrenado.
- No dispone de modo thinking explícito, visión ni audio.
- Multilingüismo limitado al inglés.

## Casos de uso

- Evaluación educativa automatizada: el modelo puede corregir respuestas de problemas de matemáticas de primaria comparando la solución generada con la del alumno, gracias a su formato de salida estructurado con `#### <respuesta>`.
- Generación de ejercicios de aritmética y lógica para plataformas de aprendizaje: su entrenamiento con datos sintéticos verificados con z3 permite producir problemas con solución paso a paso en inglés.
- Investigación en modelos pequeños: sirve como referencia reproducible para estudiar el efecto de SFT, RFT y GRPO en modelos de ~10M parámetros, con pipeline y datos documentados.
- Clasificación lógica sobre reglas: dado un conjunto de premisas y reglas, el modelo responde yes/no/unknown, útil para validar sistemas expertos sencillos o como baseline en tareas de razonamiento deductivo.
- Prototipado de asistentes de resolución de problemas en entornos con recursos muy limitados: al ocupar ~40 MB en bfloat16, cabe en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Generación de datos sintéticos de razonamiento: puede usarse para producir soluciones paso a paso que luego se filtren y se incorporen a pipelines de destilación o aumento de datos.
- Benchmark de referencia para tareas de lógica tipo ProofWriter: su rendimiento en depth-5 (58,0 %) lo hace útil como baseline ligero en experimentos de razonamiento deductivo.

## Benchmarks y rendimiento

Resultados publicados por el autor (decodificación greedy salvo indicación; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7; conjuntos de test retenidos y decontaminados):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 17,3 | 18,1 | 30,5 |
| SVAMP (300) | 30,3 | 31,7 | 45,7 |
| MATH-500 (500, 1.024 tokens) | 3,2 | 2,8 | 13,6 |
| ProofWriter depth-5 (2.100) | 58,0 | 59,3 | 86,0 |
| Aritmética sintética, 1-4 pasos | 68,8 | 67,5 | 76,0 |
| Aritmética sintética, 5-8 pasos | 15,8 | 20,5 | 29,0 |
| Lógica sintética en inglés | 77,8 | 82,0 | 95,5 |

Precisión greedy en ProofWriter por profundidad de prueba (%, 350 preguntas por profundidad):

| Depth 0 | Depth 1 | Depth 2 | Depth 3 | Depth 4 | Depth 5 |
|---|---|---|---|---|---|
| 94 | 79 | 59 | 47 | 39 | 29 |

Estabilidad entre semillas en GSM8K (3 semillas): pass@1 16,0 ± 0,1; majority@8 18,0 ± 0,6; pass@8 31,4 ± 0,0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en bfloat16 (20,4M parámetros × 2 bytes), más el overhead del tokenizador y del runtime de transformers.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090 o A100 solo aportan ventaja en throughput por lotes grandes.
- Opciones de despliegue: transformers >= 5.0 (requisito indicado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Precisión greedy (%), medida con el scorer del proyecto; los modelos abiertos recibieron 8 ejemplos resueltos para matemáticas y 6 para lógica, mientras que Logi-Nami se usó tal cual:

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 |
|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 |
| Logi-Nami | ~10M | 17,3 | 30,3 | 58,0 |

El autor advierte que ProofWriter favorece a Logi-Nami porque se ajustó sobre el split de entrenamiento de ProofWriter, mientras que los modelos abiertos solo vieron 6 ejemplos. En GSM8K y SVAMP, Qwen2.5-0.5B y Qwen2.5-1.5B superan claramente a Logi-Nami pese a no estar especializados en matemáticas.

## Limitaciones y advertencias

- Solo matemáticas y lógica; no es un modelo de chat ni de propósito general.
- Débil en problemas más largos que los vistos en entrenamiento (aritmética de 5-8 pasos: 15,8 % greedy) y en matemáticas de nivel competición (MATH-500: 3,2 %).
- Se deja engañar con facilidad por números irrelevantes en un problema verbal.
- La lógica en inglés se aprendió de ProofWriter: con vocabulario fuera de ese dominio puede citar mal las reglas y responder `unknown`.
- Puede dar respuestas incorrectas con alta confianza; es necesario revisar los pasos.
- Solo inglés y contexto de 2.048 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las licencias de los datasets de entrenamiento (ODC-By 1.0, MIT, CC-BY-4.0) si se redistribuye el modelo o datos derivados.
- Requiere transformers >= 5.0 y un formato de prompt exacto; fuera de ese formato el rendimiento puede degradarse.
- No hay datos publicados sobre sesgos demográficos ni sobre robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-nami-10M
- Dataset FineMath-4+: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
