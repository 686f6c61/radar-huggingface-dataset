# phil-grimes/silver-ModernBERT-large

## Resumen

silver-ModernBERT-large es una réplica de pesos publicada en Hugging Face del modelo ModernBERT-large, un encoder bidireccional de tipo BERT desarrollado originalmente por Answer.AI y LightOn en colaboración con la comunidad. El repositorio pertenece al usuario phil-grimes y reproduce la arquitectura y el propósito del ModernBERT-large canónico: un modelo "encoder-only" preentrenado sobre 2 billones de tokens de inglés y código con una longitud de contexto nativa de hasta 8.192 tokens.

El modelo resuelve el cuello de botella histórico de BERT en tareas de comprensión, recuperación y clasificación sobre documentos largos. Frente a BERT y RoBERTa, ModernBERT incorpora mejoras arquitectónicas recientes —Rotary Positional Embeddings (RoPE), atención alternante local-global y unpadding con Flash Attention— que le permiten procesar entradas mucho más largas con eficiencia. Con 395 millones de parámetros, se sitúa en la categoría "large" de encoders y compite con DeBERTa-v3-large, NomicBERT y GTE-en-MLM.

La relevancia de esta ficha reside en que el repositorio existe como copia o derivado del modelo base; la model card reproduce la documentación original de ModernBERT (no una ficha específica del autor phil-grimes) y no indica fine-tuning adicional ni cambios respecto al modelo canónico. Para evaluación en producción, conviene contrastar los pesos y la configuración con el repositorio oficial `answerdotai/ModernBERT-large`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only bidireccional (estilo BERT), con RoPE, atención alternante local-global, unpadding y Flash Attention |
| Parametros totales | 395.881.664 (395 M, según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens (contexto nativo) |
| Tipos de cuantizacion | No se especifican en la información disponible; el repositorio contiene safetensors, ONNX y pesos PyTorch |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |

## Arquitectura y entrenamiento

ModernBERT-large es un Transformer encoder-only de 28 capas y 395 millones de parámetros. Sustituye las embeddings posicionales absolutas de BERT por Rotary Positional Embeddings (RoPE), lo que habilita el contexto nativo de 8.192 tokens. Además emplea atención alternante local-global: algunas capas usan atención local (ventana limitada en tokens vecinos) y otras atención global completa, reduciendo el coste cuadrático en entradas largas sin perder capacidad de modelado global. El entrenamiento e inferencia usan unpadding (eliminación de tokens de relleno en lotes) y Flash Attention 2 para acelerar el procesamiento. A diferencia de modelos BERT clásicos, no utiliza token type IDs.

El preentrenamiento se realizó sobre 2 billones de tokens de texto en inglés y código, con objetivo de masked language modeling (MLM). La model card no detalla la composición exacta del dataset, la proporción texto/código ni si se aplicaron etapas de RLHF o DPO (no aplicables típicamente a un encoder MLM). El repositorio contiene pesos en safetensors, PyTorch y ONNX; los metadatos del Hub no indican un proceso de fine-tuning adicional por parte de phil-grimes sobre el modelo original.

## Capacidades

- Relleno de máscaras (masked language modeling) mediante el pipeline `fill-mask` y `AutoModelForMaskedLM`.
- Comprensión de lenguaje natural: clasificación de secuencias, NLU y tareas de GLUE tras fine-tuning.
- Recuperación de información (IR) en configuración de un solo vector (estilo DPR) y multi-vector (estilo ColBERT).
- Recuperación sobre documentos largos y recuperación de código (CodeSearchNet, StackQA) gracias a la mezcla de datos de inglés y código.
- Búsqueda semántica híbrida texto-código.
- Capacidad de procesar documentos de hasta 8.192 tokens de forma nativa, útil para clasificación y ranking sobre pasajes extensos.
- No soporta generación autoregresiva, tool calling, agentes ni razonamiento multi-paso: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- **Recuperación de documentos largos en sistemas RAG**: el modelo puede codificar pasajes de hasta 8.192 tokens sin truncar, lo que permite construir índices densos para corpus con documentos largos (informes, contratos, papers) usando la configuración DPR o ColBERT.
- **Búsqueda semántica de código**: gracias al entrenamiento sobre código, sirve como backbone para CodeSearchNet y StackQA; encaja en herramientas de búsqueda interna de repositorios o asistentes de exploración de código de solo recuperación.
- **Clasificación de secuencias tras fine-tuning**: clasificación de tickets, detección de intenciones o categorización de documentos, aprovechando el contexto de 8.192 tokens para clasificar entradas largas sin fragmentar.
- **Ranking de resultados (reranker) en pipelines de búsqueda**: puede adaptarse como cross-encoder para reordenar los top-k documentos con contexto largo, mejorando la precisión respecto a rerankers basados en BERT de 512 tokens.
- **Detección de similitud y deduplicación de documentos**: generación de embeddings de pasajes extensos para detectar duplicados o consolidar bases de conocimiento.
- **Anotación y extracción de información en corpus**: identificación de entidades y relaciones mediante cabezales de token classification tras fine-tuning, incluso en contextos que exceden los 512 tokens clásicos.
- **Evaluación e investigación en NLP**: base de comparación para experimentos sobre atención local-global, RoPE y unpadding en tareas de comprensión e IR, usando el modelo como punto de partida de estudio.

## Benchmarks y rendimiento

Los datos que siguen provienen de la model card original de ModernBERT (confirmar equivalencia con este repositorio antes de usarlos en decisiones de producción). Se muestran los resultados publicados para la categoría large.

| Modelo | IR (DPR) BEIR | IR (DPR) MLDR\_OOD | IR (DPR) MLDR\_ID | IR (ColBERT) BEIR | IR (ColBERT) MLDR\_OOD | NLU GLUE | Code CSN | Code SQA |
|---|---|---|---|---|---|---|---|---|
| BERT-large | 38.9 | 23.3 | 31.7 | 49.5 | 28.5 | 85.2 | 41.6 | 60.8 |
| RoBERTa-large | 41.4 | 22.6 | 36.1 | 49.8 | 28.8 | 88.5 | no disponible | no disponible |
| ModernBERT-large | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo publica la tabla comparativa completa para modelos base; los valores de ModernBERT-large no están visibles en la información disponible. Para el modelo base, la card indica que ModernBERT-base obtiene 88.4 en GLUE, 41.6 en BEIR (DPR), 51.3 en BEIR (ColBERT), 80.2 en MLDR\_OOD (ColBERT), 56.4 en CSN y 73.6 en SQA.

## Requisitos de hardware

- **VRAM estimada (inferencia)**: en FP32, aproximadamente 1,6 GB de pesos para 395 M de parámetros; en BF16/FP16, alrededor de 0,8 GB; en cuantizaciones de 8 bits y 4 bits, por debajo de 0,5 GB. A ello se suma la memoria de activaciones, que crece con la longitud de secuencia (hasta 8.192 tokens) y depende de si se usa atención global o Flash Attention.
- **GPU recomendadas**: cualquier GPU con soporte de Flash Attention 2 para máximo rendimiento (A100, H100, L40S, RTX 3090/4090). En hardware más antiguo se ejecuta sin Flash Attention, con mayor uso de memoria y menor throughput.
- **Cabe en consumer GPU**: sí; incluso en GPUs con 8 GB o menos en precisión reducida y con frecuencia de inferencia razonable. En CPU también es viable en modo puntual, aunque con mayor latencia.
- **Opciones de despliegue**: `transformers` >= 4.48.0 (requisito indicado en la card), `pipeline("fill-mask")`, `AutoModelForMaskedLM`; exportación ONNX incluida en el repositorio; compatible con TensorRT y con frameworks de encoders como Text Embeddings Inference (TEI) para servir embeddings. Flash Attention 2 se instala con `pip install flash-attn`.
- **Latencia y throughput**: no se proporcionan datos específicos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| ModernBERT-large (este repo) | 395 M | 8.192 | Encoder MLM | Apache 2.0 | Réplica de ModernBERT-large |
| ModernBERT-base (`answerdotai/ModernBERT-base`) | 149 M | 8.192 | Encoder MLM | Apache 2.0 | 22 capas, mismo autor original |
| BERT-large | 340 M | 512 | Encoder MLM | Apache 2.0 | Arquitectura clásica, sin RoPE |
| RoBERTa-large | 355 M | 512 | Encoder MLM | MIT | Resultados GLUE superiores según la card |
| DeBERTa-v3-large | no disponible | no disponible | Encoder | MIT (según origen) | Segundo mejor GLUE en la card base |
| NomicBERT | no disponible | no disponible | Encoder | Apache 2.0 | Referencia en MLDR según la card |
| GTE-en-MLM | no disponible | no disponible | Encoder | MIT | Mejor MLDR DPR en base |

La comparación directa con benchmarks para ModernBERT-large no está publicada en la información disponible; los valores de la tabla base sugieren que ModernBERT destaca en IR y recuperación de código, con GLUE muy competitivo.

## Limitaciones y advertencias

- **Sesgos**: al estar entrenado con 2 billones de tokens de web en inglés y código, hereda sesgos presentes en esos corpus; no se documentan evaluaciones de sesgo o seguridad.
- **Riesgo de alucinación**: al ser un modelo MLM (completado de máscaras), no "alucina" en el sentido generativo, pero puede producir predicciones plausibles pero incorrectas en relleno de huecos y tareas de clasificación.
- **Idioma**: solo inglés; no hay soporte multilingüe. Su uso con textos en castellano debe considerarse fuera del dominio de entrenamiento.
- **Contexto**: la longitud máxima es 8.192 tokens; entradas más largas deben truncarse o segmentarse. El coste de atención sigue siendo elevado sin atención local-global o Flash Attention.
- **Entrenamiento y estado del repositorio**: la model card no documenta un proceso de fine-tuning específico de phil-grimes ni verificaciones de integridad de pesos; conviene contrastar el repositorio con `answerdotai/ModernBERT-large`.
- **Uso comercial**: la licencia Apache 2.0 permite uso comercial con atribución y obligaciones de aviso, pero conviene revisar también la licencia de los pesos originales.
- **Despliegue**: requiere `transformers` >= 4.48.0; versiones anteriores no cargan la arquitectura ModernBERT. Sin Flash Attention 2, la eficiencia en secuencias largas se degrada.
- **No apto para**: generación de texto, chat, tool calling, agentes o razonamiento autoregresivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phil-grimes/silver-ModernBERT-large
- Modelo original ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Modelo original ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Blog de presentación: https://huggingface.co/blog/modernbert
- Preprint arXiv: https://arxiv.org/abs/2412.13663
- Answer.AI: https://answer.ai
- LightOn: https://lighton.ai
