# ShigaGo9/logi-sanji-50M

## Resumen

Logi-Sanji es un modelo de lenguaje causal de tipo decoder-only de aproximadamente 50 millones de parámetros (69,2 M totales, 50,3 M sin contar embeddings), entrenado desde cero por Gokulakannan Sakthivel y Basil Varghese en la Universidad de Maryland como proyecto del curso MSML610 (Advanced Machine Learning, otoño de 2026). Su propósito es resolver problemas verbales de matemáticas de nivel escolar y razonamiento lógico deductivo en inglés, generando una solución paso a paso que termina con el formato `#### <respuesta>`.

La arquitectura sigue el estilo Qwen2: 13 capas, tamaño oculto de 576, feed-forward de 1.728 con SwiGLU, RMSNorm, RoPE, attention con GQA (9 cabezas de consulta y 3 de clave/valor, dimensión 64) y embeddings de entrada/salida atados. El vocabulario es de 32.763 tokens con BPE a nivel de byte, un token por dígito y símbolos lógicos reservados. La longitud de contexto es de 2.048 tokens y los pesos están en bfloat16.

El modelo es relevante porque demuestra que un entrenamiento desde cero de escala muy reducida, con un pipeline cuidadoso (pretraining, SFT, rejection-sampling fine-tuning y RL con GRPO y recompensa de coincidencia exacta), puede superar a modelos abiertos mucho mayores en una tarea acotada como ProofWriter (62,0 frente a 45,9 de Qwen2.5-1.5B), aunque queda por detrás en matemáticas de competición. Es un caso de estudio útil sobre especialización frente a escala general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RoPE, SwiGLU, RMSNorm, GQA, embeddings atados) |
| Parametros totales | 69.218.880 (50,3 M sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (bfloat16) |
| Capas | 13 |
| Tamano oculto | 576 |
| Tamano feed-forward | 1.728 |
| Cabezas de atencion | 9 Q / 3 KV (GQA), dimension 64 |
| Vocabulario | 32.763 tokens (BPE a nivel de byte) |
| Libreria | transformers >= 5.0 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 13 capas, hidden size de 576 y feed-forward de 1.728, con activación SwiGLU y normalización RMSNorm. Usa embeddings posicionales rotatorios (RoPE), atención con grouped-query attention (9 cabezas de consulta y 3 de clave/valor con dimensión 64) y atado de embeddings de entrada y salida. El tokenizador es BPE a nivel de byte con 32.763 tokens, incluye un token por dígito y reserva símbolos lógicos, lo que facilita el razonamiento aritmético y la manipulación de premisas.

El entrenamiento se realizó desde cero en varias etapas: pretraining con 2.000 millones de tokens (aproximadamente 90 % texto y problemas matemáticos abiertos y 10 % problemas aritméticos y lógicos generados paso a paso), SFT con correcciones dirigidas, rejection-sampling fine-tuning (RFT) y finalmente RL con GRPO usando una recompensa de coincidencia exacta. Las fuentes de datos incluyen FineMath-4+, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K (train) y ProofWriter (train, solo para SFT y correcciones), además de datos sintéticos con etiquetas lógicas verificadas con z3. Todos los conjuntos de test se descontaminaron con n-gramas de 13 tokens.

## Capacidades

- Generación de soluciones paso a paso para problemas verbales de matemáticas de nivel escolar, terminando en formato `#### <respuesta>`.
- Razonamiento deductivo sobre premisas y reglas en inglés, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Aritmética sintética de 1 a 4 pasos con alta precisión (88,0 % greedy) y de 5 a 8 pasos con precisión moderada (41,0 %).
- Lógica proposicional sintética en inglés (91,6 % greedy).
- Capacidad de muestreo múltiple para mejorar resultados (Majority@8 y Pass@8).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del dominio matemático/lógico.
- Multilingüe: no; solo inglés.
- No dispone de modo thinking explícito, visión ni audio.

## Casos de uso

- Tutor de matemáticas de primaria y secundaria: el modelo genera soluciones trabajadas paso a paso para problemas verbales, lo que permite mostrar al estudiante el procedimiento y no solo la respuesta final; su formato `####` facilita la extracción automática del resultado.
- Generación de datasets sintéticos de razonamiento: dado su bajo coste computacional, puede producir soluciones paso a paso para aumentar corpus de entrenamiento de modelos mayores, filtrando por coincidencia exacta con la respuesta.
- Verificación de cadenas de razonamiento lógico: con el formato `Premises/Question/Solution`, se puede usar para comprobar si una conclusión se sigue de un conjunto de reglas, útil en pipelines de validación de argumentos.
- Evaluación educativa automatizada: integrado en un corrector que compara la respuesta extraída tras `####` con la solución de referencia, permite puntuar problemas de aritmética y lógica con bajo coste de inferencia.
- Investigación en modelos pequeños desde cero: sirve como baseline reproducible para estudiar el efecto de SFT, RFT y GRPO en modelos de menos de 100 M de parámetros.
- Prototipado en dispositivos con recursos limitados: al ocupar aproximadamente 0,14 GB en bfloat16, cabe en CPU y en GPUs de gama baja para demos interactivas de razonamiento matemático.
- Generación de problemas de lógica con etiquetas verificables: combinado con z3, puede emplearse para crear ejemplos de entrenamiento con etiquetas correctas por construcción.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy salvo indicación; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 27,4 | 32,8 | 51,6 |
| SVAMP (300) | 35,3 | 44,0 | 62,0 |
| MATH-500 (500, 1.024 tokens) | 5,8 | 8,6 | 24,6 |
| ProofWriter depth-5 (2.100) | 62,0 | 63,0 | 89,7 |
| Aritmética sintética, 1-4 pasos | 88,0 | 86,5 | 92,5 |
| Aritmética sintética, 5-8 pasos | 41,0 | 43,0 | 53,5 |
| Lógica sintética en inglés | 91,6 | 91,0 | 97,0 |

ProofWriter por profundidad de prueba (greedy, %, 350 preguntas por profundidad):

| Depth 0 | Depth 1 | Depth 2 | Depth 3 | Depth 4 | Depth 5 |
|---|---|---|---|---|---|
| 97 | 73 | 60 | 58 | 49 | 36 |

Estabilidad entre semillas en GSM8K (3 semillas): pass@1 26,7 ± 0,1; majority@8 32,8 ± 0,3; pass@8 52,2 ± 0,2.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,14 GB de pesos, más overhead de activaciones y KV cache; en la práctica cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, T4, L4, A100 y H100 sin problemas.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (>= 5.0) es la vía documentada; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (50 M de parámetros no embeddings) se espera un throughput muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

Precisión greedy (%), medida con el scorer del proyecto; los modelos abiertos recibieron ejemplos resueltos en el formato de respuesta (8 para matemáticas, 6 para lógica):

| Modelo | Parametros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| Logi-Sanji | ~50M | 27,4 | 35,3 | 62,0 | CC-BY-4.0 |
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | Apache-2.0 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | Apache-2.0 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | Apache-2.0 |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 | Apache-2.0 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | Apache-2.0 |

Logi-Sanji supera a todos los modelos comparados en ProofWriter depth-5, pero queda por detrás de Qwen2.5-0.5B y Qwen2.5-1.5B en GSM8K y SVAMP. La model card advierte que la ventaja en ProofWriter se debe a que Logi-Sanji se ajustó con el split de entrenamiento de ProofWriter, mientras que los modelos abiertos solo vieron 6 ejemplos.

## Limitaciones y advertencias

- Solo matemáticas y lógica; no es un modelo conversacional ni de propósito general.
- Rendimiento débil en problemas más largos que los vistos en entrenamiento (aritmética de 5-8 pasos) y en matemáticas de nivel de competición (MATH-500: 5,8 greedy).
- Se deja engañar con facilidad por números irrelevantes en un problema verbal.
- La lógica en inglés se aprendió de ProofWriter; con vocabulario fuera de ese dominio puede citar mal las reglas y responder `unknown`.
- Puede dar respuestas incorrectas con alta confianza; es necesario revisar los pasos.
- Solo inglés y contexto de 2.048 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las licencias de los datasets de entrenamiento (ODC-By 1.0, MIT, CC-BY-4.0) si se redistribuye el modelo.
- Requiere transformers >= 5.0; no hay pesos cuantizados publicados, lo que limita su uso en herramientas como llama.cpp u Ollama sin conversión manual.
- El modelo está entrenado para un formato de prompt muy concreto (`Problem: ...\nSolution:\n` o `Premises: ...\nQuestion: ...\nSolution:\n`); usarlo fuera de ese formato degrada la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-sanji-50M
- FineMath-4+: https://huggingface.co/datasets/HuggingFaceTB/finemath
- TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
