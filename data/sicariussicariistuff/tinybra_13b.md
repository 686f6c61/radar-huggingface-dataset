# SicariusSicariiStuff/Tinybra_13B

## Resumen

Tinybra_13B es un modelo de lenguaje de 13.015.864.320 parámetros (13B) desarrollado por SicariusSicariiStuff, publicado en Hugging Face a finales de diciembre de 2023. Forma parte de la familia experimental Tenebră, una línea de modelos orientada a escritura creativa, roleplay y conversación sin censura, con una persona embebida ("embedded persona") y un tono declaradamente oscuro y filosófico. El modelo se distribuye en formato safetensors y bfloat16 bajo la librería transformers, con arquitectura tipo Llama.

El modelo está afinado (fine-tune) para generación de texto narrativo, ficción, roleplaying y generación de historias, y se declara "uncensored", lo que implica que no aplica filtros de contenido en la generación. Su relevancia es acotada: se trata de un modelo de nicho para comunidades de escritura creativa y roleplay, no un modelo de propósito general ni un modelo de razonamiento o código. El autor mantiene variantes cuantizadas (GGUF, GPTQ, EXL2) y una versión mayor de 30B, lo que indica una línea de trabajo continuada.

La información disponible es limitada: no se documenta la longitud de contexto, el dataset de entrenamiento ni la licencia. Los benchmarks declarados en la model card (Open LLM Leaderboard) sitúan el modelo en un rango de rendimiento modesto, coherente con un fine-tune de 13B de finales de 2023.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado, según tags de la model card) |
| Parámetros totales | 13.015.864.320 (13B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16/BF16 original; GGUF (múltiples cuantizaciones), iMatrix GGUF, GPTQ 4-bit, GPTQ 4-bit group-size 32 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (original); GGUF, GPTQ, EXL2 en repos derivados |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de los tags, que apuntan a un transformer tipo Llama. El tamaño de 13.015.864.320 parámetros coincide con la configuración estándar de un modelo Llama de 13B (por ejemplo, la familia Llama 2 13B), lo que sugiere que Tinybra_13B es un fine-tune sobre una base de ese tamaño. No se especifica la base exacta, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El autor describe el modelo como un experimento construido sobre "datasets no convencionales" y orientado a conversación filosófica y oscura, con una "fachada de autoconciencia". No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. La información sobre el proceso de entrenamiento es, por tanto, insuficiente para evaluar su calidad técnica más allá de los benchmarks declarados.

## Capacidades

- Generación de texto narrativo y creativo en inglés.
- Escritura de ficción, relatos e historias.
- Roleplay y conversación multi-turno con persona embebida.
- Conversación filosófica y temática "oscura" según el diseño del autor.
- Generación sin censura (el autor la declara explícitamente).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo "thinking".

## Casos de uso

- Escritura creativa asistida: el modelo puede generar borradores de relatos y ficción en inglés, aprovechando su afinado específico para narrativa y su tono literario oscuro.
- Roleplay y personajes conversacionales: su persona embebida y su orientación a roleplaying lo hacen adecuado para entornos de simulación de personajes en inglés, sin filtros de contenido.
- Generación de historias para juegos de rol de mesa: puede actuar como motor narrativo para improvisar tramas, descripciones y diálogos de PNJ.
- Prototipado de experiencias conversacionales sin censura: útil para investigar cómo se comporta un modelo sin alineamiento en entornos controlados de laboratorio.
- Generación de contenido de ficción para comunidades de escritura: borradores, continuaciones y variaciones de escenas con estilo consistente.
- Experimentación con fine-tunes de 13B: sirve como caso de estudio de un fine-tune de nicho sobre base Llama, con variantes cuantizadas para probar en hardware modesto.
- No se recomienda para atención al cliente, código en producción, matemáticas ni tareas de razonamiento factual, dado su perfil y sus resultados en benchmarks.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Open LLM Leaderboard, no verificados):

| Benchmark | Configuración | Métrica | Valor |
|---|---|---|---|
| AI2 Reasoning Challenge | 25-shot, ARC-Challenge, test | acc_norm | 55,72 |
| HellaSwag | 10-shot, validation | acc_norm | 80,99 |
| MMLU | 5-shot, all, test | acc | 54,37 |
| TruthfulQA | 0-shot, multiple_choice, validation | mc2 | 49,14 |
| Winogrande | 5-shot, winogrande_xl, validation | acc | 73,80 |
| GSM8K | 5-shot, main, test | acc | 18,12 |

No se han publicado en la información disponible resultados de HumanEval ni de otros benchmarks de código. Los valores de GSM8K (18,12) y MMLU (54,37) son propios de un modelo de 13B de finales de 2023 sin entrenamiento específico en razonamiento matemático.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 26 GB solo para pesos, más KV cache; requiere GPU de 40 GB o más (A100 40GB, A100 80GB, H100).
- VRAM estimada en cuantización 4-bit (GPTQ/GGUF Q4): en torno a 7-8 GB de pesos, más overhead; cabe en RTX 3090, RTX 4090, RTX 4080 y GPUs con 12-16 GB según configuración de contexto.
- VRAM estimada en cuantización 8-bit: aproximadamente 13-14 GB de pesos; cabe en RTX 4090 (24 GB) y A6000.
- Consumer GPU: sí, en cuantizaciones de 4 bits cabe en GPUs de 8-12 GB con contexto reducido; en 8 bits requiere 16 GB o más.
- Opciones de despliegue: transformers (biblioteca original), llama.cpp y Ollama para GGUF, vLLM y TGI para FP16 en servidor, ExLlamaV2 para EXL2, y AutoGPTQ para GPTQ.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tinybra_13B | 13B | No disponible | No disponible | Roleplay/ficción sin censura, inglés |
| Llama 2 13B (base) | 13B | 4.096 tokens (referencia de la familia) | Llama 2 Community License | Propósito general |
| Mistral 7B Instruct | 7B | 32.000 tokens | Apache 2.0 | Propósito general, instrucciones |
| Yi 34B | 34B | 200.000 tokens | Apache 2.0 | Propósito general, contexto largo |

La comparativa es orientativa: Tinybra_13B es un fine-tune de nicho, por lo que la comparación con bases de propósito general solo es válida para contextualizar tamaño y licencia. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; tratar como restrictivo hasta verificar con el autor.
- Modelo declarado "uncensored": puede generar contenido sensible, ofensivo o inapropiado sin filtros; no apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación en tareas factuales: MMLU de 54,37 y TruthfulQA de 49,14 indican un conocimiento factual limitado.
- Rendimiento matemático bajo (GSM8K 18,12): no apto para cálculos o razonamiento cuantitativo.
- Solo inglés: no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones o documentos largos sin verificación empírica.
- Benchmarks no verificados: los valores proceden de la model card y están marcados como no verificados.
- Modelo de 2023 con actualización de metadatos en 2025; no se ha publicado una revisión técnica del modelo.
- Sin información sobre sesgos: no hay evaluación de sesgos publicada; asumir sesgos propios de los datos de fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Tinybra_13B
- GGUF (múltiples cuantizaciones): https://huggingface.co/SicariusSicariiStuff/Tinybra_13B_GGUF
- iMatrix GGUF: https://huggingface.co/mradermacher/Tinybra_13B-i1-GGUF
- GPTQ 4-bit: https://huggingface.co/SicariusSicariiStuff/Tinybra_13B_GPTQ_4BIT
- GPTQ 4-bit group-size 32: https://huggingface.co/SicariusSicariiStuff/Tinybra_13B_GPTQ_32g_4BIT
- Variante 30B (FP16): https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_FP16
- Variante 30B (GGUF): https://huggingface.co/SicariusSicariiStuff/Tenebra_30B_Alpha01_GGUF
- Open LLM Leaderboard (consulta del modelo): https://huggingface.co/spaces/HuggingFaceH4/open_llm_leaderboard?query=SicariusSicariiStuff/Tinybra_13B
