# pedrohbenetton/siglip2-fashion-recsys-multilingual

## Resumen

SigLIP 2 LoRA Multimodal Fashion RecSys es un sistema de recomendación de moda multimodal y bilingüe (inglés y portugués de Brasil) construido sobre el backbone visión-lenguaje `google/siglip2-base-patch16-224`. Lo desarrolla pedrohbenetton y se publica bajo licencia Apache 2.0. Resuelve el problema de la recuperación y el reordenamiento de artículos de moda en catálogos grandes combinando embeddings multimodales afinados con LoRA y un reranker LambdaMART sobre LightGBM.

El sistema sigue una arquitectura de dos etapas: la primera genera candidatos mediante búsqueda vectorial en FAISS sobre embeddings fusionados de imagen y texto; la segunda reordena esos candidatos con un modelo de ranking que incorpora 18 características de sesión, similitud visual-textual, precio, popularidad y señales colaborativas. Se entrena sobre el subconjunto `Clothing_Shoes_and_Jewelry` de Amazon Reviews 2023, con 24.767 artículos y 433.062 interacciones, y emplea una partición temporal estricta en cuatro ventanas para evitar fugas de información.

El modelo es relevante porque combina un backbone vision-lenguaje moderno con un pipeline de recuperación y ranking reproducible, con métricas desglosadas para usuarios cálidos, artículos de arranque en frío y cola larga. Su tamaño (375 millones de parámetros) y su latencia (unos 15 ms P50 en extremo a extremo sobre T4) lo hacen viable en entornos de investigación y prototipado con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje SigLIP 2 (ViT base patch16-224) con adaptadores LoRA, recuperación FAISS y reranker LightGBM LambdaMART |
| Parametros totales | 375.187.970 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings de imagen y texto, no generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | google/siglip2-base-patch16-224 |
| Dimension de embeddings | 768 |
| Configuracion LoRA | r=16, lora_alpha=32, lora_dropout=0.05, fusionada con merge_and_unload() |
| Indice vectorial | faiss.IndexFlatIP(768) |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

La etapa 1 codifica el historial de clics del usuario con un decaimiento exponencial de recencia (decay = 0,75) y lo fusiona con una consulta textual opcional o una imagen de referencia mediante un factor beta de consulta de 0,60. Los embeddings de artículo se construyen como `L2Norm(alpha * item_img + (1 - alpha) * item_txt)` con alpha ajustado en validación a 0,45 (valor por defecto 0,55) y se indexan en un índice FAISS de producto interno plano. La recuperación devuelve los 100 candidatos principales en unos 8 ms P50 sobre los 24.767 artículos, y soporta de forma nativa artículos de arranque en frío y consultas sin historial.

La etapa 2 reordena esos 100 candidatos con un LightGBM LambdaMART entrenado fuera de tiempo (674 grupos de entrenamiento, 665 de validación, mejor iteración 31) sobre 18 características canónicas: puntuaciones coseno de la etapa 1, alineación imagen-texto del usuario, similitudes de los últimos cinco clics, afinidad de categoría L2/L3 y marca, logaritmo del precio y deriva relativa de precio, valoraciones suavizadas bayesianamente y puntuaciones colaborativas opcionales ALS y EASE^R emitidas como NaN para entidades de arranque en frío. El reranker produce explicaciones exactas por artículo mediante TreeSHAP (`pred_contrib=True`).

El entrenamiento usa una partición temporal de cuatro vías sin fugas: `train_s1` (70 %, 305.763 interacciones, para pares SigLIP 2 LoRA y negativos duros), `train_s2` (10 %, 42.336, para el LambdaMART fuera de tiempo), `val` (10 %, 40.606, para ajustar alpha y parada temprana) y `test` (10 %, 44.357, para evaluación final). Las consultas bilingües en portugués de Brasil e inglés (6.000 de entrenamiento, 1.000 de validación, 1.000 de prueba) imponen particiones disjuntas por artículo.

## Capacidades

- Generación de embeddings multimodales de imagen y texto de 768 dimensiones para recuperación y clasificación zero-shot.
- Recuperación de candidatos a partir de historial de clics, consulta textual o imagen de referencia.
- Fusión ponderada de señales visuales y textuales con factor alpha ajustable.
- Reordenamiento con 18 características de sesión, visuales, de precio, popularidad y colaborativas.
- Manejo nativo de arranque en frío de usuarios y artículos mediante valores NaN en el reranker.
- Explicabilidad por artículo con contribuciones TreeSHAP top-3.
- Soporte bilingüe inglés y portugués de Brasil en consultas y evaluación.
- Capacidad de clasificación zero-shot de imágenes (pipeline `zero-shot-image-classification`).

## Casos de uso

- Recomendación de moda en comercio electrónico: el sistema recupera 100 candidatos del catálogo completo en unos 8 ms y los reordena en unos 15 ms en extremo a extremo, lo que permite integrarlo en la ruta crítica de una página de producto o de un carrusel personalizado.
- Búsqueda visual por imagen de referencia: un usuario sube una fotografía y el modelo la codifica con SigLIP 2 para recuperar artículos visualmente similares, con el factor beta de consulta (0,60) controlando el peso de la imagen frente al historial.
- Búsqueda textual bilingüe en portugués de Brasil e inglés: las consultas en ambos idiomas se proyectan en el mismo espacio de embeddings, útil para marketplaces con audiencias mixtas.
- Arranque en frío de catálogo: los artículos nuevos sin interacciones se indexan directamente por sus embeddings de imagen y texto, y el reranker los puntúa con NaN en las señales colaborativas, lo que evita descartarlos.
- Exploración de cola larga: el sistema mantiene cobertura del 71,97 % del catálogo en el top 10, frente al 0,06 % de un baseline de popularidad, lo que permite descubrir artículos poco populares.
- Explicabilidad para equipos de producto: las contribuciones TreeSHAP por artículo permiten justificar por qué se recomienda un artículo concreto y auditar sesgos en las señales de precio o popularidad.
- Investigación en sistemas de recomendación: el pipeline reproducible con partición temporal de cuatro vías y métricas desglosadas (cálido, frío, cola larga) sirve como base para experimentos comparativos.

## Benchmarks y rendimiento

Resultados sobre la partición `test` con el catálogo completo de 24.767 artículos (perfil completo, evaluado en Google Colab T4):

| Modelo / variante | NDCG@10 global | Recall@10 | Recall@50 | MRR@10 | NDCG@10 cálido | Recall@10 frío | NDCG@10 cola larga | Recall@10 PT-BR | Cobertura@10 | P50 (ms) | P95 (ms) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| popularity | 0,0259 | 0,0261 | 0,0453 | 0,0437 | 0,0318 | 0,0000 | 0,0000 | 0,0010 | 0,0006 | 1,71 | 2,49 |
| bm25 | 0,0051 | 0,0082 | 0,0247 | 0,0066 | 0,0054 | 0,0054 | 0,0042 | 0,0800 | 0,7630 | 3,61 | 6,27 |
| als | 0,0070 | 0,0101 | 0,0251 | 0,0096 | 0,0085 | 0,0000 | 0,0000 | 0,0000 | 0,1103 | 4,37 | 11,97 |
| ease | 0,0190 | 0,0228 | 0,0395 | 0,0281 | 0,0232 | 0,0000 | 0,0005 | 0,0000 | 0,4382 | 2,76 | 3,80 |
| siglip2_zeroshot | 0,0027 | 0,0045 | 0,0140 | 0,0035 | 0,0027 | 0,0030 | 0,0023 | 0,0140 | 0,4707 | 7,97 | 16,00 |
| marqo_fashionsiglip_zeroshot | 0,0039 | 0,0062 | 0,0195 | 0,0054 | 0,0039 | 0,0060 | 0,0030 | 0,0200 | 0,5849 | 7,84 | 15,85 |
| siglip2_ft_text | 0,0034 | 0,0051 | 0,0140 | 0,0047 | 0,0035 | 0,0041 | 0,0027 | 0,0060 | 0,6027 | 7,96 | 16,22 |
| siglip2_ft_image | 0,0025 | 0,0043 | 0,0120 | 0,0033 | 0,0023 | 0,0038 | 0,0016 | 0,0040 | 0,9208 | 8,20 | 16,53 |
| siglip2_ft_multimodal_no_hn | 0,0041 | 0,0064 | 0,0183 | 0,0054 | 0,0041 | 0,0056 | 0,0035 | 0,0020 | 0,8851 | 7,99 | 16,16 |
| siglip2_ft_multimodal_hn_ptbr | 0,0030 | 0,0048 | 0,0113 | 0,0041 | 0,0030 | 0,0046 | 0,0024 | 0,0010 | 0,8450 | 7,82 | 15,64 |
| two_stage_complete | 0,0046 | 0,0067 | 0,0144 | 0,0067 | 0,0055 | 0,0023 | 0,0016 | 0,0010 | 0,7197 | 15,33 | 29,58 |

Hallazgos destacados de la ablación: los baselines colaborativos y de popularidad concentran el rendimiento en compras cálidas repetidas pero puntúan 0,0000 en Recall@10 de frío y entre 0,0000 y 0,0005 en NDCG@10 de cola larga; el pipeline completo de dos etapas obtiene el mejor NDCG@10 global (0,0046) y MRR@10 (0,0067), con una cobertura del 71,97 % del catálogo frente al 0,06 % de popularidad.

## Requisitos de hardware

- VRAM estimada: el backbone tiene 375 millones de parámetros; en precisión completa (fp32) requiere aproximadamente 1,5 GB solo para pesos, y en fp16 alrededor de 0,75 GB. El índice FAISS de 24.767 vectores de 768 dimensiones en float32 ocupa unos 76 MB.
- GPU recomendadas: el autor reporta evaluación en Google Colab T4, lo que confirma que una GPU de 16 GB es suficiente. Para producción con mayor concurrencia se recomiendan A100 o H100, aunque no se han publicado cifras de throughput a esa escala.
- GPU de consumo: cabe holgadamente en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más, dado el reducido tamaño del backbone.
- Opciones de despliegue: transformers para la codificación, FAISS para la recuperación y LightGBM para el reranker; el pipeline no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia: recuperación en unos 8 ms P50 sobre el catálogo completo; extremo a extremo del pipeline de dos etapas en 15,33 ms P50 y 29,58 ms P95 sobre T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-fashion-recsys-multilingual | 375 M | Imagen 224x224 y texto | Recuperación multimodal con LoRA, FAISS y reranker LambdaMART | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-224 | Aproximadamente 375 M | Imagen 224x224 y texto | Vision-lenguaje base zero-shot | Apache 2.0 | Hugging Face |
| marqo-fashionSigLIP | No disponible | Imagen y texto | Embeddings de moda zero-shot | No disponible | Hugging Face |
| Baselines colaborativos (ALS, EASE^R) | No aplica | Historial de interacciones | Filtrado colaborativo | No disponible | Implementación propia |

El modelo afinado supera al SigLIP 2 zero-shot en NDCG@10 global (0,0046 frente a 0,0027) y mantiene una cobertura de catálogo muy superior a los baselines colaborativos, aunque estos últimos rinden mejor en usuarios cálidos.

## Limitaciones y advertencias

- El rendimiento absoluto es bajo en términos de NDCG@10 y Recall@10 sobre el catálogo completo; los valores son adecuados para comparación relativa entre variantes, no como indicador de calidad de producción.
- Los baselines de popularidad y colaborativos superan al pipeline en NDCG@10 cálido (0,0318 y 0,0232 frente a 0,0055), lo que sugiere que el sistema no está optimizado para usuarios con historial denso.
- El Recall@10 en frío del pipeline completo (0,0023) es inferior al de varias variantes intermedias, como `siglip2_ft_multimodal_no_hn` (0,0056) o `marqo_fashionsiglip_zeroshot` (0,0060).
- El Recall@10 en portugués de Brasil del pipeline completo es muy bajo (0,0010), por debajo de `bm25` (0,0800), lo que limita su uso en búsquedas textuales en ese idioma.
- El modelo está entrenado exclusivamente en el dominio de moda de Amazon Reviews 2023; su generalización a otros catálogos o dominios no está validada.
- Solo cubre inglés y portugués de Brasil; no hay soporte para otras lenguas.
- Riesgo de sesgo derivado de los datos de Amazon, con posible sobrerrepresentación de artículos populares y marcas dominantes.
- Aunque la licencia es Apache 2.0, los datos de entrenamiento provienen de Amazon Reviews 2023, cuyos términos de uso deben respetarse en producción.
- No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de recuperación y ranking reportadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pedrohbenetton/siglip2-fashion-recsys-multilingual
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/pedrohbenetton/fashion-recsys-amazon23-multimodal
- Dataset original Amazon Reviews 2023: https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023
