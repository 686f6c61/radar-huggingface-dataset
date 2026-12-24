# Xylolabs/Qwen3.5-0.8B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX (Apple Silicon) del modelo multimodal Qwen/Qwen3.5-0.8B. Lo publica el usuario Xylolabs y emplea un esquema de cuantización OBS/GPTQ que preserva la torre de visión en BF16, de modo que el modelo mantiene entrada de imagen y texto. El repositorio ocupa 1,0 GB y la variante de 8 bits pesa 1,02 GB.

El modelo base es un modelo de 0,8 B de parámetros de la familia Qwen3.5, con pipeline image-text-to-text, orientado a conversación multimodal y ejecución en local. La relevancia de esta ficha está en que permite ejecutar un modelo multimodal en hardware Apple con pérdida mínima de calidad respecto a la referencia en BF16: KL de 0,001132 en WikiText-2 y 98,09 % de coincidencia top-1 en el conjunto de chat.

La conversión añade además un drafter MTP de 24 MB para decodificación especulativa con oMLX >= 0.8.6rc1. No se dispone de datos sobre arquitectura interna, longitud de contexto ni idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5-0.8B; torre de visión en BF16) |
| Parametros totales | no disponible (nombre comercial: 0,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (OBS/GPTQ), con torre de visión en BF16; existen variantes de 4 y 6 bits publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX); incluye `model-mtp.safetensors` de 24 MB |

## Arquitectura y entrenamiento

El modelo es una cuantización de Qwen/Qwen3.5-0.8B (revisión `2fc06364`), con pipeline image-text-to-text, lo que indica una arquitectura multimodal con codificador de imagen y modelo de lenguaje. La cuantización emplea OBS/GPTQ a 8 bits y deja la torre de visión en BF16 para no degradar la entrada de imagen. El tamaño resultante del archivo es de 1,02 GB frente a los 0,65 GB de la variante de 4 bits y 0,84 GB de la de 6 bits.

Se incluye un drafter MTP de 24 MB con 29 tensores `language_model.mtp.*` extraídos de la revisión `2fc0636471`, destinado a decodificación especulativa en oMLX >= 0.8.6rc1. No se aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Entrada de imagen y texto combinados (pipeline `image-text-to-text`).
- Soporte de decodificación especulativa MTP mediante oMLX >= 0.8.6rc1 (`mtp_enabled = true`).
- Ejecución en Apple Silicon mediante la librería MLX y `mlx_lm.generate`.
- Capacidades de razonamiento, código, matemáticas y tool calling: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles Apple: ejecutar el modelo con `mlx_lm.generate` para prototipar conversaciones multimodales sin GPU dedicada, con un archivo de 1,02 GB.
- Asistente de escritorio para descripción y preguntas sobre imágenes: al preservar la torre de visión en BF16, mantiene la entrada de imagen con calidad cercana a la referencia (97,99 % de top-1 en WikiText-2).
- Pruebas de decodificación especulativa: usar el drafter MTP incluido en oMLX >= 0.8.6rc1 para medir aceleración de generación en hardware Apple.
- Evaluación de cuantización: comparar las variantes de 4, 6 y 8 bits publicadas por el autor para elegir el equilibrio entre tamaño (0,65–1,02 GB) y fidelidad al modelo BF16.
- Integración en pipelines de aplicaciones macOS: usar `omlx serve --model-dir` para exponer el modelo como servidor local y consumirlo desde una aplicación.
- Estudio de degradación por cuantización: utilizar las métricas de KL y coincidencia top-1 publicadas (0,001132 y 97,99 % en 8 bits) como referencia para replicar experimentos.

## Benchmarks y rendimiento

Métricas de fidelidad respecto a la referencia en BF16 publicadas por el autor:

| Variante | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,02 GB | 0,001132 | 97,99 % | 0,001239 | 98,09 % | 0,001217 | 97,89 % | 6/7 |
| Xylolabs MLX 6-bit | 0,84 GB | 0,004391 | 96,00 % | 0,005776 | 95,62 % | 0,005256 | 95,62 % | 6/7 |
| Xylolabs MLX 4-bit | 0,65 GB | 0,063234 | 84,86 % | 0,082466 | 84,34 % | 0,076741 | 84,17 % | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia pensada para Apple Silicon con la librería MLX; no se documenta soporte en GPU NVIDIA ni CUDA.
- Tamaño de archivo de 1,02 GB para la variante de 8 bits (0,84 GB en 6 bits, 0,65 GB en 4 bits); la memoria necesaria en tiempo de ejecución no está disponible.
- Opciones de despliegue: `mlx_lm.generate`, oMLX (`omlx serve --model-dir`), descarga con `hf download`.
- Decodificación especulativa MTP disponible solo en oMLX >= 0.8.6rc1.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,8 B (nombre) | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (258 descargas) |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | 0,8 B (nombre) | no disponible | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,8 B (nombre) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8 B (nombre) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; los datos de tamaño derivan del nombre del modelo base y del tamaño del repo (1,0 GB).
- Las métricas publicadas son de fidelidad frente al BF16, no de rendimiento absoluto en tareas (MMLU, HumanEval, etc.).
- Al ser una cuantización, existe degradación esperada respecto al modelo original; en 8 bits la coincidencia top-1 es del 97,89–98,09 %, con pérdida de entre el 2 % y el 3 % de coincidencias.
- La decodificación especulativa MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores no estará disponible.
- No se documentan sesgos, idiomas soportados ni limitaciones de contexto del modelo base en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución; revisar avisos de licencia del modelo base Qwen/Qwen3.5-0.8B.
- No hay datos sobre latencia ni throughput, por lo que no puede garantizarse un rendimiento mínimo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
