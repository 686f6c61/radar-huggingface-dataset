# Xylolabs/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por el usuario Xylolabs. El modelo base es un transformer de arquitectura MoE (mixture of experts) desarrollado por KRAFTON, y esta version concreta ha sido sometida a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) para producir respuestas sin filtros de seguridad, ademas de cuantizarse a 8 bits para su ejecucion en Apple Silicon mediante `mlx-lm`.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes: cuantizacion MLX de 8 bits (optimizada para hardware de Apple), arquitectura MoE (que reduce los parametros activos por token) y un fine-tune abliterado orientado a usos sin restricciones de contenido. El modelo soporta coreano e ingles y se distribuye bajo licencia Apache 2.0.

El repositorio ocupa 30,6 GB, lo que refleja el peso de los pesos cuantizados en 8 bits junto con los ficheros auxiliares. La model card reporta metricas de fidelidad frente al modelo BF16 original (KL divergence y top-1 agreement) y tasas de rechazo del 0,0 % en HarmBench-200 y Alpaca-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, KRAFTON/Raon-1-mini, emplea una arquitectura de tipo mixture of experts (MoE), segun las etiquetas del repositorio. La version publicada por Xylolabs es un fine-tune abliterado del modelo base, cuantizado a 8 bits en el formato MLX para su uso con la libreria `mlx-lm` en hardware de Apple Silicon. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo BF16 (dequantized MXFP8): KL divergence de 0,015375 en Wiki, 0,011652 en Chat y 0,007405 en Held, con top-1 agreement del 94,23 %, 94,53 % y 95,73 % respectivamente. La tasa de rechazo en HarmBench-200 y Alpaca-100 es del 0,0 %, coherente con el proceso de abliteration. El modelo admite un modo "thinking" que puede desactivarse mediante configuracion del chat template (`enable_thinking: false`).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento multi-turno con modo "thinking" opcional (etiquetas think).
- Fine-tune abliterado: sin mecanismos de rechazo en las pruebas reportadas (0,0 % en HarmBench-200 y Alpaca-100).
- Arquitectura MoE con parametros activos reducidos por token (el dato concreto no esta disponible).
- Ejecucion nativa en Apple Silicon mediante MLX.
- Soporte de chat template configurable.
- No se documenta soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base KRAFTON/Raon-1-mini en tareas de refusal y HarmBench.
- Generacion de texto creativo sin filtros: para aplicaciones donde se requiere contenido sin restricciones de rechazo, como escritura de ficcion o guiones, ejecutandose localmente en Mac.
- Prototipado en Apple Silicon: gracias a la cuantizacion MLX de 8 bits, permite probar un modelo MoE de gran tamano en equipos Mac con memoria unificada, sin necesidad de GPU dedicada.
- Evaluacion de fidelidad de cuantizacion: las metricas KL y top-1 publicadas permiten usar este modelo como referencia para comparar otras cuantizaciones del mismo base.
- Desarrollo de chatbots conversacionales en coreano e ingles: el modelo soporta conversacion multi-turno y chat template configurable.
- Benchmarking de inferencia local: util para medir throughput y latencia de MLX en distintos chips Apple (M1, M2, M3, M4) con un modelo MoE cuantizado.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de cuantizacion frente al modelo BF16:

| Metrica | Wiki | Chat | Held | Answers | HB / Alp |
|---|---|---|---|---|---|
| KL divergence | 0,015375 | 0,011652 | 0,007405 | 32/33 (BF16: 32/33) | 0,0 % / 0,0 % |
| Top-1 agreement | 94,23 % | 94,53 % | 95,73 % | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 30,6 GB en disco; la VRAM/memoria unificada necesaria para inferencia sera del orden de esa cifra o ligeramente superior, aunque el dato exacto no esta disponible.
- Requiere hardware de Apple Silicon (MLX no funciona en GPU NVIDIA ni AMD).
- No cabe en GPUs consumer NVIDIA (RTX 4090, etc.) por incompatibilidad de formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias declaradas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-8bit | no disponible (MoE) | no disponible | Apache 2.0 | MLX safetensors 8-bit | Hugging Face |
| KRAFTON/Raon-1-mini (base) | no disponible (MoE) | no disponible | no disponible | BF16 / MXFP8 | Hugging Face |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | Apache 2.0 | MLX (varios bits) | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (mismo tamano o misma tarea) en terminos de rendimiento numerico.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado, danino o sesgado sin advertencia; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Solo soporta coreano e ingles; no se garantiza calidad en otros idiomas.
- La cuantizacion a 8 bits introduce una divergencia de KL de hasta 0,015 frente al BF16, con top-1 agreement del 94-96 %; puede degradar tareas sensibles a precision.
- Restringido a hardware Apple Silicon (MLX); no es portable a CUDA ni a CPU generica sin conversion.
- No se documenta soporte de tool calling, vision ni audio, lo que limita su uso en pipelines agenticos complejos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en la informacion disponible; conviene revisar el LICENSE y NOTICE del repositorio.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
- Repositorio alternativo referenciado en imagenes: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
