# nvidia/Nemotron-3.5-Rerank-8B-BF16

## Resumen

Nemotron-3.5-Rerank-8B-BF16 es un modelo de reranking (cross-encoder) desarrollado por NVIDIA para recuperación de información multilingüe y multimodal. Su función es recibir una consulta textual junto con un documento candidato —que puede ser texto, una imagen de página o una combinación de ambos, incluyendo gráficos, tablas e infografías— y emitir un logit que representa la relevancia del documento respecto a la consulta. Está pensado para integrarse como segunda etapa de pipelines de RAG clásicos o de RAG visual agéntico, refinando los resultados de un modelo de embeddings y mejorando la precisión final.

El modelo se construye sobre el backbone Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, al que se añade un encoder visual basado en Pixtral y se convierte la torre de lenguaje en bidireccional para el cómputo de relevancia. Cuenta con 8.381.159.424 parámetros (8,38B) y una longitud de contexto máxima de 32.768 tokens. Según la model card, alcanza resultados state-of-the-art en el leaderboard ViDoRe v3.1 Reranking a fecha de 20 de octubre de 2026.

Su relevancia actual radica en cubrir el reranking multimodal (texto e imagen) con cobertura amplia de idiomas —34 idiomas evaluados en recuperación textual y 18 en recuperación de imágenes— y en estar publicado con una licencia permisiva para uso comercial (OpenMDW-1.1), lo que lo hace directamente desplegable en sistemas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder: encoder visual basado en Pixtral + torre de lenguaje Ministral3 bidireccional |
| Parametros totales | 8.381.159.424 (8,38B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (version publicada); existe variante NVFP4 del mismo modelo |
| Idiomas soportados | Multilingue: 34 idiomas evaluados en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi) y 18 en imagen |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B bajo Apache 2.0) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que procesa conjuntamente una consulta y un documento y produce un único logit de relevancia. La arquitectura combina un encoder visual de tipo Pixtral con una torre de lenguaje Ministral3 convertida a bidireccional, de modo que la representación de la secuencia pueda atender en ambas direcciones para la tarea de ranking. La entrada admite texto, imagen RGB o una combinación de ambos; el `longest_edge` por defecto para las imágenes es de 1.120 píxeles y puede elevarse hasta 1.540.

El entrenamiento se realizó en dos etapas. En la primera, un checkpoint reranker de 8B derivado del backbone Ministral-3-8B-Instruct-2512-BF16 se entrenó sobre una mezcla de datasets solo de texto. En la segunda, el modelo inicializado desde ese checkpoint se entrenó sobre datasets de imagen y de imagen más texto combinados. La model card no detalla el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO. La salida es una lista de floats (un logit por par consulta-documento), donde valores más altos indican mayor relevancia.

## Capacidades

- Reranking de relevancia consulta-documento mediante un logit escalar por par.
- Recuperación multimodal: documentos de texto, imágenes de página o combinaciones de imagen y texto, incluyendo gráficos, tablas e infografías.
- Recuperación visual de documentos (visual-document-retrieval) integrable en pipelines de vision RAG.
- Soporte multilingüe amplio: 34 idiomas en texto y 18 en imagen, con posible cobertura adicional no evaluada.
- Integración con `sentence-transformers`, `transformers` y `vLLM`.
- Procesamiento de contexto largo de hasta 32.768 tokens por par.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso; su función es puntuar relevancia.

## Casos de uso

- Reranking en pipelines de RAG textual: tras la recuperación densa inicial, el modelo reordena los candidatos evaluando consulta y documento conjuntamente, mejorando la precisión de los fragmentos que se pasan al generador.
- RAG visual sobre documentos escaneados: para páginas con tablas, gráficos o infografías, el modelo puntúa directamente la imagen de la página frente a la consulta, evitando depender solo de OCR.
- Búsqueda semántica empresarial multilingüe: en corpus con documentos en varios de los 34 idiomas evaluados, permite reranking cruzado entre consulta y documento en distintos idiomas.
- Atención al cliente con base de conocimiento: reordena artículos y FAQ recuperados para que el sistema devuelva primero los más relevantes antes de generar la respuesta.
- Búsqueda en documentación técnica y manuales: con contexto de 32.768 tokens puede evaluar fragmentos largos o páginas completas sin truncar en exceso.
- Moderación y filtrado de resultados de búsqueda: el logit de relevancia permite aplicar umbrales para descartar candidatos poco pertinentes antes de etapas posteriores.
- Evaluación y ajuste de sistemas de recuperación: sirve como juez de relevancia para medir la calidad de un retriever o comparar configuraciones.

## Benchmarks y rendimiento

La model card indica que el modelo alcanza resultados state-of-the-art en el leaderboard ViDoRe v3.1 Reranking a fecha de 20 de octubre de 2026, pero no incluye en la información proporcionada la tabla de puntuaciones numéricas por benchmark ni comparaciones cifradas con otros modelos. No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,8 GB solo para los pesos (8,38B parámetros × 2 bytes), más overhead de activaciones y del encoder visual; en la práctica se recomienda al menos 24 GB para contexto moderado.
- Existe una variante NVFP4 del mismo modelo (Nemotron-3.5-Rerank-8B-NVFP4) que reduce el footprint de memoria y está pensada para GPUs NVIDIA con soporte de FP4.
- GPU recomendadas: A100, H100, L40S y GPUs de datacenter con suficiente memoria; en consumer, RTX 4090 (24 GB) puede alojar la versión BF16 con margen limitado, y GPUs con 16 GB requerirían cuantización.
- Cabe en consumer GPU de gama alta (RTX 4090, RTX 5090) en BF16; en GPUs de 16 GB o menos conviene usar la variante NVFP4 o cuantizaciones adicionales.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `vLLM`; la model card menciona optimización para sistemas acelerados por GPU NVIDIA con CUDA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia |
|---|---|---|---|---|
| Nemotron-3.5-Rerank-8B-BF16 | 8,38B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 |
| Nemotron-3.5-Rerank-1B-BF16 | 1B (aprox.) | no disponible | Texto + imagen | OpenMDW-1.1 |
| Nemotron-3.5-Rerank-8B-NVFP4 | 8,38B | 32.768 tokens (según variante BF16) | Texto + imagen | OpenMDW-1.1 |

Las alternativas de otros fabricantes (rerankers cross-encoder de 7-8B como bge-reranker o jina-reranker) no están documentadas en la información proporcionada, por lo que no se incluyen datos comparativos de rendimiento. No disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto; solo emite un logit de relevancia.
- Riesgo de sesgo heredado del backbone Ministral-3 y de los datasets de entrenamiento; la model card no documenta evaluaciones de sesgo.
- Posible degradación en idiomas fuera de los 34 evaluados en texto y los 18 en imagen.
- El rendimiento en imágenes depende de la resolución: el `longest_edge` por defecto es 1.120 px y el máximo 1.540 px; documentos muy densos pueden requerir ajuste.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar sus términos; el modelo base Ministral-3-8B está bajo Apache 2.0.
- No se documentan en la información disponible los datos exactos de entrenamiento, por lo que no puede evaluarse la contaminación de benchmarks.
- El modelo está optimizado para hardware NVIDIA; el rendimiento en otras plataformas no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Variante 1B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Variante 1B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-NVFP4
- Variante 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-NVFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Leaderboard ViDoRe v3.1: https://leaderboard.mteb.org/benchmark/ViDoRe(v3.1)
- Blog de NVIDIA sobre retrievers: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
