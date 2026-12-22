# Xylolabs/Qwen3.5-9B-MLX-8bit

## Resumen

Qwen3.5-9B-MLX-8bit es una cuantización en 8 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs en formato MLX para su uso con las librerías `mlx-lm` y `oMLX` en hardware Apple Silicon. El modelo base pertenece a la familia Qwen3.5 de 9.000 millones de parámetros y está etiquetado como `image-text-to-text`, aunque esta conversión concreta distribuye únicamente pesos de texto (los pesos multimodal del modelo original no se incluyen).

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con cuantización de 8 bits y una fidelidad numérica muy alta respecto al modelo en BF16: los datos publicados por el autor reportan una KL de WikiText-2 de 0,000573 y un acuerdo top-1 del 99,05 %. Además, incluye un drafter MTP (multi-token prediction) de 290 MB para decodificación especulativa en `oMLX >= 0.8.6rc1`.

El repositorio ocupa 9,8 GB en disco, se distribuye bajo licencia Apache 2.0 y está orientado a inferencia local en macOS, no a servidores Linux con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo base Qwen/Qwen3.5-9B; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (incluye `model-mtp.safetensors` de 290 MB para decodificacion especulativa) |
| Tamano del repositorio | 9,8 GB |
| Libreria | mlx-lm / oMLX |
| Pipeline | image-text-to-text (etiqueta del modelo base; esta conversion es solo texto) |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento en 8 bits de Qwen/Qwen3.5-9B, realizada por Xylolabs mediante conversión a formato MLX. No se aportan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible.

La innovación técnica destacable de esta publicación es la inclusión de un drafter MTP de 290 MB (`model-mtp.safetensors`, con 29 tensores `language_model.mtp.*`) que habilita decodificación especulativa en `oMLX >= 0.8.6rc1`. El modelo base activa por defecto un modo de razonamiento (etiquetas think) que puede desactivarse mediante `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento activado por defecto (etiquetas think) y opción de desactivarlo.
- Capacidad multimodal declarada por el modelo base (`image-text-to-text`), aunque esta conversión concreta solo incluye pesos de texto.
- Decodificación especulativa mediante drafter MTP en `oMLX`.
- Compatibilidad con `mlx-lm` (generación y chat) y `oMLX` (servidor local).
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización de 8 bits permiten ejecutar un modelo de 9B en equipos con memoria unificada, usando `mlx_lm.chat` o `mlx_lm.generate` sin GPU dedicada.
- Servidor de chat local con `oMLX`: `omlx serve --model-dir ./models` expone el modelo como servicio HTTP, adecuado para prototipos y herramientas internas en macOS.
- Decodificación especulativa de baja latencia: activando `mtp_enabled = true` en `oMLX >= 0.8.6rc1` se acelera la generación mediante el drafter MTP incluido.
- Evaluación de cuantizaciones: el autor publica métricas de KL y acuerdo top-1 frente a BF16, lo que permite elegir entre las variantes de 3, 4, 6 y 8 bits según el compromiso precisión/memoria.
- Asistente conversacional con razonamiento controlable: el modo think se activa o desactiva por configuración de plantilla de chat, útil para alternar entre respuestas directas y razonamiento paso a paso.
- Integración en pipelines de desarrollo en macOS: al ser compatible con `mlx-lm==0.32.2`, puede invocarse desde scripts Python para tareas de generación de texto en local.

## Benchmarks y rendimiento

Datos de fidelidad frente a la referencia BF16 publicados por el autor (KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 9,80 GB | 0,000573 | 99,05 % | 0,000806 | 99,16 % | 0,000343 | 98,65 % |
| MLX 6-bit | 7,566 GB | 0,003068 | 97,27 % | no disponible | no disponible | 0,002201 | 97,57 % |
| MLX 4-bit | 5,990447 GB | 0,024386 | 92,220 % | 0,017237 | 92,843 % | 0,027930 | 92,304 % |
| MLX 3-bit | 4,980 GB | 0,062546 | 88,67 % | 0,047200 | 90,749 % | 0,082314 | 87,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en 8 bits ocupan 9,80 GB según la tabla del autor, por lo que se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no hay soporte CUDA porque el formato es MLX.
- Cabe en consumer GPU: no aplica a GPU NVIDIA; sí en Mac con 16 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` (`omlx serve`).
- Latencia y throughput: no disponibles en la información proporcionada; se puede reducir la latencia con el drafter MTP en `oMLX`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | no disponible | Apache 2.0 | MLX safetensors, 9,8 GB | 8-bit, solo texto, incluye drafter MTP |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | no disponible | Apache 2.0 | MLX safetensors, 7,566 GB | 6-bit, top-1 WikiText-2 97,27 % |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | no disponible | Apache 2.0 | MLX safetensors, 5,99 GB | 4-bit, top-1 WikiText-2 92,22 % |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | Hugging Face | Modelo base original, multimodal |

## Limitaciones y advertencias

- Esta conversión es solo texto: aunque el pipeline declarado es `image-text-to-text`, no incluye los pesos de visión del modelo base.
- El modelo piensa por defecto (etiquetas think); en producción conviene desactivar el modo de pensamiento si no se desea latencia extra.
- Requiere hardware Apple Silicon y las librerías MLX; no es desplegable en GPU NVIDIA con vLLM, TGI o llama.cpp.
- No hay información sobre idiomas soportados ni longitud de contexto.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, etc.) en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversión y cuantización son propias y remite a `NOTICE`.
- El recuento de parámetros de 9B no está verificado por Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
