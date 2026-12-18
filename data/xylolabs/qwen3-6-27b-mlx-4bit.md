# Xylolabs/Qwen3.6-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.6-27B, convertida al formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base lo desarrolla Alibaba (familia Qwen) y esta publicado bajo licencia Apache 2.0. La version de Xylolabs es una conversión solo de texto: excluye la torre de vision y la capa MTP (multi-token prediction) del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27.000 millones de parametros en Macs con memoria unificada mediante cuantizacion mixta: 6 bits en 20 proyecciones sensibles (`mlp.down_proj` en capas 0-7 y 56-63, y `self_attn.v_proj` en capas 3, 7, 59 y 63) y 4 bits en el resto, refinado con OBS/GPTQ. El repo ocupa 15,5 GB y el autor reporta una fidelidad del 93,56% en top-1 sobre WikiText-2 frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.6, segun tags del repo) |
| Parametros totales | 27B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixta (6-bit en 20 proyecciones sensibles, 4-bit en el resto), OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 15,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-27B es un transformer de la familia Qwen3.5/Qwen3.6 (el tag del repo indica `qwen3_5`). La version de Xylolabs es una conversion a MLX para `mlx-lm` version 0.32.2, solo texto: se eliminan la torre de vision y la capa MTP. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

La innovacion tecnica de esta conversion es la cuantizacion mixta con refinado OBS/GPTQ: se asignan 6 bits a 20 proyecciones sensibles (down_proj de MLP en capas 0-7 y 56-63, y v_proj de atencion en capas 3, 7, 59 y 63) y 4 bits al resto, lo que reduce la perdida de calidad respecto a una cuantizacion uniforme de 4 bits. El modelo tiene modo de razonamiento activado por defecto (etiquetas think); se puede desactivar con `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable.
- Capacidades de codigo y matematicas inherentes al modelo base Qwen3.6-27B (no verificadas en esta cuantizacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision: excluida explicitamente en esta conversion (solo texto).
- MTP (multi-token prediction): excluida en esta conversion.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 15,5 GB permiten ejecutar un modelo de 27B en Macs con memoria unificada de 24-32 GB o superior, sin GPU dedicada.
- Asistente conversacional de escritorio: con `mlx_lm.chat` se obtiene una interfaz interactiva multi-turno para uso personal o de prototipado.
- Generacion de texto y resumen en local: el modelo puede procesar documentos y producir resumenes sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de aplicaciones de razonamiento: el modo think activado por defecto permite obtener cadenas de razonamiento para tareas de analisis, y desactivarlo reduce la latencia cuando no se necesita.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, lo que permite usar esta version como referencia en estudios de perdida de calidad por cuantizacion.
- Integracion en pipelines de desarrollo con `mlx-lm`: la API de la libreria permite invocar el modelo desde scripts Python para generacion por lotes o tareas programadas en local.
- Docencia e investigacion: ejecucion de un modelo de 27B en hardware de consumo para experimentos de prompting, evaluacion de sesgos o estudio de tecnicas de cuantizacion.

## Benchmarks y rendimiento

Metricas de fidelidad frente al mismo modelo en BF16 (WikiText-2: 80 chunks de 512 tokens; texto held-out: 40 chunks de 512 tokens), publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,49 GB | 0,028544 | 93,56% | 0,036375 | 94,11% |
| Xylolabs MLX 6-bit | 21,86 GB | 0,005205 | 97,564% | 0,003258 | 98,029% |
| Xylolabs MLX 8-bit | 28,58 GB | 0,002949 | 97,995% | 0,001016 | 98,559% |
| Xylolabs MLX 3-bit | 13,40 GB | 0,081288 | 88,784% | 0,114786 | 88,716% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 15,5 GB en disco; la inferencia requiere al menos esa cantidad de memoria mas overhead de contexto y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: hardware Apple Silicon con memoria unificada (MLX solo funciona en Mac). No aplica a A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en GPU NVIDIA/AMD; si en Macs con memoria unificada de 24-32 GB o superior (estimacion, no confirmada por el autor).
- Opciones de despliegue: `mlx-lm` version 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B (4-bit mixta) | no disponible | top-1 93,56% (WikiText-2 vs BF16) | Apache 2.0 | MLX, solo texto |
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B (8-bit) | no disponible | top-1 97,995% | Apache 2.0 | MLX, 28,58 GB |
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B (6-bit) | no disponible | top-1 97,564% | Apache 2.0 | MLX, 21,86 GB |
| Qwen/Qwen3.6-27B (BF16) | 27B | no disponible | referencia | Apache 2.0 | safetensors, incluye vision y MTP |

## Limitaciones y advertencias

- Solo texto: la torre de vision y la capa MTP del modelo base se han eliminado, por lo que no admite entradas de imagen ni decodificacion especulativa MTP.
- Perdida de calidad por cuantizacion: frente a BF16, el top-1 baja al 93,56% en WikiText-2 y al 94,11% en held-out; la version de 8 bits alcanza el 97,995%.
- Exclusivo de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU generica sin conversion adicional.
- Recuento de parametros sin verificar: el tamano de 27B proviene del nombre y del modelo base, no de un recuento verificado.
- Idiomas soportados no disponibles: no se documenta la cobertura multilingue en esta ficha.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluacion especifica publicada para esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y NOTICE del repo.
- Modo de pensamiento activado por defecto: incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.
- Repo con pocas descargas (511) y 1 like: no hay validacion comunitaria extensa de la calidad de la conversion.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3.6-27B-MLX-4bit](https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit)
- [Modelo base: Qwen/Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B)
- [Xylolabs MLX 8-bit](https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit)
- [Xylolabs MLX 6-bit](https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit)
- [Xylolabs MLX 3-bit](https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit)
- [Repositorio MLX](https://github.com/ml-explore/mlx)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
