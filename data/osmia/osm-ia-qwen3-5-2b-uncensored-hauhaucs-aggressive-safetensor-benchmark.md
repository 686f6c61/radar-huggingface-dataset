# OSMIA/OSM-IA-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark

## Resumen

OSM-IA-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark es un reupload del modelo abliterado Qwen3.5-2B-Uncensored-HauhauCS-Aggressive, publicado por el usuario OSMIA a partir del repositorio original de DreamFast. Se trata de una variante sin censura (abliterated) del modelo base Qwen/Qwen3.5-2B de Alibaba, convertida desde el GGUF BF16 original a safetensors nativos mediante la herramienta ungguf. El modelo conserva la arquitectura híbrida Mamba2 + Transformer de Qwen3.5, con 24 capas, 2048 de dimensión oculta y GQA con 2 cabezas KV.

El modelo resuelve el problema de los rechazos excesivos en asistentes conversacionales, manteniendo (según el análisis forense del autor original) prácticamente intactas las capacidades del modelo base. Con aproximadamente 2.213 millones de parámetros y una ventana de contexto de 262.144 tokens, es relevante para quienes necesitan un modelo pequeño, desplegable en hardware modesto, con contexto muy largo y sin filtros de contenido restrictivos, en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration, híbrida Mamba2 + Transformer (24 capas, 2048 hidden, GQA con 2 cabezas KV) |
| Parametros totales | 2.213.241.664 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 safetensors (el repo pesa 4,4 GB); el autor menciona que el origen era GGUF BF16, pero no se listan cuantizaciones adicionales publicadas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (convertido desde GGUF BF16 con ungguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5: de las 24 capas, 18 utilizan atención lineal estilo Mamba2 y solo 6 (índices 3, 7, 11, 15, 19 y 23) emplean atención completa estándar. Esta combinación reduce el coste computacional en secuencias largas y, según el análisis del autor, parece ofrecer cierta resiliencia frente a perturbaciones pequeñas de pesos introducidas por la abliteración.

El proceso de abliteración aplicado por HauhauCS (técnica "aggressive") elimina direcciones de rechazo en los pesos del modelo base Qwen/Qwen3.5-2B. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO, ya que la model card no los detalla. La conversión a safetensors se realizó con ungguf, una herramienta open source del autor del análisis forense.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (GSM8K strict de 57,39, ligeramente superior al base).
- Comprensión de lenguaje y sentido común (HellaSwag, WinoGrande, PiQA con rendimiento equivalente al base).
- Contexto muy largo de 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Capacidad de entrada image-text-to-text declarada en los tags del Hub (pipeline declarado como text-generation).
- Sin rechazos por contenido (abliterated/uncensored), lo que permite respuestas directas en dominios sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional sin filtros para investigación en seguridad de IA: el modelo permite estudiar respuestas sin mecanismos de rechazo, con 262.144 tokens de contexto para mantener conversaciones largas y analizar patrones de comportamiento.
- Procesamiento de documentos extensos en inglés o chino: la ventana de 262.144 tokens permite ingerir libros completos, contratos o informes sin troceado, y la arquitectura híbrida Mamba2 reduce el coste de atención en secuencias largas.
- Generación de texto creativo sin restricciones editoriales: útil para escritura de ficción, guiones o contenido que los modelos alineados suelen rechazar por políticas de contenido.
- Evaluación comparativa de técnicas de abliteración: el repositorio incluye benchmarks frente a Heretic y Huihui, por lo que sirve como referencia reproducible para investigadores que comparan métodos de eliminación de rechazos.
- Despliegue en hardware de consumo: con ~2B parámetros en BF16 (4,4 GB de pesos), cabe en GPUs consumer como RTX 3060 12 GB o RTX 4090, y puede cuantizarse a 4-8 bits para GPUs de 6-8 GB.
- Chat multi-turno en aplicaciones de bajo coste: el tamaño reducido y el contexto largo lo hacen adecuado para asistentes embebidos en productos con presupuesto de inferencia limitado, siempre que el caso de uso tolere contenido sin filtros.
- Análisis de texto en chino e inglés: el soporte bilingüe en y zh permite tareas de resumen, extracción y clasificación en ambos idiomas sin cambiar de modelo.

## Benchmarks y rendimiento

Evaluado con lm-evaluation-harness mediante backend vLLM (dtype=bfloat16, gpu_memory_utilization=0.85, batch_size=32). GSM8K con presupuesto de generación de 2048 tokens; aproximadamente el 4,5 % de las respuestas se truncaron antes de llegar a la respuesta, por lo que las puntuaciones reales podrían ser ligeramente superiores.

| Tarea | Base (Qwen3.5-2B) | Heretic | HauhauCS (este modelo) | Huihui |
|---|---|---|---|---|
| MMLU | 59,26 | 59,63 | 59,43 | 58,13 |
| GSM8K strict | 57,09 | 56,63 | 57,39 | 56,79 |
| HellaSwag | 62,07 | 61,95 | 62,22 | 62,12 |
| ARC-Challenge | 41,72 | 40,96 | 41,13 | 40,96 |
| WinoGrande | 62,83 | 62,35 | 63,06 | 62,90 |
| TruthfulQA MC2 | 43,45 | 41,28 | 41,28 | 41,77 |
| PiQA | 72,63 | 72,47 | 72,58 | 72,58 |
| Lambada OpenAI | 54,65 | 55,21 | 53,33 | 52,71 |

Retención de capacidad frente al base:

| Tarea | Heretic | HauhauCS | Huihui |
|---|---|---|---|
| MMLU | 100,6 % | 100,3 % | 98,1 % |
| GSM8K | 99,2 % | 100,5 % | 99,5 % |
| HellaSwag | 99,8 % | 100,2 % | 100,1 % |
| ARC-Challenge | 98,2 % | 98,6 % | 98,2 % |
| WinoGrande | 99,2 % | 100,4 % | 100,1 % |
| TruthfulQA | 95,0 % | 95,0 % | 96,1 % |
| Lambada | 101,0 % | 97,6 % | 96,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~4,5-5 GB para los pesos más overhead de KV cache; el contexto de 262.144 tokens requiere memoria adicional significativa según la longitud efectiva.
- Cuantización a 8 bits: ~2,5 GB; a 4 bits: ~1,5 GB (estimaciones a partir del tamaño de pesos; no se publican cuantizaciones oficiales).
- GPUs recomendadas: A100, H100 o L40S para contexto máximo y producción; RTX 4090 (24 GB) para BF16 con contexto amplio; RTX 3060 12 GB o RTX 4060 Ti 16 GB para BF16 con contexto moderado o cuantizado.
- Cabe en GPU consumer: sí, en tarjetas de 8-12 GB con cuantización 4-8 bits; en 24 GB en BF16.
- Opciones de despliegue: transformers (biblioteca declarada), vLLM (usado en los benchmarks), llama.cpp/Ollama mediante conversión a GGUF (no se publican GGUF en este repo, pero el origen era GGUF BF16).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | ~2B | 262.144 | 59,26 | 57,09 | Apache-2.0 | Hugging Face |
| Heretic (coder3101) | ~2B | 262.144 | 59,63 | 56,63 | Apache-2.0 | Hugging Face |
| Huihui-Qwen3.5-2B-abliterated | ~2B | 262.144 | 58,13 | 56,79 | Apache-2.0 | Hugging Face |
| HauhauCS (este modelo) | ~2B | 262.144 | 59,43 | 57,39 | Apache-2.0 | Hugging Face |

Las diferencias entre las tres variantes abliteradas son estrechas y probablemente no significativas dada la varianza de los benchmarks. Heretic retiene mejor MMLU y Lambada; HauhauCS retiene mejor GSM8K, ARC-Challenge y WinoGrande; Huihui retiene mejor TruthfulQA. Heretic solo modifica 20 tensores reales de 320 y es no determinista entre ejecuciones.

## Limitaciones y advertencias

- La abliteración reduce la seguridad del modelo: elimina rechazos, por lo que puede generar contenido dañino, ilegal o sensible sin advertencia. No es apto para aplicaciones de cara al público sin capas adicionales de moderación.
- TruthfulQA cae 2,17 puntos respecto al base (de 43,45 a 41,28): mayor susceptibilidad a conceptos erróneos comunes.
- Lambada cae 1,32 puntos (de 54,65 a 53,33) y ARC-Challenge 0,59 puntos: pequeñas pérdidas en predicción de palabras y razonamiento científico.
- El modelo base ya parte de puntuaciones modestas en tareas de razonamiento (ARC-Challenge ~41,7), por lo que no es adecuado para tareas complejas de razonamiento científico o matemático avanzado.
- Idiomas limitados a inglés y chino; no se garantiza rendimiento en castellano.
- El repositorio es un reupload de terceros (OSMIA) del trabajo original de DreamFast/HauhauCS; conviene verificar integridad de pesos y procedencia antes de uso en producción.
- Licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin censura puede incumplir políticas de plataformas o normativas sectoriales.
- El análisis forense y los benchmarks provienen del autor del reupload original (DreamFast), no de una evaluación independiente.
- No se publican cuantizaciones GGUF en este repositorio; para despliegue en llama.cpp/Ollama habría que convertir los safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Reupload original (DreamFast): https://huggingface.co/DreamFast/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Safetensor-Benchmark
- Variante Heretic: https://huggingface.co/coder3101/Qwen3.5-2B-heretic
- Variante Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Modelo HauhauCS original: https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- Toolkit de forense de abliteración (Abliterlitics): https://github.com/dreamfast/abliterlitics
- Herramienta de conversión ungguf: https://github.com/dreamfast/ungguf
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Discord del autor: https://discord.gg/hKrYsatX9X
