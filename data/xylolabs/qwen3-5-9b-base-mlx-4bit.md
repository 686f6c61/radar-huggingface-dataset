# Xylolabs/Qwen3.5-9B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-9B-Base-MLX-4bit es una versión cuantizada a 4 bits del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs para su ejecución en el framework MLX de Apple (Apple silicon). Se distribuye en formato safetensors con la librería `mlx-lm` y ocupa 5,3 GB en disco, lo que permite ejecutar un modelo de 9B en equipos Apple con memoria unificada (la model card indica configuraciones de 128, 256 y 512 GB, con una ventana de contexto de 32K).

El modelo conserva la naturaleza de modelo base (sin ajuste instruccional) del original y está etiquetado como `image-text-to-text`, aunque la model card describe explícitamente "text-model weights". La relevancia de esta ficha radica en que ofrece una alternativa de cuantización MLX con métricas de degradación publicadas (KL y top-1 frente a BF16) y con soporte de decodificación especulativa MTP en oMLX, lo que facilita la evaluación de la pérdida de precisión frente a otros formatos (8-bit MLX, GGUF Q4_K_M).

La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; detalles específicos no disponibles) |
| Parametros totales | 9B (según el nombre del modelo base Qwen3.5-9B-Base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica además variantes 8-bit MLX y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` de 290 MB para decodificación especulativa MTP |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen/Qwen3.5-9B-Base; únicamente se indica que se trata de pesos de un modelo de texto cuantizados a 4 bits para MLX. El pipeline declarado es `image-text-to-text`, pero la propia model card describe los pesos como "text-model weights", por lo que no hay evidencia de capacidades multimodales en esta variante cuantizada.

El interés técnico de esta publicación está en la cuantización: Xylolabs publica métricas de fidelidad frente a una referencia BF16, con KL de 0,024769 y top-1 del 91,32% en WikiText-2, y KL de 0,030472 y top-1 del 91,36% en un conjunto held-out. Además, el repositorio incluye un drafter MTP de 8 bits (290 MB, 29 tensores `language_model.mtp.*`) para decodificación especulativa en oMLX >= 0.8.6rc1, lo que reduce la latencia de generación en Apple silicon. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva en modo modelo base (completado de texto, no instruccional).
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-9B-Base (sin benchmarks publicados en la información disponible).
- Generación de código y matemáticas: no se documenta de forma específica en esta variante.
- Soporte de tool calling / function calling: no disponible (el modelo es base, sin ajuste instruccional documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Decodificación especulativa MTP mediante el drafter incluido en oMLX >= 0.8.6rc1.
- Capacidades de visión: el pipeline declara `image-text-to-text`, pero la model card describe pesos de texto; no hay confirmación de soporte multimodal.

## Casos de uso

- Completado de texto y generación de documentación técnica: al ser un modelo base, encaja en tareas de continuación de texto (por ejemplo, completar descripciones de productos o artículos) ejecutándose localmente en Apple silicon con 5,3 GB de pesos.
- Prototipado de aplicaciones LLM en Mac: permite desarrollar y probar pipelines con `mlx-lm` en un portátil o Mac Studio sin depender de GPUs NVIDIA ni de servicios en la nube.
- Evaluación de la degradación por cuantización: investigadores pueden comparar esta variante 4-bit con la 8-bit MLX y la GGUF Q4_K_M del mismo autor usando las métricas KL y top-1 publicadas.
- Fine-tuning ligero sobre el modelo base: al ser un modelo base con licencia Apache-2.0, sirve como punto de partida para ajustes supervisados o LoRA en tareas específicas de dominio.
- Generación de texto con contexto largo (hasta 32K tokens): adecuado para resumir o continuar documentos extensos en local, siempre que la memoria unificada del equipo lo permita.
- Servicio de inferencia local con decodificación especulativa: usando oMLX >= 0.8.6rc1 con `mtp_enabled = true`, se puede reducir la latencia en aplicaciones interactivas de generación de texto.
- Investigación sobre cuantización MLX: el repositorio incluye CSV de precisión por tamaño y gráficas de divergencia KL, útiles para estudios comparativos de esquemas de cuantización.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a una referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,33 GB | 0,024769 | 91,32% | 0,030472 | 91,36% |
| Xylolabs MLX 8-bit | 9,804510 GB | 0,000773 | 97,853% | 0,000771 | 98,147% |
| Xylolabs Q4_K_M (GGUF) | 5,780091 GB | 0,024531 | 92,309% | 0,027924 | 92,255% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 5,3 GB de pesos en disco para la variante 4-bit MLX; la model card recomienda equipos Apple silicon con 128, 256 o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple silicon (M-series) con memoria unificada; no se documenta soporte para GPUs NVIDIA en esta variante MLX.
- Cabe en consumer GPU: no aplica directamente, ya que MLX está orientado a Apple silicon; para GPUs NVIDIA habría que usar la variante GGUF Q4_K_M (5,78 GB) del mismo autor.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Qwen3.5-9B-Base-MLX-4bit --prompt "..."`), oMLX >= 0.8.6rc1 con decodificación especulativa MTP (`mtp_enabled = true`).
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 9B (sin verificar) | 32K | 4-bit MLX (5,33 GB) | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 9B (sin verificar) | no disponible | 8-bit MLX (9,80 GB) | Apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-Base-GGUF (Q4_K_M) | 9B (sin verificar) | no disponible | Q4_K_M GGUF (5,78 GB) | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen/Qwen3.5-9B-Base | 9B (sin verificar) | no disponible | BF16 (referencia) | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor, ya que no se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones: no debe esperarse comportamiento de asistente ni seguimiento fiable de instrucciones complejas sin fine-tuning posterior.
- La cuantización 4-bit introduce una degradación medible frente a BF16 (KL de 0,0248 en WikiText-2 y top-1 del 91,32%), mayor que la de la variante 8-bit (KL de 0,000773 y top-1 del 97,853%).
- El pipeline declarado es `image-text-to-text`, pero la model card describe pesos de texto; no hay confirmación de capacidades de visión, por lo que no debe asumirse soporte multimodal.
- No se especifican los idiomas soportados; el rendimiento multilingüe no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo base, la generación puede producir contenido plausible pero incorrecto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con obligaciones de atribución y conservación del aviso de licencia; los cambios respecto al modelo base se listan en `NOTICE`.
- Dependencia de hardware Apple: esta variante MLX no está pensada para GPUs NVIDIA; para esos entornos debe usarse la variante GGUF del mismo autor.
- El recuento de parámetros de 9B procede del nombre del modelo base y está marcado como no verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8-bit MLX: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
