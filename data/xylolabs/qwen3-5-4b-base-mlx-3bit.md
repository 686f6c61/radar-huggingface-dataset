# Xylolabs/Qwen3.5-4B-Base-MLX-3bit

## Resumen

Qwen3.5-4B-Base-MLX-3bit es una cuantizacion en 3 bits del modelo base Qwen/Qwen3.5-4B-Base, realizada por Xylolabs mediante OBS/GPTQ y empaquetada en el formato MLX para su ejecucion en hardware de Apple (chips de la serie M). El modelo subyacente es un transformer hibrido de Qwen que combina Gated Delta Networks (atencion lineal) con capas de atencion clasica, disenado como fundacion multimodal texto-imagen con fusion temprana.

La cuantizacion reduce el peso del repositorio a 2,0 GB, lo que permite ejecutar un modelo de cerca de 4.000 millones de parametros en equipos con memoria unificada limitada. El autor publica metricas de fidelidad frente a la referencia BF16 en PyTorch (KL y top-1 en WikiText-2 y prosa reservada), lo que facilita evaluar el coste de precision de la cuantizacion a 3 bits.

Es relevante para desarrolladores que quieran inferencia local en macOS con mlx-lm u oMLX, incluyendo decodificacion especulativa MTP mediante un drafter de 8 bits incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated Delta Networks (atencion lineal) + atencion clasica; multimodal texto-imagen con fusion temprana |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el modelo base se denomina 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (OBS/GPTQ) con mapa de precision mixta: embeddings 4-bit affine group_size=128; proyecciones de atencion lineal in_proj_a/in_proj_b a 8-bit affine group_size=64; self_attn y proyecciones qkv/z/out a 3-bit affine group_size=64; MLP gate/up/down a 3-bit affine group_size=128; normas y parametros de GatedDeltaNet en BF16/FP32 |
| Idiomas soportados | no disponible en esta ficha (el modelo base Qwen3.5 declara soporte de 201 idiomas y dialectos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), mas drafter MTP opcional model-mtp.safetensors (140 MB, 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida que combina Gated Delta Networks con atencion clasica, orientada a reducir latencia y coste de inferencia manteniendo capacidad de modelado de contexto. La variante multimodal integra vision mediante fusion temprana de tokens de imagen y texto. Segun la documentacion del modelo base, el entrenamiento incluye escalado de aprendizaje por refuerzo en entornos multiagente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto.

Esta ficha corresponde a una conversion cuantizada de esos pesos, no a un entrenamiento nuevo: Xylolabs aplica OBS/GPTQ sobre el checkpoint Qwen/Qwen3.5-4B-Base (revision 1001bb4d826a) y produce pesos MLX con precision mixta por grupo de capas. El repositorio anade, en la actualizacion del 20 de diciembre de 2026, un drafter MTP de 8 bits (29 tensores language_model.mtp.*) para decodificacion especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto autoregresiva en modo base (no ajustado para chat por defecto).
- Entrada multimodal texto-imagen (pipeline image-text-to-text) heredada del modelo base.
- Razonamiento, codigo, matematicas y comprension visual segun las capacidades declaradas del modelo base Qwen3.5.
- Soporte de LoRA/PEFT eficiente gracias a los tokens de control entrenados (por ejemplo, tokens de inicio y fin de turno del template oficial).
- Decodificacion especulativa MTP opcional mediante el drafter incluido (oMLX >= 0.8.6rc1).
- Capacidades multilingues heredadas del modelo base (201 idiomas y dialectos declarados por Qwen; no verificadas en esta cuantizacion).
- No se documenta en esta ficha soporte explicito de tool calling ni de agentes para la variante base cuantizada.

## Casos de uso

- Inferencia local en macOS: ejecutar el modelo con mlx_lm.generate o con oMLX en un Mac con memoria unificada de 8-16 GB, aprovechando el peso de 2,0 GB del repositorio.
- Prototipado de aplicaciones multimodales texto-imagen: usar el pipeline image-text-to-text para tareas de descripcion y comprension visual en entornos de desarrollo sin GPU dedicada.
- Experimentos de ajuste fino con LoRA: partir del modelo base cuantizado o de su referencia BF16 para PEFT sobre tareas de dominio, aprovechando los tokens de control entrenados.
- Evaluacion de impacto de cuantizacion: comparar las metricas KL y top-1 publicadas (0,110838 de KL y 82,93 % de top-1 en WikiText-2) frente a las variantes de 4, 6 y 8 bits del mismo autor para decidir el compromiso precision/memoria.
- Decodificacion especulativa en produccion local: activar mtp_enabled = true en oMLX >= 0.8.6rc1 con el drafter de 140 MB para reducir latencia en generacion interactiva.
- Educacion e investigacion: disponer de un modelo fundacional multimodal de ~4B en un portatil Apple para clases, demos y pruebas de concepto sin infraestructura cloud.
- Generacion de texto por lotes en local: procesar prompts con mlx_lm en equipos Apple para tareas de resumen o clasificacion sin enviar datos a terceros.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente a la referencia PyTorch BF16 (8-bit evaluado en fp16), en WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm (BF16 = 7/7 en la comprobacion de respuestas):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 1,973 | 0,110838 | 82,93 % | 0,118319 | 82,63 % | 6/7 |
| Xylolabs MLX 4-bit | 2,508 | 0,033138 | 89,56 % | 0,035189 | 89,90 % | 7/7 |
| Xylolabs MLX 6-bit | 3,559 | 0,002718 | 96,88 % | 0,002808 | 96,92 % | 7/7 |
| Xylolabs MLX 8-bit | 4,610 | 0,000744 | 97,96 % | 0,000733 | 98,17 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,0 GB; con overhead de ejecucion en MLX, un Mac con 8 GB de memoria unificada deberia ser suficiente para inferencia en 3 bits, aunque no se publican cifras oficiales de consumo pico.
- GPU recomendadas: hardware Apple Silicon (serie M) con soporte MLX; no aplica a GPU NVIDIA/AMD en este formato.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o superior; no es ejecutable directamente en GPUs consumer NVIDIA sin reconvertir los pesos.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), oMLX (omlx serve, con MTP opcional), y descarga via hf download.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-3bit | ~4B (no verificado) | no disponible | KL 0,110838 / top-1 82,93 % en WikiText-2 | apache-2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | ~4B (no verificado) | no disponible | KL 0,033138 / top-1 89,56 % en WikiText-2 | apache-2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.5-4B-Base-MLX-6bit | ~4B (no verificado) | no disponible | KL 0,002718 / top-1 96,88 % en WikiText-2 | apache-2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | ~4B (no verificado) | no disponible | KL 0,000744 / top-1 97,96 % en WikiText-2 | apache-2.0 | Hugging Face, formato MLX |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad respecto a BF16: la comprobacion de respuestas cae a 6/7 frente a 7/7 en 4, 6 y 8 bits, y el top-1 baja a 82,93 % frente a 89,56 % en 4 bits.
- El modelo base es preentrenado, no ajustado para chat; la documentacion de Qwen indica que los usos previstos son ajuste fino, aprendizaje en contexto e investigacion, no interaccion directa.
- Riesgo de alucinacion inherente a modelos de ~4B y acentuado por la cuantizacion agresiva; no se han publicado evaluaciones de seguridad o sesgo para esta variante.
- Los pesos estan en formato MLX: no son directamente utilizables en vLLM, SGLang o llama.cpp sin conversion.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar los avisos de licencia del modelo base Qwen3.5.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- No hay informacion sobre longitud de contexto efectiva tras la cuantizacion ni sobre el comportamiento en idiomas distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
