# shreyaspantangi/song2vec-gte-lyrics

## Resumen

Song2Vec 2.0 es un modelo de embeddings de frases especializado en similitud semantica de letras de canciones, desarrollado por Shreyas Pantangi y Pranav Immaneni como proyecto de curso en la Universidad de Rutgers (otoño de 2026). Se trata de un fine-tuning de Alibaba-NLP/gte-base-en-v1.5, un transformer encoder de tipo GTE con 136,7 millones de parametros, que transforma la letra completa de una cancion (hasta 1.024 tokens) en un vector denso de modo que canciones con historia, tematica o sentimiento similares obtengan una similitud coseno alta.

El modelo resuelve un problema concreto: los embeddings genericos de texto no capturan bien la similitud tematica entre letras de canciones, que suelen ser largas, repetitivas y con estructuras no convencionales. Song2Vec 2.0 se entrena sobre 29.145 pares de canciones puntuados de 0 a 100 por un LLM (Claude) y se evalua con artistas no vistos durante el entrenamiento, mostrando mejoras medibles sobre el modelo base congelado.

Es relevante para sistemas de recomendacion musical, busqueda semantica de canciones y agrupacion por tematica, aunque su alcance es limitado: solo ingles, etiquetas generadas por LLM sobre resumenes y sin licencia declarada. El repositorio ocupa 0,5 GB y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GTE), fine-tuning de Alibaba-NLP/gte-base-en-v1.5 |
| Parametros totales | 136.776.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en inferencia (512 en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | no disponible (modelo base GTE-base, tipicamente 768) |
| Funcion de similitud | coseno sobre embeddings normalizados |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de Alibaba-NLP/gte-base-en-v1.5, un transformer encoder de 136,7 millones de parametros orientado a embeddings de frases. El fine-tuning se realizo durante 1 epoca y 1.028 pasos, con learning rate 2e-5, warmup del 10%, weight decay 0,01, batch efectivo de 32, bf16 y gradient checkpointing, en 27,9 minutos sobre una GPU de portatil RTX 5070. La longitud maxima fue de 512 tokens en entrenamiento y 1.024 en inferencia.

Los datos de entrenamiento son 29.145 pares de canciones puntuados de 0 a 100 por Claude, generados a partir de resumenes cortos ("cards") de cada cancion, no de la letra completa. Se emplearon dos funciones de perdida: CoSENT sobre todos los pares y MultipleNegativesRankingLoss solo sobre los pares con puntuacion igual o superior a 70. No se menciona RLHF ni DPO. El mejor Spearman de validacion sobre artistas no vistos fue 0,637.

## Capacidades

- Generacion de embeddings de letras completas de canciones de hasta 1.024 tokens.
- Similitud semantica entre canciones por historia, tematica o sentimiento.
- Recuperacion y ranking de canciones similares mediante similitud coseno.
- Funciona como sentence-transformer estandar, integrable con la libreria sentence-transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Solo procesa texto en ingles.
- No soporta tool calling, function calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Recomendacion musical por tematica: dado un vector de embedding de la cancion que escucha un usuario, recuperar las canciones mas cercanas por similitud coseno para sugerir temas con historias o sentimientos parecidos.
- Busqueda semantica en catalogos de letras: indexar un corpus de letras y permitir consultas del tipo "canciones sobre rupturas" recuperando por similitud vectorial en lugar de coincidencia de palabras clave.
- Agrupacion y etiquetado tematico: aplicar clustering sobre los embeddings para organizar playlists o catalogos por tematica (amor, perdida, celebracion) sin etiquetas manuales.
- Deteccion de versiones y similitudes: comparar la letra de una cancion con candidatas para detectar adaptaciones, covers con letra modificada o posibles plagios tematicos.
- Filtrado editorial: priorizar o descartar canciones candidatas en un pipeline de curacion segun su cercania semantica a un perfil tematico definido.
- Analisis de tendencias: calcular la distribucion de tematicas en un catalogo o en el tiempo agrupando embeddings y observando que temas dominan por epoca o genero.
- Sistemas de descubrimiento en apps musicales: integrar como componente de similitud en un motor de busqueda o de "canciones relacionadas" que ya disponga de infraestructura sentence-transformers.

## Benchmarks y rendimiento

Resultados sobre canciones de artistas no vistos en entrenamiento (mejora sobre el modelo base congelado, intervalos de confianza bootstrap al 95%).

| Conjunto de test | AUC (base → fine-tuned) | Spearman | Recall@10 |
|---|---|---|---|
| 1.109 pares limpios | 0,695 → 0,784 (+0,088 [0,061; 0,116]) | 0,393 → 0,580 | 0,167 → 0,324 |
| 296 pares personalizados | 0,826 → 0,909 (+0,083 [0,042; 0,122]) | 0,567 → 0,707 | 0,403 → 0,440 (no significativo) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB solo para pesos; en bf16/fp16, unos 0,28 GB. Con overhead de activaciones y batch pequeno, menos de 2 GB en la mayoria de configuraciones.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, RTX 5070, e incluso en CPU para volumenes moderados.
- GPU recomendadas para produccion: T4, L4, A10G o A100 para alto throughput; para lotes pequenos, cualquier GPU consumer es suficiente.
- Opciones de despliegue: sentence-transformers (nativo), Hugging Face Inference Endpoints (tag endpoints_compatible), integracion en pipelines con FAISS, Chroma, Qdrant o pgvector para la busqueda vectorial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de una epoca tardo 27,9 minutos en una RTX 5070 de portatil, lo que sugiere inferencia muy ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| Song2Vec 2.0 (este) | 136,7 M | 1.024 tokens | Ingles | no disponible | Embeddings de letras de canciones |
| Alibaba-NLP/gte-base-en-v1.5 (base) | 136,7 M | 8.192 tokens | Ingles | Apache 2.0 (segun el modelo base) | Embeddings genericos de texto |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Ingles | Apache 2.0 | Embeddings genericos ligeros |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | Ingles | MIT | Embeddings genericos de texto |

El modelo base gte-base-en-v1.5 ofrece mayor ventana de contexto y una licencia permisiva, pero no esta especializado en letras de canciones: en el test limpio obtiene AUC 0,695 frente a 0,784 del fine-tuned. Los modelos genericos MiniLM y bge-base son alternativas mas ligeras o mas probadas en produccion, pero no incorporan el ajuste especifico para similitud tematica de letras. La licencia del modelo fine-tuned no esta declarada, lo que condiciona su uso comercial frente a las alternativas con licencia Apache 2.0 o MIT.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de un LLM que puntuo resumenes cortos de cada cancion, no la letra completa; esto puede introducir sesgos y ruido respecto a la similitud real de las letras.
- Solo admite canciones en ingles.
- Los datos de entrenamiento (letras) no se distribuyen con el modelo, lo que limita la reproducibilidad y la auditoria.
- Las puntuaciones coseno estan comprimidas en la zona alta: pares similares promedian aproximadamente 0,88 y pares no similares aproximadamente 0,79. Deben compararse rangos, no puntuaciones absolutas.
- El Recall@10 en el conjunto de pares personalizados no mostro mejora significativa (0,403 → 0,440), por lo que el beneficio en recuperacion no esta garantizado en todos los dominios.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la similitud semantica puede no reflejar juicios humanos sobre generos, calidad o adecuacion cultural.
- Proyecto de curso con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa ni mantenimiento garantizado.
- El contexto de inferencia (1.024 tokens) puede truncar letras muy largas, perdiendo informacion de la parte final de la cancion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreyaspantangi/song2vec-gte-lyrics
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-base-en-v1.5
- Codigo del proyecto: https://github.com/shreyaspantangi/song2vec-lyric-similarity
