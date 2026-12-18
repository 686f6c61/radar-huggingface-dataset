# Xylolabs/Raon-1-nano-MLX-4bit

## Resumen

Raon-1-nano-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un modelo de generación de texto conversacional con soporte para coreano e inglés, y esta versión ha sido convertida eliminando el bloque MTP (multi-token prediction) del original.

La ficha resulta relevante porque ofrece una alternativa de bajo peso (2,18 GB en disco) para ejecutar un modelo conversacional con modo de razonamiento activado por defecto en equipos con memoria unificada de Apple, manteniendo una fidelidad declarada frente al BF16 de aproximadamente 93,5 % de coincidencia top-1 en WikiText-2. La licencia Apache 2.0 facilita su uso comercial y su redistribución.

No se dispone de información pública sobre el número de parámetros del modelo base ni sobre su arquitectura interna más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano; conversión MLX sin bloque MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe también versión 8-bit del mismo autor |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamaño de repo 2,2 GB; cuantización de 2,18 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base KRAFTON/Raon-1-nano: no se indica si es un transformer denso, MoE o híbrido, ni el número de capas, dimensiones o cabezas de atención. Lo único que se explicita es que la conversión a MLX se ha realizado eliminando el bloque MTP (multi-token prediction) presente en el modelo original, lo que sugiere que el modelo base incorporaba decodificación especulativa o predicción multi-token como componente de entrenamiento o inferencia.

Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card únicamente describe el proceso de cuantización y reporta métricas de fidelidad frente al BF16: divergencia KL y coincidencia top-1 en WikiText-2, un conjunto de chat y un conjunto held-out. El modelo "piensa" por defecto, lo que indica que el modelo base está entrenado con un modo de razonamiento explícito (etiquetas think) que puede desactivarse mediante configuración del chat template.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable mediante `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.
- Conversación multi-turno mediante `mlx_lm.chat`.
- Ejecución nativa en Apple Silicon a través de MLX y `mlx-lm`.
- Soporte de cuantización 4-bit con fidelidad declarada frente a BF16 (93,53 % top-1 en WikiText-2).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en equipos Apple Silicon con memoria unificada, gestionando conversaciones multi-turno sin conexión a servicios externos y con un peso en disco de 2,18 GB.
- Prototipado de aplicaciones de chat bilingües coreano-inglés: adecuado para desarrolladores que necesiten un modelo ligero que responda en ambos idiomas en fase de desarrollo antes de escalar a un modelo mayor.
- Razonamiento con modo think desactivable: útil en pipelines donde se requiere controlar el coste computacional de la generación, activando o desactivando el razonamiento según la tarea.
- Evaluación de cuantizaciones en MLX: el modelo sirve como referencia para comparar fidelidad 4-bit frente a 8-bit (KL 0,0119 frente a 0,0013 en WikiText-2) en experimentos de compresión.
- Generación de texto en entornos con restricciones de memoria: con 2,18 GB de pesos, cabe en equipos con 8 GB de memoria unificada, lo que permite desplegar generación de texto en portátiles Apple de gama base.
- Integración en aplicaciones macOS mediante la librería `mlx-lm`: el formato safetensors MLX y la API de `mlx_lm.generate` permiten incorporar el modelo en scripts y herramientas locales de línea de comandos.
- Base para fine-tuning ligero en MLX: al estar en formato MLX y con licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores en tareas específicas de dominio.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente al modelo BF16 (divergencia KL y coincidencia top-1), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,18 GB | 0,011911 | 93,53 % | 0,025136 | 92,88 % | 0,010451 | 94,06 % |
| Xylolabs MLX 8-bit | 3,355587 GB | 0,001343 | 97,137 % | 0,001630 | 97,745 % | 0,001125 | 97,431 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos 4-bit ocupan 2,18 GB; con overhead de contexto y KV cache, se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4); no es compatible con CUDA ni con GPUs NVIDIA/AMD en su formato actual.
- Cabe en consumer hardware: sí, en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-MLX-4bit | no disponible | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 273 descargas |
| Xylolabs/Raon-1-nano-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | safetensors BF16 | Apache 2.0 (según modelo base) | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de arquitectura ni de benchmarks de tareas que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; no hay evidencia de rendimiento en castellano.
- La cuantización 4-bit introduce degradación medible: KL de 0,0119 en WikiText-2 frente a 0,0013 de la versión 8-bit, y top-1 de 93,53 % frente a 97,14 %.
- El bloque MTP del modelo original ha sido eliminado en la conversión, por lo que no se dispone de decodificación especulativa nativa.
- El modelo piensa por defecto, lo que incrementa el coste de tokens generados salvo que se desactive el modo think.
- Riesgo de alucinación no cuantificado en la información disponible.
- Restricción de plataforma: requiere Apple Silicon y MLX; no puede desplegarse en GPUs NVIDIA ni en servidores Linux con CUDA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los avisos de `NOTICE` y `LICENSES/` del repositorio por las licencias heredadas del modelo base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Versión 8-bit: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio de assets y utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
