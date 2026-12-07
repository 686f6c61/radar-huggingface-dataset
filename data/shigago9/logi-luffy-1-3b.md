# ShigaGo9/logi-luffy-1.3B

## Resumen

Logi-Luffy es un modelo de lenguaje causal (decoder-only) de aproximadamente 1.360 millones de parámetros, entrenado desde cero por Gokulakannan Sakthivel y Basil Varghese (Universidad de Maryland) como proyecto del curso MSML610 "Small Language Models for Math and Logic" (otoño de 2026). Su propósito es resolver problemas verbales de matemáticas de nivel escolar, aritmética y lógica deductiva en inglés, generando una solución paso a paso que termina con el formato `#### <respuesta>`.

La arquitectura sigue el estilo Qwen2: transformer decoder con RoPE, capas feed-forward SwiGLU, RMSNorm, atención con sesgo QKV, GQA (12 cabezas para Q, 2 para KV) y embeddings de entrada/salida atados. Tiene 28 capas, tamaño oculto de 1.536, tamaño feed-forward de 8.960 y un vocabulario de 32.763 tokens BPE con un token por dígito y símbolos lógicos reservados. La longitud de contexto es de 2.048 tokens y los pesos están en bfloat16.

El entrenamiento combina preentrenamiento sobre 12.000 millones de tokens (90% texto y problemas matemáticos abiertos, 10% problemas aritméticos y lógicos sintéticos), SFT con correcciones dirigidas, fine-tuning por rejection sampling (RFT) y RL con GRPO usando una recompensa de coincidencia exacta. Es relevante como ejemplo reproducible de pipeline completo (preentrenamiento, SFT, RFT, RL) para un modelo pequeño especializado, con resultados medidos y comparados frente a modelos abiertos de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo Qwen2 (RoPE, SwiGLU, RMSNorm, GQA, QKV bias, embeddings atados) |
| Parametros totales | 1.360.664.576 (~1,36B; 1,31B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería transformers, requiere transformers >= 5.0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de 28 capas con tamaño oculto de 1.536 y feed-forward de 8.960, usando GQA con 12 cabezas de consulta y 2 de clave/valor de dimensión 128. Emplea RoPE para posiciones, SwiGLU en las capas feed-forward, RMSNorm y embeddings de entrada y salida atados. El vocabulario de 32.763 tokens es BPE a nivel de byte, con un token por dígito y símbolos lógicos reservados, lo que facilita el razonamiento aritmético paso a paso.

El preentrenamiento usó 12.000 millones de tokens, con aproximadamente un 90% de texto y problemas matemáticos abiertos (FineMath-4+, TinyGSM, OpenMathInstruct-2, MetaMathQA, Orca-Math, GSM8K train) y un 10% de problemas aritméticos y lógicos sintéticos generados por el proyecto, con etiquetas lógicas verificadas con z3. Sobre esa base se aplicó SFT con correcciones dirigidas (incluyendo el split de entrenamiento de ProofWriter), fine-tuning por rejection sampling (RFT) y RL con GRPO usando una recompensa de coincidencia exacta. No se documenta uso de DPO ni de decodificación especulativa.

## Capacidades

- Generación de soluciones paso a paso para problemas verbales de matemáticas de nivel escolar, terminando en `#### <respuesta>`.
- Aritmética multi-paso (evaluada en problemas sintéticos de 1-4 y 5-8 pasos).
- Razonamiento deductivo sobre premisas y reglas, con respuestas `#### yes`, `#### no` o `#### unknown`.
- Formato de prompt específico para matemáticas (`Problem: ...\nSolution:\n`) y para lógica (`Premises: ...\nQuestion: ...?\nSolution:\n`).
- Generación con decodificación greedy o por muestreo (evaluado con Majority@8 y Pass@8 a temperatura 0,7).
- No soporta tool calling ni function calling (no documentado).
- No está diseñado como agente multi-paso ni como modelo conversacional.
- Multilingüe: no; solo inglés.

## Casos de uso

- Tutor automático de matemáticas escolares: el modelo genera la solución paso a paso y una respuesta final parseable tras `####`, lo que permite integrarlo en una interfaz educativa que muestre el desarrollo y valide el resultado.
- Generación de datasets sintéticos de problemas matemáticos resueltos: dado su formato de salida estable, se puede usar para producir pares problema-solución y ampliar corpus de entrenamiento para modelos mayores.
- Verificación de cadenas de razonamiento en pipelines de evaluación: su salida estructurada permite extraer la respuesta final y compararla automáticamente con la referencia.
- Razonamiento deductivo sobre bases de reglas: con el formato `Premises`/`Question` responde yes/no/unknown, útil para prototipos de sistemas expertos ligeros sobre vocabulario controlado.
- Despliegue en entornos con recursos limitados: con 1,36B parámetros y pesos bfloat16 (unos 2,7 GB de repositorio), cabe en GPUs de consumo para inferencia offline o en el borde.
- Investigación y docencia sobre pipelines de entrenamiento: sirve como referencia reproducible de un ciclo completo preentrenamiento → SFT → RFT → GRPO en un modelo pequeño.
- Evaluación comparativa de modelos pequeños: sus métricas publicadas en GSM8K, SVAMP y ProofWriter permiten usarlo como baseline en estudios de razonamiento matemático a escala reducida.

## Benchmarks y rendimiento

Resultados publicados por los autores (decodificación greedy salvo indicación; Majority@8 y Pass@8 con 8 muestras a temperatura 0,7; test sets retenidos y decontaminados con 13-gramas):

| Benchmark | Greedy | Majority@8 | Pass@8 |
|---|---|---|---|
| GSM8K (1.319) | 46,3 | 53,0 | 70,0 |
| SVAMP (300) | 57,3 | 61,0 | 79,7 |
| MATH-500 (500, 1.024 tokens) | 20,0 | 25,4 | 48,2 |
| ProofWriter depth-5 (2.100) | 66,0 | 68,7 | 90,3 |
| Aritmética sintética, 1-4 pasos | 95,4 | 94,0 | 98,0 |
| Aritmética sintética, 5-8 pasos | 72,4 | 78,0 | 86,0 |
| Lógica sintética en inglés | 97,8 | 98,5 | 100,0 |

Precisión greedy de ProofWriter por profundidad de prueba (%, 350 preguntas por nivel):

| Depth 0 | Depth 1 | Depth 2 | Depth 3 | Depth 4 | Depth 5 |
|---|---|---|---|---|---|
| 99 | 83 | 69 | 63 | 49 | 33 |

Variabilidad entre semillas en GSM8K (3 semillas): pass@1 45,2 ± 0,1; majority@8 53,1 ± 0,3; pass@8 70,7 ± 0,5.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2,7-3 GB solo para pesos, más overhead de activaciones y caché KV (contexto máximo de 2.048 tokens).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,4-1,6 GB; en 4 bits, en torno a 0,8-1 GB (no se publican pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060/4060, RTX 4090); A100 o H100 para mayor throughput o lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y superiores; en GPUs de 8 GB con margen ajustado en bfloat16.
- Opciones de despliegue: transformers >= 5.0 (requisito declarado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Precisión greedy (%) medida con el scorer del proyecto; los modelos abiertos recibieron algunos ejemplos resueltos en el formato de respuesta (8 para matemáticas, 6 para lógica):

| Modelo | Parámetros | GSM8K | SVAMP | ProofWriter depth-5 | Contexto | Licencia |
|---|---|---|---|---|---|---|
| SmolLM2-135M | 135M | 1,1 | 2,7 | 17,2 | no disponible | Apache-2.0 |
| SmolLM2-360M | 360M | 4,3 | 21,3 | 27,2 | no disponible | Apache-2.0 |
| Qwen2.5-0.5B | 0,5B | 34,6 | 45,0 | 34,2 | no disponible | Apache-2.0 |
| SmolLM2-1.7B | 1,7B | 27,1 | 48,3 | 22,4 | no disponible | Apache-2.0 |
| Qwen2.5-1.5B | 1,5B | 62,2 | 72,3 | 45,9 | no disponible | Apache-2.0 |
| Logi-Luffy | ~1,31B | 46,3 | 57,3 | 66,0 | 2.048 | CC-BY-4.0 |

Logi-Luffy supera a Qwen2.5-0.5B y SmolLM2-1.7B en GSM8K y SVAMP, y destaca en ProofWriter depth-5 (66,0) frente a todos los comparados, aunque el modelo fue fine-tuneado sobre el split de entrenamiento de ProofWriter mientras que los abiertos solo vieron 6 ejemplos. Queda por debajo de Qwen2.5-1.5B en GSM8K (46,3 frente a 62,2) y SVAMP (57,3 frente a 72,3). Las licencias de los modelos comparados se indican según conocimiento general y no proceden de la información proporcionada.

## Limitaciones y advertencias

- Solo matemáticas y lógica: no es un modelo conversacional ni de propósito general.
- Rendimiento débil en problemas más largos que los vistos en entrenamiento (aritmética de 5-8 pasos) y en matemáticas de nivel competición (MATH-500: 20,0 greedy).
- Se deja engañar con facilidad por números irrelevantes en un problema verbal.
- La lógica en inglés se aprendió de ProofWriter: con vocabulario fuera de ese conjunto puede citar mal las reglas y responder `unknown`.
- Puede dar respuestas incorrectas con alta confianza; es necesario revisar los pasos.
- Solo inglés y contexto de 2.048 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos de los datasets de entrenamiento (ODC-By 1.0, MIT, CC-BY-4.0) si se redistribuye el modelo.
- Requiere `transformers >= 5.0`, lo que puede limitar la compatibilidad con stacks antiguos.
- No se documentan sesgos específicos más allá de los derivados de los datos matemáticos y lógicos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShigaGo9/logi-luffy-1.3B
- FineMath-4+: https://huggingface.co/datasets/HuggingFaceTB/finemath
- TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Orca-Math: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- ProofWriter: https://huggingface.co/datasets/tasksource/proofwriter
