# XiaofengAlg/Law_Justice-llama3_1_8B_instruct

## Resumen

Law_Justice-llama3_1_8B_instruct es un ajuste fino (fine-tuning) supervisado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario XiaofengAlg en Hugging Face. El modelo está especializado en el dominio legal y judicial, y se ha entrenado sobre el dataset BAAI/IndustryInstruction_Law-Justice, derivado de BAAI/IndustryInstruction. Su propósito es ofrecer respuestas conversacionales especializadas en terminología y razonamiento jurídico, principalmente en chino e inglés.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1, con 8.030.261.248 parámetros totales en formato safetensors y una ventana de contexto nativa de 128.000 tokens heredada del modelo base. El ajuste se realizó con Llama-Factory, una herramienta estándar de fine-tuning, lo que sugiere un pipeline de instrucción supervisada (SFT) sin indicios de RLHF adicional específico.

Es relevante porque representa un ejemplo típico de modelo vertical de dominio (domain-LLM) para el sector legal, un área donde los modelos generalistas suelen fallar en precisión terminológica y normativa. No obstante, su adopción es muy limitada (2 descargas, 1 like) y el repositorio está restringido (gated), por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | chino (zh) e inglés (en), segun tags del repositorio |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Llama-3.1-8B-Instruct, un transformer decoder-only denso con 8.030 millones de parámetros, atención con RoPE y ventana de contexto de 128.000 tokens. El ajuste se realizó mediante Llama-Factory, framework que estandariza el entrenamiento de instrucción supervisada (SFT) sobre modelos Llama. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO posteriores al SFT.

El dataset de entrenamiento es BAAI/IndustryInstruction_Law-Justice, una variante del corpus BAAI/IndustryInstruction orientada a instrucciones del ámbito legal y judicial. No se detalla el volumen de ejemplos, la proporción entre chino e inglés ni el proceso de filtrado. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las propias del modelo base.

## Capacidades

- Generación de texto conversacional en chino e inglés con orientación al dominio legal.
- Respuesta a preguntas sobre terminología jurídica, procedimientos y conceptos judiciales.
- Razonamiento multi-turno en formato chat (heredado de Llama-3.1-8B-Instruct).
- Soporte de tool calling / function calling: heredado del modelo base, aunque no verificado específicamente tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: presumiblemente conservadas del modelo base, sin validación documentada.
- Capacidades multilingües: limitadas a chino e inglés según los tags; no se garantiza buen rendimiento en castellano.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Asistencia en consultas jurídicas preliminares: el modelo puede responder preguntas frecuentes sobre conceptos legales en chino e inglés, sirviendo como primera capa de orientación antes de derivar a un profesional.
- Redacción de borradores de documentos legales: generación de plantillas y textos jurídicos básicos en los idiomas soportados, con revisión humana obligatoria.
- Explicación de terminología judicial: útil para formación de estudiantes de derecho o personal administrativo que necesite aclarar conceptos.
- Clasificación y resumen de textos legales: con 128.000 tokens de contexto, puede procesar contratos o expedientes extensos y resumirlos.
- Soporte a sistemas de atención al ciudadano: integración en chatbots de servicios jurídicos públicos para preguntas frecuentes, siempre con supervisión.
- Investigación académica sobre domain-LLMs: como caso de estudio de fine-tuning vertical con Llama-Factory sobre datasets de industria.
- Prototipado de asistentes legales bilingües: base para experimentos internos en entornos controlados antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de KV cache; se recomienda 24 GB o más.
- Cuantización a 8 bits: ~8-9 GB de VRAM; a 4 bits: ~5-6 GB (estimaciones teóricas, no verificadas para este fine-tuning).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 128K; RTX 4090 (24 GB) para contexto moderado en FP16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización o contexto reducido; en GPUs de 16 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Law_Justice-llama3_1_8B_instruct | 8,03 B | 128K (heredado) | llama3.1 | Gated, 2 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128K | llama3.1 | Público, ampliamente usado |
| Modelos legales especializados (p. ej. variantes de Llama-2/Llama-3 para derecho) | variable | variable | variable | variable; no disponible comparación directa verificada |

No se dispone de datos de rendimiento comparativo verificables para este fine-tuning frente a alternativas.

## Limitaciones y advertencias

- Modelo con adopción prácticamente nula (2 descargas, 1 like): no hay evidencia comunitaria de calidad o robustez.
- Riesgo elevado de alucinación en materia legal: un fine-tuning SFT sobre un dataset de instrucciones no garantiza precisión normativa ni actualización legislativa.
- No apto para asesoramiento jurídico real sin revisión de un profesional cualificado.
- Idiomas limitados a chino e inglés según los tags; rendimiento en castellano no garantizado.
- Repositorio restringido (gated): requiere aceptar condiciones en Hugging Face para acceder a los pesos.
- Licencia Llama 3.1 Community License: restricciones para uso comercial a gran escala (más de 700 millones de usuarios mensuales) y obligación de incluir aviso de licencia y política de uso aceptable.
- No se documentan sesgos específicos, pero hereda los del modelo base y los del dataset BAAI/IndustryInstruction.
- No se especifican datos de entrenamiento suficientes para auditar el modelo; falta transparencia sobre composición y volumen del corpus.
- No se incluyen pesos cuantizados en el repo; el despliegue eficiente requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/Law_Justice-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset de instrucciones: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset específico legal: https://huggingface.co/datasets/BAAI/IndustryInstruction_Law-Justice
- Llama-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
