# ShigaGo9/logi-chopper-1M

## Resumen

Logi-Chopper es un modelo de lenguaje causal (decoder-only) de aproximadamente 1 millón de parámetros no de embedding (5,2 millones totales, incluyendo embeddings), entrenado desde cero por Gokulakannan Sakthivel y Basil Varghese en la Universidad de Maryland para el proyecto de la asignatura MSML610 (Advanced Machine Learning, otoño de 2026) bajo el título "Small Language Models for Math and Logic". Su propósito es resolver problemas verbales de matemáticas de nivel escolar, aritmética y lógica deductiva en inglés, generando una solución paso a paso que termina con el formato `#### <respuesta>`.

La arquitectura sigue el estilo Qwen2: transformer decoder con 5 capas, hidden size de 128, feed-forward de 384, RoPE, SwiGLU, RMSNorm, atención GQA (4 cabezas Q, 2 KV, dimensión 32) y embeddings de entrada/salida atados. El vocabulario es de 32.763 tokens (BPE a nivel de byte, un token por dígito y símbolos lógicos reservados) y el contexto máximo es de 2.048 tokens. Los pesos están en bfloat16.

Su relevancia es fundamentalmente didáctica y de investigación: demuestra que un pipeline completo (pretraining, SFT, rejection-sampling fine-tuning y GRPO con recompensa de coincidencia exacta) puede aplicarse a un modelo de escala extrema y obtener resultados no triviales en tareas de lógica formal (57,5% en ProofWriter depth-5 en decodificación greedy), aunque su rendimiento en matemáticas de competición es muy limitado (2,9% en GSM8K). No es un modelo de propósito general ni un chatbot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo Qwen2 (RoPE, SwiGLU, RMSNorm, QKV bias, embeddings atados) |
| Parámetros totales | 5.179.392 (5,2M); 1,0M no de embedding |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (bfloat16) |
| Capas | 5 |
| Hidden size | 128 |
| Feed-forward size | 384 |
| Cabezas de atención | 4 Q / 2 KV (GQA), dimensión de cabeza 32 |
| Vocabulario | 32.763 tokens (BPE a nivel de byte) |
| Librería | transformers (requiere >= 5.0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 5 capas con atención de grupos de consultas (GQA), RoPE para posiciones, activación SwiGLU en las capas feed-forward, normalización RMSNorm y sesgo en las proyecciones QKV. Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros efectivos a 1,0M no de embedding frente a los 5,2M totales. El tokenizador es BPE a nivel de byte con un token por dígito y símbolos lógicos reservados, decisión coherente con el dominio aritmético.

El entrenamiento se realizó desde cero en varias etapas: pretraining sobre 0,5B tokens (aproximadamente 90% texto y problemas matemáticos abiertos y 10% problemas aritméticos y lógicos generados paso a paso), seguido de SFT con correcciones dirigidas, rejection-sampling fine-tuning (RFT) y finalmente RL con GRPO usando una recompensa de coincidencia exacta. Los datos proceden de FineMath-4+, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, el split de entrenamiento de GSM8K y ProofWriter (solo para SFT y correcciones), más datos sintéticos de aritmética y lógica con etiquetas verificadas con z3. Todos los conjuntos de test fueron decontaminados con n-gramas de 13 tokens contra las fuentes de entrenamiento.

## Capacidades

- Generación de soluciones paso a paso para problemas verbales de matemáticas de nivel escolar, terminando en `#### <respuesta>`.
- Aritmética de hasta 4 pasos con precisión moderada (24,6% greedy en el conjunto sintético del proyecto).
- Razonamiento deductivo formal sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Formato de prompt específico: `Problem: ...\nSolution:\n` para matemáticas y `Premises: ...\nQuestion: ...?\nSolution:\n` para lógica.
- Generación determinista con decodificación greedy; también admite muestreo para Majority@8 y Pass@8.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del dominio entrenado.
- Multilingüe: no; únicamente inglés.
- Sin modo thinking explícito, visión ni audio.

## Casos de uso

- Docencia e investigación sobre pipelines de entrenamiento: el modelo sirve como caso de estudio reproducible de un ciclo completo pretraining → SFT → RFT → GRPO en escala de 1M de parámetros, útil para asignaturas de machine learning.
- Experimentos de ablation en RL con recompensa verificable: su tamaño permite entrenar y evaluar variantes de GRPO en una sola GPU consumer en minutos, algo inviable con modelos de miles de millones de parámetros.
- Generación de datos sintéticos de razonamiento: puede producir trazas de solución etiquetadas para aumentar datasets de lógica formal, siempre con verificación posterior.
- Evaluación de robustez frente a distractores: su debilidad conocida ante números irrelevantes lo convierte en un banco de pruebas para estudiar sesgos de atención en modelos pequeños.
- Prototipado de evaluadores automáticos de cadenas de razonamiento: el formato `#### <respuesta>` facilita el parseo y la comparación exacta en pipelines de evaluación.
- Demostraciones educativas de razonamiento deductivo: resuelve consultas de lógica proposicional de profundidad baja (82% en depth 0, 60% en depth 1) sobre el vocabulario de ProofWriter, adecuado para ejemplos en clase.
- Investigación sobre límites de escala: permite medir cuánto razonamiento matemático se puede aprender con 0,5B tokens y 1M de parámetros no de embedding, como referencia para estudios de scaling laws en dominios acotados.

## Benchmarks y rendimiento

Resultados publicados en la model card, con decodificación greedy salvo indicación; Majority@8 y Pass@8 usan 8 muestras con temperatura 0,7. Todos los test sets están decontaminados.

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 2,9 | 2,7 | 12,0 |
| SVAMP (300) | 7,7 | 11,0 | 28,7 |
| MATH-500 (500, 1.024 tokens) | 2,6 | 3,8 | 11,6 |
| ProofWriter depth-5 (2.100) | 57,5 | 54,3 | 88,7 |
| Aritmética sintética, 1-4 pasos | 24,6 | 29,0 | 40,5 |
| Aritmética sintética, 5-8 pasos | 1,6 | 3,0 | 6,0 |
| Lógica sintética en inglés | 65,6 | 72,0 | 89,0 |

Precisión de ProofWriter por profundidad de prueba (greedy, %, 350 preguntas por profundidad):

| Depth 0 | Depth 1 | Depth 2 | Depth 3 | Depth 4 | Depth 5 |
|---|---|---|---|---|---|
| 82 | 60 | 55 | 52 | 54 | 41 |

Estabilidad entre semillas: en GSM8K, sobre 3 semillas, pass@1 1,9 ± 0,1, majority@8 2,0 ± 0,2, pass@8 11,9 ± 0,3 (media ± desviación típica).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bfloat16 (5,2M parámetros × 2 bytes ≈ 10,4 MB de pesos, más activaciones y caché KV para 2.048 tokens, que es despreciable).
- GPU recomendadas: cualquier GPU con soporte bfloat16 o float16; cabe holgadamente en RTX 3060, RTX 4090, A100, H100 e incluso en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas y placas con 4 GB o menos.
- Opciones de despliegue: transformers >= 5.0 (referencia oficial), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles. No se documenta soporte GGUF ni llama.cpp/Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

Precisión greedy (%), medida con el scorer del proyecto. Los modelos abiertos recibieron unos pocos ejemplos resueltos en el formato de respuesta del proyecto (8 para matemáticas, 6 para lógica); Logi-Chopper se usa tal cual fue entrenado.

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 | Licencia |
|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | Apache-2.0 (no confirmado en la información) |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | Apache-2.0 (no confirmado en la información) |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | Apache-2.0 (no confirmado en la información) |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 | Apache-2.0 (no confirmado en la información) |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | Apache-2.0 (no confirmado en la información) |
| Logi-Chopper | ~1M | 2,9 | 7,7 | 57,5 | CC-BY-4.0 |

La ventaja en ProofWriter debe matizarse: Logi-Chopper fue ajustado con el split de entrenamiento de ProofWriter, mientras que los modelos abiertos solo vieron 6 ejemplos. En matemáticas, cualquier modelo de 0,5B o más lo supera ampliamente.

## Limitaciones y advertencias

- Dominio restringido a matemáticas y lógica; no es un chatbot ni un modelo de propósito general.
- Rendimiento muy débil en problemas más largos que los vistos en entrenamiento (aritmética de 5-8 pasos: 1,6% greedy) y en matemáticas de nivel competición (MATH-500: 2,6%).
- Se deja engañar con facilidad por números irrelevantes en un problema verbal.
- La lógica en inglés se aprendió de ProofWriter: con vocabulario fuera de ese conjunto puede citar mal las reglas y responder `unknown`.
- Puede dar respuestas incorrectas con alta confianza; es necesario verificar los pasos, no solo la respuesta final.
- Solo inglés y contexto de 2.048 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está diseñado ni validado para producción.
- Requiere transformers >= 5.0; versiones anteriores pueden no cargar el modelo correctamente.
- El nombre hace referencia a un personaje de *One Piece* como guiño fan; no hay afiliación con la serie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-chopper-1M
- Dataset FineMath-4+: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
- Paper, blog o repositorio del proyecto: no disponible en la información proporcionada.
