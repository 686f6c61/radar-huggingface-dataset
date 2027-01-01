# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una colección de cuantizaciones GGUF del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El paquete omite la torre de visión y el bloque MTP del modelo original, por lo que está orientado a inferencia de texto (y, según la model card, admite entrada multimodal mediante `llama-mtmd-cli` con el mismo selector). El modelo base es un decoder causal de 2B parámetros con arquitectura híbrida Gated DeltaNet + Gated Attention, desarrollado por Alibaba (Qwen).

La relevancia práctica de esta ficha reside en la cuantización: el repositorio ofrece 21 variantes GGUF desde Q8_0 (2,01 GB) hasta IQ2_XXS (0,77 GB), con métricas de degradación KL frente a BF16 en WikiText-2, chat y texto reservado. La variante Q8_0 cabe en una GPU de 8 GB con contexto de 32K, y Q4_K_M requiere unos 1,34 GB de pesos, lo que la convierte en una opción viable para inferencia local en hardware de consumo.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio acumula 79.580 descargas y se actualizó el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention; 24 capas con layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 1.881.825.088 (aproximadamente 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (ejemplo de la model card con `-c 32768`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | No disponibles en los metadatos del repositorio (el modelo base Qwen3.5 declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un decoder causal con arquitectura híbrida que combina bloques Gated DeltaNet (atención lineal con 16 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Gated Attention (8 cabezas para Q y 2 para KV). La dimensión oculta es 2048, con 24 capas dispuestas en el layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) y un vocabulario de 248.320 tokens (con padding). Según la documentación de Qwen, la combinación de Gated Delta Networks con Mixture-of-Experts disperso permite inferencia de alto rendimiento con latencia y coste reducidos; sin embargo, la model card no detalla el número de parámetros activos para este tamaño de 2B.

Qwen3.5 se entrenó con fusión temprana multimodal, alcanzando paridad con Qwen3 en razonamiento, código, agentes y comprensión visual. El entrenamiento incluye pre-entrenamiento y post-entrenamiento con RL escalado en entornos de millones de agentes; no se especifica en la información disponible si se aplicó RLHF o DPO concreto ni el número de tokens de entrenamiento. La cuantización GGUF de Xylolabs utiliza imatrix y, según el changelog del 2026-12-08, las variantes IQ3_M, IQ3_S, Q2_K, Q4_0, Q4_K_S y Q5_K_M se reconstruyeron con OBS/GPTQ. El modelo cuantizado excluye la torre de visión y el bloque MTP del original; aun así, la model card indica que `llama-mtmd-cli` puede usarse para entrada multimodal con el mismo selector.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y comprensión visual (esta última solo si se usa el flujo multimodal con `llama-mtmd-cli`, ya que la torre de visión no está incluida en los pesos GGUF).
- Soporte de tool calling / function calling (el ejemplo de la model card usa `--jinja` para aplicar la plantilla de chat).
- Capacidades de agentes y razonamiento multi-paso, según las características declaradas de Qwen3.5 (RL escalado en entornos de agentes).
- Capacidades multilingües: el modelo base declara 201 idiomas y dialectos; los metadatos del repositorio GGUF no listan idiomas concretos.
- Modo conversacional, etiquetado como `conversational` en los tags del Hub.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Atención al cliente automatizada en local: con 32K tokens de contexto y un peso de 1,34 GB en Q4_K_M, el modelo puede gestionar conversaciones multi-turno en una GPU de consumo o incluso en CPU, reduciendo costes de API en despliegues de bajo volumen.
- Generación de código en pipelines de CI/CD: el soporte de tool calling con `--jinja` permite integrar el modelo en scripts de revisión o generación de parches mediante llama-server, sin depender de servicios externos.
- Prototipado de agentes: la arquitectura híbrida Gated DeltaNet reduce la latencia en secuencias largas, lo que facilita bucles de razonamiento multi-paso en entornos de desarrollo con hardware modesto.
- Procesamiento de documentos en edge: con IQ4_XS (1,17 GB) o Q3_K_M (1,11 GB), el modelo cabe en dispositivos con poca VRAM y puede resumir o extraer información de textos de hasta 32K tokens.
- Investigación y fine-tuning específico: el modelo base está pensado por Qwen para prototipado y ajuste fino por tarea; las cuantizaciones GGUF permiten evaluar rápidamente variantes antes de decidir un fine-tuning completo.
- Evaluación comparativa de cuantizaciones: la tabla de KL frente a BF16 permite elegir el punto de equilibrio tamaño/calidad (por ejemplo, Q5_K_M con KL medio en torno a 0,005 frente a Q2_K con KL en torno a 0,10).
- Despliegue en CPU con llama.cpp: el uso sin GPU es viable para tareas de generación de texto en servidores sin acelerador, gracias a los formatos GGUF y al soporte de `llama-server`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona métricas de degradación por cuantización (KL y top-1 frente a BF16 en WikiText-2, chat y texto reservado), que se resumen a continuación para las variantes más relevantes:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 2,01 GB | 0,00100 | 0,00115 | 0,00122 |
| Q6_K | 1,57 GB | 0,00301 | 0,00337 | 0,00368 |
| Q5_K_M | 1,43 GB | 0,00436 | 0,00546 | 0,00563 |
| Q4_K_M | 1,34 GB | 0,00864 | 0,01050 | 0,01076 |
| Q3_K_M | 1,11 GB | 0,04073 | 0,05912 | 0,05759 |
| Q2_K | 1,00 GB | 0,08312 | 0,11439 | 0,10871 |
| IQ2_XXS | 0,77 GB | 0,34443 | 0,49552 | 0,49797 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 (2,01 GB de pesos) cabe en una GPU de 8 GB con contexto de 32K, según la model card. Q4_K_M (1,34 GB) y Q5_K_M (1,43 GB) requieren menos VRAM, pero el consumo de KV cache crece con el contexto; para 32K tokens conviene reservar al menos 2-4 GB adicionales según la implementación.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Las cuantizaciones pequeñas (Q4_K_M, Q5_K_M) son aptas para GPUs de consumo con 6-8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 4070); Q8_0 encaja en 8 GB.
- Cabe en GPU de consumo: sí, todas las variantes excepto las de mayor tamaño si se amplía el contexto más allá de 32K. Q2_K (1,00 GB) e IQ2_XXS (0,77 GB) caben en GPUs de 4 GB o menos, con degradación de calidad significativa.
- Opciones de despliegue: llama.cpp (requiere la build b12343 o posterior para cargar el conjunto completo de archivos), llama-server, llama-mtmd-cli para multimodal, y cualquier runtime compatible con GGUF. El modelo base también es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, pero esas rutas usan safetensors, no los GGUF de este repositorio.
- Latencia y throughput: no disponibles. La model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B comparte arquitectura híbrida Gated DeltaNet + Gated Attention y licencia Apache 2.0; las cuantizaciones de Xylolabs se diferencian por el formato GGUF, el uso de imatrix/OBS-GPTQ y la tabla de KL publicada. No se han encontrado comparativas con otros modelos de 2B en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo de 2B parámetros, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño, pero no hay datos que lo cuantifiquen.
- Limitaciones de contexto o idioma: el contexto de ejemplo es de 32.768 tokens; superarlo no está garantizado. Los metadatos del repositorio no listan idiomas, aunque el modelo base declara 201; el rendimiento real por idioma no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y el archivo NOTICE.
- La cuantización elimina la torre de visión y el bloque MTP del modelo original; para entrada multimodal hay que usar `llama-mtmd-cli` y verificar que el flujo funciona con los pesos GGUF.
- Las cuantizaciones de menos de 4 bits (Q3, IQ3, Q2, IQ2) muestran degradación notable: IQ2_XXS alcanza KL de 0,344 en WikiText-2, lo que puede afectar a tareas de razonamiento y código.
- Se requiere llama.cpp b12343 o posterior; versiones anteriores pueden no cargar el conjunto completo de archivos.
- El modelo base está declarado por Qwen para prototipado, fine-tuning por tarea e investigación; no está pensado para producción de alta criticidad sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia de la implementación Qwen3.5 en llama.cpp (b12343): https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp#L81-L94
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- BENCHMARKS.md (top-1 y rivales): https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/BENCHMARKS.md
