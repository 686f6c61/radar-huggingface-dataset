# positron-ai/google_gemma-4-31B-it-ingest-best-gptq

## Resumen

`positron-ai/google_gemma-4-31B-it-ingest-best-gptq` es una cuantización GPTQ de 4 bits del modelo `google/gemma-4-31B-it`, publicada por Positron AI. Se trata de un artefacto de inferencia derivado, no de un modelo entrenado desde cero: su propósito es ofrecer una versión comprimida del Gemma 4 de 31.000 millones de parámetros para despliegue en GPU con menor huella de memoria, manteniendo una alta fidelidad respecto al original en precisión bf16.

El interés actual del artefacto radica en su evaluación de fidelidad publicada: una divergencia KL media de 0,0288 nats por token y una coincidencia top-1 del 96,0 % frente al modelo original, medidas sobre 13 prompts fijos (código, inglés técnico y científico, chat multi-turno, uso de herramientas y contenidos en árabe, chino, japonés y español). Es un dato útil para decidir si la compresión es aceptable en producción, aunque describe acuerdo con el original y no precisión en tareas.

El repositorio ocupa 19,8 GB y se distribuye en formato safetensors para la librería `transformers`, con etiquetas de `image-text-to-text` y `text-generation`, lo que sugiere capacidades multimodales heredadas del modelo base. La licencia declarada es Apache 2.0, con enlace a la licencia específica de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it; detalles internos no disponibles) |
| Parametros totales | 31B (según el nombre del modelo base; recuento no verificado en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit, grupo 64, simétrica, sin `desc_act`, damp 0,05; activaciones sin cuantizar |
| Idiomas soportados | no disponibles oficialmente; la evaluación cubre inglés, árabe, chino, japonés y español |
| Licencia | Apache 2.0 (con licencia de Gemma 4 de Google aplicable) |
| Formato de pesos | safetensors (GPTQ), librería transformers |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantización post-entrenamiento del modelo base `google/gemma-4-31B-it`. La cuantización se realizó con GPTQModel 7.1.0 sobre transformers 5.11.0, torch 2.9.1 y CUDA 12.8, con un conjunto de calibración mixto de 128 muestras y longitud de secuencia 4096. Los pesos se almacenan en 4 bits con grupo de 64 y cuantización simétrica; las activaciones permanecen sin cuantizar y no se emplea `desc_act`.

No se dispone de información sobre la arquitectura interna del modelo base (número de capas, tipo de atención, mecanismos de decodificación especulativa o atención lineal), ni sobre el número de tokens de entrenamiento, composición del dataset o si hubo RLHF o DPO. La model card tampoco documenta detalles de entrenamiento multimodal, pese a la etiqueta `image-text-to-text`.

## Capacidades

- Generación de texto conversacional en modo chat, con soporte multi-turno según los prompts de evaluación publicados.
- Generación de código y texto técnico y científico en inglés.
- Uso de herramientas (tool use), según se desprende del conjunto de evaluación empleado.
- Capacidades multilingües verificadas en la evaluación para árabe, chino, japonés y español, además de inglés.
- Posible soporte de entrada de imagen y texto, indicado por la etiqueta `image-text-to-text` del repositorio; no confirmado en la model card.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documenta modo de razonamiento extendido, audio ni otras capacidades especiales.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, y la evaluación publicada incluye chat multi-turno y español, lo que respalda su uso en atención en castellano.
- Generación de código en producción: la evaluación cubre prompts de código y tool use, por lo que es adecuado para asistentes de programación integrados en pipelines que requieran llamadas a funciones.
- Asistentes técnicos y científicos: los prompts de evaluación incluyen inglés técnico y científico, lo que lo hace apto para resúmenes y explicaciones de documentación especializada.
- Despliegue en GPU con memoria limitada: al ser una cuantización GPTQ 4-bit de un modelo de 31B, reduce la huella de pesos respecto a bf16 y permite servir el modelo en GPUs de gama alta con menos VRAM.
- Servicio multilingüe en mercados asiáticos y de Oriente Medio: la evaluación cubre árabe, chino y japonés, lo que indica que el modelo base conserva competencia en esos idiomas tras la cuantización.
- Evaluación de fidelidad de cuantizaciones: el artefacto publica métricas KL y acuerdo top-1, útil como referencia para equipos que comparen formatos de cuantización antes de desplegar.
- Integración en entornos Hugging Face: la etiqueta `endpoints_compatible` y el formato safetensors con transformers facilitan su carga directa en Inference Endpoints y pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo publica métricas de fidelidad respecto al modelo original en bf16:

| Metrica | Valor |
|---|---|
| Divergencia KL media (nats por token, menor es mejor) | 0,0288 |
| Divergencia KL percentil 95 (media de valores por prompt) | 0,141 |
| Acuerdo top-1 con el original | 96,0 % |
| Posiciones evaluadas | 12.523 |
| Prompts evaluados | 13 |

Las métricas se midieron sobre los pesos exactos del artefacto, en hardware FPGA de Positron con el runtime tron, el 19 de noviembre de 2026. La propia model card advierte de que estos valores describen el acuerdo con el original y no la precisión en tareas, y que no son comparables con mediciones de KL sobre otros textos (por ejemplo, WikiText en llama.cpp).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 19,8 GB, lo que da una referencia del tamaño en disco de los pesos cuantizados, pero no se debe inferir la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card no especifica runtime objetivo (`Target runtime: n/a`) ni hardware objetivo (`Hardware target: n/a`). El artefacto se distribuye para transformers y es compatible con endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el artefacto deriva de `google/gemma-4-31B-it` en bf16, que sería la alternativa directa sin cuantizar; la comparación cuantitativa entre ambos se limita a las métricas de fidelidad de la tabla anterior. No se han documentado comparaciones con otras cuantizaciones del mismo modelo base ni con modelos de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el comportamiento del modelo base, arrastra los sesgos de este.
- Riesgo de alucinación: no evaluado en la model card; las métricas publicadas miden acuerdo con el original, no veracidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible y los idiomas oficialmente soportados no están listados; la evaluación solo cubre cinco idiomas.
- Restricciones de licencia: aunque el repositorio declara Apache 2.0, la model card indica que la licencia original de Gemma 4 de Google y sus restricciones de uso siguen aplicándose; conviene revisar el enlace a la licencia de Gemma 4 antes de uso comercial.
- Caveat de evaluación: las métricas KL y top-1 se midieron en hardware FPGA con el runtime tron y sobre 13 prompts fijos; no son comparables con mediciones en otros textos ni con otros métodos de promedio.
- Caveat de cuantización: las activaciones no están cuantizadas y no se usa `desc_act`; el rendimiento real puede variar según el runtime y el hardware de destino.
- El recuento de parámetros de 31B procede del nombre del modelo base y no está verificado en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/positron-ai/google_gemma-4-31B-it-ingest-best-gptq
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
