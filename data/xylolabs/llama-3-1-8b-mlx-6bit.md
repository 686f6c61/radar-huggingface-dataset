# Xylolabs/Llama-3.1-8B-MLX-6bit

## Resumen

Llama-3.1-8B-MLX-6bit es una versión cuantizada a 6 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato MLX para su ejecución en hardware Apple Silicon. El modelo base es el transformer autorregresivo de Meta de 8.030 millones de parámetros, entrenado con más de 15 billones de tokens y una ventana de contexto de 128.000 tokens. Esta conversión preserva la arquitectura y los pesos originales, aplicando únicamente una reducción de precisión numérica para disminuir el espacio en disco y la memoria necesaria durante la inferencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Llama 3.1 en equipos con memoria unificada de Apple, sin necesidad de GPUs dedicadas. El repositorio ocupa 6,9 GB, frente a los aproximadamente 16 GB del modelo en BF16, lo que facilita su despliegue en portátiles y estaciones de trabajo Mac. La model card reporta métricas de fidelidad frente a la referencia BF16, con una divergencia KL de 0.002927 en WikiText-2 y una tasa de coincidencia top-1 del 97,12 %.

El modelo está pensado para generación de texto y conversación multilingüe, y hereda las capacidades del Llama 3.1 instruction tuned original. Su licencia es la Llama 3.1 Community License, que permite uso comercial con condiciones. Al ser una cuantización, no incorpora entrenamiento adicional ni ajuste fino propio; su valor está en la eficiencia de despliegue en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 6 bits (esta versión); la familia Xylolabs ofrece 3, 4, 6 y 8 bits |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | Llama 3.1 Community License (llama3.1) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo de 8.000 millones de parámetros que emplea Grouped-Query Attention para mejorar la escalabilidad de la inferencia. Según la información de Meta incluida en la model card, fue entrenado con más de 15 billones de tokens de una mezcla de datos online públicos, con corte de conocimiento en diciembre de 2023. Las versiones instruction tuned, de las que deriva este checkpoint, se alinearon mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF).

Esta publicación concreta no entrena el modelo: parte del checkpoint meta-llama/Llama-3.1-8B (revisión d04e592bb4f6) y aplica una cuantización a 6 bits con la librería MLX de Apple. La model card documenta la fidelidad de la conversión comparando la divergencia KL y la coincidencia top-1 frente a una referencia BF16 ejecutada en GPU completa, con un control de auto-KL de 0.000000. No se detalla el algoritmo exacto de cuantización más allá de la librería MLX ni se especifica si se aplica a todas las capas o solo a las matrices de proyección.

## Capacidades

- Generación de texto y conversación multilingüe en los ocho idiomas soportados por Llama 3.1.
- Razonamiento y respuesta a instrucciones heredados del modelo instruction tuned de Meta.
- Generación de código y texto técnico, ya que el modelo base se entrenó con datos de código.
- Capacidad de contexto largo de hasta 128.000 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling y function calling según las capacidades del Llama 3.1 original.
- Uso en pipelines de agentes y razonamiento multi-paso, condicionado a la integración del runtime.
- Ejecución en hardware Apple Silicon mediante MLX, con memoria unificada compartida entre CPU y GPU.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno con contexto de hasta 128.000 tokens, ejecutándose íntegramente en un portátil Apple con memoria unificada suficiente, sin enviar datos a servicios externos.
- Procesamiento de documentos largos: informes, contratos o artículos de decenas de miles de tokens pueden analizarse en una sola pasada gracias a la ventana de contexto, con resúmenes y extracción de datos.
- Generación de código en entornos de desarrollo locales: integrado en editores o scripts, el modelo puede completar funciones y explicar código, aprovechando la naturaleza instruction tuned del checkpoint.
- Prototipado de agentes con tool calling: el modelo puede invocar funciones definidas por el desarrollador en flujos de razonamiento multi-paso, útil para automatizar tareas de consulta y transformación de datos.
- Traducción y atención al cliente multilingüe: cubre español, inglés, francés, alemán, italiano, portugués, hindi y tailandés, lo que permite atender usuarios en varios idiomas con un único modelo local.
- Investigación y experimentación con cuantización: sirve como referencia para estudiar la degradación de calidad entre 3, 4, 6 y 8 bits en MLX, ya que Xylolabs publica métricas comparables para cada variante.
- Generación de datos sintéticos y destilación: la licencia permite usar las salidas para mejorar otros modelos, según los casos de uso previstos por Meta.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de la cuantización frente a la referencia BF16 en GPU completa, no benchmarks de tareas estándar como MMLU o HumanEval. Se reproducen a continuación los datos disponibles para esta versión y las variantes de la misma familia.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 6,90 GB | 0.002927 | 97,12 % | 0.001657 | 97,94 % | 0.002140 | 97,20 % | 6/7 |
| MLX 8-bit | 8,54 GB | 0.000621 | 98,10 % | 0.000415 | 98,69 % | 0.000571 | 98,10 % | no disponible |
| MLX 4-bit | 4,64 GB | 0.038611 | 90,68 % | 0.024559 | 92,86 % | 0.027745 | 90,04 % | no disponible |
| MLX 3-bit | 4,164 GB | 0.129544 | 85,14 % | 0.075244 | 88,33 % | 0.102968 | 83,92 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 6,9 GB en disco; la inferencia en MLX requiere aproximadamente esa cantidad más el espacio para caché KV, que crece con el contexto. Para contextos largos cercanos a 128.000 tokens, la memoria necesaria puede superar los 10-12 GB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada. Un Mac con 16 GB o más puede ejecutar el modelo con contextos moderados; para contextos largos conviene disponer de 24 GB o más.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 16 GB o superior. No está diseñado para GPUs NVIDIA, ya que el formato MLX es específico de Apple.
- Opciones de despliegue: runtime MLX (librería mlx de Apple) y herramientas compatibles con MLX. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa a otro formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-MLX-6bit | 8,03 B | 128k | MLX safetensors, 6 bits | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B | 8,03 B | 128k | safetensors BF16 | Llama 3.1 Community | Hugging Face |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8,03 B | 128k | MLX safetensors, 8 bits | Llama 3.1 Community | Hugging Face |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8,03 B | 128k | MLX safetensors, 4 bits | Llama 3.1 Community | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a la referencia original, ya que la información disponible no incluye otros modelos de la misma categoría con métricas equiparables. La diferencia principal entre las variantes es el equilibrio entre tamaño en disco y fidelidad: el 6-bit ofrece una coincidencia top-1 del 97,12 % con 6,9 GB, mientras que el 8-bit sube al 98,10 % con 8,54 GB y el 4-bit baja al 90,68 % con 4,64 GB.

## Limitaciones y advertencias

- Al ser una cuantización, introduce degradación respecto al modelo BF16: la divergencia KL de 0.002927 y la coincidencia top-1 del 97,12 % implican que una parte de las predicciones difiere del original.
- Riesgo de alucinación inherente al modelo base Llama 3.1, no corregido ni evaluado en esta conversión.
- Sesgos conocidos del modelo original de Meta, que no se han medido ni mitigado en esta publicación.
- El corte de conocimiento es diciembre de 2023, por lo que no dispone de información posterior.
- La licencia Llama 3.1 Community License impone condiciones al uso comercial, incluidos requisitos de atribución y restricciones para usuarios con más de 700 millones de usuarios mensuales.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA o entornos de servidor convencionales sin conversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han publicado benchmarks de tareas estándar, solo métricas de fidelidad de cuantización, por lo que el rendimiento real en aplicaciones concretas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de Meta Llama 3: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Paper de referencia citado en los tags (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
