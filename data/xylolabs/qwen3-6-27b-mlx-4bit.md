# Xylolabs/Qwen3.6-27B-MLX-4bit

## Resumen

Qwen3.6-27B-MLX-4bit es una conversión cuantizada a 4 bits del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con la librería MLX de Apple en hardware con silicio de la serie M. El modelo original lo desarrolla el equipo Qwen de Alibaba, mientras que esta variante se limita a la conversión de pesos y a la cuantización, manteniendo la licencia Apache 2.0 del modelo base. La conversión es solo de texto: se han eliminado la torre de visión y la capa MTP (multi-token prediction) presentes en el modelo original.

El interés de esta ficha reside en que ofrece un modelo de aproximadamente 27.000 millones de parámetros en un paquete de 15,49 GB, lo que permite ejecutarlo en equipos con memoria unificada de 36 GB, como un Mac Studio M5 Max con GPU de 32 núcleos, manteniendo una ventana de contexto de hasta 140K tokens según la tabla del autor. La cuantización no es uniforme: emplea 6 bits en 20 proyecciones sensibles y 4 bits en el resto, refinada con OBS/GPTQ para minimizar la pérdida de precisión.

La relevancia de esta variante es práctica: permite desplegar localmente un modelo de escala media-grande en estaciones de trabajo Apple sin GPU dedicada, con una degradación de calidad medida y documentada frente al modelo en BF16. El modelo piensa por defecto (modo thinking), comportamiento que puede desactivarse mediante configuración de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.6), cuantizada para MLX; sin torre de visión ni capa MTP |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; el nombre indica 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 140K tokens en la configuración de 36 GB; hasta 256K en configuraciones de mayor memoria (según tabla del autor) |
| Tipos de cuantizacion | 4 bits mixto (6 bits en 20 proyecciones sensibles, 4 bits en el resto), refinado con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.6. Esta publicación no entrena el modelo: parte de los pesos de Qwen/Qwen3.6-27B y los convierte al formato MLX para su ejecución con `mlx-lm`. Durante la conversión se descartan la torre de visión y la capa MTP, por lo que la variante es exclusivamente de texto y no conserva la capacidad de predicción multi-token del original.

La cuantización aplica una estrategia mixta: 6 bits en 20 proyecciones consideradas sensibles (`mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63) y 4 bits en el resto, con refinamiento OBS/GPTQ. El autor reporta la precisión frente al mismo modelo en BF16 sobre WikiText-2 (80 fragmentos de 512 tokens) y sobre texto reservado (40 fragmentos de 512 tokens), con divergencia KL y acuerdo top-1 como métricas. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento en modo thinking por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3.6-27B, no verificadas de forma independiente en esta variante).
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles; el autor no documenta idiomas soportados.
- Visión: no soportada (la torre de visión se elimina en la conversión).
- Predicción multi-token (MTP): no soportada (la capa MTP se elimina en la conversión).

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con `mlx_lm.chat` en un Mac Studio M5 Max de 36 GB de memoria unificada, adecuado para prototipos y uso personal sin conexión a servicios en la nube.
- Generación de texto por lotes en estación de trabajo Apple: con `mlx_lm.generate` y 15,49 GB de pesos, permite procesar prompts largos aprovechando la ventana de hasta 140K tokens en la configuración de 36 GB.
- Análisis de documentos extensos: la ventana de contexto de 140K permite resumir o extraer información de contratos, informes o transcripciones largas en un solo paso, siempre que el hardware disponga de memoria suficiente.
- Desarrollo y depuración de pipelines MLX: sirve como banco de pruebas para integraciones con `mlx-lm` 0.32.2, validando plantillas de chat y el modo thinking antes de pasar a variantes de mayor precisión.
- Generación de código asistida en local: útil para autocompletado y explicación de fragmentos en entornos sin GPU dedicada, con la salvedad de que el soporte de tool calling no está confirmado.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a las variantes de 3, 6 y 8 bits, lo que permite elegir el equilibrio tamaño/calidad adecuado para cada equipo.
- Investigación sobre degradación por cuantización: los datos de WikiText-2 y texto reservado permiten estudiar el impacto de esquemas mixtos 4/6 bits con OBS/GPTQ en modelos de ~27B.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo en BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Texto reservado KL | Texto reservado top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,49 GB | 0,028544 | 93,56% | 0,036375 | 94,11% |
| Xylolabs MLX 6-bit | 21,856383 GB | 0,005205 | 97,564% | 0,003258 | 98,029% |
| Xylolabs MLX 8-bit | 28,579721 GB | 0,002949 | 97,995% | 0,001016 | 98,559% |
| Xylolabs MLX 3-bit | 13,400928 GB | 0,081288 | 88,784% | 0,114786 | 88,716% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,49 GB solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana utilizada.
- Configuración mínima documentada por el autor: Mac Studio M5 Max con GPU de 32 núcleos y 36 GB de memoria unificada, con contexto de 140K.
- Configuraciones de mayor memoria (48, 64, 96, 128, 256 y 512 GB) se reservan en la tabla del autor para la variante de 8 bits con contexto de 80K o 256K.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX está orientado a silicio Apple y no se documenta soporte para CUDA.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-4bit | ~27B (no verificado) | 140K (36 GB) / 256K (más memoria) | 15,49 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-8bit | ~27B (no verificado) | 80K (48 GB) / 256K (64 GB+) | 28,58 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-6bit | ~27B (no verificado) | no disponible | 21,86 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.6-27B-MLX-3bit | ~27B (no verificado) | no disponible | 13,40 GB | Apache 2.0 | MLX safetensors |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (mismo tamaño y mismo runtime MLX) para esta ficha.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP se han eliminado, por lo que no reproduce las capacidades multimodales ni de predicción multi-token del modelo base.
- Degradación medible frente a BF16: KL de 0,028544 en WikiText-2 y acuerdo top-1 del 93,56%, inferior a las variantes de 6 y 8 bits.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe equivalente al del modelo base.
- Soporte de tool calling, agentes y razonamiento multi-paso no confirmado en esta conversión.
- Dependencia de hardware Apple: el formato MLX no es portable a CUDA ni a CPU genérica sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad para esta variante.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse el `LICENSE` y el `NOTICE` incluidos en el repositorio.
- La ventana de contexto efectiva depende de la memoria disponible; en configuraciones de 36 GB se limita a 140K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Comparativa completa: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
