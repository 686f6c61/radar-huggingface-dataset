# XiaofengAlg/CareBot_Medical_multi-llama3-8b-base

## Resumen

CareBot_Medical_multi-llama3-8b-base es un ajuste fino (fine-tune) del modelo Meta-Llama-3-8B de Meta, publicado por el usuario XiaofengAlg en Hugging Face. El modelo está orientado al dominio médico y sanitario, con especial atención a la medicina tradicional china, y se distribuye bajo la licencia Llama 3 con acceso restringido (gated), lo que obliga a aceptar las condiciones de uso en la plataforma antes de descargarlo.

El modelo conserva la arquitectura transformer decoder-only de Llama 3 con 8.030.261.248 parámetros totales (aproximadamente 8B), y se ha entrenado sobre el modelo base Meta-Llama-3-8B, no sobre la variante Instruct. Según los tags del repositorio, el ajuste utiliza datasets de BAAI como IndustryCorpus2, un subconjunto específico de medicina, salud y psicología con medicina tradicional china, e IndustryInstruction.

Su relevancia es limitada pero concreta: se trata de un experimento de adaptación de dominio sanitario en chino e inglés, con muy poca tracción en la comunidad (2 descargas y 0 likes en el momento de la consulta). Es útil como referencia para quien quiera evaluar fine-tunes médicos sobre Llama 3 o reproducir el pipeline de ajuste con los corpus de BAAI, pero no es un modelo con validación pública extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp, GPTQ, AWQ, aunque no se documenta en el repo) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Llama 3 (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3: un transformer decoder-only con atención causal, normalización RMSNorm, activaciones SwiGLU y RoPE para codificación posicional. El modelo parte de Meta-Llama-3-8B (no Instruct) y se ajusta de forma supervisada sobre corpus de dominio médico. Los tags indican el uso de BAAI/IndustryCorpus2, un subconjunto de medicina, salud y psicología con medicina tradicional china (BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine) y BAAI/IndustryInstruction.

No se dispone de información pública sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset, la presencia de RLHF/DPO o técnicas de alineación adicionales, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El tag arxiv:2412.15236 apunta a un paper asociado, pero su contenido no se ha verificado en la información disponible.

## Capacidades

- Generación de texto en chino e inglés, heredada del modelo base Llama 3.
- Razonamiento y respuesta a preguntas de dominio sanitario, incluyendo terminología de medicina tradicional china.
- Comprensión y generación de texto médico en contexto conversacional multi-turno.
- Capacidad de seguir instrucciones (el ajuste se apoya en IndustryInstruction), aunque el modelo base es la variante no Instruct.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Asistente de triaje sanitario en chino: el modelo puede gestionar conversaciones multi-turno sobre síntomas y derivar a especialistas, aprovechando el ajuste sobre corpus médicos en chino.
- Consulta de medicina tradicional china: útil para responder preguntas sobre fitoterapia, acupuntura o diagnósticos según la MTC, gracias al subconjunto específico del dataset de entrenamiento.
- Generación de material divulgativo sanitario: redacción de fichas, resúmenes y explicaciones para pacientes en chino e inglés.
- Extracción y estructuración de información clínica: procesamiento de notas y textos médicos para poblar bases de datos o historiales.
- Prototipado de chatbots de salud para investigación: base para experimentos académicos sobre adaptación de dominio con Llama 3.
- Evaluación comparativa de fine-tunes médicos: referencia para medir el efecto del ajuste con corpus de BAAI frente al modelo base.
- Soporte a la formación de personal sanitario: generación de casos clínicos y preguntas de estudio en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 20-24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo y concurrencia; RTX 4090 (24 GB) para FP16 en single-stream; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con FP16 y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se respete la licencia Llama 3 y el acceso gated.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CareBot_Medical_multi-llama3-8b-base | 8,03B | no disponible (base: 8.192) | Llama 3 | Gated | Fine-tune médico zh/en sobre Llama 3 base |
| meta-llama/Meta-Llama-3-8B | 8,03B | 8.192 | Llama 3 | Gated | Modelo base generalista |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8.192 | Llama 3 | Gated | Variante alineada para instrucciones |
| Modelos médicos abiertos tipo Meditron o BioMistral | 7-8B | variable | variable (Llama 2 / Mistral) | Abierto o gated | Alternativas de dominio sanitario, sin datos verificados aquí |

La comparativa con modelos médicos especializados no puede completarse con datos verificados en la información disponible; los valores de rendimiento relativos no están publicados.

## Limitaciones y advertencias

- Riesgo elevado de alucinación en contenido médico: no debe usarse como fuente de verdad clínica ni para decisiones diagnósticas o terapéuticas.
- Sesgos potenciales derivados de los corpus de BAAI y del modelo base Llama 3, no evaluados públicamente.
- Cobertura lingüística limitada a chino e inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada en el repo; se asume la del modelo base (8.192 tokens) salvo indicación contraria.
- Licencia Llama 3: restricciones de uso comercial y obligación de cumplir la política de uso aceptable de Meta; el acceso es gated.
- Ausencia de validación clínica, benchmarks publicados y documentación de alineación (RLHF/DPO) en la información disponible.
- Tracción mínima en la comunidad (2 descargas, 0 likes): no hay evidencia de uso en producción ni de revisión por terceros.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-base
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Dataset IndustryCorpus2: https://huggingface.co/datasets/BAAI/IndustryCorpus2
- Dataset médico MTC: https://huggingface.co/datasets/BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine
- Dataset IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Paper referenciado (arxiv:2412.15236): https://arxiv.org/abs/2412.15236
- Licencia Llama 3: https://llama.meta.com/llama3/license/
