# Xylolabs/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini Uncensored MLX 8-bit es una versión modificada del modelo KRAFTON/Raon-1-mini, un transformer de arquitectura MoE con 28.779.029.222 parámetros totales, publicado por el usuario Xylolabs. La modificación consiste en la eliminación de la dirección de rechazo (refusal direction) de los pesos, técnica conocida como abliteration, y su conversión a formato MLX cuantizado a 8 bits para su uso con la librería mlx-lm en hardware Apple Silicon. El modelo base es de KRAFTON y está orientado a generación de texto y conversación en coreano e inglés.

El modelo resuelve el problema de los rechazos en conversaciones: al eliminar la dirección de rechazo, el modelo deja de negarse a responder ante prompts que el modelo original rechazaría, lo que lo hace adecuado para investigación sobre alineamiento, generación creativa sin restricciones y escenarios donde el filtrado excesivo resulta contraproducente. Según la model card, la tasa de rechazo en HarmBench (200 prompts) baja del 99,0% del modelo original MLX 8-bit al 0,0%, manteniendo una fidelidad alta respecto al BF16 original (KL de 0,015375 en WikiText-2 y top-1 del 94,23%).

La relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo Apple (Mac Studio con memoria unificada desde 36 GB) con una ventana de contexto de 256K tokens, lo que permite desplegar un MoE de casi 29.000 millones de parámetros en local sin GPU dedicada. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza uncensored introduce consideraciones éticas y de seguridad importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según tag `moe` |
| Parametros totales | 28.779.029.222 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | 8-bit MLX (también existe variante 4-bit de 19,9 GB) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 8-bit) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura de mezcla de expertos (MoE), tal como indica el tag `moe` de la model card. No se dispone de información detallada sobre el número de expertos, la proporción de parámetros activos por token, la composición del dataset de entrenamiento ni el proceso de alineamiento (RLHF/DPO) del modelo original en la información proporcionada. El modelo modificado conserva la arquitectura del base y solo altera los pesos mediante la técnica de abliteration: se calcula una dirección de rechazo en el espacio de activaciones y se resta de los pesos, eliminando la tendencia a negarse a responder.

La conversión a MLX 8-bit se realizó para su ejecución con mlx-lm en Apple Silicon. La model card reporta métricas de fidelidad frente al BF16 original: divergencia KL de 0,015375 en WikiText-2, 0,011652 en datos de chat y 0,007405 en un conjunto held-out, con acuerdos top-1 del 94,23%, 94,53% y 95,73% respectivamente. El modelo "piensa por defecto" (thinking mode activado), y se puede desactivar mediante configuración de la plantilla de chat (`enable_thinking: false`). No se detalla si el entrenamiento incluyó decodificación especulativa u otras innovaciones.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think), desactivable por configuración.
- Respuestas sin rechazo ante prompts que el modelo original rechazaría (tasa de rechazo del 0,0% en HarmBench y Alpaca según la model card).
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni capacidades de visión o audio.
- Capacidades multilingües limitadas a coreano e inglés según los tags del modelo.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente al original, comparando tasas de rechazo y fidelidad mediante las métricas KL y top-1 reportadas, en un entorno local controlado.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa donde el filtrado del modelo original interfiere con la expresividad, ejecutándose en un Mac Studio con 48 GB o más de memoria unificada.
- Análisis de documentos largos en coreano e inglés: con 256K tokens de contexto, el modelo puede procesar contratos, informes o transcripciones extensas en una sola pasada sin truncamiento.
- Asistente conversacional local en Apple Silicon: despliegue con `mlx_lm.chat` en equipos Mac con memoria unificada suficiente, sin dependencia de servicios en la nube ni GPU dedicada.
- Prototipado de aplicaciones de chat en coreano: el soporte nativo del idioma coreano lo hace útil para productos dirigidos al mercado surcoreano, con la ventaja de ejecución local y licencia Apache 2.0.
- Evaluación comparativa de cuantizaciones: la disponibilidad de variantes 4-bit (19,9 GB) y 8-bit (30,6 GB) permite medir el compromiso entre calidad y memoria en hardware Apple, usando las tablas de fidelidad de la model card como referencia.
- Experimentación con modo thinking: comparar respuestas con y sin razonamiento explícito para tareas de lógica o matemáticas, ajustando la plantilla de chat.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad respecto al BF16 original y tasas de rechazo, no benchmarks estándar de tareas (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check (33) | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uncensored MLX 8-bit | 30,60 GB | 0,015375 | 94,23% | 0,011652 | 94,53% | 0,007405 | 95,73% | 32/33 | 0,0% | 0,0% |
| Original MLX 8-bit | 30,60 GB | 0,009532 | 95,42% | 0,004958 | 96,55% | 0,003637 | 96,47% | 32/33 | 99,0% | 1,0% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,6 GB para la variante 8-bit; 19,9 GB para la variante 4-bit.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card recomienda Mac Studio M5 Max con 48 GB o más para 8-bit, y 36 GB para 4-bit, siempre con contexto de 256K.
- No cabe en GPUs de consumo con VRAM dedicada inferior a 32 GB; no se documenta soporte para CUDA ni ROCm, ya que el formato es MLX.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.chat` con mlx 0.32.4, mlx-lm 0.32.2 y transformers 5.20.1 (versiones indicadas en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored MLX 8-bit | 28,78 B (MoE) | 256K | MLX 8-bit | Apache 2.0 | Abliterated, sin rechazos |
| Xylolabs/Raon-1-mini-MLX-8bit | 28,78 B (MoE) | 256K | MLX 8-bit | Apache 2.0 | Versión original con rechazos (99,0% en HarmBench) |
| KRAFTON/Raon-1-mini | 28,78 B (MoE) | no disponible | safetensors (BF16/MXFP8) | Apache 2.0 | Modelo base sin cuantizar para MLX |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de información sobre otros modelos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo implica que el modelo puede generar contenido dañino, ofensivo o ilegal sin filtro; no es adecuado para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad en la información disponible.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La cuantización 8-bit introduce una pérdida de fidelidad medible (KL de 0,015375 frente a BF16 en WikiText-2), superior a la de la versión original MLX 8-bit (0,009532).
- Solo compatible con MLX y Apple Silicon; no se puede desplegar en GPUs NVIDIA/AMD ni en entornos Linux con CUDA sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado por un modelo sin rechazos.
- El modo thinking activado por defecto incrementa el consumo de tokens y la latencia; debe desactivarse explícitamente para respuestas directas.
- No se documenta soporte de tool calling, agentes o visión, lo que limita su uso en pipelines de automatización complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Versión original MLX 8-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Variante 4-bit citada: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Documentación mlx-lm: https://github.com/ml-explore/mlx-lm
