# veripazari/Kumru-2B-Base

## Resumen

Kumru-2B-Base es un modelo de lenguaje de 2.375 millones de parámetros desarrollado originalmente por VNGRS (vngrs-ai) y archivado en este repositorio por VeriPazarı. Se trata de la versión base (solo preentrenada, sin ajuste por instrucciones) de la familia Kumru LLM, diseñada específicamente para el turco desde cero. El modelo emplea una arquitectura transformer de tipo Mistral, con licencia Apache 2.0 y un tokenizador BPE nativo de 50.176 tokens optimizado para turco.

El modelo se preentrenó sobre un corpus limpio y deduplicado de 500 GB durante 300.000 millones de tokens, e incluye una plantilla de chat y soporte para código y matemáticas en su tokenizador. Su contexto nativo es de 8.192 tokens. La versión instruct del mismo modelo está disponible por separado en el repositorio vngrs-ai/Kumru-2B.

La relevancia de este modelo radica en su enfoque monolingüe: al usar un tokenizador nativo de turco, consume entre un 38 % y un 98 % menos tokens que modelos multilingües de mayor tamaño para representar el mismo texto, lo que reduce costes y latencia en producción. Según la model card, supera en el benchmark turco Cetvel a modelos mucho mayores como LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B en tareas de matices lingüísticos del turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (tipo Mistral, según tags del repo) |
| Parámetros totales | 2.375.138.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantización | No disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 2.375 millones de parámetros con arquitectura compatible con Mistral (así etiquetado en el repositorio). Se preentrenó desde cero sobre un corpus de 500 GB limpio y deduplicado, consumiendo 300.000 millones de tokens. Posteriormente se aplicó un ajuste supervisado (SFT) sobre 1 millón de ejemplos, aunque esta versión Base solo conserva el preentrenamiento y no el ajuste por instrucciones. No se documenta en la información disponible el uso de RLHF o DPO.

La innovación técnica principal es el tokenizador: un BPE moderno con vocabulario de 50.176 tokens, regex de pre-tokenización y plantilla de chat, desarrollado específicamente para turco. Según la model card, otros modelos open source gastan entre un 38 % y un 98 % más tokens que Kumru para representar los mismos textos, pese a tener vocabularios mayores. Esto implica que, aunque el contexto nativo es de 8.192 tokens, su longitud efectiva equivale a entre 1.128 y 1.618 tokens de modelos multilingües comparables, lo que se traduce en menor coste y mayor velocidad.

## Capacidades

- Generación de texto en turco con cobertura de matices lingüísticos propios del idioma (corrección gramatical, resumen de textos).
- Soporte de código y matemáticas a través del tokenizador nativo (la model card menciona que el tokenizador soporta code, math y chat template).
- Plantilla de chat incluida en el tokenizador, lo que facilita el formateo de conversaciones multi-turno.
- Capacidad de completar texto libre (la model card incluye un ejemplo de completion a partir de "Efes antik kenti").
- Al ser una versión Base (solo preentrenada), no está optimizada para seguir instrucciones ni para tool calling; esas capacidades corresponden a la versión instruct.
- Capacidades multilingües: no disponibles; el modelo está diseñado y entrenado únicamente para turco.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Generación de texto en turco para medios y editoriales: el modelo puede completar y redactar borradores en turco con un tokenizador nativo que reduce el coste por token entre un 38 % y un 98 % frente a modelos multilingües, lo que abarata la generación a gran escala.
- Corrección gramatical y de estilo: según la model card, el modelo destaca en tareas de corrección de errores gramaticales del turco, por lo que puede integrarse en herramientas de revisión de textos para hablantes nativos y no nativos.
- Resumen automático de documentos en turco: la model card indica un rendimiento destacado en summarization; útil para resumir noticias, informes o actas con contexto de hasta 8.192 tokens.
- Punto de partida para fine-tuning especializado: al ser una versión Base con licencia Apache 2.0, sirve como base para ajustar modelos instruct, clasificadores o asistentes de dominio específico en turco sin restricciones comerciales.
- Búsqueda semántica y representación de texto en turco: la eficiencia del tokenizador permite indexar y procesar grandes volúmenes de texto turco con menor coste computacional en pipelines de NLP.
- Investigación en lingüística computacional del turco: el modelo y su tokenizador nativo permiten estudiar el impacto de la tokenización específica de idioma en el rendimiento y el coste, comparándolo con modelos multilingües.
- Generación de contenido conversacional en turco (con la plantilla de chat incluida): aunque la versión Base no está ajustada por instrucciones, la plantilla permite experimentar con diálogos multi-turno antes de aplicar SFT.

## Benchmarks y rendimiento

La model card menciona que tanto Kumru-7B como Kumru-2B se evalúan en el benchmark Cetvel y que Kumru supera a LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B en tareas de matices del turco. Sin embargo, los resultados numéricos concretos se presentan únicamente en imágenes incrustadas en la model card, no como texto, por lo que no se dispone de cifras verificables en la información proporcionada.

| Benchmark | Resultado |
|---|---|
| Cetvel | Resultados solo en imagen; cifras no disponibles en texto |

No se han publicado resultados numéricos de benchmarks en formato texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 9,5 GB (2.375 M parámetros × 4 bytes).
- VRAM estimada en fp16/bf16: aproximadamente 4,8 GB, coincidiendo con el tamaño del repo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2,4 GB; en 4 bits: aproximadamente 1,2 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para fp32 se recomienda una GPU con 12 GB o más (RTX 4070, A10, etc.).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más en fp16, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el repo incluye el tag), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kumru-2B-Base | 2.375 M | 8.192 | Turco | Apache 2.0 | Tokenizador nativo de turco, base preentrenada |
| Kumru-2B (instruct) | 2.375 M | 8.192 | Turco | Apache 2.0 | Versión ajustada por instrucciones del mismo modelo |
| LLaMA-3.3-70B | 70.000 M | No disponible | Multilingüe | Llama 3.3 Community License | Superado por Kumru en Cetvel según la model card |
| Gemma-3-27B | 27.000 M | No disponible | Multilingüe | Gemma Terms of Use | Superado por Kumru en Cetvel según la model card |
| Qwen-2-72B | 72.000 M | No disponible | Multilingüe | Apache 2.0 (según versión) | Superado por Kumru en Cetvel según la model card |
| Aya-32B | 32.000 M | No disponible | Multilingüe | No disponible | Superado por Kumru en Cetvel según la model card |

La comparativa se basa en las afirmaciones de la model card; no se dispone de cifras numéricas para contrastar. Los modelos multilingües citados tienen muchos más parámetros, pero peor eficiencia de tokenización en turco.

## Limitaciones y advertencias

- Es una versión Base (solo preentrenada): no está ajustada por instrucciones, por lo que no sigue órdenes de forma fiable ni es adecuada para uso conversacional directo sin fine-tuning.
- Modelo monolingüe: solo soporta turco; su uso en otros idiomas producirá resultados deficientes.
- Riesgo de alucinación: como todo modelo de lenguaje preentrenado, puede generar información falsa o inventada, especialmente en dominios especializados.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al entrenarse sobre un corpus web puede heredar sesgos presentes en esos datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del corpus de entrenamiento (vngrs-ai/vngrs-web-corpus) por posibles restricciones adicionales.
- Contexto limitado a 8.192 tokens nativos; aunque la eficiencia del tokenizador amplía su alcance efectivo, no es adecuado para documentos muy largos sin técnicas de recuperación.
- Repositorio archivado por VeriPazarı: el mantenimiento y las actualizaciones dependen del repositorio original de vngrs-ai; este fork tiene 0 descargas y 0 likes, lo que indica escasa validación comunitaria.
- No se documentan variantes cuantizadas ni formatos GGUF, lo que limita el despliegue en entornos de bajos recursos sin conversión manual.

## Enlaces

- Repositorio Hugging Face (archivo): https://huggingface.co/veripazari/Kumru-2B-Base
- Repositorio original: https://huggingface.co/vngrs/Kumru-2B-Base
- Versión instruct: https://huggingface.co/vngrs-ai/Kumru-2B
- Demo del modelo 7B: https://kumru.ai/
- Plataforma VeriPazarı: https://veripazari.com.tr
- Dataset de entrenamiento: https://huggingface.co/datasets/vngrs-ai/vngrs-web-corpus
