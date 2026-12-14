# Xylolabs/WeMM-Embedding-9B-GGUF

## Resumen

WeMM-Embedding-9B-GGUF es la conversión a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-9B, realizada por Xylolabs. El modelo original, desarrollado por Tencent, genera representaciones vectoriales densas tanto de texto como de imágenes en un espacio compartido, lo que permite tareas de recuperación cruzada entre modalidades (texto a imagen, imagen a texto) y búsqueda semántica unificada. Con 7.935.693.312 parámetros y una dimensión de embedding de 4096 valores, se posiciona como una alternativa de código abierto (licencia Apache 2.0) a los embeddings propietarios de gran escala.

La relevancia de esta conversión reside en que hace ejecutable el modelo en llama.cpp y llama-server, con cuantizaciones que van desde Q8_0 hasta Q2_K, incluyendo un proyector visual en F16. Xylolabs publica métricas de fidelidad frente al modelo BF16 original: su Q8_0 alcanza una similitud coseno media de 0,99948 sobre 2170 textos, y su Q4_K_M mantiene 0,99553, lo que permite desplegar un modelo de casi 8.000 millones de parámetros en hardware mucho más modesto sin degradar sustancialmente la calidad de los embeddings.

El modelo soporta Matryoshka Representation Learning (MRL), de modo que los embeddings pueden truncarse a 64, 256, 512, 1024 o 2048 dimensiones renormalizando el prefijo correspondiente. Esta característica es especialmente útil para indexación vectorial a gran escala, donde reducir la dimensionalidad disminuye el coste de almacenamiento y acelera la búsqueda aproximada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y Gated DeltaNet (según procedencia de la conversión); modelo de embeddings multimodales |
| Parametros totales | 7.935.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de ejemplo en llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K; proyector visual en F16 |
| Idiomas soportados | No disponible (la model card no detalla la lista; las pruebas incluyen pasajes en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en BF16 |
| Dimension de embedding | 4096 valores, con truncamiento MRL a 2048, 1024, 512, 256, 128 y 64 |
| Token de embedding | ID 248077 (``), añadido al final de cada entrada |
| Pooling | LAST (último estado oculto del token de embedding), normalización L2 en BF16 |
| Proyector visual | mmproj-F16, 918.165.504 bytes, convertido desde BF16 sin cambios adicionales |

## Arquitectura y entrenamiento

El modelo base tencent/WeMM-Embedding-9B es un modelo de embeddings multimodales que combina un decodificador de lenguaje con un proyector visual. Según los metadatos de la conversión, la arquitectura incluye capas de atención estándar junto con Gated DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste computacional en secuencias largas. La conversión a GGUF conserva las proyecciones de entrada de atención y Gated DeltaNet como tensores separados, tal como aparecen en los ficheros originales de Tencent, y omite la cabeza de vocabulario, ya que el embedding se obtiene del estado oculto final en lugar de la distribución de tokens.

El proceso de embedding consiste en añadir un token especial `` (ID 248077) al final de cada entrada, tomar su estado oculto final (4096 dimensiones) y aplicar normalización L2 en BF16. Para dimensiones reducidas mediante MRL, se toman los primeros N valores y se renormalizan. En el caso de imágenes, el proyector visual F16 transforma la entrada visual y el decodificador de lenguaje genera el embedding correspondiente. No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card de la conversión no los menciona.

La innovación técnica destacable de esta conversión es el uso de una importance matrix (imatrix) para todas las cuantizaciones excepto Q8_0 y Q8_0-XL, lo que mejora la fidelidad de las cuantizaciones bajas. Además, Xylolabs documenta un proceso de validación riguroso: comparación de similitud coseno frente al modelo BF16 sobre 2170 textos (2000 párrafos de calibración y 170 pasajes retenidos de Wikipedia en coreano y código), evaluación en SciFact con 300 consultas y 2400 documentos, y pruebas de imagen sobre 300 imágenes de Flickr30k.

## Capacidades

- Generación de embeddings de texto de 4096 dimensiones, con truncamiento MRL a 2048, 1024, 512, 256, 128 y 64 dimensiones.
- Generación de embeddings de imagen en el mismo espacio vectorial que el texto, lo que habilita recuperación cruzada entre modalidades.
- Búsqueda semántica texto a texto, texto a imagen e imagen a texto mediante similitud coseno.
- Recuperación de documentos científicos y técnicos: evaluado en SciFact con nDCG@10 y Recall@10.
- Soporte de instrucciones de rol mediante el formato de plantilla `<|im_start|>user\n{texto}<|im_end|>`.
- Procesamiento de imágenes intercaladas con texto mediante el marcador de medios `<__media__>`.
- Capacidades multilingües parciales: las pruebas de calibración incluyen pasajes en coreano, aunque no se publica una lista completa de idiomas.
- Compatibilidad con llama.cpp y llama-server para despliegue local y en servidor.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento; el modelo está especializado en extracción de características (feature-extraction).

## Casos de uso

- Búsqueda semántica empresarial: el modelo genera embeddings de 4096 dimensiones (o truncados a 256 para indexación ligera) que permiten recuperar documentos internos por significado en lugar de por coincidencia exacta de palabras, aprovechando la ventana de contexto de 8192 tokens para pasajes largos.
- Recuperación multimodal en archivos audiovisuales: la combinación de embeddings de texto e imagen permite consultas como "¿qué grabación contiene gente hablando?" sobre catálogos de vídeo o fotografía, tal como se muestra en el ejemplo de uso de la model card.
- Motor de búsqueda para literatura científica: los resultados en SciFact (nDCG@10 de 0,6209 con Q8_0) lo hacen adecuado para sistemas de recuperación de artículos y verificación de afirmaciones científicas.
- Deduplicación y agrupación de contenidos: los embeddings normalizados permiten detectar documentos o imágenes casi duplicados mediante umbrales de similitud coseno, con la ventaja de que el truncamiento MRL a 64 dimensiones acelera la comparación masiva.
- Sistemas de recomendación basados en contenido: representar ítems (texto e imagen) en un espacio vectorial común facilita la recomendación cruzada, por ejemplo sugerir productos visualmente similares a partir de una descripción textual.
- Clasificación y filtrado zero-shot: usar los embeddings como características de entrada para clasificadores ligeros en tareas de moderación de contenido o etiquetado temático, sin necesidad de reentrenar el modelo base.
- Indexación vectorial a gran escala con cuantización Q4_K_M: con 5,49 GB de pesos, permite desplegar el modelo en servidores con GPU de gama media y mantener una fidelidad de 0,99553 frente a BF16, adecuado para pipelines de RAG en producción.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs comparan cada cuantización con el modelo BF16 original mediante similitud coseno media y métricas de recuperación en SciFact. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de embeddings y no de generación.

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 11.345.722.176 | 0,99980 | 0,99985 | 0,99991 | 0,6188 | 0,7731 |
| Q8_0 | 8.445.754.176 | 0,99948 | 0,99961 | 0,99977 | 0,6209 | 0,7698 |
| Q6_K | 6.524.085.696 | 0,99879 | 0,99909 | 0,99948 | 0,6174 | 0,7764 |
| Q5_K_M | 5.767.882.176 | 0,99764 | 0,99820 | 0,99895 | 0,6240 | 0,7848 |
| Q4_K_M | 5.485.995.456 | 0,99553 | 0,99663 | 0,99803 | 0,6171 | 0,7764 |
| Q3_K_M | 4.185.662.912 | 0,97315 | 0,97968 | 0,98750 | 0,6451 | 0,7820 |
| IQ3_M | 3.977.520.576 | 0,97208 | 0,97925 | 0,98772 | 0,6212 | 0,7742 |
| Q2_K | 3.492.701.632 | 0,93622 | 0,95184 | 0,97145 | 0,6452 | 0,8178 |

En el dominio de imagen, Q8_0 con proyector F16 se comparó con el modelo BF16 sobre 300 imágenes de Flickr30k: similitud coseno media de 0,99575 (mínimo 0,98570), Recall@1 imagen a caption del 94,3 % frente al 95,3 % de BF16, y Recall@1 caption a imagen del 96,3 % en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB para Q8_0, 6,6 GB para Q6_K, 5,8 GB para Q5_K_M, 5,5 GB para Q4_K_M y 3,5 GB para Q2_K, más el proyector visual F16 de 0,92 GB si se procesan imágenes.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput con Q8_0-XL; RTX 4090, RTX 3090 o L40S para Q8_0 y Q6_K; RTX 4080, RTX 4070 Ti o GPUs con 8 GB o más para Q4_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en tarjetas con 8 GB de VRAM; Q2_K e IQ3_M permiten incluso tarjetas de 6 GB, aunque con pérdida de fidelidad (coseno de 0,93622 en Q2_K).
- Opciones de despliegue: llama.cpp y llama-server con soporte de embeddings (`--embeddings --pooling last`), con `-ngl 99` para descargar todas las capas en GPU; el cliente `wemm_embed.py` incluido aplica el pooling del checkpoint. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de configuración: es necesario definir `LLAMA_MEDIA_MARKER='<__media__>'` para fijar el marcador de imagen; sin él, la build de llama.cpp elige un marcador aleatorio por petición y rechaza la imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| WeMM-Embedding-9B-GGUF (Xylolabs) | 7,94 B | 8192 | 4096 (MRL hasta 64) | Apache 2.0 | GGUF | Multimodal texto+imagen; cuantizaciones validadas con imatrix |
| tencent/WeMM-Embedding-9B (original) | 7,94 B | No disponible | 4096 | Apache 2.0 | BF16 (safetensors) | Modelo base; requiere Transformers 5.2.0 para su código original |
| Embeddings GGUF públicos de la misma categoría | No disponible | No disponible | No disponible | No disponible | GGUF | La model card compara contra ellos: el Q8_0 de Xylolabs es 0,92 veces el tamaño del mejor Q4_K_M público y logra coseno 0,99948 frente a 0,99360 |

No se dispone de información sobre otros modelos comparables de embeddings multimodales de tamaño similar en la documentación proporcionada. La comparativa directa publicada por Xylolabs se limita a ficheros GGUF públicos del mismo modelo base, donde sus cuantizaciones superan a las alternativas de igual o mayor tamaño en similitud coseno y métricas de SciFact.

## Limitaciones y advertencias

- El modelo está especializado en extracción de características (embeddings); no es adecuado para generación de texto libre, razonamiento conversacional ni tool calling.
- La fidelidad de las cuantizaciones bajas se degrada: Q2_K presenta un coseno de 0,93622 frente a BF16, y Q3_K_M e IQ3_M rondan 0,972-0,973, lo que puede afectar a tareas de recuperación sensibles.
- Las métricas de SciFact con 300 consultas no separan diferencias pequeñas del modelo BF16; la model card advierte que las columnas de coseno son más informativas para evaluar la pérdida de cada fichero.
- No se publica una lista completa de idiomas soportados; las pruebas incluyen coreano e inglés, pero el rendimiento en otras lenguas no está documentado.
- Riesgo de sesgos y alucinaciones inherente al modelo base: no se detallan en la información disponible los sesgos conocidos ni las evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE con la atribución correspondiente.
- Para imágenes es imprescindible usar el proyector mmproj-F16 y definir correctamente `LLAMA_MEDIA_MARKER`; una configuración incorrecta provoca el rechazo de la imagen.
- El cliente `wemm_embed.py` es necesario para replicar el pooling exacto del checkpoint; usar llama-server sin él puede producir embeddings no normalizados correctamente.
- No se dispone de información sobre latencia, throughput ni requisitos de memoria en producción más allá de los tamaños de fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-9B
- Comparativa de cuantizaciones (BENCHMARKS.md): https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
