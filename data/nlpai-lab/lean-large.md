# nlpai-lab/LEAN-large

## Resumen

LEAN-large es un compresor de contexto extractivo de nivel de frase disenado para pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla el grupo nlpai-lab y se presenta en el articulo *LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training* (AAAI 2027). No es un modelo generativo: su funcion es decidir, para cada frase de los pasajes recuperados, si se conserva o se descarta antes de entregar el contexto a un lector (reader) de mayor tamano, reduciendo el numero de tokens de entrada sin reescribir el texto.

El modelo parte de un encoder ModernBERT-large (395M parametros) al que se anaden un pooling de atencion de 8 cabezas y una cabeza de decision keep/drop. Procesa cada par (pregunta, pasaje) en una sola pasada del encoder con un maximo de 512 tokens, y todas las decisiones de conservacion se derivan de esa unica pasada, lo que lo hace barato en computo frente a enfoques generativos de compresion.

Su relevancia practica esta en el coste: al eliminar frases irrelevantes del contexto recuperado, reduce la longitud de entrada del lector y, con ello, latencia y consumo de memoria en sistemas RAG. La licencia MIT y su tamano contenido permiten desplegarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large con pooling de atencion de 8 cabezas y cabeza de clasificacion keep/drop |
| Parametros totales | 394.781.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por entrada (pregunta + pasaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors; soporta bfloat16 y FlashAttention 2) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (el encoder base ModernBERT-large es Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LEAN-large es un transformer encoder basado en ModernBERT-large. Sobre la representacion del encoder se aplica un pooling de atencion de 8 cabezas que agrega la informacion a nivel de frase, y una cabeza final que emite una decision binaria keep/drop por frase. La pregunta y todas las frases de un pasaje se codifican conjuntamente en una sola pasada (hasta 512 tokens), de modo que las decisiones de todas las frases del pasaje salen de ese unico forward pass. El modelo es puramente extractivo: el contexto comprimido es un subconjunto del texto original, en el orden original.

El entrenamiento sigue la receta de LEAN-base. Primero hay un calentamiento supervisado sobre los hechos de soporte (supporting facts) de HotpotQA. Despues, la politica se optimiza con RLOO (REINFORCE leave-one-out) contra un lector congelado Llama-3.1-8B-Instruct, con la recompensa `EM + F1 - F1^2 * (frases conservadas / frases totales)`, que premia la calidad de respuesta del lector y penaliza conservar demasiado contexto. Los datos de entrenamiento provienen de HotpotQA y Natural Questions. El particionado de frases usado en el entrenamiento emplea spaCy `en_core_web_sm`, con el titulo del pasaje plegado en su primera frase con el formato `"{title}\n{sentence}"`.

## Capacidades

- Compresion extractiva de contexto a nivel de frase: conserva o descarta frases completas de los pasajes recuperados.
- Decision keep/drop por frase en una sola pasada del encoder por pasaje.
- Optimizado para question answering sobre contexto recuperado (pipeline `question-answering`).
- Integracion como etapa previa a un lector LLM en pipelines RAG.
- Soporte de bfloat16 y FlashAttention 2 para mayor throughput en GPU.
- Procesamiento por lotes de pasajes (batching).
- No genera texto, no hace tool calling, no soporta agentes ni multi-step reasoning, y no tiene capacidades multimodales ni de audio.

## Casos de uso

- Compresion previa en pipelines RAG: antes de enviar los pasajes recuperados al lector, LEAN-large elimina las frases irrelevantes, reduciendo el numero de tokens de entrada y el coste por consulta del LLM.
- Reduccion de latencia en atencion al cliente: en sistemas de QA sobre base documental, recortar el contexto permite respuestas mas rapidas con ventanas de contexto mas ajustadas.
- QA multi-hop sobre documentos: entrenado con HotpotQA, es adecuado para preguntas que requieren combinar evidencia de varios pasajes, conservando solo las frases de soporte.
- Filtrado de evidencia en busqueda documental: dado un conjunto de pasajes recuperados por un retriever, selecciona las frases que sustentan la respuesta y descarta el resto antes de la etapa de generacion.
- Despliegue en GPU de consumo: con 395M parametros cabe en tarjetas modestas, lo que permite ejecutar la compresion en el mismo nodo que el retriever sin GPU de datacenter.
- Procesamiento por lotes offline: precomputar contextos comprimidos para un corpus de preguntas frecuentes y reutilizarlos, aprovechando el batching y FlashAttention 2.
- Control de coste en produccion: al reducir tokens de entrada al lector, disminuye el gasto de inferencia en despliegues con APIs de LLM facturadas por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de LEAN-large en la informacion disponible. La model card indica que los resultados del articulo se reportan con LEAN-base y remite a su model card para la comparacion con compresores de referencia. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de tasas de compresion o latencia para esta variante.

## Requisitos de hardware

- VRAM estimada: en torno a 0,8 GB en bfloat16 (395M parametros) y aproximadamente 1,6 GB en float32; el repo ocupa 1,6 GB.
- GPU recomendadas: cualquier GPU con soporte de FlashAttention 2 para maximo throughput (A100, H100, L40S); tambien funciona en RTX 4090, RTX 3090 y tarjetas de gama media.
- Cabe en GPU de consumo: si, con margen amplio; incluso en GPUs con 8 GB de VRAM.
- Opciones de despliegue: la clase `SentenceCompressor` vive en el repositorio GitHub de LEAN, no en `transformers`; se carga con `SentenceCompressor.from_checkpoint(path, torch_dtype=torch.bfloat16, attn_implementation="flash_attention_2")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card recomienda batching de pasajes para mejorar throughput.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de LEAN-large ni de sus alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. La model card menciona que LEAN-base se compara con siete compresores de referencia en 2WikiMultihopQA, pero no se incluyen sus nombres ni sus cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LEAN-large | 394,8M | 512 tokens por (pregunta, pasaje) | MIT | Hugging Face |
| LEAN-base | no disponible | no disponible | no disponible | Hugging Face |
| Compresores de referencia (7) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles, por lo que su uso en castellano no esta validado.
- Compresion extractiva: no reescribe ni resume; si la evidencia relevante esta repartida dentro de frases largas, la decision a nivel de frase puede descartar informacion util.
- Dependencia del lector: la politica se optimizo contra Llama-3.1-8B-Instruct; el comportamiento puede degradarse con lectores de distinta familia o tamano.
- Limite de 512 tokens por par (pregunta, pasaje): los pasajes mas largos deben truncarse o dividirse.
- Dependencia de codigo externo: requiere el repositorio GitHub de LEAN para cargar el modelo; no es compatible de forma nativa con `transformers`.
- Riesgo de descartar evidencia: al ser un clasificador binario por frase, puede eliminar frases de soporte en preguntas ambiguas o multi-hop complejas.
- Sin datos publicados de benchmarks para esta variante: las cifras del articulo corresponden a LEAN-base.
- Licencia MIT: permite uso comercial, pero el encoder base ModernBERT-large se distribuye bajo Apache 2.0, cuyos terminos deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nlpai-lab/LEAN-large
- Modelo base LEAN-base: https://huggingface.co/nlpai-lab/LEAN-base
- Repositorio GitHub: https://github.com/dltmddbs100/LEAN
- Articulo (arXiv): https://arxiv.org/abs/2612.03679
- Conferencia AAAI 2027: https://aaai.org/conference/aaai/aaai-27/
- Encoder base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia: https://github.com/dltmddbs100/LEAN/blob/main/LICENSE
