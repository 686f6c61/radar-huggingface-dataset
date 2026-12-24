# Xylolabs/Qwen3.5-9B-Base-MLX-3bit

## Resumen

Qwen3.5-9B-Base-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs. El modelo original es un modelo de lenguaje causal con codificador de vision desarrollado por Qwen (Alibaba), disenado para tareas de generacion de texto e image-text-to-text, con un enfoque en eficiencia arquitectonica y cobertura multilingue.

La version cuantizada reduce el peso del repositorio a 4,3 GB, lo que permite ejecutar un modelo de 9B parametros en equipos con Apple Silicon y memoria unificada limitada. La cuantizacion emplea un mapa de precision heterogeneo: capas de atencion y MLP en 3 bits, proyecciones de atencion lineal en 8 bits y embeddings en 4 bits, con pesos de normalizacion en BF16/FP32.

Es relevante porque demuestra que un modelo base multimodal de 9B puede ejecutarse en hardware de consumo con MLX, manteniendo un 85,85 % de coincidencia top-1 respecto a la referencia BF16 en WikiText-2, lo que lo hace adecuado para experimentacion local y prototipado rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision, Gated Delta Networks y Mixture-of-Experts disperso |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (mapa heterogeneo: 3-bit, 4-bit y 8-bit segun capa) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura hibrida que combina Gated Delta Networks con un Mixture-of-Experts disperso, segun la model card del modelo original. Incluye un codificador de vision integrado mediante entrenamiento de fusion temprana sobre tokens multimodales. El entrenamiento paso por fases de pre-entrenamiento y post-entrenamiento, con escalado de aprendizaje por refuerzo en entornos multiagente.

La cuantizacion de Xylolabs aplica un mapa de precision por grupos de capas: `embed_tokens` y `lm_head` (no atados) en 4-bit affine con group_size=128; `linear_attn.{in_proj_a,in_proj_b}` en 8-bit affine con group_size=64; `self_attn.*` y `linear_attn.{in_proj_qkv,in_proj_z,out_proj}` en 3-bit affine con group_size=64; `mlp.{gate,up,down}_proj` en 3-bit affine con group_size=128; y pesos de normalizacion y parametros de GatedDeltaNet en BF16/FP32. El repositorio incluye ademas un drafter MTP de 8 bits (`model-mtp.safetensors`, 290 MB) para decodificacion especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (capacidades heredadas de Qwen3.5-9B-Base).
- Procesamiento image-text-to-text gracias al codificador de vision integrado.
- Soporte multilingue amplio (201 idiomas y dialectos segun el modelo base).
- Capacidad de fine-tuning y aprendizaje en contexto, segun la model card del modelo base.
- Compatibilidad con LoRA-style PEFT mediante tokens de control (`<|im_start|>`, `<|im_end|>`).
- Decodificacion especulativa mediante drafter MTP incluido en el repositorio.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` para pruebas de generacion de texto sin necesidad de GPU dedicada, aprovechando los 4,3 GB de pesos.
- Experimentacion con modelos multimodales en equipos de consumo: el pipeline image-text-to-text permite probar tareas de descripcion de imagenes y razonamiento visual en un Mac con memoria unificada.
- Fine-tuning con LoRA: el modelo base admite PEFT con la plantilla de chat oficial, y la version cuantizada sirve como punto de partida para experimentos de adaptacion.
- Evaluacion de cuantizacion: util para investigadores que comparan el impacto de la cuantizacion 3-bit frente a 4, 6 y 8 bits usando las metricas KL y top-1 publicadas.
- Despliegue en entornos con memoria limitada: el tamano de 4,253 GB permite servir el modelo en dispositivos con menos de 8 GB de RAM unificada.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3.5, aunque no se han publicado benchmarks especificos para esta cuantizacion.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,253 | 0,086613 | 85,85 % | 0,105218 | 85,62 % | 7/7 |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88 % | 0,032558 | 90,96 % | 7/7 |
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87 % | 0,001935 | 97,92 % | 7/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94 % | 0,000736 | 98,19 % | no disponible |

Las metricas se midieron frente a la referencia PyTorch BF16 (8-bit evaluado en fp16) sobre WikiText-2 (80x512) y prosa held-out (40x512). Las comprobaciones de completado usan decodificacion greedy en mlx-lm (BF16 = 7/7).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,3 GB de pesos mas overhead de activaciones y KV cache; se recomienda al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no es compatible con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX (>= 0.8.6rc1 para decodificacion especulativa MTP).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (top-1 WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit | 9B | no disponible | 85,85 % | apache-2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 9B | no disponible | 90,88 % | apache-2.0 | Hugging Face |
| Xylolabs MLX 6-bit | 9B | no disponible | 97,87 % | apache-2.0 | Hugging Face |
| Xylolabs MLX 8-bit | 9B | no disponible | 97,94 % | apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 3-bit degrada notablemente la fidelidad respecto a 4-bit y superiores (KL 0,0866 frente a 0,0268 en 4-bit), por lo que no es recomendable para tareas sensibles a precision.
- El modelo base esta orientado a fine-tuning, aprendizaje en contexto e investigacion, no a interaccion directa segun su model card.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- Compatibilidad limitada a MLX y Apple Silicon; no es directamente utilizable en CUDA, vLLM o SGLang sin conversion.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen3.5-9B-Base.
- No se dispone de informacion sobre sesgos conocidos ni sobre el rendimiento en los 201 idiomas declarados para esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
