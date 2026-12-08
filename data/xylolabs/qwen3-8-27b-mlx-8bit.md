# Xylolabs/Qwen3.8-27B-MLX-8bit

## Resumen

Qwen3.8-27B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de la familia Qwen3.5 con 26.895.993.856 parámetros (aproximadamente 27B), y esta conversión conserva únicamente la torre de texto: se eliminan explícitamente la torre de visión y la capa MTP (multi-token prediction) del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~27B en equipos Mac con memoria unificada, algo impracticable con los pesos en BF16 (que ocuparían en torno a 54 GB). La cuantización de 8 bits reduce el peso a 28,58 GB con una degradación mínima respecto a BF16: divergencia KL de 0,000384 en WikiText-2 y una tasa de coincidencia top-1 del 99,186% frente a los pesos originales.

Está publicada bajo licencia Apache 2.0, lo que facilita su uso comercial, y se distribuye como safetensors en el repositorio (28,6 GB). El modelo conserva el modo de razonamiento por defecto del original, desactivable mediante configuración de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), solo texto; torre de visión y capa MTP eliminadas |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens (según memoria disponible; 80K con 48 GB, 147K con 36 GB usando la variante 4-bit) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica además 6-bit, 4-bit, 3-bit y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el autor ofrece también GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3.5 con aproximadamente 27B parámetros. Esta conversión no entrena ni afina el modelo: se limita a convertir los pesos a MLX y cuantizarlos a 8 bits, eliminando la torre de visión y la capa de predicción multi-token (MTP). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La innovación técnica de esta publicación es la propia cuantización: el autor documenta métricas de fidelidad frente a BF16 (KL y coincidencia top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite elegir el nivel de cuantización en función del compromiso entre tamaño y calidad. El modelo conserva el modo de razonamiento (thinking) por defecto del original, que puede desactivarse mediante la opción `enable_thinking: false` en la plantilla de chat.

## Capacidades

- Generación de texto conversacional y de propósito general, en modo texto únicamente (sin visión).
- Razonamiento con modo thinking activado por defecto; desactivable para respuestas directas.
- Razonamiento multi-paso y cadenas de pensamiento (hereda las capacidades del modelo base Qwen3.8-27B).
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card, pero heredado del modelo base; verificar en la documentación de Qwen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión ni audio: la torre de visión se elimina en esta conversión.
- Sin decodificación especulativa MTP: la capa MTP se elimina, por lo que no se aprovecha la aceleración por predicción multi-token del original.

## Casos de uso

- Asistente conversacional local en Mac: ejecución de un modelo de ~27B en un Mac Studio con 64 GB o más de memoria unificada mediante `mlx_lm.chat`, con contexto de hasta 256K tokens para conversaciones largas.
- Procesamiento de documentos extensos: el contexto de 256K permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código completas sin fragmentación.
- Generación y revisión de código en local: el modelo hereda las capacidades de código de Qwen3.8-27B y puede integrarse en flujos de trabajo de desarrollo en equipos Apple sin enviar datos a la nube.
- Razonamiento analítico con modo thinking: útil para tareas de matemáticas, lógica y análisis que se benefician de cadenas de pensamiento explícitas, desactivables cuando se prioriza la latencia.
- Prototipado de agentes y pipelines con tool calling: el soporte de llamadas a funciones del modelo base permite construir agentes que consulten APIs o ejecuten acciones, siempre que se valide el soporte real en la plantilla de chat incluida.
- Inferencia privada y conforme a normativa: al ejecutarse íntegramente en local bajo licencia Apache 2.0, es adecuado para entornos con requisitos de soberanía de datos o cumplimiento estricto.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten seleccionar 8-bit, 6-bit, 4-bit o 3-bit según la memoria disponible y la tolerancia a la degradación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a los pesos BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% |
| MLX 6-bit | 21,856 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% |
| GGUF Q4_K_M | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 28,6 GB solo para los pesos en 8 bits; hay que añadir la memoria para el contexto KV, que crece con la longitud de contexto.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card documenta Mac Studio M5 Max (40-core GPU, 48 GB) con contexto de 80K, y Mac Studio M5 Max de 64 GB, M5 Ultra de 96 GB, 128 GB, 256 GB y 512 GB con contexto de hasta 256K.
- Para 36 GB de memoria unificada el autor recomienda la variante 4-bit (15,1 GB) con contexto de 147K.
- No es compatible con GPU NVIDIA ni CUDA: el formato MLX está diseñado para Apple Silicon. Para GPUs NVIDIA o AMD, usar la variante GGUF del autor.
- Despliegue: `mlx-lm` versión 0.32.2 o superior, con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, TGI ni Ollama para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-8bit | ~27B | hasta 256K | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-MLX-4bit | ~27B | hasta 147K (36 GB) | MLX safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | ~27B | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (Llama, Mistral, Gemma) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión se ha eliminado, por lo que el modelo no puede procesar imágenes.
- Sin capa MTP: no se aprovecha la decodificación especulativa del modelo original, lo que puede reducir el throughput frente a la versión BF16.
- Métricas de fidelidad, no de capacidad: los datos publicados miden la divergencia respecto a BF16, no el rendimiento en tareas; no hay benchmarks de MMLU, HumanEval o GSM8K.
- Riesgo de alucinación: inherente al modelo base; no se documentan mitigaciones específicas en esta conversión.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base Qwen3.8-27B.
- Idiomas: no se especifican los idiomas soportados; verificar en la documentación del modelo base antes de usarlo en producción multilingüe.
- Contexto dependiente de memoria: el contexto máximo de 256K solo es alcanzable con 64 GB o más de memoria unificada; con 48 GB se limita a 80K.
- Compatibilidad restringida: el formato MLX no funciona en GPUs NVIDIA ni en CPU x86; requiere Apple Silicon y `mlx-lm` 0.32.2 o superior.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por si incluye atribuciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
