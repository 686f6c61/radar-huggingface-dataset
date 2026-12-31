# Xylolabs/LFM3-1.7B-NVFP4

## Resumen

Xylolabs/LFM3-1.7B-NVFP4 es una versión cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo LiquidAI/LFM3-1.7B, publicada por Xylolabs el 28 de diciembre de 2026. El modelo base está orientado a generación de texto y conversación, y esta variante reduce los pesos de 142 capas de atención, convolución y MLP a 4 bits, manteniendo en BF16 los embeddings (que también actúan como capa de salida), las convoluciones depthwise y 11 puertas de atención.

La relevancia de esta publicación reside en su eficiencia: los pesos ocupan 1,35 GB y el conjunto completo (pesos, caché KV para 32 000 tokens de contexto y sobrecarga de vLLM) cabe en una GPU de 8 GB, lo que permite desplegar un modelo conversacional de contexto largo en hardware de consumo. La cuantización es de solo pesos (W4A16), con activaciones en 16 bits, y está pensada para servirse con vLLM mediante el backend `modelopt_fp4`.

La model card reporta métricas de fidelidad frente al modelo BF16: divergencia KL media de 0,06680 y una tasa de coincidencia top-1 del 87,50 % sobre ventanas de 512 tokens de WikiText-2, conversación y un conjunto reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base LFM3-1.7B de LiquidAI emplea capas de atención, convolución y MLP (arquitectura híbrida, según la estructura de capas descrita) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32 768 tokens (configurado con `--max-model-len 32768` en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos de 4 bits, activaciones de 16 bits); embeddings, convoluciones depthwise y 11 puertas de atención en BF16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other`); no cubre uso comercial por entidades con ingresos anuales de 10 millones de USD o más |
| Formato de pesos | safetensors (librería transformers; repo de 1,4 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint LiquidAI/LFM3-1.7B (revisión `f72dfe95`). Según la model card, 142 capas de atención, convolución y MLP tienen pesos de 4 bits, mientras que los embeddings (compartidos con la capa de salida), las convoluciones depthwise y 11 puertas de atención permanecen en BF16. Esta selección de capas sensibles en precisión completa es una práctica habitual para preservar la calidad en modelos pequeños. El pipeline de cuantización emplea herramientas de NVIDIA ModelOpt (`modelopt_fp4` como backend en vLLM).

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas del proceso de cuantización más allá de la evaluación de fidelidad descrita. La model card incluye una etiqueta `arxiv:2612.00514`, que sugiere la existencia de un artículo asociado, aunque su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Contexto largo de hasta 32 768 tokens, adecuado para documentos extensos y diálogos con historial amplio.
- Compatibilidad con endpoints de vLLM, lo que habilita su uso en servidores compatibles con la API de OpenAI.
- Capacidades de razonamiento, código, matemáticas y tool calling: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistencia conversacional en hardware de consumo: con 1,35 GB de pesos y una caché KV de 0,7 GB para 32 000 tokens, el modelo puede ejecutarse en GPUs de 8 GB para chatbots locales con historial extenso sin necesidad de infraestructura de datacenter.
- Procesamiento de documentos largos en el borde: el contexto de 32 768 tokens permite resumir o responder preguntas sobre contratos, informes o artículos técnicos directamente en un equipo de sobremesa o en un dispositivo NVIDIA DGX Spark.
- Prototipado rápido de aplicaciones con la API de vLLM: el comando `vllm serve ... --quantization modelopt_fp4` levanta un endpoint compatible con OpenAI en minutos, útil para validar ideas antes de escalar a modelos mayores.
- Evaluación de técnicas de cuantización: investigadores pueden comparar el rendimiento NVFP4 frente a BF16 con las métricas de divergencia KL y perplejidad publicadas (24,97 frente a 24,43 en WikiText-2), lo que sirve como caso de estudio reproducible.
- Despliegue en entornos con restricciones de memoria (edge, portátiles, estaciones de trabajo modestas): la reducción de memoria a 1,4 GB de pesos hace viable la inferencia en GPUs como RTX 3060 o superiores, siempre que se disponga de soporte para kernels FP4.
- Generación de texto en pipelines por lotes con alta lectura de prompts: la model card reporta 34 390 tokens por segundo de lectura de prompts largos con activaciones de 4 bits, lo que puede interesar en tareas de clasificación o resumen masivo, aunque esa variante no es la publicada.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo BF16 (no benchmarks estándar como MMLU o HumanEval):

| Cuantización | Tamaño | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,35 GB | 0,04155 | 0,09182 | 0,06704 | 0,06680 | 87,50 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 24,97 | 29,12 |
| BF16, NVIDIA DGX Spark | - | 24,43 | 28,88 |

Con activaciones también en 4 bits, la KL media sube a 0,16531 y la perplejidad a 26,38 y 31,55, motivo por el que los autores publican solo la versión W4A16. Las mediciones se realizaron sobre 80 ventanas de WikiText-2, 39 de chat y 40 reservadas, de 512 tokens cada una, en vLLM 0.34.0.

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: planificar una GPU de 8 GB como mínimo. Pesos: 1,4 GB; caché KV para 32K de contexto: hasta 0,7 GB; sobrecarga de vLLM: 2,1 GB en la prueba de los autores.
- GPU probada: una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`.
- GPUs recomendadas: NVIDIA DGX Spark (configuración de referencia). No se especifican otras en la documentación; la inferencia requiere soporte para el formato NVFP4 (kernels FP4 de NVIDIA).
- Cabe en GPU de consumo: previsiblemente en RTX 4060/3060 de 8 GB o superiores, aunque no está verificado en la información disponible; la compatibilidad real depende de que la GPU y la versión de vLLM soporten NVFP4.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (único backend documentado). Soporte en llama.cpp, Ollama o TGI: no disponible.
- Rendimiento: en DGX Spark, 18 619 tokens/s de lectura de prompts con la versión publicada (W4A16); la variante con activaciones de 4 bits alcanza 34 390 tokens/s de lectura y genera un 8 % más lento. No se reporta throughput de generación absoluto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-NVFP4 | 1,7B | 32 768 | NVFP4 (W4A16), 1,35 GB | LFM Open License v1.0 | Solo vLLM con `modelopt_fp4`; última revisión dic-2026 |
| LiquidAI/LFM3-1.7B | 1,7B | 32 768 (según configuración de vLLM) | BF16 | LFM Open License v1.0 | Modelo original en precisión completa; ~3,4 GB de pesos |
| Otras cuantizaciones de LFM3-1.7B (GGUF, otros formatos) | 1,7B | No disponible | Diversos | LFM Open License v1.0 | La model card menciona archivos adicionales con curvas de KL frente a tamaño, pero no los detalla |

No se dispone de comparaciones con modelos de la misma categoría (p. ej., Qwen, Llama, Gemma de ~1-2B) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: divergencia KL media de 0,06680 y 87,50 % de coincidencia top-1 frente a BF16; en chat la KL es la más alta (0,09182), lo que sugiere mayor deriva en formatos conversacionales.
- Solo está soportado oficialmente en vLLM 0.34.0 con `--quantization modelopt_fp4`; la disponibilidad en otros motores (llama.cpp, Ollama, TGI) no está documentada.
- Requiere hardware NVIDIA con soporte NVFP4; en GPUs sin kernels FP4 la ejecución puede fallar o degradarse.
- La licencia LFM Open License v1.0 excluye el uso comercial por entidades legales (incluidas filiales) con ingresos anuales de 10 millones de USD o más. Para empresas por encima de ese umbral, este modelo no es utilizable comercialmente sin acuerdo adicional.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; son atribuibles al modelo base, no al proceso de cuantización.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento fuera del inglés sin verificación.
- El número de descargas (54) y likes (0) indican que es una publicación muy reciente y poco validada por la comunidad.
- Los parámetros totales (1,7B) provienen del nombre del modelo y no han sido verificados según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Guía de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/lfm3-1.7b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Blog de LiquidAI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de LiquidAI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de LiquidAI: https://playground.liquid.ai/
- Consola de LiquidAI: https://console.liquid.ai/dashboard
- Artículo referenciado (etiqueta arxiv, contenido no disponible): https://arxiv.org/abs/2612.00514
