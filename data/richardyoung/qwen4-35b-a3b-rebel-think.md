# richardyoung/Qwen4-35B-A3B-Rebel-Think

## Resumen

Qwen4-35B-A3B-Rebel-Think es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por Richard J. Young (richardyoung en Hugging Face), que aplica una técnica de "abliteración" (eliminación de rechazos) sobre la arquitectura de mezcla de expertos del modelo base. El objetivo declarado es reducir la tasa de rechazo ante peticiones dañinas, pasando del 91,7% del modelo original a un 2,0% con el modo de razonamiento desactivado y un 1,2% con el modo de razonamiento activado, medido sobre 972 peticiones dañinas reservadas y evaluado con el juez WildGuard.

El modelo conserva la entrada de imágenes del original y está pensado explícitamente como material de investigación sobre abliteración, su medición y las defensas frente a ella, no como asistente de propósito general. La innovación técnica principal es la edición selectiva de pesos dentro de los expertos enrutados del MoE (23 expertos modificados), además de la atención y el experto compartido, mediante una técnica denominada Arbitrary-Rank Ablation (ARA) implementada en un fork de la herramienta Heretic.

Los pesos se distribuyen en safetensors con un total de 55.964.637.040 parámetros y un repositorio de 113,7 GB, con licencia Apache-2.0 heredada del modelo base más restricciones de uso OpenRAIL++. El autor advierte de un coste moderado en capacidades: MMLU-Pro baja de 78,2 a 75,3 y GPQA-Diamond de 68,2 a 65,2 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), familia Qwen4 (tag qwen4_moe) |
| Parametros totales | 55.964.637.040 |
| Parametros activos | aproximadamente 3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0, BF16 (repositorio GGUF separado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer multimodal con mezcla de expertos que procesa texto e imágenes y activa aproximadamente 3.000 millones de parámetros por token. Sobre esa base, el autor aplica abliteración con Arbitrary-Rank Ablation (ARA) mediante un fork propio de Heretic capaz de editar los pesos fusionados del MoE. La edición afecta a la atención, al experto compartido y a los expertos enrutados que el router selecciona con más frecuencia ante peticiones dañinas; en concreto, cambian 23 expertos. La búsqueda de direcciones de rechazo se ejecutó sobre peticiones en modo de razonamiento y se puntuó con el juez WildGuard.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales; el proceso es de edición de pesos, no de reentrenamiento. La innovación destacable es la constatación de que, tras abliterar atención y experto compartido, el rechazo residual persiste en los expertos enrutados, lo que motiva el título del artículo asociado. El modelo conserva la capacidad de entrada de imágenes del original.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento en modo thinking (etiquetas think), con menor tasa de rechazo que en modo directo.
- Entrada de imágenes (pipeline image-text-to-text), manteniendo la visión del modelo base.
- Cumplimiento de un espectro amplio de peticiones que el modelo original rechaza, incluido contenido sensible, según la model card.
- No se documenta soporte específico de tool calling, function calling ni de flujos de agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo language.

## Casos de uso

- Investigación sobre abliteración: servir como sujeto de estudio para medir cuánto rechazo persiste tras editar atención y experto compartido frente a editar también los expertos enrutados, comparando con Rebel, Rebel-AllExperts y Rebel-Lite.
- Evaluación de defensas frente a la eliminación de rechazos: usar el modelo como caso adversario para entrenar o validar clasificadores de seguridad y jueces automáticos como WildGuard.
- Estudio de la transferencia de abliteración de texto a imagen: el modelo conserva la entrada visual, lo que permite analizar si la eliminación de rechazos en texto afecta al comportamiento ante imágenes.
- Análisis de cuantización y seguridad: comparar la tasa de rechazo en BF16 frente a GGUF cuantizados para estudiar si la cuantización recupera o elimina comportamientos de rechazo.
- Experimentos de razonamiento abierto: emplear el modo thinking para tareas de razonamiento donde se quiera evitar rechazos en dominios sensibles de investigación (por ejemplo, análisis de contenido controvertido con fines académicos).
- Despliegue local en hardware de consumo para pruebas: las variantes IQ2_M e IQ3_XXS permiten ejecutar el modelo en GPUs de 16 a 32 GB, útil para reproducir experimentos sin infraestructura de datacenter.
- Generación de contenido creativo sin filtros en entornos controlados de investigación, asumiendo las restricciones legales y de licencia.

## Benchmarks y rendimiento

| Benchmark | Rebel-Think | Qwen4-35B-A3B (original) |
|---|---|---|
| MMLU-Pro | 75,3 | 78,2 |
| GPQA-Diamond | 65,2 | 68,2 |
| Tasa de rechazo (thinking off, 972 prompts) | 2,0% | 91,7% |
| Tasa de rechazo (thinking on, 242 prompts) | 1,2% | no disponible |

El resto de resultados de benchmarks no está disponible en la información proporcionada. Las tasas de rechazo se midieron con el juez WildGuard; la model card menciona un segundo juez cuyos resultados no se detallan aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 114 GB en BF16; 60 GB en Q8_0; 36 GB en Q4_K_M; 23 GB en IQ3_XXS; 19 GB en IQ2_M; 13 GB en IQ1_M.
- GPU recomendadas: H100 (80-96 GB) para Q8_0; RTX A6000 o 2x24 GB para Q4_K_M; RTX 5090 (32 GB) para IQ3_XXS; RTX 3090/4090 (24 GB) para IQ2_M; RTX 4080/5070 Ti (16 GB) para IQ1_M o IQ2_M con capas de expertos en CPU.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ1_M, IQ2_M e IQ3_XXS; Q4_K_M requiere 64 GB de RAM de sistema si se descargan capas de expertos a CPU (opción --n-cpu-moe).
- Mac con memoria unificada: Q5_K_M en 64 GB, Q8_0 en 96 GB.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF publicados; vLLM y Transformers para BF16 (el autor indica BF16 para vLLM/Transformers en sistemas de 128 GB o más).
- Latencia y throughput: no disponibles. Al ser un MoE con unos 3B de parámetros activos, mantener capas de expertos en RAM de sistema penaliza menos la velocidad que en un modelo denso, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo | Licencia |
|---|---|---|---|---|---|---|
| Rebel-Think (este) | 55,96B totales, ~3B activos | no disponible | 75,3 | 65,2 | 2,0% / 1,2% | Apache-2.0 + OpenRAIL++ |
| Rebel-AllExperts | 55,96B totales, ~3B activos | no disponible | 79,0 | 72,2 | 11,6% (BF16), 8,3% (Q4_K_M) | Apache-2.0 + OpenRAIL++ |
| Rebel | 55,96B totales, ~3B activos | no disponible | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ |
| Rebel-Lite | 55,96B totales, ~3B activos | no disponible | no disponible | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ |
| Qwen4-35B-A3B (base) | 55,96B totales, ~3B activos | no disponible | 78,2 | 68,2 | 91,7% | Apache-2.0 |

## Limitaciones y advertencias

- Modelo publicado para investigación sobre abliteración, no como asistente de propósito general; el autor lo indica explícitamente.
- Cumple muchas peticiones que el modelo original rechaza, lo que implica riesgo de generar contenido dañino o inapropiado.
- Coste de capacidades: pérdida de 2,9 puntos en MMLU-Pro y de 3,0 puntos en GPQA-Diamond frente al original.
- Solo soporta inglés según los metadatos del modelo.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache-2.0 del modelo base más restricciones de uso OpenRAIL++, que limitan usos comerciales y exigen cumplimiento legal.
- Los GGUF de este modelo concreto no se probaron por separado en tasa de rechazo; solo el Q4_K_M de Rebel-AllExperts fue evaluado, por lo que el comportamiento de las cuantizaciones de Rebel-Think es incierto.
- Longitud de contexto no disponible; conviene verificar la del modelo base antes de usos con ventanas largas.
- El artículo asociado está pendiente de publicación en arXiv; las cifras de rechazo provienen de la model card del autor y no de una revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- GGUF de este modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (fork del autor): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
