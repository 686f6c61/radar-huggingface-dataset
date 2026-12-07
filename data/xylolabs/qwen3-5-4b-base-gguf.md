# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen3.5-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo original lo desarrolla el equipo Qwen (Alibaba) y se distribuye bajo licencia Apache 2.0. Esta versión concreta ofrece únicamente el archivo Q4_K_M (2,644 GB) con el codificador de visión omitido, pensado para inferencia local en hardware de consumo y para tareas de continuación de texto, no de conversación directa.

El modelo subyacente es un transformer híbrido de 4.205.751.296 parámetros que combina Gated Delta Networks con una arquitectura de mezcla de expertos dispersa (MoE), según la model card original de Qwen. Está entrenado como modelo base (pre-trained only), por lo que su uso previsto son el fine-tuning, el aprendizaje en contexto y experimentos de investigación, no la interacción directa con usuarios finales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Qwen3.5 en equipos con GPU de consumo gracias a la cuantización Q4_K_M, que mantiene una divergencia KL media de 0,013224 frente a los pesos BF16 en WikiText-2 y una coincidencia top-1 del 94,353 %. El contexto declarado en la model card es de 32K tokens para todos los perfiles de hardware listados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated Delta Networks y mezcla de expertos dispersa (MoE) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), pesos originales en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida que combina Gated Delta Networks con una mezcla de expertos dispersa, según los puntos destacados de la model card de Qwen. La model card original menciona entrenamiento con fusión temprana de tokens multimodales (vision-language foundation unificada), paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y generalización escalable mediante aprendizaje por refuerzo. No se especifica en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La versión de Xylolabs es una conversión a GGUF con cuantización Q4_K_M, actualizada el 2026-12-06 mediante Full-Hessian Block-OBS e Intra-Block GPTQ. El codificador de visión fue omitido en esta conversión, por lo que las capacidades multimodales del modelo original no están disponibles en este archivo. Los tokens de control (`<|im_start|>` y `<|im_end|>`) fueron entrenados para permitir PEFT tipo LoRA con la plantilla de chat oficial, según la model card de Qwen.

## Capacidades

- Generación y continuación de texto: el archivo está pensado para continuación de un prefijo de texto mediante `llama-completion`, no para diálogo conversacional.
- Razonamiento, código, matemáticas y agentes: heredados del modelo base Qwen3.5-4B-Base según las capacidades declaradas por Qwen, aunque esta conversión GGUF no incluye el codificador de visión.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del repositorio.
- Soporte de plantilla de chat con tokens de control para fine-tuning tipo LoRA (según la model card original).
- Sin soporte de tool calling ni function calling documentado en la información disponible para esta conversión.
- Sin modo thinking, visión ni audio en este archivo GGUF (el codificador de visión fue omitido).

## Casos de uso

- Fine-tuning con LoRA: el modelo base conserva los tokens de control de la plantilla de chat oficial, lo que permite adaptar el modelo a dominios concretos con PEFT sin reentrenar los embeddings.
- Experimentos de aprendizaje en contexto: al ser un modelo base, es adecuado para probar few-shot prompting y evaluación de capacidades emergentes en investigación.
- Generación de texto en local: con 2,6 GB en Q4_K_M cabe en GPUs de consumo como la RTX 4090 o la RTX 3090 con 24 GB, dejando margen para contexto de 32K.
- Prototipado de pipelines de generación: integrable en llama.cpp para tareas de continuación de texto en scripts y herramientas de desarrollo.
- Evaluación de cuantizaciones: el repositorio publica métricas de divergencia KL y coincidencia top-1 frente a BF16, útil para comparar estrategias de cuantización en investigación.
- Despliegue en hardware unificado: la model card lista compatibilidad con DGX Spark, Mac Studio M5 Max/Ultra y GPUs de datacenter como H100, B200 y B300 con contexto de 32K.
- Educación y experimentación con arquitecturas híbridas MoE: permite estudiar el comportamiento de Gated Delta Networks en un modelo pequeño sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de la cuantización frente a los pesos BF16 del GGUF, medidas con llama.cpp sobre WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 2,644 GB | 0,013224 | 94,353 % | 0,014679 | 93,912 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB para los pesos en Q4_K_M, más memoria para el contexto KV; la model card indica contexto de 32K en todos los perfiles listados.
- GPU recomendadas según la model card: RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), GPU de datacenter de 141 GB, B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada) y B300 (288 GB HBM3e).
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 5090 y cualquier GPU con al menos 24 GB para contexto de 32K.
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); el modelo base original es compatible con Hugging Face Transformers, vLLM y SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-GGUF | 4,2 B | 32K | Apache 2.0 | GGUF Q4_K_M | Cuantización de Qwen3.5-4B-Base sin visión |
| Qwen/Qwen3.5-4B-Base | 4,2 B | no disponible | Apache 2.0 | safetensors | Modelo original completo, incluye visión |
| Alternativas de 4B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de capacidad para establecer una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: la model card original indica que su uso previsto es fine-tuning, aprendizaje en contexto e investigación, no interacción directa.
- El codificador de visión fue omitido en esta conversión, por lo que no hereda las capacidades multimodales del modelo original.
- Idiomas limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; al ser un modelo base, la generación puede desviarse sin instrucciones de sistema.
- Sesgos conocidos: no documentados en la información proporcionada.
- Solo se publica una cuantización (Q4_K_M); no hay opciones Q8, Q5 ni Q2 en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base original y las dependencias de llama.cpp.
- Para producción, verificar la versión de llama.cpp indicada; versiones anteriores pueden no soportar la arquitectura híbrida del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Model card original (commit): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- llama.cpp (build referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
