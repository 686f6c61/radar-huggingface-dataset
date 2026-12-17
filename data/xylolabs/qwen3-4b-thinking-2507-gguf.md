# Xylolabs/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo Qwen/Qwen3-4B-Thinking-2507, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B) desarrollado por Qwen (Alibaba), orientado a generación de texto con modo de razonamiento extendido (thinking), y esta versión GGUF permite ejecutarlo en hardware de consumo y Apple Silicon.

El repositorio ofrece un rango de cuantizaciones desde Q2_K (1,67 GB) hasta Q8_0 (4,28 GB), con calibración imatrix que mejora la fidelidad frente a cuantizaciones estándar. El tamaño total del repo es de 37,0 GB porque agrupa todas las variantes. La licencia Apache 2.0 facilita el uso comercial y la integración en producción.

Su relevancia radica en que permite desplegar un modelo de razonamiento de 4B con contexto de hasta 32K en GPUs de 24 GB o en Macs con Apple Silicon, con métricas de divergencia KL y acuerdo top-1 publicadas por el autor para cada cuantización, lo que facilita elegir el equilibrio entre tamaño y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K segun la model card (en Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 4B parámetros perteneciente a la familia Qwen3 en su variante Thinking-2507, diseñada para razonamiento extendido con etiquetas think. Esta versión concreta no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento del checkpoint BF16 original (referencia `768f209d`) realizada por Xylolabs.

La cuantización emplea calibración imatrix (importance matrix) y cubre desde Q2_K hasta Q8_0. El autor publica métricas de fidelidad frente al GGUF BF16 de referencia: divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out). Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato de chat (pipeline text-generation, tag conversational).
- Modo de razonamiento extendido con etiquetas think, propio de la variante Thinking del modelo base.
- Razonamiento multi-paso y resolución de problemas complejos derivados del modo thinking.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el pipeline declarado es text-generation).

## Casos de uso

- Asistente de razonamiento local en estación de trabajo: ejecutar el modelo con Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) en una GPU de consumo para tareas de análisis y resolución de problemas sin depender de la nube, aprovechando el modo thinking.
- Chat conversacional en Apple Silicon: desplegar Q8_0 (4,28 GB) con llama.cpp en un Mac con Apple Silicon para conversaciones multi-turno con hasta 32K de contexto, manteniendo casi la fidelidad del BF16 (98,28% de acuerdo top-1 en WikiText-2).
- Generación de código asistida en local: usar Q5_K_M o Q6_K para tareas de generación y revisión de código en entornos con requisitos de privacidad, donde el modelo no puede salir de la máquina.
- Prototipado de pipelines de razonamiento: emplear Q4_K_M como modelo de bajo coste para validar cadenas de razonamiento multi-paso antes de escalar a modelos mayores.
- Servicio de inferencia con vLLM o llama.cpp server: exponer el modelo mediante una API compatible con endpoints para integrarlo en aplicaciones internas, con la ventaja de que el repo está marcado como endpoints_compatible.
- Evaluación comparativa de cuantizaciones: utilizar las variantes publicadas (de Q2_K a Q8_0) con las métricas KL/top-1 del autor para medir el impacto de la cuantización en una tarea concreta antes de fijar la variante de producción.
- Educación e investigación: reproducir experimentos de razonamiento en equipos modestos gracias al tamaño reducido (1,67 GB en Q2_K) y a la licencia Apache 2.0.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización (divergencia KL media y acuerdo top-1) frente al GGUF BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,309184 | 76,69% | 0,376487 | 74,98% |
| Q3_K_M | 2,08 GB | 0,098871 | 86,38% | 0,111466 | 86,72% |
| IQ4_XS | 2,27 GB | 0,034857 | 91,54% | 0,036137 | 91,71% |
| Q4_K_S | 2,38 GB | 0,034398 | 91,89% | 0,035464 | 91,90% |
| Q4_K_M | 2,50 GB | 0,029217 | 92,47% | 0,031708 | 92,19% |
| Q5_K_M | 2,89 GB | 0,010457 | 95,20% | 0,012350 | 95,46% |
| Q6_K | 3,31 GB | 0,004391 | 96,83% | 0,005375 | 96,82% |
| Q8_0 | 4,28 GB | 0,001171 | 98,28% | 0,001327 | 98,22% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano de pesos + overhead de contexto): aproximadamente 1,7 GB en Q2_K, 2,5 GB en Q4_K_M, 2,9 GB en Q5_K_M, 3,3 GB en Q6_K y 4,3 GB en Q8_0, más el coste de la KV cache según la longitud de contexto.
- La model card indica que el modelo cabe en GPUs de 24 GB o superiores y en Macs con Apple Silicon, con hasta 32K de contexto usando Q8_0.
- Cabe en GPUs de consumo: cualquier GPU con 6-8 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M con contextos moderados; Q8_0 requiere aproximadamente 5-6 GB incluyendo overhead.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y otros runtimes compatibles con GGUF; el repo está marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-GGUF | ~4B | hasta 32K (Q8_0) | GGUF (Q2_K–Q8_0) | Apache 2.0 | Hugging Face, 9.514 descargas |
| Qwen/Qwen3-4B-Thinking-2507 (base) | ~4B | no disponible | safetensors/BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-4B-Thinking-2507 | ~4B | no disponible | GGUF | Apache 2.0 | Hugging Face (no verificadas en esta ficha) |

La comparativa con alternativas de otros fabricantes (p. ej. Llama 3.2 3B, Phi-3.5-mini) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) degradan notablemente la fidelidad: Q2_K baja al 76,69% de acuerdo top-1 en WikiText-2 frente al 98,28% de Q8_0.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento largo; el modo thinking no elimina este riesgo.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe del modelo base.
- Soporte de tool calling y agentes no confirmado en la información disponible; conviene verificarlo antes de usarlo en pipelines de agentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 puede tener términos adicionales que conviene revisar en su model card original.
- El tamaño del repo (37,0 GB) incluye todas las cuantizaciones; descargar solo la variante necesaria para evitar consumo innecesario de disco.
- El contexto de 32K está declarado para Q8_0; en cuantizaciones menores el contexto efectivo puede verse limitado por la memoria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
