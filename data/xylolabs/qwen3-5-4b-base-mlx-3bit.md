# Xylolabs/Qwen3.5-4B-Base-MLX-3bit

## Resumen

Qwen3.5-4B-Base-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. El modelo original lo desarrolla el equipo Qwen de Alibaba y pertenece a la familia Qwen3.5, que introduce una arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas y capas FFN, ademas de un encoder de vision para un fundamento multimodal unificado. Esta version cuantizada reduce el peso del repositorio a 1,9 GB, lo que la hace apta para inferencia en Apple Silicon con memoria limitada.

El modelo base tiene 4.000 millones de parametros, una dimension oculta de 2560, 32 capas y un vocabulario de 248.320 tokens. La cuantizacion aplica una mezcla de precisiones (precision map) que preserva en 8 bits las proyecciones de la atencion lineal y en 3 bits las proyecciones de atencion y MLP, manteniendo las normas y los parametros de Gated DeltaNet en BF16/FP32.

Es relevante ahora porque demuestra que es posible bajar de 4,5 bits por peso manteniendo una fidelidad razonable respecto al BF16 de referencia (82,93 % de coincidencia top-1 en WikiText-2), lo que abre la puerta a ejecutar un modelo de 4B con arquitectura hibrida en equipos de consumo con memoria unificada. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention + FFN, con encoder de vision |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no se especifica si es MoE disperso en esta variante) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (mezcla: 3-bit afín group_size=64/128, 8-bit afín group_size=64, 4-bit afín group_size=128 en embeddings) |
| Idiomas soportados | no disponible en la ficha; el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida: un layout de 8 bloques compuestos por 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention, cada una con su FFN asociado. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE. La dimension oculta es 2560 y el vocabulario de 248.320 tokens (con padding). Incluye un encoder de vision, lo que confirma el entrenamiento multimodal de fusion temprana descrito por Qwen.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento, con aprendizaje por refuerzo escalado a entornos multiagente y una infraestructura de entrenamiento multimodal asincrona. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset. La cuantizacion de Xylolabs aplica OBS/GPTQ sobre los pesos en BF16, con un mapa de precision selectivo: embeddings y lm_head atados en 4 bits, proyecciones de atencion lineal en 8 bits, y proyecciones de atencion y MLP en 3 bits, dejando normas y parametros de Gated DeltaNet en BF16/FP32 para preservar estabilidad numerica.

## Capacidades

- Generacion de texto y modelado de lenguaje causal.
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3.5.
- Comprension visual: el modelo base incluye encoder de vision y entrenamiento multimodal de fusion temprana.
- Soporte multilingue amplio segun el modelo base (201 idiomas y dialectos declarados).
- Capacidad de fine-tuning y experimentos de in-context learning (uso previsto del modelo base).
- Soporte de LoRA/PEFT mediante tokens de control (`<|im_start|>`, `<|im_end|>`) segun la model card del base.
- No se confirma en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking para esta variante cuantizada.

## Casos de uso

- Inferencia local en Apple Silicon: el peso de 1,9 GB permite ejecutar el modelo en Macs con memoria unificada mediante `mlx_lm.generate`, ideal para prototipado sin GPU dedicada.
- Experimentos de investigacion en cuantizacion: sirve como referencia para estudiar el impacto de precisiones mixtas (3/4/8 bits) en la fidelidad respecto a BF16, con metricas KL y top-1 ya publicadas.
- Fine-tuning ligero con LoRA: el modelo base fue disenado para PEFT eficiente usando la plantilla de chat oficial, y esta variante puede servir como punto de partida en entornos con poca memoria.
- Generacion de texto asistida en local: tareas de redaccion, resumen o continuacion de texto en un portatil, aprovechando la ventana de contexto del base (no confirmada en esta ficha).
- Evaluacion comparativa de cuantizaciones: util para pipelines que necesiten medir degradacion de calidad entre 3, 4, 6 y 8 bits con las mismas metricas (WikiText-2, held-out prose).
- Prototipado de aplicaciones multimodales en local: aunque la cuantizacion se centra en el language model, el base incluye encoder de vision, lo que permite explorar casos de comprension de imagen en entornos de recursos limitados.
- Docencia y demos: el tamano reducido facilita desplegar demos interactivas en equipos de estudiantes sin infraestructura cloud.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion respecto a la referencia PyTorch BF16 (evaluadas en fp16), segun la model card:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 1,833 | 0,110838 | 82,93 % | 0,118319 | 82,63 % | 6/7 |
| MLX 4-bit | 2,367 | 0,033138 | 89,56 % | 0,035189 | 89,90 % | 7/7 |
| MLX 6-bit | 3,418 | 0,002718 | 96,88 % | 0,002808 | 96,92 % | 7/7 |
| MLX 8-bit | 4,470 | 0,000744 | 97,96 % | 0,000733 | 98,17 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,9 GB solo para pesos en 3 bits; con overhead de ejecucion y cache KV, se recomienda al menos 3-4 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada, dado que el formato es MLX. No es compatible directamente con CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada; en GPUs NVIDIA consumer requeriria conversion a otro formato (GGUF, etc.).
- Opciones de despliegue: `mlx_lm` (libreria oficial MLX); para otros entornos habria que reconvertir desde el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Base-MLX-3bit | 4B | no disponible | apache-2.0 | MLX safetensors | 1,83 GB, top-1 82,93 % |
| Xylolabs Qwen3.5-4B-Base-MLX-4bit | 4B | no disponible | apache-2.0 | MLX safetensors | 2,37 GB, top-1 89,56 % |
| Xylolabs Qwen3.5-4B-Base-MLX-8bit | 4B | no disponible | apache-2.0 | MLX safetensors | 4,47 GB, top-1 97,96 % |
| Qwen/Qwen3.5-4B-Base (original) | 4B | no disponible | apache-2.0 | safetensors (BF16) | Referencia de fidelidad |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: KL de 0,1108 en WikiText-2 frente a 0,0007 en 8 bits, y top-1 del 82,93 % frente al 97,96 %.
- El answer check es 6/7, es decir, una de las comprobaciones de completado falla respecto al BF16 de referencia.
- El modelo base es pre-entrenado, no ajustado para dialogo; su uso previsto es fine-tuning e investigacion, no interaccion directa.
- No se dispone de informacion sobre sesgos, alucinacion o robustez especificos de esta variante cuantizada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion por separado.
- El formato MLX limita el despliegue a entornos Apple; no es portable directamente a CUDA sin conversion.
- No se confirma la longitud de contexto soportada en esta ficha, lo que impide garantizar casos de uso con contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
