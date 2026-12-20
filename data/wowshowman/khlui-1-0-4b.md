# wowshowman/Khlui-1.0-4B

## Resumen

Khlui-1.0-4B (ขลุ่ย-1.0-4B, en referencia a la flauta tradicional tailandesa) es un modelo de lenguaje de 4,2B parámetros especializado en tailandés, desarrollado por el usuario wowshowman y ajustado a partir de Qwen/Qwen3.5-4B mediante el pipeline Forged In Tokens (FIT). El modelo cubre el hueco existente entre los modelos de 0,8B y 4B para uso local y en el borde en tailandés, combinando comprensión lectora, seguimiento de instrucciones y function calling nativo en dicho idioma.

El ajuste se realizó con SFT y DPO y conserva las capacidades multimodales (image-text-to-text) del modelo base Qwen3.5-4B, además de un modo de razonamiento conmutable (thinking levels: off, low, medium, high) mediante etiquetas think. El repositorio incluye cuantizaciones GGUF listas para usar (Q4_K_M de 2,82 GB y Q8_0 de 4,61 GB) y un Modelfile para Ollama, lo que permite desplegarlo en GPUs de consumo y en CPU.

Su relevancia actual reside en que ofrece un modelo pequeño, con licencia Apache 2.0, con tool calling nativo en tailandés y sin fugas de escritura CJK en respuestas tailandesas (0/455 según el autor), orientado a despliegues locales en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B); arquitectura interna exacta no disponible |
| Parametros totales | 4,2B (según la model card; el recuento no está verificado por Hugging Face) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,82 GB) y Q8_0 (4,61 GB); safetensors en bfloat16 |
| Idiomas soportados | Tailandés (th) e inglés (en); traducción al chino cuando se solicita explícitamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, un transformer decoder-only con capacidad multimodal de entrada (image-text-to-text). El ajuste se llevó a cabo con el pipeline Forged In Tokens (FIT), combinando supervisión fina (SFT) y optimización directa de preferencias (DPO). El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

Entre las innovaciones destacables, el modelo incorpora un modo de razonamiento conmutable con cuatro niveles (off, low, medium y high), controlado mediante etiquetas think en el chat template, compatible con transformers, vLLM, FIT Studio y Ollama. Además, emplea el formato XML nativo de tool calling de Qwen3.5 y se ha optimizado para eliminar fugas de escritura CJK en las respuestas en tailandés sin perder la capacidad de traducir al chino cuando se pide explícitamente.

## Capacidades

- Generación de texto en tailandés e inglés, con razonamiento matemático y de sentido común.
- Comprensión lectora en tailandés (84,54% en Belebele Thai) y conocimiento académico (56,64% en ThaiExam).
- Seguimiento de instrucciones en tailandés (75,8% de acierto por prompt y 81,4% por instrucción en Thai IFEval).
- Function calling y tool calling nativo en tailandés con el formato XML de Qwen3.5, incluyendo aclaración de argumentos faltantes y síntesis de resultados de herramientas (100% en 72 casos retenidos según el autor).
- Modo de razonamiento conmutable con niveles off, low, medium y high mediante etiquetas think.
- Capacidad multimodal de entrada (image-text-to-text) heredada del modelo base.
- Soporte multilingüe limitado a tailandés e inglés, con traducción al chino bajo petición explícita.
- Compatible con endpoints y despliegue en Ollama, transformers y vLLM.

## Casos de uso

- Atención al cliente en tailandés: el modelo gestiona conversaciones multi-turno en tailandés con seguimiento de instrucciones fiable (81,4% en Thai IFEval), adecuado para chatbots de soporte en comercio electrónico o servicios públicos.
- Automatización de consultas con herramientas: con tool calling nativo en tailandés, puede integrarse en asistentes que consulten APIs (horarios de trenes, reservas, inventario) y sinteticen los resultados en tailandés.
- Procesamiento de documentos tailandeses: su comprensión lectora (84,54% en Belebele Thai) permite resumir, extraer datos o responder preguntas sobre textos administrativos, contratos o normativa en tailandés.
- Educación y tutoría: el modo de razonamiento con niveles permite explicar problemas matemáticos paso a paso (por ejemplo, cálculo de descuentos o problemas de física) adaptando el esfuerzo de cómputo.
- Asistentes locales en el borde: las cuantizaciones Q4_K_M (2,82 GB) y Q8_0 (4,61 GB) permiten ejecutarlo en portátiles con 4 GB o más de VRAM, Apple Silicon o CPU mediante Ollama, útil para aplicaciones offline en tailandés.
- Traducción y localización: puede traducir entre tailandés, inglés y chino bajo petición, con control de fugas de escritura CJK en respuestas tailandesas.
- Análisis de imágenes con texto en tailandés: al heredar la capacidad image-text-to-text del modelo base, puede describir o extraer información de imágenes con instrucciones en tailandés.

## Benchmarks y rendimiento

Resultados declarados por el autor bajo el mismo harness local FIT (do_sample=False, prompts idénticos, splits retenidos a nivel de pasaje). Los datos de OpenThaiGPT 1.5 7B y Pathumma 3.0 8B Think estaban pendientes de completar en el momento de la publicación.

| Benchmark (retenido / no visto) | Khlui-1.0-4B (4,2B) | Qwen3.5-4B (base) | Typhoon 2.5 Qwen3 4B (4,0B) |
|---|---:|---:|---:|
| Belebele Thai Reading (718) | 84,54% (607/718) | 79,11% (568/718) | 80,08% (575/718) |
| ThaiExam Overall (452) | 56,64% (256/452) | 55,09% (249/452) | 52,65% (238/452) |
| Thai IFEval Prompt (215) | 75,8% (163/215) | 73,0% (157/215) | En evaluación |
| Thai IFEval Instruction (306) | 81,4% (249/306) | 78,8% (241/306) | En evaluación |
| Held-Out Thai Tools (72) | 100,0% (72/72) | 98,6% (71/72) | No disponible |

El autor también reporta 120/120 (100%) en tool calling tailandés sobre esquemas retenidos y no vistos, y 0/455 de fugas de escritura CJK en respuestas tailandesas generadas en todos los benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB con Q4_K_M, 4,6 GB con Q8_0 y en torno a 8-9 GB en bfloat16 (estimación basada en el tamaño de los pesos; el contexto adicional consume VRAM extra).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M (RTX 3050, RTX 4060, RTX 4090, A100, H100); para bfloat16 se recomienda una GPU con 12 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM usando Q4_K_M; también en Apple Silicon y en CPU.
- Opciones de despliegue: Ollama (con el Modelfile incluido o directamente desde Hugging Face con `ollama run hf.co/wowshowman/Khlui-1.0-4B:Q4_K_M`), transformers, vLLM y FIT Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Belebele Thai | ThaiExam | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Khlui-1.0-4B | 4,2B | No disponible | 84,54% | 56,64% | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3.5-4B (base) | 4B | No disponible | 79,11% | 55,09% | No disponible | Hugging Face |
| Typhoon 2.5 Qwen3 4B | 4,0B | No disponible | 80,08% | 52,65% | No disponible | Hugging Face |
| OpenThaiGPT 1.5 7B | 7B | No disponible | En evaluación | En evaluación | No disponible | No disponible |
| Pathumma 3.0 8B Think | 8B | No disponible | En evaluación | En evaluación | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados por Hugging Face; además, se midieron con un harness propio, por lo que la comparación con otros modelos puede no ser directamente equivalente.
- El recuento de parámetros de 4,2B no está verificado y no debe usarse para inferir el tamaño de los pesos o la VRAM.
- La longitud de contexto no está documentada; conviene verificarla antes de usarlo en tareas con ventanas largas.
- El soporte multilingüe se limita a tailandés e inglés; el rendimiento en otros idiomas no está evaluado.
- La especialización en tailandés puede implicar un rendimiento inferior en inglés o en tareas generales frente al modelo base Qwen3.5-4B.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en ThaiExam (56,64%), donde el margen sobre el base es pequeño.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; su ecosistema y soporte comunitario son mínimos.
- El repositorio ocupa 16,8 GB, por lo que el almacenamiento local debe planificarse en consecuencia.

## Enlaces

- Hugging Face: https://huggingface.co/wowshowman/Khlui-1.0-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset ThaiExam: https://huggingface.co/datasets/typhoon-ai/thai_exam
