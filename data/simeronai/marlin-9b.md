# SimeronAI/Marlin-9B

## Resumen
Marlin-9B es un modelo de lenguaje de 9B parámetros desarrollado por SimeronAI (Simeron Technologies) mediante un ajuste fino sobre Qwen/Qwen3.5-9B. Su propuesta principal es el "razonamiento silencioso": gracias al método Marlin de memoria KV (arXiv:2612.39723), el modelo emite respuestas visibles muy cortas mientras mantiene la capacidad de razonar internamente, sin añadir parámetros adicionales a la arquitectura base.

Es relevante porque mejora la eficiencia de decodificación sin sacrificar precisión: según la model card pasa de 40,8 s a 15,5 s por consulta (a 100 GB/s) y reduce las respuestas visibles de 770,5 a 98,3 tokens, con un diseño estándar k=1 compatible directamente con vLLM, transformers, Ollama y llama.cpp.

Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y GGUF, y declara 4.415 descargas y 10 likes en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForCausalLM (32 capas, hidden size 4.096, 16 cabezas Q / 4 KV) |
| Parámetros totales | 8.953.803.264 (≈9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | BF16 (17,0 GB) y 4-bit (5,3 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
Marlin-9B conserva exactamente la arquitectura híbrida de 32 capas de Qwen/Qwen3.5-9B, con hidden size de 4.096, 16 cabezas de atención Q y 4 KV, y vocabulario de 248.320 tokens. El ajuste fino aplica el método Marlin de memoria KV, que añade cero parámetros extra: el modelo se ejecuta como pesos estándar k=1, aunque el paper también documenta resultados con k=8.

La model card indica que el mejor rendimiento se obtiene con decodificación estándar k=1 (supera a k=8 en 5 de 6 exámenes core, 68,3% frente a 66,4% de media). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento en modo silencioso, con emisión de respuestas visibles muy cortas.
- Razonamiento científico y matemático (GPQA Diamond, MATH-500, MMLU-Redux, MMLU-Pro, GSM8K).
- Generación de código (HumanEval, MBPP, LiveCodeBench v6) y evaluación de código (CRUXEval).
- Seguimiento de instrucciones (IFEval prompt-strict).
- Compatibilidad con decodificación greedy k=1 estándar en vLLM, transformers, Ollama y llama.cpp.
- Idiomas: inglés (única lengua declarada).
- No se documentan capacidades de tool calling, uso de agentes, visión o audio en la información disponible.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto de 262.144 tokens y respuestas visibles cortas (98,3 tokens de media), lo que reduce coste de salida en producciones de diálogo.
- Generación de código en producción: su rendimiento en HumanEval (90,8%) y MBPP (82,5%) lo hace adecuado para asistentes de autocompletado y revisión de código en pipelines de integración continua, siempre que se requiera inglés.
- Resolución de problemas científicos y matemáticos: alcanza 62,1% en GPQA Diamond con 5,0 tokens visibles por tarea, útil en sistemas de tutoría o consulta técnica donde la respuesta concisa es preferible.
- Investigación en eficiencia de inferencia: reproducción de resultados del método Marlin KV-memory (arXiv:2612.39723) con pesos abiertos y compatibles con transformers ≥5.2.0.
- Despliegue en entornos con GPU limitada: su versión 4-bit (5,3 GB) facilita la ejecución en GPU de consumo y ajusta el tiempo de decodificación a 15,5 s por consulta a 100 GB/s.
- Clasificación y resumen de documentación técnica en inglés: el modelo base y el ajuste están orientados a texto en inglés, con salidas concisas que favorecen pipelines automatizados de análisis.

## Benchmarks y rendimiento

| Benchmark | Métrica | Marlin-9B | Qwen3.5-9B (Base) | Marlin-4B | Gemma 3 12B | Mistral Small 3.2 24B |
|---|---|---|---|---|---|---|
| GPQA Diamond | Pass@1 | 62,1 | 49,5 | 54,0 | 35,4 | 52,0 |
| MATH-500 | Pass@1 | 73,4 | 78,4 | 71,8 | 77,4 | 71,4 |
| HumanEval | Pass@1 | 90,8 | 88,4 | 86,6 | 84,2 | 81,1 |
| MBPP | Pass@1 | 82,5 | 82,1 | 77,8 | 80,9 | 75,5 |
| IFEval | Prompt Strict | 74,9 | 81,9 | 78,4 | 80,6 | 72,3 |
| LiveCodeBench v6 | Pass@1 | 26,3 | 32,6 | 27,4 | 25,1 | 28,0 |
| Media 6 exámenes | Mean (%) | 68,3 | 68,8 | 66,0 | 63,9 | 63,4 |
| Decode estimado (100 GB/s) | Segundos / pregunta | 15,5 s | 40,8 s | 11,2 s | 37,9 s | 78,4 s |
| Respuesta visible media | Tokens / pregunta | 98,3 | 770,5 | 149,5 | 505,9 | 548,2 |

Benchmarks adicionales documentados en la model card (k=8, held-out): 86,2 MMLU-Redux, 70,4 MMLU-Pro, 93,2 GSM8K, 69,5 CRUXEval y 6,7 HMMT 25 (media de 10 exámenes: 71,8%). Protocolo zero-shot greedy (temperature=0.0, max_tokens=2048 en los baselines, B=512 en Marlin).

## Requisitos de hardware
- VRAM estimada: 17,0 GB en BF16 y 5,3 GB en 4-bit para Marlin-9B.
- GPU recomendadas: en BF16 cabe en A100 40/80 GB y H100; en 4-bit puede ejecutarse en RTX 4090, L40S y similares con 8-24 GB.
- Compatible con GPU de consumo en cuantización 4-bit (5,3 GB).
- Opciones de despliegue: vLLM, transformers (≥5.2.0), Ollama y llama.cpp mediante pesos GGUF.
- Latencia/throughput estimados: 15,5 s por consulta a 100 GB/s, frente a 40,8 s del base Qwen3.5-9B; 98,3 tokens visibles de media por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (media 6 exámenes) |
|---|---|---|---|---|
| Marlin-9B | 9B | 262.144 | Apache-2.0 | 68,3% |
| Qwen3.5-9B (base) | 9B | 262.144 | Apache-2.0 | 68,8% |
| Marlin-4B | 4B | 262.144 | Apache-2.0 | 66,0% |
| Gemma 3 12B | 12B | no disponible | no disponible | 63,9% |
| Mistral Small 3.2 24B | 24B | no disponible | no disponible | 63,4% |

## Limitaciones y advertencias
- Solo idioma inglés declarado; su uso en castellano no está soportado oficialmente.
- Sesgos conocidos no documentados en la model card; se heredan potencialmente los del base Qwen/Qwen3.5-9B.
- Riesgo de alucinación no evaluado específicamente; el modo silencioso reduce texto visible, lo que dificulta auditar el razonamiento interno.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el fichero LICENSE del repositorio.
- El "razonamiento silencioso" puede ocultar errores en respuestas extremadamente cortas; los benchmarks bajan en IFEval y LiveCodeBench frente al base.
- Requiere transformers ≥5.2.0 y k=1 como configuración recomendada; k=8 rinde ligeramente peor.

## Enlaces
- Hugging Face: https://huggingface.co/SimeronAI/Marlin-9B
- Paper: https://arxiv.org/abs/2612.39723
- Página del paper en HF: https://huggingface.co/papers/2612.39723
- GitHub: https://github.com/simeronAI/marlin
- Licencia: https://huggingface.co/SimeronAI/Marlin-9B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
