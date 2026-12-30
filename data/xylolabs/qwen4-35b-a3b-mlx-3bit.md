# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen
Xylolabs/Qwen4-35B-A3B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs y orientada a ejecucion local en Apple Silicon mediante mlx-lm y oMLX. El modelo base es un MoE de 35B parametros activos con arquitectura Qwen4, que combina atencion lineal, atencion dispersa y embeddings n-gram, y declara una ventana de contexto nativa de 1.000.000 de tokens. En este repositorio se ofrece una version solo-texto del checkpoint, cuantizada a 3 bits (28,67 GB) e incluye un drafter MTP de 8 bits (913 MB) para decodificacion especulativa en oMLX. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, hibrido de atencion lineal y atencion dispersa) |
| Parametros totales | no disponible (el nombre indica 35B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos) |
| Longitud de contexto | 1.000.000 de tokens segun el modelo base; 32K-256K en el modelo card segun hardware |
| Tipos de cuantizacion | MLX 3 bits (variantes 4, 6, 8 bits disponibles de Xylolabs) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `model-mtp.safetensors` (drafter MTP 8 bits) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con arquitectura Qwen4, caracterizada por un hibrido de atencion lineal y atencion dispersa, embeddings n-gram y una ventana de contexto nativa de 1.000.000 de tokens con menor huella de cache KV. El modelo card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. Esta version de Xylolabs es una conversion de los pesos a MLX seguida de cuantizacion a 3 bits, con el drafter MTP de 8 bits extraido del checkpoint base (tensor `mtp.*`, commit `e45bb9529f`).

## Capacidades
- Generacion de texto conversacional (pipeline `text-generation`, tags `conversational`).
- Razonamiento y generacion de codigo (el modelo base se describe orientado a "long-horizon agentic applications").
- Capacidades agenticas de largo horizonte, segun el modelo base.
- Decodificacion especulativa mediante el drafter MTP de 8 bits en oMLX (`mtp_enabled = true`).
- Solo texto: no se ofrecen capacidades de vision ni audio en esta cuantizacion.
- Tool calling / function calling: no se documenta explicitamente; el modelo base cita "official built-in tools" en Qwen Cloud, pero no se detalla en la model card.

## Casos de uso
- Ejecucion local en Apple Silicon: inferencia en MacBook Pro (M4/M5 Max, 48 GB) o Mac Studio con `mlx-lm` u `oMLX`, usando el modelo 3-bit de 28,7 GB para tareas de generacion de texto offline.
- Agentes de programacion: integracion via agente de codigo con `mlx-lm` (PR #2140) o `oMLX >= 0.8.6rc1`, aprovechando contexto largo (32K a 256K segun memoria) y decodificacion especulativa MTP.
- Contextos largos: uso con ventana de 128K-256K en Mac Studio M5 Max/Ultra para analisis de documentos extensos y conversaciones multi-turno prolongadas.
- Servidor local de modelos con oMLX: `omlx serve --model-dir ./models` para exponer el modelo a aplicaciones locales.
- Prototipado de IA sin GPU dedicada: aprovechando memoria unificada de los Mac.
- Comparativas de calidad de cuantizacion: el modelo card publica datos KL/top-1 para comparar variantes 3-8 bits y elegir el compromiso adecuado.

## Benchmarks y rendimiento
Datos de fidelidad de la cuantizacion publicados en el model card (KL y top-1 frente al BF16 de referencia en `mlx-lm`):

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % |
| Xylolabs MLX 6-bit | 47,09 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % |
| Xylolabs MLX 4-bit | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % |
| Xylolabs MLX 3-bit | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % |

No se publican resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- 28,67 GB de pesos en 3 bits; memoria unificada recomendada: 48 GB (M4/M5 Max), 64 GB (MacBook Pro / Mac Studio), 128 GB (Mac Studio M5 Max), 256 GB (Mac Studio M5 Ultra).
- Contexto practico segun el model card: 32K con 48-64 GB, 128K con 128 GB y 256K con 256 GB.
- Requiere `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4 (PR #2140), u `oMLX >= 0.8.6rc1` con `mtp_enabled = true`.
- No cabe en GPUs consumer estandar; orientado a Apple Silicon. No hay datos de latencia ni throughput.
- Formatos MLX: no compatible directamente con vLLM, llama.cpp o TGI; el modelo base original si es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad vs BF16 (WikiText-2 top-1) | Licencia |
|---|---:|---|---:|---|
| Xylolabs MLX 3-bit | 28,67 GB | 32K-256K segun hardware | 86,54 % | Apache 2.0 |
| Xylolabs MLX 4-bit | 35,73 GB | 32K-256K segun hardware | 90,36 % | Apache 2.0 |
| Xylolabs MLX 6-bit | 47,09 GB | 32K-256K segun hardware | 93,21 % | Apache 2.0 |
| Xylolabs MLX 8-bit | 60,26 GB | 32K-256K segun hardware | 93,37 % | Apache 2.0 |

Otros modelos comparables en formato MLX: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion 3-bit degrada notablemente la fidelidad frente al BF16: KL 0,116015 en WikiText-2 frente a 0,053613 en 4-bit.
- Solo texto; no dispone de vision ni audio.
- Es una cuantizacion de la comunidad; no es una version oficial de Qwen y no se han verificado los parametros del recuento.
- Idiomas soportados no documentados en el model card; el held-out incluye coreano, codigo y prosa.
- No se documenta tool calling ni function calling en esta cuantizacion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Uso comercial permitido bajo Apache 2.0.
- Requiere versiones especificas de `mlx` y `mlx-lm` (PR #2140 no mergeada).
- No hay datos de latencia ni throughput.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm (PR de soporte Qwen4: PR #2140)
- Variantes: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit, https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit, https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/accuracy-by-size.csv
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
