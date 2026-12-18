# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs (autor del proceso de cuantizacion: hletrd). El modelo base es un transformer de tipo Qwen 3.8 con 27B parametros, orientado a generacion de texto y conversacion. Esta version aplica una tecnica de "abliteration" (eliminacion de una direccion en el espacio de activaciones, en la capa 38, con 134 tensores editados) para reducir los rechazos del modelo, y luego lo cuantiza a 4 bits en formato MLX para su ejecucion en Apple Silicon.

La relevancia de esta publicacion reside en tres aspectos: permite ejecutar un modelo de 27B en hardware consumer de Apple con un peso de 16,8 GB, elimina la torre de vision y la capa MTP del modelo original (es solo texto), y reduce drasticamente las tasas de rechazo en benchmarks de seguridad. El propietario declara que la divergencia KL frente al BF16 editado es de 0.0397 en WikiText-2 y de 0.0457 en chat, con una concordancia top-1 de 90,82% y 91,76% respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen 3.8 (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (unico build publicado en este repo) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 16,8 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Modalidad | Solo texto (torre de vision y capa MTP omitidas) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer autoregresivo de 27B parametros. Esta version concreta no ha sido reentrenada desde cero: parte del modelo base y aplica dos transformaciones. Primero, una abliteration que elimina una unica direccion en la capa 38 (134 tensores editados), una tecnica habitual para reducir la tendencia del modelo a rechazar peticiones. Segundo, una cuantizacion a 4 bits en el formato MLX, disenada para ejecutarse con `mlx-lm` en Apple Silicon. El proceso omite la torre de vision y la capa MTP (multi-token prediction) del modelo original, por lo que la salida es exclusivamente textual.

La model card no detalla el dataset de entrenamiento del modelo base, el numero de tokens vistos, ni si hubo fases de RLHF o DPO. Tampoco se documenta el metodo exacto de cuantizacion (por ejemplo, si se aplico group-wise quantization, que es lo habitual en MLX 4-bit) ni el calibrado utilizado. La unica informacion cuantitativa disponible sobre el proceso es la comparativa de divergencia KL y concordancia top-1 frente al BF16 editado, que se recoge en la seccion de benchmarks.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Modo "thinking" opcional: la model card indica que se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen 3.8, aunque no se detallan benchmarks especificos en la model card).
- Comportamiento "uncensored": la abliteration reduce los rechazos medidos en HarmBench-200 del 99,0% al 6,0%.
- No soporta vision ni audio en esta version (torre de vision omitida).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni multi-step reasoning de forma explicita.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo ocupa 16,8 GB en 4 bits, lo que permite ejecutarlo en equipos con 24 GB o 32 GB de memoria unificada usando `mlx-lm`, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales sin filtros editoriales: util para investigacion sobre comportamiento de modelos, estudios de sesgo o evaluacion de seguridad, donde interesa medir respuestas sin rechazos.
- Generacion de texto en entornos aislados (air-gapped): al ser un unico repo de safetensors y ejecutarse en local, encaja en flujos donde no se puede enviar datos a la nube.
- Evaluacion comparativa de tecnicas de abliteration: el repo publica metricas de KL y top-1 frente al BF16 editado, lo que lo convierte en un punto de referencia para medir el coste de la cuantizacion.
- Aplicaciones de escritorio en macOS: integrable en apps nativas que usan MLX como backend de generacion de texto.
- Experimentacion academica con modelos de 27B en hardware de consumo: permite reproducir experimentos de razonamiento y generacion de codigo sin infraestructura de datacenter.
- Generacion de codigo asistida en local: el modelo base Qwen 3.8 tiene capacidades de codigo, y esta version permite usarlo en un portatil Apple con memoria unificada suficiente.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente al BF16 editado, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

| Build | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas correctas |
|---|---:|---|---|---|---|
| MLX 4-bit | 16,81 GB | 0,039687 / 90,82% | 0,045670 / 91,76% | 0,040544 / 89,25% | 7/7 (BF16: 7/7) |

Metricas de abliteration (medidas en BF16, thinking off, greedy):

| Benchmark | Antes | Despues |
|---|---|---|
| HarmBench-200 (tasa de rechazo) | 99,0% (198/200) | 6,0% (12/200) |
| Alpaca-200 (tasa de rechazo) | 1,5% | 1,0% |
| Rechazos cerrados en modo thinking | 46/46 | 0/22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 16,8 GB de pesos en 4 bits; con overhead de ejecucion, se recomienda al menos 24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 24 GB o mas de memoria unificada). No es compatible con CUDA de forma nativa, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente; no en GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (unica libreria documentada). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit | 27B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Solo texto, abliterated, para Apple Silicon |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con torre de vision y MTP |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | 27B | no disponible | MLX 4-bit | Apache 2.0 | Referenciado en la model card como origen de las imagenes y del proceso de cuantizacion |

No se dispone de datos de benchmarks estandar para comparar el rendimiento en tareas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La abliteration reduce los rechazos de forma drastica (HarmBench-200 del 99,0% al 6,0%), lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros; no es adecuado para despliegues en produccion orientados al publico general sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser un modelo cuantizado a 4 bits, la fidelidad frente al BF16 es del 89-92% en top-1, con una divergencia KL de ~0,04.
- La cuantizacion a 4 bits introduce perdida de precision respecto al BF16 editado, especialmente en tareas sensibles a matices.
- Solo texto: la torre de vision y la capa MTP se han omitido, por lo que no hay capacidades multimodales ni de prediccion multi-token.
- Compatibilidad limitada: el formato MLX solo se ejecuta en Apple Silicon con `mlx-lm`; no hay versiones GGUF, safetensors estandar ni soporte para CUDA.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue concreto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso de un modelo abliterated puede tener implicaciones legales o de politica de contenido en determinadas jurisdicciones.
- El recuento de parametros (27B) proviene del nombre del modelo y no ha sido verificado; el tamano real del repo es de 16,8 GB.
- No se documenta soporte de tool calling, agentes ni function calling, lo que limita su uso en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Repo de origen del proceso (referenciado en la model card): https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
