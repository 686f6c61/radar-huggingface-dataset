# Xylolabs/Qwen3.5-9B-Base-MLX-3bit

## Resumen
Qwen3.5-9B-Base-MLX-3bit es una cuantizacion de 3 bits en formato MLX de Qwen/Qwen3.5-9B-Base, un modelo base multimodal de 9B de parametros desarrollado por Qwen (Alibaba). El modelo original combina arquitectura hibrida con Gated Delta Networks y Mixture-of-Experts disperso, y fue entrenado con fusion temprana de tokens multimodales (texto e imagen). Esta version concreta ha sido producida por Xylolabs mediante OBS/GPTQ sobre el commit `68c46c4b3498` del modelo base, y esta orientada a ejecucion en Apple Silicon con `mlx-lm` u `oMLX`.
La relevancia practica de esta variante es el ahorro de memoria: el repositorio ocupa 4,3 GB y los pesos pesan 4,253 GB en 3 bits, por debajo de 4,5 bits por peso, lo que permite ejecutar un modelo de 9B multimillonario en equipos con memoria unificada limitada. El modelo base soporta 201 idiomas y dialectos, ademas de capacidades de vision, codigo y agentes.
Licencia Apache 2.0, compatible con uso comercial segun los terminos del modelo base. Los pesos se distribuyen en `safetensors` (formato MLX) y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks (linear attention) + Mixture-of-Experts disperso; transformer multimodal con fusion temprana |
| Parametros totales | ~9B (segun nombre del modelo base; no verificados en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (OBS/GPTQ) con mapa de precision mixta; existen variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | 201 idiomas y dialectos (segun informacion del modelo base Qwen3.5) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX); libreria `mlx` |
| Tamano del repo | 4,3 GB (pesos 3-bit: 4,253 GB) |
| Drafter MTP | `model-mtp.safetensors`, 290 MB, 29 tensores, 8 bits |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-9B-Base utiliza una arquitectura hibrida que combina Gated Delta Networks (una familia de linear attention) con Mixture-of-Experts disperso, disenada para alta eficiencia de inferencia y baja latencia. El entrenamiento incluye fusion temprana de tokens multimodales (texto e imagen), lo que unifica capacidades de vision y lenguaje en una sola base. Qwen reporta que el entrenamiento RL escala a entornos de millones de agentes para mejorar la adaptabilidad generalizacion.
Los datos exactos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El modelo se distribuye como pre-trained only, destinado a fine-tuning, in-context learning e investigacion en lugar de interaccion directa.

La cuantizacion de Xylolabs aplica un mapa de precision mixta:
- `embed_tokens` y `lm_head` (untied): 4 bits affine, `group_size=128`.
- `linear_attn.{in_proj_a,in_proj_b}`: 8 bits affine, `group_size=64`.
- `self_attn.*` y `linear_attn.{in_proj_qkv,in_proj_z,out_proj}`: 3 bits affine, `group_size=64`.
- `mlp.{gate,up,down}_proj`: 3 bits affine, `group_size=128`.
- Norm weights y `GatedDeltaNet A_log/dt_bias/conv1d`: BF16/FP32.

## Capacidades
- Generacion de texto y razonamiento del modelo base Qwen3.5 (pre-trained, sin ajuste instruct).
- Comprension de imagen-texto segun el pipeline declarado (`image-text-to-text`) y la fusion temprana multimodal.
- Capacidades de codigo y agentes heredadas del modelo base Qwen3.5.
- Capacidad de decodificacion especulativa mediante drafter MTP 8-bit (`model-mtp.safetensors`) en `oMLX >= 0.8.6rc1`.
- Soporte de `mlx-lm` y `oMLX serve` para despliegue local en Apple Silicon.
- Multilingue: 201 idiomas y dialectos segun la documentacion del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en Apple Silicon con memoria unificada limitada: el modelo 3-bit ocupa 4,25 GB, por lo que cabe en Mac equipados con 8-16 GB de memoria unificada usando `mlx-lm` o `oMLX`.
- Fine-tuning con LoRA sobre base pre-entrenado: el modelo base incluye control tokens `<|im_start|>` y `<|im_end|>` entrenados para permitir PEFT estilo LoRA con la plantilla oficial, sin necesidad de reentrenar embeddings.
- Experimentos de in-context learning: el modelo pre-trained, al no estar ajustado para chat, es adecuado para investigacion academica sobre conocimiento emergente y prompting.
- Investigacion multimodal: el pipeline image-text-to-text y el modelo base con fusion temprana permiten experimentos sobre razonamiento visual y comprension de imagenes.
- Despliegue de agentes con decodificacion especulativa: el drafter MTP incluido permite reducir latencia en `oMLX`, util en entornos de colaboracion con agentes de codigo.
- Evaluacion comparativa de cuantizacion: el repositorio incluye tablas de KL y agreement, util para comparar 3/4/6/8 bits en tareas de generacion y decidir el compromiso memore/calidad en produccion.

## Benchmarks y rendimiento
Datos de calidad de cuantizacion publicados por el autor (WikiText-2, 80x512; held-out, 40x512; referencia PyTorch BF16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,253 | 0,086613 | 85,85% | 0,105218 | 85,62% | 7/7 |
| Xylolabs MLX 4-bit | 5,328 | 0,026754 | 90,88% | 0,032558 | 90,96% | 7/7 |
| Xylolabs MLX 6-bit | 8,076 | 0,001747 | 97,87% | 0,001935 | 97,92% | 7/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,000765 | 97,94% | 0,000736 | 98,19% | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Memoria: pesos 3-bit de 4,253 GB; el repo completo ocupa 4,3 GB. Con overhead de ejecucion MLX, cabe en equipos de 8 GB de memoria unificada en Apple Silicon.
- Apple Silicon recomendado: chips M1/M2/M3/M4 en configuraciones de 16 GB o superiores para margen con contexto extendido y batch.
- GPU no Apple: el formato MLX es especifico de Apple Silicon; no hay soporte directo en CUDA.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Qwen3.5-9B-Base-MLX-3bit --prompt "Hello"`) y `oMLX serve` (oMLX >= 0.8.6rc1 para decodificacion especulativa con el drafter MTP).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- VRAM estimada en GPU dedicada: no aplica; modelo orientado a MLX.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base MLX 3-bit | ~9B | no disponible | Apache-2.0 | 3 bits | MLX safetensors | Hugging Face / Xylolabs Model Zoo |
| Xylolabs Qwen3.5-9B-Base MLX 4-bit | ~9B | no disponible | Apache-2.0 | 4 bits | MLX safetensors | Hugging Face |
| Xylolabs Qwen3.5-9B-Base MLX 6-bit | ~9B | no disponible | Apache-2.0 | 6 bits | MLX safetensors | Hugging Face |
| Qwen/Qwen3.5-9B-Base (original) | ~9B | no disponible | Apache-2.0 | BF16 | safetensors (HF Transformers) | Hugging Face |

## Limitaciones y advertencias
- El modelo base es pre-trained only; no esta optimizado para chat ni interaccion directa sin fine-tuning.
- La cuantizacion 3-bit introduce degradacion medible: KL de 0,0866 en WikiText-2 y 85,85% de top-1 agreement frente a la referencia BF16. Para produccion con requisitos de fidelidad alta se recomienda valorar las variantes 6 u 8 bits.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje base; no se cuantifica en la informacion disponible.
- Formato MLX exclusivo de Apple Silicon: no es directamente utilizable en CUDA, vLLM, TGI, llama.cpp ni Ollama.
- No se especifican sesgos conocidos, longitud de contexto ni idiomas exactos en la cuantizacion; los datos de 201 idiomas provienen del modelo base.
- Licencia Apache-2.0 en el modelo base; conviene revisar tambien la LICENSE del repositorio de Xylolabs por si incorpora condiciones adicionales.
- Los parametros exactos (total y activos) no estan verificados en la ficha; no se deben inferir de los tamanos de peso.
- La decodificacion especulativa MTP requiere oMLX >= 0.8.6rc1 y activar `mtp_enabled = true`; no funciona en `mlx-lm` estandar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
