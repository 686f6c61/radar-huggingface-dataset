# Xylolabs/Qwen3.5-9B-Base-MLX-3bit

## Resumen

Qwen3.5-9B-Base-MLX-3bit es una cuantizacion de 3 bits en formato MLX de los pesos del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. El modelo original es un modelo de lenguaje causal de 9B parametros desarrollado por el equipo Qwen (Alibaba), con una arquitectura hibrida que combina Gated DeltaNet (attention lineal) y Gated Attention (attention estandar) en un layout de 32 capas, junto con un encoder de vision para capacidades multimodales.

Esta version concreta aplica cuantizacion OBS/GPTQ sobre los pesos en BF16 para reducir el tamano del repositorio a aproximadamente 4 GB, manteniendose por debajo de 4,5 bits por peso. El objetivo es permitir la inferencia en entornos con memoria limitada, especialmente en hardware Apple Silicon donde MLX es el framework nativo. La precision se mantiene selectivamente alta en capas sensibles (embeddings, lm_head, proyecciones de attention lineal) mientras se comprime agresivamente el resto.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 9B con capacidades multimodales y arquitectura hibrida en equipos de consumo, a costa de una degradacion medible pero acotada en la calidad de generacion (KL de 0,0866 en WikiText-2 frente al BF16 de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (attention lineal) + Gated Attention, con encoder de vision |
| Parametros totales | 9B (modelo base) |
| Parametros activos | no disponible (no se especifica si es MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (grupo 64 y 128), 4-bit affine (grupo 128), 8-bit affine (grupo 64), BF16/FP32 en normas |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida con 32 capas organizadas en un layout de 8 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention. La Gated DeltaNet utiliza 32 cabezas de attention lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention emplea 16 cabezas para Q y 4 para KV, con dimension de cabeza 256. La dimension oculta es 4096 y el embedding de tokens es de 248.320 entradas (padded). El modelo incluye un encoder de vision, lo que lo convierte en un modelo vision-lenguaje de fusion temprana.

El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento, con tecnicas de RL escalado en entornos multi-agente y una cobertura linguistica de 201 idiomas. La model card menciona eficiencia de entrenamiento multimodal cercana al 100% respecto a texto solo. Esta version cuantizada aplica OBS/GPTQ con un mapa de precision selectivo: embeddings y lm_head en 4-bit (grupo 128), proyecciones in_proj_a e in_proj_b de attention lineal en 8-bit (grupo 64), proyecciones de self-attention y linear_attn en 3-bit (grupo 64), y proyecciones MLP en 3-bit (grupo 128). Las normas y parametros de GatedDeltaNet (A_log, dt_bias, conv1d) se mantienen en BF16/FP32.

## Capacidades

- Generacion de texto y razonamiento: modelo causal de 9B con capacidad de generar texto coherente y resolver tareas de razonamiento.
- Codigo y matematicas: el base reporta paridad con Qwen3 en benchmarks de razonamiento, codigo y agentes.
- Vision: incluye encoder de vision con fusion temprana, permitiendo tareas de comprension visual.
- Tool calling / function calling: el base esta disenado para soportar agentes y llamadas a funciones, segun los highlights de Qwen3.5.
- Razonamiento multi-paso y agentes: entrenado con RL en entornos multi-agente para adaptabilidad en tareas complejas.
- Multilingue: soporte de 201 idiomas y dialectos.
- Modo thinking: no disponible en la informacion proporcionada para esta version base.
- Control tokens: incluye etiquetas de control (tipo im_start/im_end) para PEFT eficiente con la plantilla de chat oficial.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 4 GB permiten ejecutar el modelo en Macs con 16 GB de RAM unificada usando mlx_lm, ideal para desarrollo sin GPU dedicada.
- Prototipado de aplicaciones multimodales: al incluir encoder de vision, se puede usar para experimentar con descripcion de imagenes y VQA en entornos de investigacion con recursos limitados.
- Fine-tuning con LoRA: el base soporta PEFT eficiente gracias a los control tokens entrenados, y esta version cuantizada sirve como punto de partida para adaptaciones de bajo rango en tareas especificas.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling, se puede integrar en asistentes de codigo o agentes que consulten APIs y ejecuten tareas multi-paso.
- Atencion al cliente multilingue: los 201 idiomas del base permiten desplegar conversaciones multi-turno en mercados internacionales, aunque la cuantizacion 3-bit degrada la calidad respecto al BF16.
- Investigacion en eficiencia de cuantizacion: util como referencia para estudiar el impacto de OBS/GPTQ en arquitecturas hibridas con attention lineal, comparando KL y top-1 frente a las versiones 4, 6 y 8 bits del mismo autor.
- Experimentos de in-context learning: el base esta pensado para fine-tuning e investigacion, y esta version permite iterar rapidamente en equipos de consumo.

## Benchmarks y rendimiento

| Metrica | 3-bit | 4-bit | 6-bit | 8-bit |
|---|---:|---:|---:|---:|
| Tamano (GB) | 3,963 | 5,038 | 7,786 | 9,515 |
| WikiText-2 KL | 0,086613 | 0,026754 | 0,001747 | 0,000765 |
| WikiText-2 top-1 | 85,85% | 90,88% | 97,87% | 97,94% |
| Held-out KL | 0,105218 | 0,032558 | 0,001935 | 0,000736 |
| Held-out top-1 | 85,62% | 90,96% | 97,92% | 98,19% |
| Answer check | 7/7 | 7/7 | 7/7 | - |

Los datos se midieron contra la referencia PyTorch BF16 (8-bit evaluado en fp16) en WikiText-2 (80x512) y prosa held-out (40x512), con decodificacion greedy en mlx-lm. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4 GB para los pesos en 3-bit, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no especificada).
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con al menos 8 GB de memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 8 GB o superior; no aplica a RTX 4090 u otras GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate`), ecosistema MLX de Apple; no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-3bit | 9B | no disponible | 3-bit | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 9B | no disponible | 4-bit | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 9B | no disponible | 8-bit | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.5-9B-Base (BF16) | 9B | no disponible | BF16 | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad: la cuantizacion 3-bit reduce el top-1 a 85,85% en WikiText-2 frente al 97,94% del 8-bit, con un KL de 0,0866; esto implica mayor riesgo de errores en generacion y posible perdida de matices.
- Riesgo de alucinacion: inherente al modelo base y acentuado por la cuantizacion agresiva; no apto para produccion sin validacion humana en tareas criticas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el base hereda los sesgos de sus datos de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; aunque el base soporta 201 idiomas, la cuantizacion puede degradar el rendimiento en idiomas de bajos recursos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.5-9B-Base.
- Compatibilidad: el formato MLX limita el despliegue a hardware Apple Silicon; no es directamente usable en GPUs NVIDIA ni en frameworks como vLLM o TGI.
- Modelo base pre-entrenado: esta version es "Base", no instruida ni afinada para chat; el uso directo en conversacion puede requerir plantilla y ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
