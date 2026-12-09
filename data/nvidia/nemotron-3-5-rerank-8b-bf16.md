# nvidia/Nemotron-3.5-Rerank-8B-BF16

## Resumen

Nemotron-3.5-Rerank-8B-BF16 es un modelo de reranking (cross-encoder) desarrollado por NVIDIA para recuperación de información multilingüe y multimodal, orientado a sistemas de generación aumentada por recuperación (RAG). A diferencia de un modelo generativo, recibe un par consulta-documento y emite un único logit de relevancia: cuanto mayor es el valor, más pertinente es el documento para la consulta. El documento puede ser texto plano, una imagen de página (gráficos, tablas, infografías) o una combinación de ambos, lo que lo habilita para pipelines de *vision RAG* tanto clásicos como agénticos.

El modelo parte del backbone Mistral Ministral-3-8B-Instruct-2512-BF16 (8.381.159.424 parámetros según los pesos en safetensors, 8,38B reportados por el autor) y añade un codificador visual basado en Pixtral junto con una torre lingüística Ministral3 convertida en bidireccional. Soporta hasta 32.768 tokens de contexto y fue evaluado en 34 idiomas para texto y 18 para imagen.

Su relevancia actual radica en que encabeza la clasificación ViDoRe v3.1 Reranking (a fecha de 20 de octubre de 2026) y se distribuye con licencia OpenMDW-1.1 que permite uso comercial, en formatos BF16 y NVFP4 y con soporte declarado para vLLM y sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder; codificador visual Pixtral + torre lingüística Ministral3 bidireccional |
| Parametros totales | 8.381.159.424 (8,38B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (esta variante); NVFP4 (variante separada del mismo modelo) |
| Idiomas soportados | Multilingüe; 34 idiomas evaluados en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi) y 18 en imagen |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B-Instruct bajo Apache 2.0) |
| Formato de pesos | safetensors (BF16); variante NVFP4 disponible por separado |

## Arquitectura y entrenamiento

El modelo es un cross-encoder multimodal. La entrada es un par (consulta de texto, documento) donde el documento puede ser texto, imagen RGB o ambos; la salida es un vector unidimensional de logits de relevancia. La arquitectura combina un codificador visual de tipo Pixtral con una torre de lenguaje Ministral3 configurada como bidireccional, lo que permite que cada token atienda al conjunto completo de la secuencia consulta-documento en lugar de generar de forma autorregresiva. La resolución de imagen por defecto es `longest_edge` de 1.120 píxeles, ampliable a 1.540.

El entrenamiento se realizó en dos etapas: primero se entrenó un checkpoint reranker de 8B derivado del backbone Ministral-3-8B-Instruct-2512-BF16 sobre una mezcla de conjuntos de datos solo de texto; después, partiendo de ese checkpoint, se entrenó sobre datos de imagen y de imagen-texto combinados. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles en la información proporcionada.

## Capacidades

- Puntuación de relevancia consulta-documento mediante un logit escalar (mayor valor, mayor relevancia).
- Reranking de texto multilingüe en 34 idiomas evaluados.
- Reranking multimodal: documentos con imágenes de página, gráficos, tablas e infografías.
- Recuperación visual de documentos (visual-document-retrieval) en 18 idiomas evaluados.
- Integración en pipelines RAG clásicos y agénticos de tipo vision RAG.
- Compatibilidad con sentence-transformers, transformers y vLLM.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso por sí mismo; su función es puntuar y reordenar candidatos.
- Capacidad de procesar pares individuales consulta-documento; el batching y la orquestación recaen en el sistema anfitrión.

## Casos de uso

- Reranking en pipelines RAG de texto: tras una recuperación densa inicial, el modelo reordena los candidatos y eleva la precisión de los fragmentos que se pasan al generador, aprovechando su ventana de 32.768 tokens para documentos largos.
- Vision RAG sobre documentos escaneados: permite puntuar páginas con tablas, gráficos o infografías frente a una consulta, algo que un reranker solo de texto no puede hacer.
- Búsqueda semántica empresarial multilingüe: cubre 34 idiomas en texto, útil para bases documentales con contenido en español, árabe, hindi, japonés o suajili entre otros.
- Atención al cliente con base de conocimiento: reordena artículos y capturas de pantalla de producto para que el agente generativo reciba el contexto más relevante.
- Recuperación en investigación académica: clasifica figuras, tablas y texto de artículos científicos según su relevancia para una pregunta concreta.
- Filtrado de candidatos en motores de búsqueda internos: reduce el ruido de la primera etapa de recuperación antes de la respuesta final, mejorando la precisión global del sistema.
- Moderación y triaje documental: puntúa la pertinencia de documentos frente a criterios textuales en flujos de revisión automatizada.

## Benchmarks y rendimiento

La model card indica que el modelo alcanza resultados state-of-the-art en la clasificación ViDoRe v3.1 Reranking (a 20 de octubre de 2026). No se han publicado en la información disponible las puntuaciones numéricas desglosadas por benchmark (MMLU, HumanEval, GSM8K u otros), por lo que no se presentan cifras concretas.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 16,8 GB solo para los pesos (tamaño del repo), más overhead de activaciones y del codificador visual; se recomienda al menos 24 GB para inferencia cómoda.
- La variante NVFP4 reduce sustancialmente el peso en memoria y está pensada para GPUs con soporte de FP4.
- GPU recomendadas: A100, H100 y GPUs de la familia RTX con memoria suficiente; el fabricante declara optimización para sistemas acelerados por NVIDIA (CUDA).
- En GPUs de consumo, una RTX 4090 (24 GB) o superior puede alojar la variante BF16; la NVFP4 facilita el despliegue en GPUs con menos memoria.
- Opciones de despliegue: sentence-transformers, transformers y vLLM; también está etiquetado para Azure.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-8B-BF16 | 8,38B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 (uso comercial) | Hugging Face, variantes BF16 y NVFP4 |
| Nemotron-3.5-Rerank-1B-BF16 | 1B (aprox.) | no disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face, variantes BF16 y NVFP4 |
| Rerankers de texto de la familia BGE / Cohere | no disponible | no disponible | Solo texto | variable | Hugging Face / API |

La comparación con alternativas de terceros no puede completarse con datos verificados en la información disponible; los datos de la familia Nemotron 3.5 Rerank provienen de la propia model card.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto; solo emite logits de relevancia.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos o negativos en la puntuación de relevancia, especialmente con documentos ambiguos o muy largos.
- La evaluación multimodal cubre 18 idiomas frente a 34 en texto; el rendimiento fuera de esos conjuntos no está garantizado.
- El contexto máximo es de 32.768 tokens; documentos más largos deben truncarse o dividirse.
- La resolución de imagen por defecto es de 1.120 píxeles de lado mayor, ampliable a 1.540; imágenes de mayor resolución pueden degradar la calidad o requerir preprocesado.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar sus términos completos; el modelo base Ministral-3-8B-Instruct está bajo Apache 2.0.
- El fabricante declara optimización para hardware NVIDIA; el rendimiento en otras plataformas no está documentado.
- No se han publicado en la información disponible datos sobre sesgos, composición del dataset de entrenamiento ni auditorías de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Variante 1B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Variante 1B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-NVFP4
- Variante 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-NVFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Blog de NVIDIA sobre retrieval: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Informe técnico (arXiv): https://arxiv.org/abs/2612.02850
- Leaderboard ViDoRe v3.1: https://leaderboard.mteb.org/benchmark/ViDoRe(v3.1)
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
