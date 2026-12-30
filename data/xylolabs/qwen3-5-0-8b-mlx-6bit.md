# Xylolabs/Qwen3.5-0.8B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs el 7 de diciembre de 2026. El modelo base, desarrollado por Alibaba Qwen, es un modelo de lenguaje de vision (pipeline image-text-to-text) de 0,8 mil millones de parametros que admite conversacion multirronda y entrada conjunta de imagen y texto.

Esta version aplica cuantizacion OBS/GPTQ al backbone de lenguaje y conserva la torre de vision en BF16, lo que reduce el peso del repositorio a unos 0,9 GB sin degradar la precision de la parte visual. El resultado es un modelo que cabe en Macs con Apple Silicon, incluidos equipos entry-level, y que mantiene una fidelidad de 96,00 % de top-1 frente a la referencia BF16 en WikiText-2.

La relevancia actual radica en que permite ejecutar localmente un modelo multimodal de tamano pequeno con calidad cercana a la referencia en formato no cuantizado, con soporte para decodificacion especulativa MTP (un drafter de 8 bits de 24 MB) en entornos oMLX >= 0.8.6rc1. El tamano reducido y la licencia Apache 2.0 lo hacen adecuado para prototipado en portatiles y despliegues de edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + torre de vision BF16); detalle exacto no disponible |
| Parametros totales | 0,8B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit OBS/GPTQ (MLX); disponibles versiones 4-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP adicional en safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen3.5-0.8B (revision `2fc06364`) realizada con OBS/GPTQ y orientada a MLX. La torre de vision se mantiene en BF16 para preservar la precision en tareas image-text-to-text, mientras que el backbone de lenguaje se cuantiza a 6 bits. El repositorio pesa 0,9 GB y el archivo 6-bit medido ocupa 0,84 GB.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas como atencion lineal o decodificacion especulativa mas alla del soporte MTP descrito por el autor. Se menciona la disponibilidad de un drafter MTP de 8 bits (`model-mtp.safetensors`, 24 MB, 29 tensores `language_model.mtp.*`) para decodificacion especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto y conversacion multirronda.
- Entrada multimodal image-text-to-text (imagen y texto combinados).
- Modo conversacional (etiqueta `conversational`).
- Soporte de cuantizacion de 4, 6 y 8 bits por el mismo autor.
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1 con `mtp_enabled = true`.
- Ejecucion local en Apple Silicon mediante MLX.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: vision si, audio no disponible.

## Casos de uso

- Asistente local en Mac: ejecucion de un chatbot multimodal en un MacBook con Apple Silicon usando MLX, sin conexion a internet, con un peso de 0,84 GB.
- Descripcion y etiquetado de imagenes en lote: procesar imagenes junto con prompts de texto para generar descripciones o clasificaciones en un flujo local.
- Prototipado rapido de productos multimodales: validar ideas de interfaz voz/texto-imagen antes de invertir en modelos mayores.
- Aplicaciones de edge en entornos con recursos limitados: despliegue en portatiles o dispositivos Apple con 8-16 GB de memoria unificada.
- Generacion de codigo asistida en local: aunque no se documenta tool calling, el modelo puede usarse para completar y explicar fragmentos en editores locales.
- Evaluacion comparativa de cuantizaciones: usar las versiones 4, 6 y 8 bits del mismo autor para analizar trade-offs de precision y tamano en un pipeline de benchmark.
- Inferencia con decodificacion especulativa: configurar oMLX con `mtp_enabled = true` para reducir latencia en generacion de texto.

## Benchmarks y rendimiento

Datos publicados por el autor frente a la referencia BF16 (todos los modelos del mismo autor):

| Quant | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % |
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % |
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~0,84 GB para los pesos en 6 bits; sumar el drafter MTP de 24 MB si se usa decodificacion especulativa. No se ha verificado el requisito total con KV cache y activaciones.
- GPU recomendadas: exclusivamente Apple Silicon, ya que MLX no soporta CUDA ni ROCm.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX >= 0.8.6rc1. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa dentro de la familia de cuantizaciones del mismo autor (mismo modelo base, distinto bit-width):

| Modelo | Parametros | Contexto | Tamano | Precision top-1 (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-MLX-6bit | 0,8B | no disponible | 0,84 GB | 96,00 % | apache-2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B-MLX-4bit | 0,8B | no disponible | 0,65 GB | 84,86 % | apache-2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B-MLX-8bit | 0,8B | no disponible | 1,02 GB | 97,99 % | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | referencia BF16 | apache-2.0 | Hugging Face |

Modelos comparables de otros autores: no disponible en la informacion.

## Limitaciones y advertencias

- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; la cifra de 0,8B procede del nombre del modelo base.
- La longitud de contexto no se documenta en la ficha; cualquier caso de uso que dependa de ventanas largas requiere verificacion adicional.
- Los benchmarks publicados son de fidelidad frente a BF16 (KL y top-1) y no de calidad de tarea; se desconoce el rendimiento real en MMLU, codigo o matematicas.
- Riesgo de alucinacion propio de un modelo de 0,8B; no se han publicado evaluaciones de tasas de alucinacion.
- Idiomas soportados no disponibles; no se garantiza un soporte multilingue fiable en castellano de Espana.
- Compatibilidad limitada a MLX y Apple Silicon; no es utilizable directamente en GPUs NVIDIA ni en entornos Linux/Windows con CUDA.
- La torre de vision se conserva en BF16, lo que ocupa mas memoria de la habitual en una cuantizacion pura; no se publica el desglose de memoria.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit/blob/main/BENCHMARKS.md
