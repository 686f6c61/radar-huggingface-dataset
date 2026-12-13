# ronke21/rlcl-Qwen2.5-7B-Instruct-eot-chem-s123

## Resumen

El modelo `rlcl-Qwen2.5-7B-Instruct-eot-chem-s123` es un fine-tuning del modelo Qwen2.5-7B-Instruct desarrollado por el usuario ronke21. El nombre sugiere que se ha aplicado una técnica denominada "rlcl" (probablemente reinforcement learning con algún tipo de curriculum o continual learning) sobre el modelo base, con un adaptador LoRA que posteriormente se ha fusionado con los pesos originales (tag `lora-merged`). El sufijo `eot-chem-s123` apunta a un dominio de aplicación concreto, posiblemente química, y a una semilla o configuración de entrenamiento específica (s123).

El modelo se distribuye en formato safetensors con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones), lo que coincide con la arquitectura densa de la familia Qwen2.5-7B. El repositorio ocupa 15,2 GB, consistente con pesos en precisión de 16 bits. La etiqueta `forgetting` sugiere que el trabajo de investigación asociado estudia el olvido catastrófico durante el ajuste fino.

La relevancia de esta ficha es limitada por la escasez de documentación pública: no hay model card sustantiva, cero descargas, cero likes y el acceso está restringido (gated). Aun así, se trata de un artefacto de investigación que puede interesar a quienes estudian técnicas de mitigación del olvido en fine-tuning de modelos instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos, extensibles a 131.072 con YaRN; no confirmado para este fine-tuning) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no hay GGUF ni AWQ publicados en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con 28 capas, atención con query/key/value biases, activación SwiGLU, RMSNorm y RoPE. El modelo base fue entrenado por Alibaba Qwen con aproximadamente 18 billones de tokens y posteriormente alineado mediante instrucción y preferencias.

Sobre este base, el autor ha aplicado un procedimiento etiquetado como `rlcl` con un adaptador LoRA que después se fusionó en los pesos (`lora-merged`). La etiqueta `forgetting` indica que el experimento mide o mitiga el olvido de capacidades previas tras el ajuste. El sufijo `eot-chem` sugiere un dataset o tarea de dominio químico, y `s123` probablemente identifica la semilla 123 de un barrido experimental. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros del LoRA (rango, alpha, dropout) ni si se aplicó RLHF o DPO adicional. Tampoco se documenta ninguna innovación técnica específica más allá de la fusión del adaptador.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matemáticas y generación de código a nivel del modelo base (no verificado tras el fine-tuning).
- Soporte de tool calling y function calling, presumiblemente conservado del base.
- Capacidad de seguir instrucciones y mantener formato conversacional (tag `conversational`).
- Posible especialización en tareas de dominio químico (`chem`), no documentada.
- Capacidades multilingües: no disponibles de forma explícita; el base soporta 29 idiomas, pero no se confirma que este fine-tuning los preserve.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar el rendimiento del modelo antes y después del fine-tuning LoRA fusionado en tareas generales para cuantificar la degradación.
- Experimentos de química asistida por LLM: si el sufijo `chem` es correcto, usar el modelo para extraer entidades químicas, responder preguntas sobre compuestos o generar descripciones de reacciones, siempre validando contra el base.
- Reproducibilidad de experimentos: servir como punto de control (semilla 123) en estudios comparativos de técnicas `rlcl`.
- Evaluación de pipelines de fusión LoRA: analizar si la fusión de adaptadores introduce regresiones frente al adaptador sin fusionar.
- Generación de texto conversacional en entornos controlados de laboratorio, sin requisitos de producción.
- Base para nuevos fine-tunings de dominio, dado que parte de un instruct consolidado de 7B con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15,2 GB de pesos más overhead de activaciones y KV cache, en torno a 17-19 GB para contextos moderados.
- En cuantización int8: ~8 GB; en int4 (si se generara GGUF/AWQ, no publicado): ~4-5 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 6000 Ada para fp16 sin compromisos; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16; en RTX 4080/4070 Ti (16 GB) requeriría cuantización no publicada.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM y SGLang (compatibles con arquitectura Qwen2); llama.cpp/Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-7B-Instruct-eot-chem-s123 | 7,6B | no disponible (base: 32k) | no disponible | Gated, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 (131.072 con YaRN) | Apache 2.0 | Publico |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Apache 2.0 | Publico |
| Llama-3.1-8B-Instruct | 8,0B | 131.072 | Llama 3.1 Community | Publico (gated) |

El modelo aquí descrito no aporta mejoras documentadas frente a su base y carece de licencia y benchmarks públicos, por lo que su comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación.
- Licencia no disponible: no se puede asumir uso comercial; el acceso gated implica condiciones adicionales que deben revisarse.
- Riesgo elevado de olvido catastrófico: la propia etiqueta `forgetting` sugiere que el fine-tuning puede degradar capacidades generales del base.
- Riesgo de alucinación heredado del base y potencialmente agravado por el ajuste de dominio.
- Idiomas soportados no confirmados; el multilingüismo del base puede no preservarse.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.
- Cero tracción comunitaria (0 descargas, 0 likes): sin validación externa ni reportes de uso.
- Fecha de creación futura en los metadatos (2026-12-13), lo que puede indicar error de registro o artefacto de sincronización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-Instruct-eot-chem-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
