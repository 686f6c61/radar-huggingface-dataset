# Xylolabs/Qwen3.5-0.8B-MLX-3bit

## Resumen

Qwen3.5-0.8B-MLX-3bit es una cuantización a 3 bits del modelo Qwen/Qwen3.5-0.8B, publicada por Xylolabs y orientada específicamente al ecosistema MLX de Apple Silicon. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo causal de lenguaje con codificador de visión de 0,8 mil millones de parámetros que combina una arquitectura híbrida de atención lineal (Gated DeltaNet) con atención completa y capas de mezcla de expertos dispersos. Esta versión cuantizada reduce el peso en disco a aproximadamente 0,53 GB, lo que la hace viable en equipos con memoria unificada limitada.

El interés de esta ficha radica en que documenta una técnica de cuantización agresiva (por debajo de 4,5 bits por peso) aplicada con un método propietario de reconstrucción de bloques: Full-Hessian Block-OBS combinado con GPTQ intra-bloque. El autor preserva en BF16 sin pérdida los 153 tensores del torre de visión (unos 201 MB), de modo que las capacidades multimodales del modelo base se mantienen intactas mientras el backbone lingüístico se comprime.

Es relevante ahora porque los modelos pequeños multimodales con contexto amplio y soporte de agentes son cada vez más demandados para despliegue local en portátiles y estaciones de trabajo Mac. Esta cuantización permite ejecutar un modelo de la familia Qwen3.5 en 3 bits con una degradación medible pero acotada, según las métricas de divergencia KL publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) y atención completa, más codificador de visión; capas FFN con mezcla de expertos dispersos |
| Parametros totales | 852.985.920 (0,85B) según safetensors; el modelo base declara 0,8B |
| Parametros activos | no disponible (el modelo base menciona MoE disperso, pero no se detalla el número de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine con group_size=64 (L2-MSE clipping + ALS para embeddings; 2-pass OBS + refit para atención y MLP); visión, normas y parámetros de GatedDeltaNet en BF16/FP32 |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura causal con codificador de visión y un layout híbrido de 24 capas organizadas en 6 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La dimensión oculta es de 1024 y el embedding de tokens tiene 248.320 entradas (con padding). Las capas Gated DeltaNet implementan atención lineal, mientras que las capas de Gated Attention usan atención completa; las FFN incorporan mezcla de expertos dispersos. El modelo base fue entrenado con preentrenamiento y postentrenamiento multimodal de fusión temprana, con escalado de aprendizaje por refuerzo en entornos multiagente y una infraestructura que declara cerca del 100% de eficiencia de entrenamiento multimodal respecto al texto puro.

Esta versión concreta es una cuantización, no un modelo entrenado desde cero. Xylolabs aplica Full-Hessian Block-OBS de dos pasadas con reconstrucción de bloques y GPTQ intra-bloque sobre el checkpoint `2fc06364715b` del modelo base. Los embeddings atados (`embed_tokens` y `lm_head`) usan cuantización 3-bit con clipping L2-MSE y refit ALS sin coste adicional de bytes. Las métricas de fidelidad se calculan contra la referencia exacta en PyTorch BF16 con control de auto-KL a 0,000000 y `eval_dtype=bf16`.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general.
- Comprensión de imágenes gracias al codificador de visión preservado en BF16 sin pérdida (153 tensores).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.5.
- Soporte multilingüe amplio según el modelo base (201 idiomas y dialectos declarados).
- Compatible con tool calling y function calling en la medida en que lo sea el modelo base (no detallado en esta ficha).
- Soporte de agentes y razonamiento multi-paso heredado del entrenamiento por refuerzo del modelo base.
- Ejecución nativa en MLX para Apple Silicon mediante `mlx_lm`.

## Casos de uso

- Prototipado local en Mac: ejecutar `mlx_lm.generate` con un modelo de 0,53 GB permite iterar sobre prompts y flujos conversacionales en portátiles Apple Silicon sin GPU dedicada, gracias al bajo peso en disco y memoria.
- Asistente de atención al cliente en el dispositivo: el modelo puede gestionar conversaciones multi-turno y, al conservar el codificador de visión, procesar capturas o documentos escaneados enviados por el usuario.
- Clasificación y extracción de información multimodal: usar la torre de visión en BF16 para tareas de OCR ligero o descripción de imágenes en pipelines de preprocesado, donde la fidelidad visual importa más que la del backbone lingüístico.
- Generación de código en entornos con memoria limitada: integrar el modelo en editores o scripts de automatización en Mac para autocompletado y explicación de fragmentos, aceptando la degradación de calidad de la cuantización a 3 bits.
- Investigación sobre cuantización: servir como referencia práctica para estudiar el impacto de 3 bits frente a 4, 6 y 8 bits del mismo autor, con métricas KL y top-1 publicadas sobre WikiText-2, chat y prosa reservada.
- Fine-tuning específico de tarea: el modelo base está pensado para prototipado y ajuste fino; esta versión cuantizada sirve para evaluar si la calidad es suficiente antes de invertir en el modelo completo en BF16.
- Despliegue educativo y demos: por su tamaño reducido, es adecuado para talleres y demostraciones donde se necesita un modelo multimodal funcional en hardware de consumo.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor contra la referencia PyTorch BF16, sobre WikiText-2 (80×512), chat en texto plano (37×512) y prosa reservada (40×512). La comprobación de respuestas usa decodificación greedy en `mlx-lm` (BF16 = 5/7).

| Cuantización | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,531 | 0,253661 | 72,81% | 0,315798 | 72,73% | 0,308041 | 71,06% | 5/7 |
| Xylolabs MLX 8-bit | 1,001 | 0,001146 | 97,89% | 0,001129 | 98,24% | 0,001219 | 97,89% | 5/7 |
| Xylolabs MLX 6-bit | 0,813 | 0,004380 | 95,99% | 0,005243 | 96,23% | 0,005338 | 95,71% | 5/7 |
| Xylolabs MLX 4-bit | 0,625 | 0,063224 | 84,99% | 0,072679 | 85,91% | 0,076980 | 84,23% | 5/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 0,53 GB de pesos más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contexto moderado.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el backend MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada de 8 GB o más; también en iPhone/iPad recientes vía MLX si el entorno lo permite.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), integración en aplicaciones MLX; no es compatible directamente con vLLM, TGI o llama.cpp por el formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-3bit | 0,85B | no disponible | 3-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,85B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,85B | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada. La diferencia principal entre variantes es el tamaño en disco y la fidelidad KL/top-1: la versión de 3 bits sacrifica aproximadamente 25 puntos de top-1 frente a la de 8 bits a cambio de la mitad de tamaño.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada notablemente la fidelidad: top-1 del 71-73% frente al 97-98% de la versión de 8 bits, con KL de 0,25-0,31 frente a 0,001. No es recomendable para tareas que exijan alta precisión lingüística.
- Riesgo de alucinación incrementado por la compresión agresiva del backbone lingüístico; la torre de visión se preserva en BF16, pero el razonamiento sobre el texto generado puede verse afectado.
- Sesgos conocidos: no documentados en esta ficha; el modelo base hereda los sesgos de sus datos de entrenamiento, no detallados aquí.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica en esta ficha; el soporte de 201 idiomas corresponde al modelo base y no se ha verificado en la versión cuantizada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-0.8B y las condiciones de la técnica de cuantización de Xylolabs.
- Compatibilidad limitada: solo MLX; no funciona con vLLM, TGI, llama.cpp ni Ollama sin conversión adicional.
- El autor indica que el modelo base está pensado para prototipado, ajuste fino específico e investigación, no para producción de alta exigencia.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento real en producción debe medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
