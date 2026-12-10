# Xylolabs/WeMM-Embedding-9B-GGUF

## Resumen

WeMM-Embedding-9B-GGUF es la conversión a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-9B, publicada por Xylolabs. El modelo original lo desarrolla Tencent y está diseñado para generar representaciones vectoriales (embeddings) conjuntas de texto e imagen, lo que permite tareas de recuperación y búsqueda cruzada entre modalidades. Esta versión GGUF lo hace ejecutable en llama.cpp y por tanto desplegable en hardware de consumo.

El modelo cuenta con 7.935.693.312 parámetros (aproximadamente 7,9 mil millones) y produce embeddings de 4096 dimensiones con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el vector a 2048, 1024, 512, 256, 128 o 64 dimensiones y renormalizar sin reentrenar. Esta característica es relevante para sistemas de recuperación que necesitan equilibrar precisión y coste de almacenamiento e índice vectorial.

La relevancia actual radica en que combina embeddings multimodales con un formato de pesos abierto y ejecutable localmente, algo poco común en modelos de esta categoría. La conversión incluye un proyector de visión separado (mmproj) y un cliente en Python para aplicar el pooling correcto sobre la salida de llama-server. La model card advierte de que las comprobaciones de calidad de la release están pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas Gated DeltaNet (según la model card del autor) |
| Parametros totales | 7.935.693.312 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue de la model card) |
| Tipos de cuantizacion | Q8_0, Q8_0-XL, Q4_K_M (atención y Gated DeltaNet en Q6_K); imatrix para todas salvo Q8_0 y Q8_0-XL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal + mmproj-F16 para visión) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo combina capas de atención con capas Gated DeltaNet, una arquitectura de estado recurrente lineal que reduce el coste computacional frente a la atención completa en secuencias largas. La conversión a GGUF mantiene las proyecciones de entrada de atención y Gated DeltaNet como tensores separados, igual que en los ficheros originales de Tencent, y elimina la cabeza de vocabulario porque el embedding se extrae del estado oculto final.

El modelo genera el embedding a partir del estado oculto final de un token especial `` (ID 248077) que se añade a cada entrada. El pooling consiste en normalización L2 de los 4096 valores en BF16 y, para dimensiones menores (MRL), normalización de los primeros N valores. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización usa una matriz de importancia (imatrix) generada a partir de 2600 párrafos de calibración renderizados en el formato de entrada del modelo.

## Capacidades

- Generación de embeddings de texto de 4096 dimensiones con truncamiento Matryoshka a 2048, 1024, 512, 256, 128 y 64 dimensiones.
- Embeddings multimodales: procesa imágenes mediante el proyector `mmproj-F16` y las proyecta al mismo espacio vectorial que el texto.
- Recuperación cruzada texto-imagen e imagen-texto mediante similitud coseno.
- Búsqueda semántica y ranking de documentos por similitud coseno.
- Compatible con llama.cpp y llama-server mediante el flag `--embeddings --pooling last`.
- Cliente Python (`wemm_embed.py`) que aplica el pooling del checkpoint sobre la salida cruda del servidor.
- Soporte de marcador de imagen configurable mediante la variable `LLAMA_MEDIA_MARKER`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; es un modelo de extracción de características, no generativo.

## Casos de uso

- Búsqueda semántica de documentación técnica: indexar párrafos con embeddings de 256 dimensiones (MRL) para reducir el tamaño del índice vectorial manteniendo buena parte de la precisión del vector completo de 4096.
- Recuperación multimodal en archivos multimedia: buscar una fotografía o un fotograma a partir de una descripción textual, usando el proyector de visión y el mismo espacio vectorial que el texto.
- Deduplicación y clustering de contenido: calcular similitud coseno entre embeddings de artículos o pasajes para agrupar duplicados o temas afines en pipelines de curación de datos.
- Sistemas RAG locales y con privacidad: desplegar el modelo en llama.cpp sobre hardware propio para que los documentos no salgan de la infraestructura del cliente.
- Moderación y clasificación semántica: usar los embeddings como features de entrada para clasificadores ligeros de intención, toxicidad o temática.
- Búsqueda en bases de conocimiento multilingües: aunque la model card no detalla los idiomas, la validación de la conversión incluye pasajes en coreano, lo que sugiere cobertura más allá del inglés; conviene verificar por idioma antes de producción.
- Motor de recomendación por similitud de contenido: representar ítems (texto e imagen) en un espacio común y recomendar por vecinos más cercanos.

## Benchmarks y rendimiento

La model card incluye una tabla de validación de la conversión GGUF frente al modelo BF16 original, pero todos los valores de calidad figuran como "pending". La tabla de comparación con los ficheros de Tencent está en `BENCHMARKS.md` y no se han publicado resultados numéricos en la información disponible.

| Metrica | Valor |
|---|---|
| Cosine 4096 (Q8_0 vs BF16) | pending |
| Cosine 256 (Q8_0 vs BF16) | pending |
| Cosine 64 (Q8_0 vs BF16) | pending |
| SciFact nDCG@10 (Q8_0) | pending |
| SciFact Recall@10 (Q8_0) | pending |
| Cosine del proyector mmproj-F16 | idéntico bit a bit al de Tencent |

La metodología descrita compara la similitud coseno media entre el embedding agrupado de cada fichero y el del modelo BF16 sobre 2170 textos (2000 párrafos de calibración y 170 pasajes reservados de Wikipedia en coreano y código). SciFact usa 300 consultas de test contra 2400 documentos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 8.445.754.176 bytes (unos 7,9 GiB) más el proyector mmproj-F16 de 918.165.504 bytes (unos 0,86 GiB), lo que suma en torno a 8,7 GiB de pesos; hay que añadir la caché KV para el contexto usado.
- GPU recomendadas: para Q8_0 completo, GPU con 16 GB o más de VRAM (RTX 4080, RTX 4090, A10, L4, A100, H100). Para cuantizaciones menores como Q4_K_M el requisito baja y puede caber en GPU de 8-12 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q8_0 y en tarjetas de 8-12 GB con cuantizaciones más agresivas, aunque la información disponible solo detalla Q8_0, Q8_0-XL y Q4_K_M.
- Opciones de despliegue: llama.cpp y llama-server con `--embeddings --pooling last -ngl 99 -c 8192` y `--mmproj` para visión; cliente `wemm_embed.py` para el pooling correcto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-9B-GGUF | 7,9 B | 8192 (ejemplo) | Sí (texto + imagen) | Apache-2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos de la misma categoría para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Las comprobaciones de calidad de la release están pendientes: los valores de cosine y SciFact de la tabla de validación figuran como "pending", por lo que la fidelidad de la cuantización Q8_0 frente al BF16 no está confirmada.
- La verificación de imágenes frente al modelo BF16 no está terminada.
- La model card no documenta los idiomas soportados; la validación incluye pasajes en coreano, pero no hay una lista oficial de idiomas.
- Es un modelo de embeddings, no generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- El uso con llama-server requiere fijar `LLAMA_MEDIA_MARKER`; sin esa variable, la build de llama.cpp elige un marcador de imagen aleatorio por petición y rechaza la imagen.
- Hay que usar la misma dimensión MRL para consultas y documentos y ordenar por similitud coseno; mezclar anchos degrada el ranking.
- Con 300 consultas, SciFact no distingue diferencias pequeñas frente al BF16; las columnas de cosine son más informativas sobre la pérdida de cada fichero.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` por la atribución a Tencent.
- Riesgo de sesgo y alucinación: no documentado en la información disponible; al ser un modelo de recuperación, el riesgo se traslada al corpus indexado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-9B
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks de la conversión: `BENCHMARKS.md` en el repositorio del modelo
- Cliente de embeddings: `wemm_embed.py` en el repositorio del modelo
