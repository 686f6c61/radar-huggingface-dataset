# Xylolabs/Nemotron-3-Nano-4B-MLX-3bit

## Resumen

Nemotron-3-Nano-4B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de lenguaje pequeno (SLM) de 4.000 millones de parametros desarrollado por NVIDIA. La cuantizacion la ha realizado Xylolabs mediante la tecnica OBS/GPTQ, con un peso medio inferior a 4,5 bits por parametro, y esta pensada para despliegue en memoria limitada sobre hardware Apple Silicon a traves de la libreria `mlx` y `mlx-lm`.

El modelo base es un hibrido transformer-Mamba (arquitectura `nemotron_h`) disenado como modelo unificado para tareas de razonamiento y no razonamiento: genera primero una traza de razonamiento y luego la respuesta final, controlable mediante prompt de sistema. La version cuantizada reduce el peso de 8,4 GB aproximados en BF16 a 1,741 GB, lo que permite ejecutarlo en equipos con poca memoria unificada.

Su relevancia radica en que permite probar localmente un modelo de NVIDIA con capacidades de razonamiento en Macs con 8-16 GB de RAM unificada, a costa de una perdida medible de fidelidad respecto al BF16 (KL de 0,0925 en WikiText-2 y 83,89 % de acuerdo top-1, frente a 98,41 % en la version de 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer-Mamba (`nemotron_h`) |
| Parametros totales | 4B (modelo base NVIDIA-Nemotron-3-Nano-4B-BF16) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit affine (group size 64) con OBS/GPTQ; capas Mamba y RMSNorm en BF16/F32 sin perdida |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo Apache-2.0) |
| Formato de pesos | MLX safetensors (repo de 1,8 GB; 1,741 GB de pesos cuantizados) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, un hibrido que combina capas transformer con capas Mamba (SSM). La cuantizacion de Xylolabs aplica 3 bits affine con group size 64 y calibracion OBS/GPTQ a los proyectores del mixer (`in_proj`, `out_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`), a `lm_head` y a los embeddings; los parametros Mamba `conv1d`, `A_log`, `D`, `dt_bias` y las RMSNorms se mantienen en BF16/F32 sin perdida. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, aunque indica que el corte de datos de preentrenamiento es septiembre de 2024 y que el modelo se entreno desde cero por NVIDIA entre diciembre de 2025 y enero de 2026.

La cuantizacion se evalua frente a la referencia BF16 en `mlx-lm` sobre los splits WikiText-2 (80x512), chat (37x512) y held-out (40x512), ademas de una comprobacion greedy de 7 preguntas de chat. No se especifica en la informacion disponible si el modelo base empleo RLHF, DPO u otras tecnicas de post-entrenamiento.

## Capacidades

- Generacion de texto conversacional y de proposito general (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento configurable: el modelo base genera traza de razonamiento y respuesta final, y puede desactivarse la traza mediante prompt de sistema con ligera perdida de precision en tareas dificiles.
- Capacidad de razonamiento potenciada por la arquitectura hibrida transformer-Mamba del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (los idiomas no estan listados en la model card).
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles en la informacion proporcionada; la model card menciona trazas de razonamiento pero no etiquetas think.

## Casos de uso

- Ejecucion local en Apple Silicon con memoria limitada: el modelo ocupa 1,741 GB en disco y cabe en Macs con 8-16 GB de memoria unificada usando `mlx_lm.generate`, lo que permite disponer de un SLM de NVIDIA con razonamiento sin conexion.
- Prototipado de aplicaciones conversacionales en macOS: integracion mediante `mlx-lm` como backend de chat para pruebas de concepto, aprovechando el pipeline `text-generation` y la etiqueta `conversational`.
- Evaluacion comparativa de cuantizaciones: el repo incluye metricas KL y acuerdo top-1 frente a BF16, util para decidir entre las variantes de 3, 4, 6 y 8 bits segun la memoria disponible.
- Despliegue en entornos con restricciones de VRAM/RAM: al mantener las capas Mamba y RMSNorm en BF16/F32 y cuantizar solo los proyectores y el `lm_head`, se conserva la estabilidad numerica de la parte recurrente mientras se reduce el peso total.
- Generacion de texto en aplicaciones de borde (edge) con requisitos de privacidad: al ejecutarse localmente con `mlx_lm` no requiere enviar datos a servicios externos.
- Investigacion sobre tecnicas de cuantizacion OBS/GPTQ en arquitecturas hibridas: el modelo y sus metricas publicadas sirven como referencia para estudiar el impacto de 3 bits en modelos transformer-Mamba.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en `mlx-lm` (KL divergence y acuerdo top-1 en WikiText-2, chat y held-out, mas una comprobacion de 7 preguntas greedy):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este modelo) | 1,741 | 0,092511 | 83,89 % | 0,102855 | 85,31 % | 0,092186 | 84,03 % | 6/7 |
| Xylolabs MLX 4-bit | 2,237 | 0,020118 | 91,87 % | 0,021866 | 92,60 % | 0,019649 | 91,97 % | 6/7 |
| Xylolabs MLX 6-bit | 3,230 | 0,001872 | 97,41 % | 0,001837 | 97,96 % | 0,001803 | 97,65 % | 6/7 |
| Xylolabs MLX 8-bit | 4,223 | 0,000697 | 98,41 % | 0,000639 | 98,88 % | 0,000662 | 98,55 % | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,8 GB de pesos en disco; en memoria unificada de Apple Silicon se recomienda al menos 4-8 GB para KV cache y overhead de `mlx-lm`.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por el formato MLX; no aplica a GPU NVIDIA/AMD sin conversion previa.
- Cabe en consumer GPU: si, en Macs con memoria unificada de 8 GB o superior; en GPUs NVIDIA no se puede ejecutar directamente en MLX.
- Opciones de despliegue: `mlx_lm.generate` y `mlx-lm` (libreria oficial MLX); no se mencionan soportes para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-3bit | 4B | No disponible | NVIDIA Nemotron Open Model License | MLX safetensors 3-bit | 1,741 GB, KL 0,0925 en WikiText-2 |
| Xylolabs/Nemotron-3-Nano-4B-MLX-4bit | 4B | No disponible | NVIDIA Nemotron Open Model License | MLX safetensors 4-bit | 2,237 GB, KL 0,0201 |
| Xylolabs/Nemotron-3-Nano-4B-MLX-6bit | 4B | No disponible | NVIDIA Nemotron Open Model License | MLX safetensors 6-bit | 3,230 GB, KL 0,00187 |
| Xylolabs/Nemotron-3-Nano-4B-MLX-8bit | 4B | No disponible | NVIDIA Nemotron Open Model License | MLX safetensors 8-bit | 4,223 GB, KL 0,000697 |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | No disponible | NVIDIA Nemotron Open Model License | BF16 safetensors | Modelo base de referencia |

## Limitaciones y advertencias

- Perdida significativa de fidelidad frente a BF16: KL de 0,0925 en WikiText-2 y acuerdo top-1 del 83,89 %, muy lejos del 98,41 % de la variante de 8 bits; la cuantizacion a 3 bits degrada la calidad de forma notable.
- La model card advierte explicitamente que esta variante es para uso con memoria limitada; para produccion con requisitos de calidad se recomienda 6 u 8 bits.
- Riesgo de alucinacion: inherente a los SLM de 4B; la cuantizacion agresiva puede incrementarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el corte de datos de preentrenamiento del modelo base es septiembre de 2024, por lo que puede desconocer eventos posteriores.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en contextos largos.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License no es una licencia permisiva tipo Apache-2.0; es necesario revisar sus terminos antes de uso comercial. El codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` si esta bajo Apache-2.0.
- Compatibilidad: el formato MLX solo es ejecutable en Apple Silicon; no es portable a GPUs NVIDIA/AMD sin conversion.
- El recuento de parametros no esta verificado en la metadata de Hugging Face; el tamano de 4B se infiere del nombre del modelo base.
- Repositorio con pocas descargas (93) y 0 likes en el momento de la consulta; no hay evidencia de adopcion amplia ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Coleccion de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de post-entrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Repositorio de Xylolabs (codigo de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Papers referenciados en las etiquetas (arXiv): 2511.16664, 2504.03624, 2512.20856, 2512.20848, 2412.02595 (disponibles en https://arxiv.org/abs/2511.16664, https://arxiv.org/abs/2504.03624, https://arxiv.org/abs/2512.20856, https://arxiv.org/abs/2512.20848 y https://arxiv.org/abs/2412.02595)
