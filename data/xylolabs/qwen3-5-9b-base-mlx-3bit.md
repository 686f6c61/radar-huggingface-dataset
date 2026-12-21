# Xylolabs/Qwen3.5-9B-Base-MLX-3bit

## Resumen

Qwen3.5-9B-Base-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo base Qwen3.5-9B-Base de Alibaba (Qwen), publicada por Xylolabs. El objetivo es ofrecer una versión de muy bajo peso (4,253 GB) ejecutable en Apple Silicon mediante la librería MLX y `mlx-lm`, pensada para entornos con memoria limitada donde la versión en BF16 o las cuantizaciones de 4, 6 y 8 bits no caben.

La cuantización se ha realizado con OBS/GPTQ y emplea un mapa de precisión mixto: capas de atención y MLP en 3 bits, proyecciones concretas de la atención lineal en 8 bits y embeddings y `lm_head` en 4 bits. El autor publica métricas de divergencia KL frente a la referencia BF16 en PyTorch, lo que permite cuantificar la pérdida de calidad de forma explícita. El repositorio incluye además un drafter MTP en 8 bits para decodificación especulativa en oMLX.

El modelo hereda la arquitectura híbrida de Qwen3.5 (Gated Delta Networks combinadas con Mixture-of-Experts disperso), con soporte multimodal de fusión temprana y una licencia Apache 2.0 permisiva. Es relevante ahora porque permite ejecutar un modelo de 9B con capacidades de visión y lenguaje en portátiles Apple con memoria unificada moderada, a costa de una degradación medible en la fidelidad de la distribución de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated Delta Networks (atención lineal) + Mixture-of-Experts disperso; transformer multimodal con fusión temprana |
| Parametros totales | 9B (según el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (OBS/GPTQ) con mapa de precisión mixto: 3-bit affine (group_size 64 y 128), 4-bit affine (group_size 128), 8-bit affine (group_size 64), BF16/FP32 para normas y parámetros de GatedDeltaNet |
| Idiomas soportados | 201 idiomas y dialectos según la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); drafter MTP adicional en `model-mtp.safetensors` (8 bits, 290 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida que combina Gated Delta Networks (una forma de atención lineal con estado recurrente) con capas de Mixture-of-Experts disperso. Según la model card de Qwen, esta combinación busca alto rendimiento de inferencia con baja latencia y coste reducido. El entrenamiento incluye fusión temprana de tokens multimodales, de modo que el modelo es nativo de visión y lenguaje, y un escalado de RL sobre entornos con millones de agentes y distribuciones de tarea progresivamente complejas. No se han publicado en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

La versión de Xylolabs no reentrena el modelo: aplica cuantización OBS/GPTQ sobre los pesos de `Qwen/Qwen3.5-9B-Base` (commit `68c46c4b3498`). El mapa de precisión asigna 3 bits a `self_attn` y a las proyecciones `gate/up/down` del MLP, 8 bits a `in_proj_a` e `in_proj_b` de la atención lineal, 4 bits a `embed_tokens` y `lm_head` (no atados) y mantiene en BF16/FP32 las normas y los parámetros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet. El changelog del 20 de diciembre de 2026 añade un drafter MTP en 8 bits (29 tensores `language_model.mtp.*`) para decodificación especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generación de texto y razonamiento en modo base (modelo preentrenado, no instruct).
- Comprensión de imagen y texto (`image-text-to-text`) gracias a la fusión temprana multimodal del modelo base.
- Codificación y matemáticas: la model card de Qwen3.5 afirma paridad con Qwen3 y mejora sobre Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Soporte multilingüe amplio: 201 idiomas y dialectos según Qwen.
- Capacidad de ajuste fino eficiente: los tokens de control (`<|im_start|>`, `<|im_end|>`) están entrenados para permitir LoRA/PEFT con la plantilla de chat oficial sin reentrenar embeddings.
- Decodificación especulativa mediante el drafter MTP incluido en el repositorio (solo en oMLX >= 0.8.6rc1 con `mtp_enabled = true`).
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento extendido; al ser un modelo base, estas capacidades dependen del ajuste posterior.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: con 4,253 GB de pesos, el modelo cabe en equipos Apple Silicon de 8-16 GB de memoria unificada, permitiendo ejecutar un 9B multimodal sin GPU dedicada mediante `mlx_lm.generate`.
- Prototipado de aplicaciones multimodales en portátil: la pipeline `image-text-to-text` permite experimentar con descripción de imágenes y preguntas visuales en local antes de desplegar en servidor.
- Ajuste fino con LoRA sobre el modelo cuantizado o sobre el base: los tokens de control entrenados reducen el coste de PEFT al evitar reentrenar embeddings, útil para adaptar el modelo a dominios concretos.
- Investigación en cuantización: el repositorio publica métricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que lo convierte en un caso de estudio reproducible sobre el compromiso tamaño-calidad con OBS/GPTQ.
- Generación de texto multilingüe en local: con 201 idiomas declarados por el modelo base, sirve para tareas de traducción o generación en idiomas minoritarios en entornos sin conexión.
- Decodificación especulativa en oMLX: el drafter MTP de 290 MB permite acelerar la generación en Apple Silicon cuando se usa oMLX >= 0.8.6rc1, útil para reducir latencia en aplicaciones interactivas.
- Evaluación de agentes y razonamiento en entornos de investigación: el modelo base admite experimentos de in-context learning y evaluación de razonamiento multimodal antes de pasar a variantes instruct.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 en PyTorch (evaluada en fp16), medidas en WikiText-2 (80x512) y en prosa reservada (40x512), con decodificación greedy en `mlx-lm` para la comprobación de respuestas (BF16 = 7/7).

| Cuantización | Tamaño (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este modelo) | 4,253 | 0,086613 | 85,85% | 0,105218 | 85,62% | 7/7 |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88% | 0,032558 | 90,96% | 7/7 |
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87% | 0,001935 | 97,92% | 7/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94% | 0,000736 | 98,19% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base Qwen3.5-9B-Base en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 4,253 GB de pesos en 3 bits; con overhead de ejecución (KV cache, buffers) se recomienda al menos 6-8 GB de memoria unificada en Apple Silicon. El drafter MTP añade 290 MB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX. No es un formato pensado para GPU NVIDIA; para esas plataformas habría que usar el modelo base en Transformers, vLLM o SGLang.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 8 GB o superior; en NVIDIA no aplica directamente por el formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Qwen3.5-9B-Base-MLX-3bit`), oMLX >= 0.8.6rc1 con `mtp_enabled = true` para decodificación especulativa, y descarga con `hf download`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-MLX-3bit | 9B (base) | no disponible | MLX safetensors | Apache 2.0 | 4,253 GB |
| Xylolabs Qwen3.5-9B-Base-MLX-4bit | 9B (base) | no disponible | MLX safetensors | Apache 2.0 | 5,328 GB |
| Xylolabs Qwen3.5-9B-Base-MLX-8bit | 9B (base) | no disponible | MLX safetensors | Apache 2.0 | 9,805 GB |
| Qwen/Qwen3.5-9B-Base (BF16) | 9B (base) | no disponible | Transformers safetensors | Apache 2.0 | no disponible |

La comparativa directa con otros modelos de la misma categoría (por ejemplo, otros 9B multimodales cuantizados en MLX) no está disponible en la información proporcionada. La tabla anterior compara únicamente las variantes de cuantización del mismo modelo base, que es la referencia natural para evaluar el compromiso tamaño-calidad.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no está ajustado para instrucciones ni conversación directa; la model card de Qwen indica que su uso previsto es ajuste fino, in-context learning e investigación, no interacción directa.
- La cuantización de 3 bits introduce una degradación medible: KL de 0,0866 y top-1 del 85,85% en WikiText-2 frente a 0,000765 y 97,94% en 8 bits. Para tareas sensibles a la fidelidad de la distribución de salida conviene usar 4, 6 u 8 bits.
- El mapa de precisión mixto hace que el comportamiento no sea uniforme entre capas; las proyecciones de atención lineal en 8 bits y las normas en BF16/FP32 compensan parcialmente la pérdida, pero no la eliminan.
- Riesgo de alucinación: no se documenta en la información disponible; al ser un modelo base, la tendencia a generar contenido plausible pero incorrecto depende del ajuste posterior.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales en la información disponible.
- Formato MLX: no es portable directamente a vLLM, SGLang o llama.cpp; requiere Apple Silicon y la librería MLX.
- El drafter MTP solo funciona en oMLX >= 0.8.6rc1; en `mlx-lm` estándar no se aprovecha la decodificación especulativa.
- No se documentan sesgos conocidos ni limitaciones específicas de idioma en la información disponible, más allá de la cobertura declarada de 201 idiomas por el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit/blob/main/BENCHMARKS.md
