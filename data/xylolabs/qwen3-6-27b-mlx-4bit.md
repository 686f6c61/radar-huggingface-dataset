# Xylolabs/Qwen3.6-27B-MLX-4bit

## Resumen

Qwen3.6-27B-MLX-4bit es una cuantización de 4 bits (mixta con 6 bits en proyecciones sensibles) del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs y empaquetada en formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base, desarrollado por Alibaba Qwen, es un transformer denso de aproximadamente 26.900 millones de parámetros, orientado a generación de texto y conversación, con modo de razonamiento activado por defecto (etiquetas think). Esta conversión es relevante porque permite ejecutar un modelo de ~27B en equipos Mac con memoria unificada moderada (a partir de 36 GB) manteniendo una fidelidad alta respecto al BF16 original.

La conversión elimina deliberadamente la torre de visión y la capa MTP (multi-token prediction) del modelo original: es, por tanto, una variante exclusivamente de texto. El resultado ocupa 15,49 GB en disco frente a los ~54 GB que requeriría el modelo en BF16, lo que reduce el requisito de memoria en más de tres veces.

La licencia Apache 2.0 y la disponibilidad de variantes de 3, 4, 6 y 8 bits del mismo autor permiten elegir el compromiso entre precisión y memoria según el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/3.6), empaquetado para MLX |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 256K tokens (segun hardware; 140K con 36 GB) |
| Tipos de cuantizacion | 4 bits mixto: 6 bits en 20 proyecciones sensibles, 4 bits en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.6, con aproximadamente 26,9 mil millones de parámetros. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original Qwen/Qwen3.6-27B y no se reproduce aquí. Sí se indica que el modelo base incluye una torre de visión y una capa MTP (multi-token prediction), ambas descartadas en esta conversión MLX, que es estrictamente de texto.

La innovación técnica de esta ficha está en el proceso de cuantización: se aplica 6 bits a 20 proyecciones sensibles (`mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63) y 4 bits al resto de pesos. El refinamiento usa OBS (Optimal Brain Surgeon) con ordenación hessiana en dos pasadas y un reajuste completo de escalas y sesgos basado en la matriz hessiana. El resultado es un checkpoint de 15,49 GB con una divergencia KL media de 0,028544 frente al BF16 en WikiText-2 y una coincidencia top-1 del 93,56 %.

## Capacidades

- Generación de texto y conversación multi-turno en el modelo base.
- Modo de razonamiento ("thinking") activado por defecto; se puede desactivar pasando `--chat-template-config '{"enable_thinking": false}'` a `mlx_lm.generate`.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3.6; no se detallan en esta model card).
- Tool calling / function calling: no confirmado explícitamente en la información disponible para esta conversión.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la model card.
- Sin visión ni audio: la torre de visión se elimina en esta conversión.
- Sin decodificación especulativa nativa: la capa MTP se descarta.

## Casos de uso

- Asistente de código en local sobre Mac: con 15,5 GB de pesos y contexto de hasta 140K en un Mac de 36 GB, se puede mantener un repositorio mediano en contexto y generar parches o explicaciones sin enviar código a la nube.
- Procesamiento de documentos largos: el contexto de hasta 256K tokens (en configuraciones de 64 GB o más) permite resumir contratos, informes o transcripciones extensas en una sola pasada.
- Chat de atención al cliente con contexto largo: el modelo gestiona conversaciones multi-turno y mantiene el hilo de la conversación gracias a la ventana de contexto amplia, ejecutándose íntegramente en hardware local.
- Razonamiento asistido en investigación: el modo thinking por defecto es adecuado para tareas de análisis que requieren cadenas de razonamiento explícitas, como revisión de literatura o verificación de hipótesis.
- Prototipado rápido en `mlx-lm`: la instalación con `pip install mlx-lm==0.32.2` y un único comando (`mlx_lm.chat`) permiten tener un modelo de ~27B operativo en minutos en un Mac.
- Generación de texto en pipelines offline: al ser Apache 2.0 y ejecutarse en local, encaja en entornos con requisitos de privacidad o sin conectividad, como generación de borradores o resúmenes internos.
- Evaluación de cuantizaciones: la disponibilidad de variantes de 3, 4, 6 y 8 bits con métricas KL y top-1 publicadas facilita comparar el impacto de la cuantización en una tarea concreta antes de decidir el despliegue.

## Benchmarks y rendimiento

Los datos publicados son métricas de fidelidad de la cuantización frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 15,49 GB | 0,028544 | 93,56 % | 0,036375 | 94,11 % |
| MLX 6-bit | 21,86 GB | 0,005205 | 97,564 % | 0,003258 | 98,029 % |
| MLX 8-bit | 28,58 GB | 0,002949 | 97,995 % | 0,001016 | 98,559 % |
| MLX 3-bit | 13,40 GB | 0,081288 | 88,784 % | 0,114786 | 88,716 % |

Medición sobre WikiText-2 (80 fragmentos de 512 tokens) y texto held-out (40 fragmentos de 512 tokens), comparando contra el mismo modelo en BF16.

## Requisitos de hardware

- VRAM/memoria unificada: 15,5 GB de pesos; con contexto de 140K se recomienda un equipo de 36 GB de memoria unificada (Mac Studio M5 Max, GPU de 32 núcleos).
- GPU recomendadas: Apple Silicon con memoria unificada; la model card cita Mac Studio M5 Max (32 y 40 núcleos de GPU) y M5 Ultra. No se documenta soporte para GPU NVIDIA, AMD u otras.
- Cabe en consumer GPU: no aplica en el sentido habitual; está pensado para Mac. En Apple Silicon, un Mac con 36 GB o más de memoria unificada es suficiente para la variante de 4 bits.
- Despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para contexto de 256K se recomienda la variante de 8 bits con 64 GB o más de memoria unificada, según la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Fidelidad vs BF16 |
|---|---|---:|---|---|---|
| Xylolabs Qwen3.6-27B MLX 4-bit (esta) | ~26,9B | hasta 256K (140K con 36 GB) | MLX, Apple Silicon | Apache 2.0 | KL 0,0285 / top-1 93,56 % |
| Xylolabs Qwen3.6-27B MLX 8-bit | ~26,9B | hasta 256K | MLX, Apple Silicon | Apache 2.0 | KL 0,0029 / top-1 98,00 % |
| Xylolabs Qwen3.6-27B MLX 3-bit | ~26,9B | no disponible | MLX, Apple Silicon | Apache 2.0 | KL 0,0813 / top-1 88,78 % |
| Qwen/Qwen3.6-27B (BF16) | ~26,9B | no disponible | safetensors, GPU | Apache 2.0 | referencia |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros autores (por ejemplo, Llama o Mistral de tamaño similar); esa comparación no está disponible.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP se eliminan, por lo que no hay capacidades multimodales ni decodificación especulativa.
- Pérdida de precisión: la cuantización de 4 bits implica una divergencia KL de 0,0285 y una coincidencia top-1 del 93,56 % frente a BF16; en tareas sensibles a matices (código, matemáticas, extracción de datos) conviene validar antes de producción o usar la variante de 6 u 8 bits.
- Idiomas soportados: no documentados en esta model card; no se puede garantizar un comportamiento multilingüe concreto.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas de factualidad para esta conversión.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el archivo `LICENSE` y el `NOTICE` del autor de la conversión.
- Hardware restringido: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPU NVIDIA ni a CPU convencional sin reconversión.
- Contexto efectivo dependiente de la memoria: la ventana de 256K solo es alcanzable con 64 GB o más de memoria unificada; con 36 GB se limita a 140K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del proceso de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
