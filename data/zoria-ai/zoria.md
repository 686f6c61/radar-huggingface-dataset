# zoria-ai/Zoria

## Resumen

Zoria es un modelo de lenguaje de 31 273 088 876 parámetros desarrollado por zoria-ai, obtenido mediante ajuste fino (finetune) del modelo base google/gemma-4-31B-it. Está especializado en ucraniano y en inglés, e incorpora capacidades de razonamiento. Según la model card, su objetivo es ofrecer el mejor rendimiento en la Ukrainian LLM Leaderboard, con un rango medio de 1,41 y el primer puesto en 14 de las 17 columnas evaluadas, incluyendo ZNO, MMLU, TriviaQA, ARC, Winogrande, Belebele, GSM8K, IFEval, SQuAD y XLSum.

El modelo se distribuye en formato safetensors con cuantización FP8 (compressed-tensors) y está pensado para servirse con vLLM, lo que facilita su despliegue en producción con un contexto declarado de 256K tokens. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, algo relevante para equipos que necesiten un modelo fuerte en ucraniano sin depender de soluciones propietarias.

La relevancia actual de Zoria reside en la escasez de modelos abiertos de gran tamaño con rendimiento competitivo en ucraniano: la mayoría de alternativas (Lapa, MamayLM) son de menor tamaño (12B-27B) y obtienen resultados claramente inferiores en los benchmarks publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); detalles internos no disponibles |
| Parámetros totales | 31 273 088 876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según la model card) |
| Tipos de cuantización | FP8 (compressed-tensors); no se detallan otras variantes |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 33,3 GB) |

## Arquitectura y entrenamiento

Zoria es un ajuste fino del modelo google/gemma-4-31B-it, por lo que hereda la arquitectura transformer del modelo base. La model card no detalla la composición del dataset de ajuste fino, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO; tampoco se especifican innovaciones técnicas propias más allá de la cuantización FP8 con compressed-tensors, que reduce el peso del modelo y acelera la inferencia en hardware compatible.

El foco del entrenamiento parece haber sido la adaptación al ucraniano y la mejora del razonamiento, a juzgar por las etiquetas "ukrainian" y "reasoning" y por los benchmarks orientados a conocimiento curricular ucraniano (ZNO) y a tareas de razonamiento (GSM8K, ARC, IFEval). No se dispone de información sobre la metodología exacta de ajuste ni sobre el volumen de datos en ucraniano empleado.

## Capacidades

- Generación de texto y conversación multi-turno en ucraniano e inglés.
- Razonamiento explícito (etiquetas think) según la etiqueta "reasoning" de la model card.
- Resolución de problemas matemáticos (GSM8K en ucraniano: 94,39 de exact match).
- Conocimiento curricular ucraniano: historia, lengua y literatura, geografía y matemáticas (ZNO).
- Comprensión lectora y question answering (SQuAD uk: 71,71 de F1; TriviaQA uk: 67,59 de exact match).
- Razonamiento de sentido común y elección múltiple (Winogrande uk: 88,08; ARC-Challenge uk: 96,93; Belebele ukr_Cyrl: 95,67).
- Traducción en-uk y uk-en (WMT24++: 30,63 BLEU; FLORES-200: 37,09 BLEU).
- Resumen de textos en ucraniano (XLSum uk: 6,82 BLEU).
- Seguimiento de instrucciones (IFEval uk: 82,26 de prompt-level strict accuracy).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en ucraniano: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, manteniendo el hilo de consultas complejas y respondiendo con fluidez en ucraniano e inglés.
- Generación y revisión de documentación técnica en ucraniano: su buen rendimiento en IFEval (82,26) y su capacidad de seguir instrucciones lo hacen adecuado para redactar manuales, guías y textos normativos con formato controlado.
- Traducción en-uk y uk-en en pipelines de localización: los resultados en WMT24++ (30,63 BLEU) y FLORES-200 (37,09 BLEU) permiten integrarlo como motor de traducción para contenidos corporativos y webs.
- Resumen automático de noticias y documentos largos: con 256K de contexto y capacidad de resumen (XLSum uk), puede condensar informes extensos o actas en ucraniano.
- Asistencia educativa: resolución de ejercicios de matemáticas (GSM8K uk: 94,39) y preguntas de historia, geografía y lengua ucranianas (ZNO), útil para plataformas de preparación de exámenes.
- Extracción de respuestas sobre base documental: question answering sobre corpus en ucraniano (SQuAD uk, TriviaQA uk) para construir asistentes de consulta interna o atención al ciudadano.
- Razonamiento multi-paso en agentes: la etiqueta "reasoning" y el soporte de vLLM permiten desplegarlo como motor de agentes que necesiten planificación y ejecución de pasos intermedios, aunque el soporte explícito de tool calling no está documentado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Benchmark | Zoria | MamayLM | Lapa |
|---|---|---|---|
| ZNO: historia de Ucrania | 88,45 | 83,28 (MamayLM-27B v2) | 79,03 (Lapa-12B) |
| ZNO: lengua y literatura ucranianas | 74,78 | 54,43 (MamayLM-27B v2) | 50,30 (Lapa v0.1.2) |
| ZNO: geografía | 97,02 | 89,28 (MamayLM-27B v2) | 83,43 (Lapa-12B) |
| ZNO: matemáticas | 97,83 | 32,61 (MamayLM-12B v2) | 42,75 (Lapa-12B) |
| Global MMLU (uk) | 89,08 | 67,58 (MamayLM-27B v2) | 62,84 (Lapa-12B) |
| TriviaQA (uk) | 67,59 | 25,57 (MamayLM-27B v2) | 48,85 (Lapa-12B) |
| ARC-Challenge (uk) | 96,93 | 87,88 (MamayLM-12B v2) | 71,08 (Lapa v0.1.2) |
| ARC-Easy (uk) | 96,84 | 83,92 (MamayLM-27B v2) | 79,12 (Lapa-12B) |
| Winogrande (uk) | 88,08 | 70,64 (MamayLM-27B v2) | 70,64 (Lapa-12B) |
| Belebele (ukr_Cyrl) | 95,67 | 91,00 (MamayLM-27B v2) | 88,44 (Lapa-12B) |
| GSM8K (uk) | 94,39 | no disponible | no disponible |
| IFEval (uk) | 82,26 | no disponible | no disponible |
| SQuAD (uk) | 71,71 (F1) | no disponible | no disponible |
| XLSum (uk) | 6,82 (BLEU) | no disponible | no disponible |
| WMT24++ en-uk | 30,63 (BLEU) | no disponible | no disponible |
| FLORES-200 en-uk / uk-en | 37,09 (BLEU) | no disponible | no disponible |
| Long FLORES en-uk / uk-en | 37,70 (BLEU) | no disponible | no disponible |

El autor indica que estos resultados están pendientes de confirmación en la Ukrainian LLM Leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 31-35 GB para los pesos, más overhead de KV cache; con contexto de 256K el consumo de KV cache puede crecer de forma significativa.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para contexto largo; para contexto moderado, una RTX 4090 24 GB no es suficiente en FP8 sin offloading.
- Cabe en GPU de consumo: no de forma nativa en FP8; requeriría cuantizaciones adicionales (no publicadas) o descarga a CPU/offloading.
- Opciones de despliegue: vLLM (librería declarada), con soporte de compressed-tensors para FP8; no se documentan otros runners (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Global MMLU uk) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria | 31B | 256K | 89,08 | Apache 2.0 | Hugging Face (zoria-ai/Zoria) |
| MamayLM-27B v2 | 27B | no disponible | 67,58 | no disponible | Hugging Face |
| Lapa-12B | 12B | no disponible | 62,84 | no disponible | Hugging Face |

Zoria supera a MamayLM-27B v2 y Lapa-12B en todas las columnas comparadas de la model card, con una diferencia especialmente marcada en matemáticas (ZNO: 97,83 frente a 32,61 y 42,75) y en TriviaQA (67,59 frente a 25,57 y 48,85). No se dispone de comparación con modelos multilingües generalistas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados; deben tomarse con cautela hasta su confirmación en la leaderboard.
- El modelo está especializado en ucraniano e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en preguntas factuales fuera del dominio ucraniano.
- Sesgos conocidos: no disponibles en la información proporcionada; el ajuste fino sobre datos curriculares ucranianos puede introducir sesgos de dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-31B-it, ya que el finetune hereda posibles restricciones adicionales.
- El despliegue en FP8 requiere hardware compatible y vLLM con soporte de compressed-tensors; no se han publicado cuantizaciones GGUF para CPU o GPU de consumo.
- El contexto de 256K implica un consumo elevado de memoria KV cache; en producción conviene limitar la ventana efectiva según el hardware.
- No se documenta soporte de tool calling ni capacidades multimodales, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-ai/Zoria
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Ukrainian LLM Leaderboard: https://huggingface.co/spaces/lang-uk/ukrainian-llm-leaderboard
- Canal de Telegram: https://t.me/zoria_lm
- Dataset ZNO: https://huggingface.co/datasets/osyvokon/zno
- Dataset Global MMLU: https://huggingface.co/datasets/CohereLabs/Global-MMLU
- Dataset TriviaQA uk: https://huggingface.co/datasets/INSAIT-Institute/trivia_qa_ukr
- Dataset ARC-Challenge uk: https://huggingface.co/datasets/INSAIT-Institute/arc-challenge_ukr
- Dataset ARC-Easy uk: https://huggingface.co/datasets/INSAIT-Institute/arc-easy_ukr
- Dataset Winogrande uk: https://huggingface.co/datasets/INSAIT-Institute/winogrande_ukr
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset GSM8K uk: https://huggingface.co/datasets/INSAIT-Institute/gsm8k_ukr
- Dataset IFEval uk: https://huggingface.co/datasets/INSAIT-Institute/ifeval_ukr
- Dataset SQuAD uk: https://huggingface.co/datasets/FIdo-AI/ua-squad
- Dataset XLSum: https://huggingface.co/datasets/csebuetnlp/xlsum
- Dataset WMT24++: https://huggingface.co/datasets/google/wmt24pp
- Dataset FLORES-200: https://huggingface.co/datasets/facebook/flores
- Dataset Long FLORES: https://huggingface.co/datasets/robinhad/long_flores
