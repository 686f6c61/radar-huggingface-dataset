# Xylolabs/Qwen3.5-9B-MLX-4bit

## Resumen

Qwen3.5-9B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen3.5-9B de Alibaba (familia Qwen), publicada por Xylolabs. El repositorio contiene pesos en safetensors para `mlx-lm` y `oMLX`, con un drafter MTP de 8 bits (`model-mtp.safetensors`, 290 MB) para decodificación especulativa. El tamaño del repo es de 6,0 GB y la licencia es Apache 2.0.

El modelo base es multimodal (pipeline `image-text-to-text`), aunque esta conversión se presenta como "text-only MLX weights": los pesos están adaptados para ejecución de texto en Apple Silicon mediante MLX. La cuantización a 4 bits reduce el peso a 5,99 GB, lo que permite ejecutar un modelo de 9B de parámetros en equipos con memoria unificada de gama alta de Apple (Mac con 16-32 GB de RAM).

Su relevancia radica en que ofrece una alternativa de inferencia local en Mac con un modelo de razonamiento de última generación (Qwen3.5), incluyendo modo de pensamiento activado por defecto y decodificación especulativa MTP, con métricas de fidelidad frente a la referencia BF16 publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5); pesos convertidos a MLX |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica además variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); drafter MTP en safetensors de 8 bits |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer denso de la familia Qwen3.5. Esta publicación no entrena el modelo: convierte los pesos originales a MLX y los cuantiza a 4 bits. El repositorio incluye un drafter MTP (multi-token prediction) de 8 bits, con 29 tensores `language_model.mtp.*`, que habilita decodificación especulativa en `oMLX >= 0.8.6rc1` mediante `mtp_enabled = true`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La model card indica que el modelo "piensa por defecto" y que el modo de pensamiento puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.

## Capacidades

- Generación de texto conversacional en inglés (idiomas adicionales no documentados).
- Modo de razonamiento activado por defecto (etiquetas think en el chat template), desactivable para respuestas directas.
- Decodificación especulativa mediante drafter MTP de 8 bits en `oMLX`.
- Capacidad multimodal en el modelo base (pipeline `image-text-to-text`), aunque esta conversión se distribuye como pesos "text-only".
- Compatibilidad con `mlx-lm` 0.32.2 y `oMLX >= 0.8.6rc1`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 9B cuantizado a 4 bits (5,99 GB) en equipos Apple Silicon con memoria unificada, usando `mlx-lm` u `oMLX` sin GPU dedicada.
- Asistentes de chat en escritorio: el modo de pensamiento por defecto y la opción de desactivarlo permiten alternar entre respuestas razonadas y respuestas rápidas según la tarea.
- Generación acelerada con decodificación especulativa: en `oMLX`, activar `mtp_enabled = true` para reducir la latencia de generación con el drafter MTP de 8 bits.
- Prototipado de aplicaciones de razonamiento: usar el modelo como backend local para experimentar con prompts de cadena de pensamiento sin coste de API.
- Evaluación de cuantizaciones: el autor publica métricas de KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite elegir el equilibrio tamaño/fidelidad (4 bits: 92,22 % top-1 en WikiText-2).
- Despliegue en pipelines de texto: al ser pesos text-only en MLX, encaja en flujos de generación de texto y resumen en local, aunque no se documentan capacidades de visión en esta conversión.

## Benchmarks y rendimiento

Métricas de fidelidad frente a la referencia BF16 publicadas por el autor (KL divergence y top-1 agreement):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,99 GB | 0,024386 | 92,22 % | 0,017237 | 92,84 % | 0,027930 | 92,30 % |
| Xylolabs MLX 8-bit | 9,80 GB | 0,000573 | 99,05 % | 0,000806 | 99,16 % | 0,000343 | 98,65 % |
| Xylolabs MLX 6-bit | 7,57 GB | 0,003068 | 97,27 % | no disponible | no disponible | 0,002201 | 97,57 % |
| Xylolabs MLX 3-bit | 4,98 GB | 0,062546 | 88,67 % | 0,047200 | 90,75 % | 0,082314 | 87,72 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos de 4 bits ocupan 5,99 GB; con overhead de ejecución y caché KV se recomienda al menos 8-12 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX requiere Mac con chip M-series). No se documenta soporte en GPU NVIDIA o AMD.
- Cabe en Mac con 16 GB de memoria unificada; con 32 GB hay margen para contexto largo.
- Despliegue: `mlx-lm` (versión 0.32.2 o superior) y `oMLX` (0.8.6rc1 o superior para MTP). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | no disponible | Apache 2.0 | MLX safetensors | 5,99 GB, 92,22 % top-1 vs BF16 |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | no disponible | Apache 2.0 | MLX safetensors | 9,80 GB, 99,05 % top-1 vs BF16 |
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | no disponible | Apache 2.0 | MLX safetensors | 4,98 GB, 88,67 % top-1 vs BF16 |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache 2.0 | safetensors | Referencia BF16 original |

No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de fidelidad: 92,22 % de top-1 frente a BF16 en WikiText-2 (frente al 99,05 % de la variante de 8 bits).
- El modelo está orientado a MLX y Apple Silicon; no es directamente usable en ecosistemas CUDA sin reconversión.
- Aunque el pipeline declarado es `image-text-to-text`, la model card indica que esta conversión es "text-only": no se garantizan capacidades de visión en estos pesos.
- Idiomas soportados no documentados; el ejemplo de uso está en inglés.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor añade un archivo `NOTICE` con condiciones de conversión y cuantización.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 9B proviene del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
