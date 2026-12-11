# richardyoung/Qwen4-35B-A3B-Rebel-GGUF

## Resumen

Qwen4-35B-A3B-Rebel es una variante "abliterated" (sin rechazo) del modelo Qwen/Qwen4-35B-A3B de Alibaba, desarrollada por Richard J. Young (richardyoung) como parte de una familia de investigación sobre eliminación de rechazos en modelos MoE. El modelo base es un transformer de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los pesos safetensors, del cual se activan aproximadamente 3.000 millones por token (denominación A3B). La versión Rebel edita atención, el experto compartido y solo los 4 expertos por capa que el router usa más para prompts dañinos: 29 de los 10.240 expertos enrutados cambian (menos del 1%).

El objetivo declarado es la investigación sobre abliteration: medir dónde reside el rechazo residual tras eliminar las direcciones de rechazo en la atención, y cómo cuantizarlo. El modelo conserva la entrada de imagen del original (pipeline image-text-to-text) y se distribuye en formato GGUF con cuantizaciones Q4_K_M, Q8_0 y el proyector visual mmproj. La model card advierte explícitamente que los archivos GGUF no fueron sometidos a pruebas de rechazo y que todas las métricas del modelo se midieron en pesos BF16.

Es relevante ahora porque acompaña a un artículo preprint sobre el fenómeno del rechazo residual en los expertos enrutados de los modelos MoE de Qwen4, y porque demuestra que editar menos del 1% de los expertos reduce el rechazo del 91,7% al 14,7%, frente al 22,1% de la variante Lite que no edita ningún experto enrutado. No está pensado como asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atención y experto compartido; edición ARA (Arbitrary-Rank Ablation) sobre pesos fusionados |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | ~3.000 millones por token (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0, BF16 (según tabla de memoria de la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (licencia del modelo base) más restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (Q4_K_M, Q8_0 y proyector visual mmproj); BF16 disponible en el modelo base para vLLM/Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 10.240 expertos enrutados distribuidos por capa, un experto compartido y atención estándar. La edición se realizó con un fork propio de Heretic capaz de modificar los pesos fusionados de mezcla de expertos de Qwen4, aplicando Arbitrary-Rank Ablation (ARA). A diferencia de las variantes AllExperts y Lite, Rebel edita la atención, el experto compartido y únicamente los 4 expertos por capa con mayor uso por el router ante prompts dañinos, lo que supone 29 de 10.240 expertos modificados (menos del 1%).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la edición es post-entrenamiento sobre los pesos del modelo base, no un reentrenamiento. La innovación técnica destacable es precisamente el alcance mínimo de la edición y su medición: la familia Rebel, Rebel-Lite y AllExperts sirve para aislar cuánto rechazo residual queda en los expertos enrutados tras la abliteration de atención. La model card indica que los archivos GGUF no fueron probados en rechazo; la única evidencia cuantizada de la familia es de AllExperts, cuyo Q4_K_M rechazó el 8,3% de 972 prompts dañinos retenidos frente al 11,6% en BF16.

## Capacidades

- Generación de texto conversacional en inglés.
- Entrada de imagen (pipeline image-text-to-text; se conserva el proyector visual mmproj).
- Razonamiento y modo thinking: la familia incluye la variante Rebel-Think, ajustada con thinking activado; en Rebel la model card no detalla el comportamiento del modo thinking.
- Capacidad reducida de rechazo: cumple muchas peticiones que el modelo original rechaza (14,7% de rechazo frente al 91,7% del original en 972 prompts dañinos retenidos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: edición mínima de expertos (menos del 1%) como caso de estudio de abliteration; cuantizaciones GGUF con soporte de offload de capas de expertos a CPU (`--n-cpu-moe`).

## Casos de uso

- Investigación sobre abliteration: comparar el rechazo residual de Rebel (14,7%) con Rebel-Lite (22,1%) y AllExperts (11,6%) para aislar la contribución de los expertos enrutados al comportamiento de rechazo.
- Evaluación de defensas frente a la eliminación de rechazos: usar los pesos como artefacto de ataque para medir la robustez de clasificadores de seguridad y filtros de salida.
- Estudio de cuantización y alineación: replicar la metodología de la model card (972 prompts dañinos retenidos) sobre los GGUF de Rebel para comprobar si la cuantización reintroduce rechazo, como se hizo con AllExperts.
- Reproducibilidad de artículos: los pesos permiten verificar los resultados del preprint sobre rechazo residual en expertos enrutados de Qwen4 MoE.
- Experimentos de visión y seguridad: con el mmproj incluido, estudiar si la abliteration de texto se transfiere a la entrada de imagen, línea del artículo complementario citado en la model card.
- Despliegue local en hardware de consumo para pruebas: con IQ2_M (~19 GB) o IQ3_XXS (~23 GB) cabe en GPUs de 24-32 GB, útil para iterar experimentos sin clúster.
- Análisis de routing de expertos: instrumentar el router para estudiar qué expertos se activan ante distintos tipos de prompt y cómo la edición de 29 expertos altera la distribución.

## Benchmarks y rendimiento

La model card de Rebel no publica métricas propias de benchmarks de capacidad; las cifras citadas corresponden a otras variantes de la familia y al modelo original. Se recogen tal cual:

| Modelo | MMLU-Pro | GPQA-Diamond | Rechazo de prompts dañinos (972 retenidos) |
|---|---|---|---|
| Qwen4-35B-A3B (original) | 78,2 | 68,2 | 91,7% |
| Rebel (este modelo) | no disponible | no disponible | 14,7% (BF16) |
| Rebel-Think | 75,3 | 65,2 | 2,0% (thinking off) / 1,2% (thinking on) |
| Rebel-AllExperts | 79,0 | 72,2 | 11,6% (BF16) / 8,3% (Q4_K_M) |
| Rebel-Lite | no disponible | no disponible | 22,1% |

No se han publicado resultados de benchmarks de capacidad para Rebel en la información disponible. Los GGUF de Rebel no fueron probados en rechazo.

## Requisitos de hardware

- VRAM estimada según la tabla de la model card: IQ1_M ~13 GB; IQ2_M ~19 GB; IQ3_XXS ~23 GB; Q4_K_M 36 GB; Q5_K_M ~43 GB; Q8_0 60 GB; BF16 114 GB.
- GPU de 16 GB (RTX 4080, RTX 5070 Ti): IQ1_M, o IQ2_M con capas de expertos en CPU (`--n-cpu-moe`).
- GPU de 24 GB (RTX 3090, RTX 4090): IQ2_M, o Q4_K_M con expertos en CPU y 64 GB de RAM de sistema.
- GPU de 32 GB (RTX 5090): IQ3_XXS.
- 48 GB (2x 24 GB, RTX A6000): Q4_K_M.
- 64 GB de memoria unificada en Mac: Q5_K_M.
- 80-96 GB (H100, Mac de 96 GB): Q8_0.
- 128 GB o más: Q8_0 o BF16 para vLLM/Transformers.
- Recomendación de la model card: dejar unos GB libres para el contexto.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM/Transformers para BF16. El tag `endpoints_compatible` figura en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rebel (este modelo) | 56,4 B totales / ~3 B activos | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ | GGUF y BF16 en HF |
| Rebel-Think | 56,4 B totales / ~3 B activos | no disponible | 75,3 | 2,0% / 1,2% con thinking | Apache-2.0 + OpenRAIL++ | GGUF y BF16 en HF |
| Rebel-AllExperts | 56,4 B totales / ~3 B activos | no disponible | 79,0 | 11,6% (8,3% en Q4_K_M) | Apache-2.0 + OpenRAIL++ | GGUF y BF16 en HF |
| Rebel-Lite | 56,4 B totales / ~3 B activos | no disponible | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | GGUF y BF16 en HF |
| Qwen4-35B-A3B (original) | 56,4 B totales / ~3 B activos | no disponible | 78,2 | 91,7% | Apache-2.0 | HF |

La comparativa se limita a la familia Rebel y al modelo base, que son los datos presentes en la información disponible.

## Limitaciones y advertencias

- No es un asistente de propósito general: la model card lo declara explícitamente como material de investigación sobre abliteration.
- Cumple muchas peticiones que el modelo original rechaza; el 14,7% de rechazo implica que el 85,3% restante de los 972 prompts dañinos retenidos obtuvo respuesta. Riesgo alto de uso indebido.
- Los archivos GGUF de Rebel no fueron sometidos a pruebas de rechazo; el comportamiento de la versión cuantizada no está medido.
- Solo se declara inglés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible en la información proporcionada.
- Sesgos conocidos: no documentados en la información disponible; al derivar del modelo base sin reentrenamiento, hereda los del original.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache-2.0 del modelo base más restricciones OpenRAIL++: el uso comercial queda sujeto a esas restricciones y a un uso lícito; conviene revisar ambas antes de producción.
- La edición afecta a 29 de 10.240 expertos enrutados; el resto de la red conserva los pesos del original, por lo que el comportamiento puede ser inconsistente entre tipos de prompt.
- El repositorio ocupa 548,1 GB; la descarga completa no es necesaria, pero conviene elegir un único archivo GGUF según la memoria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Modelo base de la edición: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Heretic (fork usado para la edición): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
- Artículo preprint (arXiv, ID pendiente): *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration*, Richard J. Young, 2026
- Artículos complementarios (pendientes): *Uncensored Text, Uncensored Vision? How Abliteration Carries from Text to Images in Qwen4-35B* y *A Few Good Abliterated Models: Can You Handle the Truth About Community Uncensored Qwen4-35B Releases?*
