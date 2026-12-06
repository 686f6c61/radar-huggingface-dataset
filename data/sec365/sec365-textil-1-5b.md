# Sec365/sec365-textil-1.5b

## Resumen

Sec365 Textil 1.5B es un modelo de lenguaje especializado en logística textil, desarrollado por Sec365 mediante un fine-tune con LoRA sobre Qwen2.5-1.5B-Instruct (Apache-2.0). El resultado es un modelo fundido en 16 bits en el que la identidad y el conocimiento del dominio textil están grabados en los pesos, no en el prompt. Está pensado para ejecutarse 100% on-premise dentro del sistema de almacén de Urbano Textil, sin dependencia de APIs externas.

El modelo aborda un problema concreto: asistentes logísticos que manejan vocabulario técnico textil (tipos de tejido, composiciones como 60% PES, reglas de almacén) y que, por requisitos de privacidad, no pueden enviar datos de cliente a servicios en la nube. Con 1.543.714.304 parámetros y un tamaño de repositorio de 3,1 GB, está diseñado para desplegarse en hardware modesto, incluso en una única GPU de consumo.

Su relevancia radica en el enfoque de diseño: los datos específicos de cada cliente (pedidos, cantidades, nombres) se inyectan en tiempo de ejecución vía RAG, de modo que los pesos del modelo no contienen información sensible de ningún cliente. Esto permite vender la misma instancia base a múltiples instalaciones sin riesgo de fuga cruzada de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con fine-tune LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; num_ctx 8192 configurado en inferencia con Ollama |
| Tipos de cuantizacion | safetensors bf16 (16 bits fundido); GGUF Q8 para Ollama |
| Idiomas soportados | Portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 2,9 GB) y GGUF Q8 |

## Arquitectura y entrenamiento

La base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. Sobre él se aplicó un fine-tune LoRA con r=16, alpha=16 y dropout=0, con targets en las proyecciones q/k/v/o/gate/up/down. El entrenamiento se realizó en 4 bits con Unsloth y gradient checkpointing, con una longitud máxima de secuencia de 2048 tokens y semilla 42. Posteriormente, el adaptador se fusionó en los pesos en 16 bits (bf16).

El dataset de entrenamiento consta de aproximadamente 30.000 ejemplos sintéticos (`sec365_sft.jsonl`), generados a partir de unas 200 semillas mediante aumento con un modelo local qwen2.5:7b, con anclaje y deduplicación. El vocabulario proviene de datos reales de Parquet textil anonimizado (`vocab_textil.json`), incluyendo tipos de tejido y composiciones. El pipeline de datos incluye extracción de vocabulario, generación de semillas (identidad, reglas, vocabulario, conocimiento curado), aumento y pruebas adversarias. Todo el entrenamiento se realizó en una RTX 3060 de 12 GB en aproximadamente 1-2 horas.

## Capacidades

- Generación de texto conversacional en portugués, orientada a consultas logísticas y textiles.
- Conocimiento de dominio textil: tipos de tejido, composiciones (por ejemplo, interpretación de porcentajes como 60% PES), reglas de almacén.
- Respuesta anclada al contexto recuperado: el modelo está instruido para usar únicamente el contexto RAG y no inventar.
- Identidad de sistema embebida: se presenta como asistente de logística textil de Sec365 para Urbano Textil.
- Integración con sistemas de almacén on-premise mediante despliegue local.
- Soporte de plantilla de chat (apply_chat_template) con roles system/user/assistant.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Atención al personal de almacén: el modelo responde consultas sobre composiciones textiles y reglas de almacén usando el contexto recuperado, con temperatura 0.3 para respuestas deterministas y directas.
- Interpretación de fichas técnicas de tejido: dado un vocabulario real anonimizado, el modelo explica el significado de composiciones y clasificaciones en portugués.
- Asistente embebido en el sistema de almacén de Urbano Textil: desplegado con Ollama y num_ctx 8192, atiende consultas operativas sin salir de la red local.
- Despliegue multi-cliente sin fuga de datos: la misma instancia base se instala en distintos clientes, inyectando los datos específicos vía RAG en tiempo de ejecución, de modo que el modelo vendido no contiene información de ningún cliente.
- Clasificación y resumen de documentación logística: con 2048 tokens de contexto de entrenamiento y 8192 en inferencia, puede resumir documentos de pedidos o albaranes recuperados por RAG.
- Prototipado rápido en hardware de consumo: al caber en una RTX 3060 de 12 GB y ofrecerse en GGUF Q8, permite validar flujos logísticos en estaciones de trabajo sin infraestructura dedicada.
- Base para fine-tunes adicionales: al ser Apache-2.0 y estar fundido en bf16, sirve como punto de partida para especializaciones verticales dentro del sector textil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona pruebas adversarias (`qa_adversarial.py`) pero no reporta métricas cuantitativas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB con contexto moderado.
- VRAM estimada en GGUF Q8: en torno a 1,6-2 GB de pesos, con margen adicional para el contexto.
- GPU recomendadas: RTX 3060 12 GB (hardware usado en el entrenamiento), RTX 4060 Ti 16 GB, RTX 4090; para servidor, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6-8 GB de VRAM en bf16, y en GPUs de 4 GB o menos con cuantizaciones más agresivas (aunque solo se documenta Q8).
- Opciones de despliegue: Hugging Face Transformers (código de ejemplo en la model card), Ollama con GGUF Q8 (configuración documentada: temperature 0.3, top_p 0.9, num_ctx 8192). No se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 Textil 1.5B | 1,54 B | 2048 (entrenamiento) / 8192 (inferencia Ollama) | Apache-2.0 | Logistica textil, portugues | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 (nativo Qwen2.5) | Apache-2.0 | Generalista multilingue | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Apache-2.0 | Generalista multilingue | Hugging Face |

Frente a su modelo base, Sec365 Textil 1.5B gana especialización y anclaje al dominio textil, pero pierde contexto nativo (2048 frente a 32768) y cobertura de idiomas (solo portugués). No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente en portugués; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto de entrenamiento limitado a 2048 tokens; aunque en Ollama se configura num_ctx 8192, el modelo no fue entrenado para esa longitud y puede degradarse más allá de 2048.
- Dataset sintético de ~30.000 ejemplos generado con un modelo local de 7B: posible propagación de errores y sesgos del generador, además de cobertura limitada del dominio real.
- Riesgo de alucinación: aunque se instruye al modelo a usar solo el contexto recuperado y no inventar, no hay garantía formal; requiere validación en producción.
- Sin datos de benchmarks ni evaluaciones independientes publicadas; rendimiento real no verificado.
- El modelo no contiene datos de cliente por diseño, pero la calidad de las respuestas depende críticamente de la calidad del RAG en tiempo de ejecución.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte documentado.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: modelo recién publicado, sin validación comunitaria.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-textil-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
