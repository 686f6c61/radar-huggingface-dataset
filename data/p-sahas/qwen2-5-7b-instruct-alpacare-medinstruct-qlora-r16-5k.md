# p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k

## Resumen

p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k es un ajuste fino del modelo Qwen2.5-7B-Instruct de Alibaba, especializado en dominios médico y sanitario mediante QLoRA. Lo desarrolla el usuario independiente p-sahas, autofinanciado con cómputo en Google Colab, y se publica como pesos fusionados en 16 bits (no como adaptador). El objetivo es explorar la adaptación de un modelo generalista de 7.600 millones de parámetros a tareas de pregunta-respuesta médica y explicación de terminología clínica en inglés.

El modelo parte de la arquitectura Qwen2.5 (transformer decoder-only) y se entrena sobre un subconjunto limpio y deduplicado del dataset lavita/AlpaCare-MedInstruct-52k, usando Unsloth QLoRA con enmascaramiento de pérdida solo en respuestas (train_on_responses_only) y regularización NEFTune. El resultado es un modelo conversacional de dominio médico orientado a uso educativo e investigación, no a despliegue clínico.

Es relevante ahora como ejemplo reproducible de flujo QLoRA sobre un modelo base consolidado, con métricas de validación publicadas (loss, perplejidad, ROUGE-L y evaluación por LLM juez). Su licencia Apache-2.0 facilita la experimentación, aunque las limitaciones del dataset sintético y el tamaño reducido de la muestra de entrenamiento condicionan su fiabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct; no confirmada en la model card) |
| Tipos de cuantización | pesos fusionados en 16 bits (bfloat16/float16); cuantización GGUF mencionada como uso downstream posible, no publicada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base; verificar términos del dataset) |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la arquitectura Qwen2.5-7B, sin modificaciones estructurales. El ajuste se realiza con QLoRA de rango 16 sobre el modelo base cuantizado, usando la librería Unsloth, con enmascaramiento de pérdida aplicado únicamente a los tokens de respuesta (train_on_responses_only) y regularización NEFTune. Posteriormente, los adaptadores LoRA se fusionan en pesos completos de 16 bits, generando un checkpoint autónomo que puede cargarse directamente con transformers sin necesidad de PEFT.

El entrenamiento utiliza un subconjunto limpio y deduplicado de 4.800 ejemplos del dataset lavita/AlpaCare-MedInstruct-52k durante 2 épocas. No se documenta en la información disponible el número total de tokens procesados, la composición detallada del dataset ni si hubo fases de RLHF o DPO posteriores. El dataset de origen contiene pares instrucción-respuesta de naturaleza sintética o curada, no guías clínicas revisadas por pares, lo que condiciona la calidad y cobertura del ajuste.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (roles system/user/assistant).
- Respuesta a preguntas médicas de tipo educativo y explicación de terminología clínica en lenguaje accesible.
- Resumen de notas clínicas de ejemplo.
- Seguimiento de instrucciones médicas dentro del dominio del dataset AlpaCare.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base Qwen2.5 lo soporta, pero no se verifica tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card; rendimiento en otros idiomas no verificado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Exploración educativa de pregunta-respuesta médica: el modelo responde consultas de estudiantes de medicina o divulgación sanitaria en inglés, aprovechando el ajuste sobre AlpaCare para generar explicaciones estructuradas de conceptos clínicos.
- Explicación de terminología clínica a pacientes: se puede usar para reformular jerga médica en lenguaje llano en materiales de educación para la salud, siempre con revisión humana.
- Resumen de notas clínicas de ejemplo: útil en entornos de demostración o docencia para condensar historiales ficticios o anonimizados.
- Benchmarking de flujos QLoRA: sirve como referencia reproducible para comparar técnicas de ajuste eficiente (completion-only masking, NEFTune, fusión de adaptadores) sobre Qwen2.5-7B.
- Punto de partida para ajustes posteriores: base para SFT específico de dominio, alineamiento de seguridad con DPO/RLHF o cuantización GGUF para sandboxes locales educativos.
- Evaluación de seguridad y red-teaming: la model card menciona comparaciones de seguridad y A/B ciego, por lo que puede emplearse como sujeto de pruebas en pipelines de evaluación de riesgos en IA sanitaria.
- Generación de material docente simulado: creación de casos clínicos ficticios y preguntas de autoevaluación para cursos, con revisión por profesionales.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Métrica | Dataset | Valor |
|---|---|---|
| Validation Loss | lavita/AlpaCare-MedInstruct-52k | 0,6944 |
| Validation Perplexity | lavita/AlpaCare-MedInstruct-52k | 2,0 |
| ROUGE-L F1 | lavita/AlpaCare-MedInstruct-52k | 0,4134 |
| Gemini Judge (gemini-3.5-flash-lite, escala 1-5) | lavita/AlpaCare-MedInstruct-52k | 3,83 |
| Blind A/B Win Rate vs Base (%) | lavita/AlpaCare-MedInstruct-52k | 0,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible. El win rate del 0 % frente al modelo base en comparación A/B ciega sugiere que, según el propio autor, el ajuste no supera de forma medible al base en preferencia humana/LLM juez.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más para contexto largo.
- VRAM en cuantización 8 bits: alrededor de 8-9 GB; en 4 bits (si se genera GGUF), alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alta concurrencia; RTX 4090 (24 GB) para 16 bits con contexto moderado; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 a 16 bits con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (snippet oficial), vLLM, TGI (tag text-generation-inference), llama.cpp/Ollama previa conversión a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k | 7,6 B | no disponible | Médico educativo (inglés) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 tokens (según documentación del base) | Generalista | Apache-2.0 | Hugging Face |
| Meditron-7B | 7 B | no disponible | Médico | Llama 2 (uso restringido) | Hugging Face |
| BioMistral-7B | 7 B | no disponible | Biomédico | Apache-2.0 | Hugging Face |

La comparación con Meditron-7B y BioMistral-7B se ofrece como referencia de categoría; no se dispone de resultados de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un dispositivo médico y no debe usarse para diagnóstico, prescripción, triaje ni atención clínica real.
- Riesgo elevado de alucinación médica: el dataset de entrenamiento es sintético o curado, no guías clínicas revisadas por pares, y puede omitir contraindicaciones críticas.
- Muestra de entrenamiento pequeña (4.800 ejemplos, 2 épocas): cobertura limitada de enfermedades raras y protocolos clínicos actualizados.
- Sesgos demográficos y lingüísticos heredados del preentrenamiento y de corpus médicos centrados en inglés.
- Solo inglés: rendimiento en castellano u otros idiomas no verificado.
- El win rate A/B ciego del 0 % frente al base indica que el ajuste no mejora la preferencia en la evaluación del autor; conviene validar antes de cualquier uso.
- Licencia Apache-2.0 para los pesos, pero deben revisarse los términos del dataset lavita/AlpaCare-MedInstruct-52k para usos derivados.
- En producción, cualquier aplicación debe combinarse con recuperación sobre fuentes clínicas autorizadas y supervisión de profesionales sanitarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k
- Adaptador LoRA: https://huggingface.co/p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-LoRA
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset AlpaCare-MedInstruct-52k: https://huggingface.co/datasets/lavita/AlpaCare-MedInstruct-52k
- Paper Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
- Paper AlpaCare (arXiv:2310.14558): https://arxiv.org/abs/2310.14558
- Paper QLoRA (arXiv:2305.14314): https://arxiv.org/abs/2305.14314
- Paper NEFTune (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Perfil del autor: https://huggingface.co/p-sahas
