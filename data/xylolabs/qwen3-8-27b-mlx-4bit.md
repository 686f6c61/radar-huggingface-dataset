# Xylolabs/Qwen3.8-27B-MLX-4bit

## Resumen

Qwen3.8-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs. El objetivo es permitir la ejecución de un modelo de 27.000 millones de parámetros en hardware Apple Silicon con memoria unificada moderada (a partir de 36 GB), manteniendo una fidelidad alta respecto a los pesos BF16 originales. El repositorio ocupa 15,2 GB y está pensado exclusivamente para texto: la torre de visión y la capa MTP del modelo base se han eliminado en la conversión.

La relevancia de esta ficha radica en que es una cuantización de un modelo muy reciente (creado en noviembre de 2026) y de gran tamaño para el ecosistema MLX, con métricas de divergencia KL y acuerdo top-1 publicadas frente a BF16. La model card incluye una tabla de selección de fichero según hardware y contexto, lo que facilita la planificación de despliegues en Mac Studio.

La licencia es Apache 2.0, heredada del modelo base, y la librería de referencia es `mlx-lm` en su versión 0.32.2. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks de tareas (MMLU, HumanEval, etc.) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`); sin torre de visión ni capa MTP en esta conversión |
| Parametros totales | 27B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K según la tabla de hardware de la model card; 147K con 36 GB de memoria unificada en configuración 4-bit |
| Tipos de cuantizacion | 4-bit (este repo); la familia incluye 8-bit, 6-bit, 3-bit y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B pertenece a la familia Qwen3.5 y es un transformer de 27.000 millones de parámetros. Esta publicación no entrena el modelo: convierte los pesos BF16 originales a MLX y los cuantiza a 4 bits. En la conversión se han omitido la torre de visión y la capa MTP (multi-token prediction), por lo que el resultado es estrictamente text-only y no conserva la decodificación especulativa que podría aportar esa capa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. La model card sí documenta el proceso de cuantización y su impacto medido: divergencia KL de 0,024419 en WikiText-2, 0,033275 en chat y 0,044713 en held-out, con acuerdos top-1 de 92,245 %, 93,908 % y 92,137 % respectivamente frente a los pesos BF16.

## Capacidades

- Generación de texto conversacional y de uso general (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento activado por defecto: el modelo "piensa" antes de responder; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking sugiere razonamiento interno, pero no se documenta integración de agentes.
- Visión: no soportada (la torre de visión se eliminó en la conversión).
- Audio: no soportado.
- Decodificación especulativa vía MTP: no disponible (capa MTP omitida).

## Casos de uso

- Asistente conversacional local en Mac: con `mlx_lm.chat` se puede desplegar un chatbot multi-turno en un Mac Studio con 36 GB de memoria unificada, aprovechando el modo thinking para respuestas razonadas y desactivándolo para respuestas rápidas.
- Procesamiento de documentos largos: la ventana de hasta 256K tokens (en configuraciones de 64 GB o más) permite resumir o extraer información de contratos, informes o codebases completos en una sola pasada.
- Generación de código en local: al ser un modelo de 27B con capacidades generales de texto, puede usarse para autocompletado y generación de código en entornos sin conexión, integrado mediante `mlx-lm` en scripts o servidores locales.
- Análisis y redacción técnica: redacción de documentación, traducción de notas técnicas y reescritura de textos largos, con la ventaja de que los datos no salen del equipo.
- Prototipado de investigación en Apple Silicon: investigadores que necesitan evaluar un modelo de 27B en MLX sin infraestructura GPU NVIDIA pueden usar esta cuantización como referencia aproximada a BF16 (92 % de acuerdo top-1 en WikiText-2).
- Educación y experimentación con cuantización: la tabla comparativa de 3, 4, 6 y 8 bits permite estudiar el compromiso entre tamaño, contexto disponible y fidelidad, útil en cursos o trabajos sobre cuantización de LLM.
- Despliegue en estaciones de trabajo con memoria limitada: la variante 3-bit (13,4 GB) permite ejecutar el modelo en equipos con menos memoria, a costa de un acuerdo top-1 del 88,7 %.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a los pesos BF16 del modelo base (no benchmarks de tareas):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este repo) | 15,133 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % |
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % |
| MLX 6-bit | 21,856 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % |
| GGUF Q4_K_M (referencia) | 16,564 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 36 GB para la variante 4-bit con contexto de 147K (Mac Studio M5 Max, GPU de 32 núcleos).
- Con 48 GB (M5 Max, 40 núcleos): 4-bit o 8-bit con contexto de 80K.
- Con 64 GB o más: 8-bit con contexto completo de 256K.
- Con 96 GB (M5 Ultra): 8-bit con 256K.
- Con 128 GB, 256 GB o 512 GB (M5 Ultra): 8-bit con 256K.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente; el formato MLX está orientado a Apple Silicon. Para esas GPU habría que usar el modelo base o la variante GGUF.
- Cabe en GPU de consumo Apple Silicon (M5 Max de 36 GB o superior); no se documenta compatibilidad con GPU discretas de consumo.
- Despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo (existe una variante GGUF separada para llama.cpp).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B | hasta 256K (147K con 36 GB) | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 1024 descargas |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B | hasta 256K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | 27B | no disponible | GGUF 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño y tarea) en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP se han eliminado, por lo que no hay capacidades multimodales ni decodificación especulativa.
- Pérdida de fidelidad respecto a BF16: 92,1 % de acuerdo top-1 en held-out y KL de 0,0447; puede degradar tareas sensibles a matices finos.
- El modo thinking está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano ni en otros idiomas sin evaluación propia.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del autor.
- El recuento de parámetros (27B) no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; el tamaño real del repo es 15,2 GB.
- Compatibilidad limitada al ecosistema MLX (`mlx-lm` 0.32.2); no es directamente utilizable en vLLM, TGI o llama.cpp.
- Contexto efectivo dependiente de la memoria unificada disponible: con 36 GB baja a 147K, no a 256K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit/blob/main/BENCHMARKS.md
