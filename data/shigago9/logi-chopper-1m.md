# ShigaGo9/logi-chopper-1M

## Resumen

Logi-Chopper es un modelo de lenguaje decoder-only de aproximadamente 1 millón de parámetros (5.179.392 exactos según los pesos en safetensors), desarrollado por ShigaGo9 como proyecto de la asignatura MSML610 (Advanced Machine Learning, University of Maryland, otoño de 2026) bajo el título "Small Language Models for Math and Logic". El modelo se ha entrenado desde cero y está especializado en problemas de enunciado matemático y razonamiento lógico formal, con un formato de respuesta que termina en `#### <respuesta>`.

La arquitectura sigue el estilo Qwen2 (RMSNorm, RoPE, SwiGLU, atención con query agrupadas, sesgo en QKV y embeddings atados) con 128 dimensiones ocultas, 5 capas, 4 cabezas de atención (2 para clave/valor) y FFN de 384. El contexto es de 2.048 tokens y el tokenizador es un BPE de 32k con dígitos individuales, lo que facilita la aritmética paso a paso.

Su relevancia es doble: por un lado, sirve como referencia de hasta dónde llega un modelo de un millón de parámetros en tareas matemáticas y lógicas; por otro, forma parte de una familia de seis tamaños (de 1M a 1,31B) que comparte receta de entrenamiento y permite analizar empíricamente el efecto del tamaño, los datos y las etapas de alineamiento. El modelo se distribuye con licencia CC-BY-4.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen2 (RMSNorm, RoPE, SwiGLU, GQA, QKV bias, embeddings atados) |
| Parametros totales | 5.179.392 (~1M, redondeado por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 128 dimensiones ocultas, 5 capas, 4 cabezas de atención (2 cabezas KV por GQA), FFN de 384 y tokenizador BPE de 32k con dígitos individuales. Usa RMSNorm, RoPE, SwiGLU, sesgo en las proyecciones QKV y embeddings atados entre entrada y salida. El contexto máximo es de 2.048 tokens.

El entrenamiento se realizó desde cero en varias etapas: preentrenamiento con 0,5B tokens (aproximadamente 90% datos matemáticos abiertos y 10% problemas sintéticos de aritmética y lógica paso a paso), seguido de SFT con correcciones dirigidas a fallos observados, fine-tuning por rejection sampling (RFT) y, finalmente, RL con GRPO y recompensas de coincidencia exacta. Los datasets citados incluyen FineMath, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K y ProofWriter. La innovación metodológica destacable es el análisis por etapas: las correcciones de SFT (proofs resueltos de ProofWriter y soluciones aritméticas que reescriben la expresión restante en cada paso) aportaron la mayor ganancia en lógica y aritmética larga, mientras que GRPO aportó mejoras pequeñas pero medibles en MATH-500 y ProofWriter.

## Capacidades

- Generación de soluciones paso a paso para problemas de enunciado matemático, terminando en `#### <respuesta>`.
- Razonamiento lógico formal sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Aritmética sintética de 1 a 4 pasos con precisión moderada; de 5 a 8 pasos con precisión muy baja.
- Razonamiento de múltiples pasos encadenado dentro de la ventana de 2.048 tokens.
- Formato de prompt específico: `Problem: ...\nSolution:\n` para matemáticas y `Premises: ...\nQuestion: ...?\nSolution:\n` para lógica.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Docencia e investigación sobre leyes de escala: el modelo sirve como punto de partida de una familia de seis tamaños con la misma receta, lo que permite estudiar cómo evoluciona la precisión en GSM8K (2,1% a 1M frente a 47,5% a 1,31B) sin cambiar el pipeline de datos.
- Clasificación lógica en dominios cerrados: con el formato de premisas y reglas, puede responder yes/no/unknown en bases de conocimiento pequeñas; su 57,5% en ProofWriter depth-5 lo hace útil como baseline de comparación, no como sistema de producción.
- Generación de datos sintéticos de razonamiento: dado su bajo coste computacional, puede emplearse para producir borradores de soluciones que luego se filtran con un modelo mayor (destilación inversa).
- Pruebas de pipelines de evaluación: su tamaño mínimo permite ejecutar suites completas de benchmarks matemáticos en CPU en segundos, útil para validar scorers y formatos de respuesta antes de lanzar evaluaciones costosas.
- Experimentos de alineamiento RL: al ser entrenable en una sola GPU de consumo, sirve como banco de pruebas para recetas de GRPO, RFT y SFT con correcciones dirigidas.
- Educación interactiva en aritmética básica: puede resolver problemas de 1 a 4 pasos con un 24,6% de acierto greedy y un 40,5% pass@8, suficiente para demostraciones controladas donde el usuario verifica la respuesta.
- Investigación sobre formatos de respuesta: el uso de `#### <respuesta>` y dígitos individuales en el tokenizador lo convierte en un caso de estudio reproducible sobre parsing de soluciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (precisión en %, decodificación greedy salvo indicación):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 2,9 | 2,7 | 12,0 |
| SVAMP (300) | 7,7 | 11,0 | 28,7 |
| MATH-500 (500, 1.024 tokens) | 2,6 | 3,8 | 11,6 |
| ProofWriter depth-5 (2.100) | 57,5 | 54,3 | 88,7 |
| Aritmética sintética, 1-4 pasos | 24,6 | 29,0 | 40,5 |
| Aritmética sintética, 5-8 pasos | 1,6 | 3,0 | 6,0 |
| Lógica sintética en inglés | 65,6 | 72,0 | 89,0 |

Evolución por etapas de entrenamiento (greedy, %):

| Benchmark | Pretrained | SFT + fixes | RFT | GRPO (liberado) |
|---|---|---|---|---|
| GSM8K | 2,1 | 1,9 | 2,2 | 2,9 |
| SVAMP | 8,7 | 8,0 | 6,0 | 7,7 |
| MATH-500 | 0,2 | 0,4 | 0,6 | 2,6 |
| ProofWriter depth-5 | 6,1 | 51,3 | 51,4 | 57,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (5,18M parámetros ≈ 21 MB de pesos) más overhead de activaciones y caché KV; cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) o CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las NVIDIA/AMD modernas e incluso en Raspberry Pi.
- Opciones de despliegue: transformers (requiere `transformers >= 5.0`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles de Hugging Face. No se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Precisión greedy (%) medida con el scorer del proyecto; los modelos abiertos recibieron ejemplos resueltos en el formato del autor.

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 |
|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 |
| Logi-Chopper (este modelo) | ~1M | 2,9 | 7,7 | 57,5 |
| Logi-Nami | ~10M | 17,3 | 30,3 | 58,0 |
| Logi-Sanji | ~50M | 27,4 | 35,3 | 62,0 |
| Logi-Robin | ~119M | 38,4 | 48,3 | 68,3 |
| Logi-Zoro | ~358M | 42,3 | 57,0 | 67,5 |
| Logi-Luffy | ~1,31B | 46,3 | 57,3 | 66,0 |

Nota del autor: ProofWriter favorece a la familia Logi porque fue fine-tuned en su split de entrenamiento, mientras que los modelos abiertos solo vieron 6 ejemplos.

## Limitaciones y advertencias

- Precisión muy baja en matemáticas reales: 2,9% en GSM8K y 2,6% en MATH-500 en greedy, lejos de modelos de 0,5B como Qwen2.5-0.5B (34,6% y superior).
- Aritmética larga prácticamente inexistente: 1,6% en 5-8 pasos, con errores de contabilidad de la expresión restante más que de cálculo.
- Ventana de contexto de solo 2.048 tokens, insuficiente para problemas con enunciados largos o cadenas de razonamiento extensas.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo alto de alucinación en dominios fuera de matemáticas y lógica: el modelo no ha sido entrenado para conversación general ni conocimiento factual.
- El resultado en ProofWriter está inflado por fine-tuning sobre el split de entrenamiento del benchmark; no debe interpretarse como capacidad de generalización.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto académico sin garantías de robustez.
- Requiere `transformers >= 5.0`; versiones anteriores pueden fallar al cargar el checkpoint.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al ser un modelo entrenado desde cero con datos matemáticos, su comportamiento fuera del formato esperado es impredecible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-chopper-1M
- Datasets citados: https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/TinyGSM/TinyGSM, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/meta-math/MetaMathQA, https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/tasksource/proofwriter
- Repositorio y paper: no disponibles en la información proporcionada.
