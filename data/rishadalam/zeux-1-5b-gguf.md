# rishadalam/Zeux-1.5B-GGUF

## Resumen

Zeux-1.5B-GGUF es un modelo de lenguaje conversacional de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) publicado por el usuario rishadalam en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base Qwen2.5-1.5B-Instruct, según se deduce de la nomenclatura del único archivo de pesos incluido en el repositorio (`Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) y de la etiqueta `qwen2` presente en los metadatos. El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M, lo que lo hace directamente desplegable con llama.cpp y Ollama.

La relevancia de esta ficha es limitada: el repositorio no incluye información sobre el proceso de entrenamiento, el dataset utilizado, la licencia, los idiomas soportados ni resultados de evaluación. La model card es prácticamente un stub generado por la herramienta Unsloth, que documenta únicamente el proceso de conversión a GGUF y los comandos de uso. No hay publicaciones, papers ni demos asociados.

Por tanto, esta ficha debe interpretarse como una descripción de un artefacto derivado de Qwen2.5-1.5B-Instruct, cuyas capacidades heredadas se comentan a continuación, pero sin poder atribuir al finetune ninguna mejora verificable sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; no confirmada explícitamente en la model card) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este finetune) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo. Por la nomenclatura del archivo de pesos y la etiqueta `qwen2`, se infiere que Zeux-1.5B-GGUF es un finetune de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención de consultas agrupadas (GQA), normalización RMSNorm y activación SwiGLU, típico de la familia Qwen2.5. El número de parámetros reportado (1.543.714.304) coincide con el tamaño del modelo base de 1,5 mil millones de parámetros.

El autor indica que el modelo fue ajustado y convertido a GGUF usando Unsloth, una librería de entrenamiento optimizada para GPUs de consumo. No se especifican el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF, DPO o cualquier otra técnica de alineación, ni si hubo innovaciones técnicas destacables en el finetune. La única información operativa es que se generó un archivo GGUF cuantizado a Q4_K_M y un Modelfile para Ollama.

## Capacidades

Dado que no hay documentación específica del finetune, las capacidades listadas se derivan del modelo base Qwen2.5-1.5B-Instruct, sin garantía de que se conserven tras el ajuste:

- Generación de texto conversacional multi-turno.
- Razonamiento básico y respuesta a instrucciones.
- Generación de código y matemáticas elementales (capacidad limitada por el tamaño de 1,5B).
- Soporte de tool calling / function calling (heredado del modelo base, no confirmado en este finetune).
- Capacidades multilingües (el modelo base soporta varios idiomas, pero no se confirma para este artefacto).
- No se documenta soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: al ser un GGUF de 1,5B en Q4_K_M, se puede ejecutar en CPU o GPU de consumo con llama.cpp, lo que permite validar flujos de diálogo antes de escalar a modelos mayores.
- Despliegue en dispositivos con recursos limitados: su tamaño reducido (aproximadamente 1 GB en Q4_K_M) permite ejecutarlo en portátiles, Raspberry Pi o entornos sin GPU dedicada.
- Generación de texto asistida en local: resúmenes, reescritura y respuestas a preguntas sobre documentos cortos, siempre que se acepte la calidad limitada de un modelo de 1,5B.
- Integración en pipelines de CI/CD para pruebas de humo: usar el modelo como dependencia ligera en tests de integración de aplicaciones que consumen APIs compatibles con OpenAI (la etiqueta `endpoints_compatible` sugiere esta orientación).
- Educación y experimentación: servir como base para aprender a hacer finetunes con Unsloth y a convertir modelos a GGUF.
- Chatbot de bajo coste para demos internas: con Ollama y el Modelfile incluido, se puede levantar un servicio local en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB para el archivo Q4_K_M (el repositorio ocupa 1,0 GB), más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores; también en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zeux-1.5B-GGUF | 1,54B | no disponible | no disponible | GGUF Q4_K_M | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 (modelo base) | safetensors, GGUF | Hugging Face, Ollama |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa se basa en datos públicos de los modelos alternativos; para Zeux-1.5B-GGUF no hay datos de rendimiento ni licencia confirmados, por lo que la comparación es estructural y no de calidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor o asumir la licencia del modelo base (Apache 2.0) con cautela.
- Idiomas no documentados: no se puede garantizar un rendimiento multilingüe aceptable.
- Riesgo de alucinación: inherente a modelos de 1,5B, especialmente en tareas de razonamiento y datos factuales.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, el finetune no lo documenta y la cuantización Q4_K_M puede degradar la calidad en contextos largos.
- Sin benchmarks ni evaluación: no hay evidencia de que el finetune mejore al modelo base; podría incluso degradarlo.
- Repositorio con 0 descargas y 1 like: no hay validación comunitaria ni señales de uso en producción.
- Un solo archivo de cuantización (Q4_K_M): no hay opciones Q8_0, Q5_K_M ni FP16 para quienes necesiten mayor precisión.
- La model card no documenta el dataset de entrenamiento, lo que impide evaluar sesgos o contaminación.

## Enlaces

- Hugging Face: https://huggingface.co/rishadalam/Zeux-1.5B-GGUF
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- Modelo base presumible (Qwen2.5-1.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
