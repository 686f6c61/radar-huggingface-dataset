# Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit

## Resumen

Qwen3-4B-Instruct-2507-MLX-4bit es una cuantización en 4 bits del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs y orientada a la ejecución en Apple silicon mediante el framework MLX. El modelo base es un transformer de 4.000 millones de parámetros ajustado para instrucciones, y esta versión reduce el peso de los pesos a 2,32 GB manteniendo una fidelidad alta respecto a la referencia en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4B con ventana de contexto de 32K en equipos Apple con memoria unificada, sin necesidad de GPU dedicada. La cuantización está calibrada y evaluada con métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite decidir entre las variantes de 3, 4, 6 y 8 bits según el compromiso entre tamaño y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (modelo base); recuento de esta cuantización no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit (MLX); existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 2,32 GB |

## Arquitectura y entrenamiento

Esta publicación es una cuantización, no un entrenamiento desde cero. El modelo base Qwen/Qwen3-4B-Instruct-2507 es un transformer de 4B parámetros ajustado para instrucciones; los detalles de su entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta ficha es el proceso de cuantización a 4 bits para MLX. La model card documenta una revisión del 1 de diciembre de 2026 en la que se reemplazaron los pesos de 4 bits por una build de 2,32 GB, reduciendo la divergencia KL en WikiText-2 de 0,1124 a 0,0619. El autor publica métricas de fidelidad frente a la referencia BF16 en tres conjuntos (WikiText-2, Chat y Held-out), lo que permite comparar directamente con las variantes de 3, 6 y 8 bits.

## Capacidades

- Generación de texto conversacional y ajuste a instrucciones (pipeline text-generation, tag conversational).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3-4B-Instruct-2507, aunque no se detallan en la información disponible.
- Generación de código: heredada del modelo base; no se especifican benchmarks en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Capacidades especiales: ejecución nativa en Apple silicon vía MLX; no se mencionan modos de pensamiento, visión ni audio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto, ejecutándose íntegramente en memoria unificada de Apple silicon sin GPU dedicada.
- Prototipado de aplicaciones de IA en desarrollo: con 2,3 GB de pesos y la librería mlx-lm, se puede integrar en scripts de Python para generar texto y validar prompts antes de desplegar en producción.
- Generación de texto en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que resulta adecuado para documentos internos o prototipos con datos sensibles.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas permiten usar esta build como referencia para comparar el impacto de distintas cuantizaciones en tareas propias.
- Generación de código asistida en el editor: el modelo base está ajustado para instrucciones y puede emplearse en flujos de autocompletado o explicación de código en local.
- Educación e investigación: sirve para experimentar con modelos de 4B en Apple silicon y estudiar el efecto de la cuantización en la calidad de salida.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) para las distintas cuantizaciones del mismo autor:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,32 GB | 0,061853 | 87,95% | 0,051801 | 88,94% | 0,055271 | 88,92% |
| Xylolabs MLX 8-bit | 4,274158 GB | 0,000614 | 98,627% | 0,000708 | 98,686% | 0,000567 | 98,961% |
| Xylolabs MLX 6-bit | 3,366 GB | 0,002537 | 97,09% | 0,002420 | 97,57% | 0,002365 | 97,41% |
| Xylolabs MLX 3-bit | 2,039 GB | 0,115213 | 85,83% | 0,116386 | 85,57% | 0,104573 | 86,02% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden fidelidad respecto a la referencia BF16, no rendimiento en tareas.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 2,32 GB de pesos en 4 bits; el consumo total depende del contexto y de los buffers de MLX.
- GPU recomendadas: Apple silicon con memoria unificada; la model card lista configuraciones de 128 GB, 256 GB y 512 GB de memoria unificada.
- Cabe en consumer GPU: no aplica directamente, ya que MLX está orientado a Apple silicon; no se documenta soporte para GPU NVIDIA o AMD en esta ficha.
- Opciones de despliegue: mlx-lm (versión 0.32.2 indicada en la model card) sobre el framework MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4B (base) | 32K | MLX safetensors, 2,32 GB | Apache 2.0 | Hugging Face, 577 descargas |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4B (base) | 32K | MLX safetensors, 4,27 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4B (base) | 32K | MLX safetensors, 3,37 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit | 4B (base) | 32K | MLX safetensors, 2,04 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se proporcionan datos de modelos de otros desarrolladores. La variante de 4 bits ofrece el mejor equilibrio documentado entre tamaño y fidelidad: frente a la de 3 bits reduce la KL en WikiText-2 de 0,115 a 0,062 con solo 0,28 GB más, y frente a la de 6 bits ahorra 1,05 GB a costa de una KL mayor (0,062 frente a 0,0025).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; el modelo base es un ajuste para instrucciones y puede generar contenido plausible pero incorrecto, como cualquier LLM de su tamaño.
- Limitaciones de contexto o idioma: el contexto documentado es de 32K; los idiomas soportados no están especificados en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; deben conservarse los archivos LICENSE y NOTICE.
- Caveats para producción: la cuantización de 4 bits introduce una divergencia KL de 0,0619 y un acuerdo top-1 del 87,95% en WikiText-2 respecto a BF16, lo que puede degradar tareas sensibles a la precisión; el despliegue está limitado a MLX sobre Apple silicon y no se documentan alternativas para otros backends.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
