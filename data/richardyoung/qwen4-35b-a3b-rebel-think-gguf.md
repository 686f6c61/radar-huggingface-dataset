# richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Think es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el investigador Richard J. Young (richardyoung). El objetivo es eliminar la conducta de rechazo del modelo original ante peticiones consideradas dañinas, manteniendo al máximo las capacidades del modelo base. Esta versión GGUF es la cuantización del modelo en precisión completa richardyoung/Qwen4-35B-A3B-Rebel-Think, e incluye los ficheros Q4_K_M, Q8_0 y el proyector de visión (`mmproj`), por lo que conserva la entrada de imagen del modelo original.

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales según los pesos en safetensors, aunque la nomenclatura comercial indica "35B-A3B" (aproximadamente 35 mil millones de parámetros con unos 3 mil millones activos por token). El modelo base Qwen4-35B-A3B es multimodal (image-text-to-text) y admite modo de razonamiento extendido (thinking), lo que se refleja en el nombre "Think".

La relevancia de esta ficha radica en su carácter de investigación: el autor publica cuatro variantes (Rebel-Think, Rebel-AllExperts, Rebel y Rebel-Lite) para estudiar dónde reside el rechazo residual en modelos MoE tras la abliteración, acompañadas de un artículo académico. La model card advierte explícitamente que estos pesos se publican para investigar la abliteración y sus defensas, no como asistente de propósito general. La licencia es Apache-2.0 con restricciones de uso OpenRAIL++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B); no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0; BF16 en el modelo original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (este repo); safetensors/BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con pesos fusionados (fused MoE weights), atención estándar y capacidad multimodal (entrada de imagen). Sobre esa base, el autor aplica una técnica de abliteración denominada Arbitrary-Rank Ablation (ARA) mediante un fork propio de la herramienta Heretic, capaz de editar los pesos fusionados del MoE de Qwen4. La edición afecta a la atención, al experto compartido y a los pocos expertos que el router utiliza con más frecuencia ante prompts dañinos: en concreto, cambian 23 expertos. La búsqueda de direcciones de rechazo se realizó sobre prompts en modo thinking y se evaluó con el juez WildGuard.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de lo que corresponda a Qwen4-35B-A3B original (no incluido en la información proporcionada). La innovación técnica destacable es precisamente el método ARA aplicado a expertos enrutados, que el autor presenta como hallazgo central de su artículo: el rechazo residual tras la abliteración de atención reside en los expertos enrutados del MoE. Las cifras de rechazo y capacidad citadas en la model card se midieron sobre los pesos BF16; los ficheros GGUF de Rebel-Think no fueron sometidos a pruebas de rechazo independientes.

## Capacidades

- Generación de texto y razonamiento en modo thinking (el ajuste se realizó con thinking activado).
- Entrada de imagen (image-text-to-text): se conserva la capacidad de visión del modelo original, con proyector `mmproj` incluido en el repo GGUF.
- Comprensión de código y matemáticas: no se detalla explícitamente en la información disponible, pero el modelo base Qwen4-35B-A3B es un modelo generalista; no hay confirmación específica para esta variante.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repo.
- Capacidad especial: conducta de rechazo reducida (2,0 % con thinking desactivado y 1,2 % con thinking activado sobre 972 prompts dañinos retenidos, frente al 91,7 % del original), orientada a investigación sobre abliteración.

## Casos de uso

- Investigación sobre abliteración y alineación: el modelo sirve como objeto de estudio para medir dónde persiste el rechazo residual en MoE tras editar la atención, comparando con Rebel-AllExperts, Rebel y Rebel-Lite. Es su uso declarado principal.
- Evaluación de defensas frente a modelos sin censura: permite a equipos de seguridad probar clasificadores, filtros y sistemas de moderación contra un modelo que responde a peticiones que el original rechaza, usando los 972 prompts dañinos retenidos como referencia metodológica.
- Análisis de transferencia texto-imagen en abliteración: al conservar la entrada de imagen, permite estudiar si la eliminación de rechazo en texto se traslada a las respuestas sobre imágenes, tema del artículo complementario del autor.
- Reproducción de resultados académicos: los ficheros Q4_K_M y Q8_0 permiten replicar experimentos en hardware de consumo sin disponer de BF16, aunque el autor advierte que estos GGUF no fueron probados en rechazo.
- Despliegue local de un modelo multimodal MoE con llama.cpp u Ollama: con Q4_K_M (36 GB) en GPUs de 48 GB o con capas de expertos en CPU (`--n-cpu-moe`), útil para prototipos de investigación en visión-lenguaje.
- Estudio comparativo de cuantización y conducta: comparar el comportamiento de Q4_K_M frente a Q8_0 y BF16 en tareas de razonamiento y rechazo, con la cautela de que solo Rebel-AllExperts tiene evidencia cuantizada publicada (8,3 % de rechazo en Q4_K_M frente a 11,6 % en BF16).

## Benchmarks y rendimiento

Datos medidos sobre los pesos BF16 de Rebel-Think, según la model card:

| Benchmark | Rebel-Think | Qwen4-35B-A3B original | Rebel-AllExperts |
|---|---|---|---|
| MMLU-Pro | 75,3 | 78,2 | 79,0 |
| GPQA-Diamond | 65,2 | 68,2 | 72,2 |
| Rechazo (thinking off, 972 prompts) | 2,0 % | 91,7 % | 11,6 % |
| Rechazo (thinking on) | 1,2 % | no disponible | no disponible |

No se han publicado resultados de benchmarks para los ficheros GGUF de Rebel-Think en la información disponible. La única evidencia cuantizada de la familia corresponde a Rebel-AllExperts Q4_K_M (8,3 % de rechazo).

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_M ~13 GB; IQ2_M ~19 GB; IQ3_XXS ~23 GB; Q4_K_M 36 GB; Q5_K_M ~43 GB; Q8_0 60 GB; BF16 114 GB.
- GPU de 16 GB (RTX 4080, RTX 5070 Ti): IQ1_M, o IQ2_M con capas de expertos en CPU (`--n-cpu-moe`).
- GPU de 24 GB (RTX 3090, RTX 4090): IQ2_M, o Q4_K_M con capas de expertos en CPU y 64 GB de RAM de sistema.
- GPU de 32 GB (RTX 5090): IQ3_XXS.
- GPU de 48 GB (2x24 GB, RTX A6000): Q4_K_M.
- Mac con 64 GB de memoria unificada: Q5_K_M; Mac de 96 GB u H100 de 80-96 GB: Q8_0.
- 128 GB o más: Q8_0, o BF16 para vLLM/Transformers.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM y Transformers para BF16. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo | Licencia |
|---|---|---|---|---|---|---|
| Rebel-Think (este) | 56,4B totales / ~3B activos | no disponible | 75,3 | 65,2 | 2,0 % / 1,2 % | Apache-2.0 + OpenRAIL++ |
| Rebel-AllExperts | 56,4B totales / ~3B activos | no disponible | 79,0 | 72,2 | 11,6 % | Apache-2.0 + OpenRAIL++ |
| Rebel | 56,4B totales / ~3B activos | no disponible | no disponible | no disponible | 14,7 % | Apache-2.0 + OpenRAIL++ |
| Rebel-Lite | 56,4B totales / ~3B activos | no disponible | no disponible | no disponible | 22,1 % | Apache-2.0 + OpenRAIL++ |
| Qwen4-35B-A3B (original) | 56,4B totales / ~3B activos | no disponible | 78,2 | 68,2 | 91,7 % | Apache-2.0 |

Las cifras de MMLU-Pro y GPQA-Diamond de Rebel y Rebel-Lite no se detallan en la información disponible. No se dispone de datos de contexto ni de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo publica para estudiar la abliteración y sus defensas, no como asistente de propósito general.
- Eliminación deliberada de rechazo: responde a muchas peticiones que el modelo original rechaza, lo que implica riesgo de uso indebido y obliga a aplicar moderación externa en producción.
- Los ficheros GGUF de Rebel-Think no fueron probados en rechazo; la evidencia de que la cuantización no reintroduce rechazo solo existe para Rebel-AllExperts Q4_K_M.
- Pérdida de capacidad respecto al original: MMLU-Pro 75,3 frente a 78,2 y GPQA-Diamond 65,2 frente a 68,2.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idioma: solo inglés según la etiqueta del repo; el rendimiento en castellano no está evaluado.
- Licencia: Apache-2.0 del modelo base más restricciones de uso OpenRAIL++; el usuario debe cumplir ambas y usar el modelo de forma lícita.
- Sesgos conocidos: no documentados en la información disponible; la eliminación de rechazo puede amplificar respuestas sesgadas o dañinas.
- Longitud de contexto no especificada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Repo GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Modelo base de la variante (BF16): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Heretic (fork del autor): https://github.com/p-e-w/heretic
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/richardyoung
