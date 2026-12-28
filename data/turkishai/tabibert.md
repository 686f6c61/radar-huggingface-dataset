# turkishai/TabiBERT

## Resumen
TabiBERT es un modelo de lenguaje de tipo encoder-only basado en la arquitectura ModernBERT, desarrollado por TABILAB (Universidad del Bósforo) con el apoyo de VNGRS. Está preentrenado desde cero sobre un corpus de 1 billón de tokens que incluye turco, inglés, código y matemáticas, con una ventana de contexto nativa de 8.192 tokens.

El modelo resuelve tareas de comprensión de lenguaje natural en turco (clasificación, QA, NLI, recuperación de información, búsqueda semántica) y representa uno de los primeros encoders de gran escala específicamente diseñados para turco con soporte de contexto largo. Su relevancia radica en que la mayoría de los modelos BERT para turco están limitados a 512 tokens, mientras que TabiBERT amplía ese contexto hasta 8.192 tokens gracias a innovaciones de ModernBERT como RoPE y atención local-global alternada.

Con aproximadamente 149,5 millones de parámetros, TabiBERT se posiciona en el rango de ModernBERT-base (~149M) y es adecuado para despliegue en hardware de consumo. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder-only, basada en BERT) |
| Parametros totales | 149.507.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión nativa) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
TabiBERT emplea una arquitectura ModernBERT de tipo encoder-only (estilo BERT) con aproximadamente 149,5 millones de parámetros. Hereda las mejoras clave de ModernBERT: Rotary Positional Embeddings (RoPE) para soporte de contexto largo, atención local-global alternada para eficiencia en entradas extensas, y mecanismos de unpadding y Flash Attention para inferencia eficiente. La longitud de contexto nativa alcanza los 8.192 tokens.

El modelo fue preentrenado desde cero sobre 1 billón de tokens de un corpus diverso que incluye turco, inglés, código y matemáticas. Los datasets citados son HuggingFaceFW/fineweb-2 y selimfirat/bilkent-turkish-writings-dataset. No se dispone de información sobre si se aplicó RLHF, DPO u otras técnicas de alineación. El objetivo de entrenamiento es masked language modeling (MLM), lo que permite usar el pipeline `fill-mask`.

## Capacidades
- Generación de texto mediante rellenado de huecos (masked language modeling, pipeline `fill-mask`).
- Comprensión de texto en turco e inglés: clasificación de secuencias, inferencia de lenguaje natural (NLI), respuesta a preguntas extractiva y recuperación de información.
- Procesamiento de contexto largo de hasta 8.192 tokens, adecuado para documentos extensos, clasificación de documentos y búsqueda semántica sobre pasajes largos.
- Representación de código para tareas de recuperación y representation learning.
- Razonamiento matemático y simbólico básico en el contexto de representaciones de texto.
- Capacidad de seguir pistas distribuidas a lo largo de textos largos (por ejemplo, recordar un detalle mencionado al inicio de un documento extenso para predecir un token al final).
- No dispone de soporte de tool calling, function calling ni modo agente, al ser un encoder-only.

## Casos de uso
- Clasificación de documentos largos en turco: el modelo puede clasificar contratos, artículos legales o informes extensos de hasta 8.192 tokens en una sola pasada, evitando truncamientos que degradarían la precisión en BERT clásico (512 tokens).
- Búsqueda semántica y recuperación sobre corpus turcos: utilizando las representaciones del encoder para indexar pasajes largos y recuperar fragmentos relevantes en sistemas de búsqueda interna o motores de recomendación documental.
- Respuesta a preguntas extractiva sobre textos de contexto largo: aprovecha la ventana de 8.192 tokens para localizar la respuesta en pasajes extensos sin necesidad de trocear el documento.
- Análisis de sentimiento y moderación de contenido en turco: clasificación de secuencias para filtrar comentarios, reseñas o mensajes en plataformas turcófonas.
- Extracción de información y NLI en pipelines de procesamiento documental: detección de entidades, relaciones o implicaciones textuales en flujos de análisis de documentos en producción.
- Representación de código para búsqueda o emparejamiento semántico: uso de embeddings de TabiBERT para tareas de recuperación de fragmentos de código en repositorios mixtos turco-inglés.
- Reconocimiento de detalles en contexto largo: tareas donde una pista mencionada al inicio de un texto condiciona la predicción de un token posterior, útil para evaluación de memoria contextual y sistemas de resumen o análisis de documentos largos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card y los datos de búsqueda mencionan la existencia de un benchmark asociado, TabiBench (colección en Hugging Face: https://huggingface.co/collections/boun-tabilab/tabibench), pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 149,5 millones de parámetros en FP32 (~0,6 GB de pesos) se requiere aproximadamente 1-2 GB de VRAM incluyendo overhead de activaciones; en FP16/BF16 baja a ~0,3-0,6 GB de pesos.
- GPU recomendadas: A100, H100 o GPUs de datacenter para cargas de alto throughput; RTX 4090, RTX 3090 y similares para inferencia y fine-tuning local.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo RTX 3060, RTX 4060), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` v4.48.0+ con `AutoModelForMaskedLM` y pipeline `fill-mask`; se recomienda Flash Attention 2 (`pip install flash-attn`) en GPU compatibles para máxima eficiencia. No se mencionan vLLM, llama.cpp ni Ollama como soportados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| TabiBERT | ModernBERT encoder | ~149,5M | 8.192 | Apache 2.0 | Turco + inglés + código + matemáticas |
| ModernBERT-base | ModernBERT encoder | ~149M | 8.192 | Apache 2.0 | Modelo base de arquitectura; multilingüe/inglés |
| BERT-base turco (modelos clásicos) | BERT encoder | ~110M | 512 | Variable | Sin contexto largo ni soporte de código/matemáticas |
| no disponible | — | — | — | — | — |

La comparación detallada con modelos turcos alternativos no está disponible en la información proporcionada. TabiBERT se compara por arquitectura y tamaño con ModernBERT-base y se sitúa por encima de los BERT-base turcos clásicos en longitud de contexto (8.192 frente a 512 tokens).

## Limitaciones y advertencias
- Modelo encoder-only: no genera texto libre ni mantiene conversaciones; solo realiza rellenado de huecos y representaciones.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí puede producir predicciones erróneas o sesgadas en tareas de clasificación y fill-mask.
- Cobertura idiomática limitada a turco e inglés; rendimiento degradado en otros idiomas.
- No se dispone de evaluación publicada de sesgos; no se documentan medidas específicas de mitigación de sesgos.
- Aunque la licencia Apache 2.0 permite uso comercial con atribución, debe revisarse el cumplimiento de las condiciones de los datasets de entrenamiento (fineweb-2 y bilkent-turkish-writings-dataset) en caso de uso comercial.
- La copia `turkishai/TabiBERT` conserva los pesos de `boun-tabilab/TabiBERT`; para citación y referencias oficiales debe usarse la versión original.
- No se proporcionan datos sobre rendimiento en producción, latencia ni throughput, por lo que debe validarse empíricamente antes de un despliegue a gran escala.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/turkishai/TabiBERT
- Modelo original: https://huggingface.co/boun-tabilab/TabiBERT
- Revisión de referencia del modelo original: https://huggingface.co/boun-tabilab/TabiBERT/tree/36d24bfae8d67f7b1f7d0827fc43076e4a1c3e9f
- Paper (arXiv): https://arxiv.org/abs/2512.23065
- Código (GitHub): https://github.com/boun-tabi-LMG/Tabibert
- Benchmark TabiBench: https://huggingface.co/collections/boun-tabilab/tabibench
- TABILAB: https://tabilab.cmpe.bogazici.edu.tr/
- VNGRS: https://vngrs.com/
- Tarjeta de demostración: https://turkishai-blog.static.hf.space/kartlar/tabibert.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-yapay-zeka-aralik-2026.html
- Listado de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset bilkent-turkish-writings-dataset: https://huggingface.co/datasets/selimfirat/bilkent-turkish-writings-dataset
- Dataset wikipedia-tr-summarization: https://huggingface.co/datasets/musabg/wikipedia-tr-summarization
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
