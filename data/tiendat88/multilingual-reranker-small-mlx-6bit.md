# Tiendat88/multilingual-reranker-small-mlx-6bit

## Resumen

`multilingual-reranker-small-mlx-6bit` es una cuantización de 6 bits en formato MLX del modelo de reranking `Horizon-Labs/multilingual-reranker-small`, publicada por el usuario de la comunidad Tiendat88. Su función es reordenar por relevancia una lista de pasajes candidatos dada una consulta, una tarea de segunda fase típica en pipelines de búsqueda y RAG. El modelo está etiquetado con la arquitectura ModernBERT según los tags del repositorio y se distribuye en formato safetensors para el runtime MLX de Apple, con un tamaño de repositorio de 0,2 GB (123 MB según la model card).

La relevancia de esta variante es práctica: reduce el peso del reranker original (563 MB según las mediciones de la propia model card) a 123 MB, lo que permite ejecutar el reordenamiento en portátiles y equipos de sobremesa con chip de Apple sin GPU dedicada. La model card reporta una correlación de puntuaciones de 0,9990 con el modelo original, con una degradación mínima en las métricas medidas por el autor de la conversión. No es una conversión oficial: está hecha por la comunidad y no tiene relación con los autores originales.

El alcance multilingüe declarado cubre 48 idiomas, entre ellos español, inglés, alemán, francés, portugués, chino, japonés, árabe e hindi. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT, con cabeza de clasificación para ranking |
| Parametros totales | no disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado aplicado en los ejemplos y en la evaluación del autor) |
| Tipos de cuantizacion | 6 bits en MLX; existe una variante hermana de 8 bits |
| Idiomas soportados | 48 idiomas: multilingual, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, sk, ro, bg, hr, sr, sl, sv, da, no, fi, et, lv, lt, hu, el, tr, ar, he, fa, ur, hi, mr, bn, ta, te, zh, ja, ko, vi, th, id, ms, tl, sw, yo, ca |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo y cabeza en `classifier.safetensors`), librería MLX |

## Arquitectura y entrenamiento

El modelo base es `Horizon-Labs/multilingual-reranker-small`, un reranker de tipo cross-encoder etiquetado como ModernBERT. En este esquema, la consulta y el pasaje candidato se procesan juntos como una sola secuencia y el modelo produce una puntuación de relevancia por par. La cabeza de puntuación está separada del cuerpo del modelo: en el repositorio se almacena en `classifier.safetensors` con una capa densa, una normalización `layer_norm` con epsilon 1e-5, una activación GELU y una capa clasificadora final con sesgo. El código de ejemplo de la model card aplica esta cabeza manualmente y devuelve logits en bruto, sin normalizar a un rango 0-1.

Esta publicación es exclusivamente una cuantización de 6 bits del modelo base, no un entrenamiento nuevo. La model card afirma que usa el mismo procedimiento de activación que el original para devolver puntuaciones comparables. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la propia model card remite a la página del modelo original para esos datos.

## Capacidades

- Reordenamiento de pasajes (reranking) por relevancia para una consulta, la tarea principal etiquetada en el pipeline (`text-ranking`).
- Puntuación de pares consulta-documento como cross-encoder, con salida de logits comparables entre candidatos de una misma consulta.
- Cobertura multilingüe declarada en 48 idiomas, incluyendo familias romance, germánica, eslava, semítica, túrquica y asiáticas como chino, japonés, coreano, vietnamita, tailandés e indonesio.
- Soporte de texto de hasta 512 tokens por par consulta-pasaje.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo de puntuación, no de generación.

## Casos de uso

- Segunda fase de un pipeline RAG: tras una búsqueda vectorial o léxica que devuelva 20-50 candidatos, el reranker reordena los pasajes por relevancia real a la pregunta antes de pasarlos al LLM, reduciendo el ruido en el contexto inyectado.
- Buscadores corporativos multilingües: el modelo cubre consultas y documentos en 48 idiomas, lo que permite un único reordenador para repositorios documentales heterogéneos en español, inglés, francés, alemán y otros.
- Asistentes de atención al cliente sobre bases de conocimiento: reordenar artículos de ayuda y FAQs para que el artículo más pertinente ocupe la primera posición antes de generar la respuesta.
- Búsqueda jurídica o normativa: seleccionar los artículos o cláusulas más relevantes de una normativa larga antes de su análisis, con la ventaja de que la puntuación se ejecuta localmente sin enviar documentos sensibles a la nube.
- Aplicaciones locales en portátiles con chip de Apple: al pesar 123 MB en 6 bits, cabe en memoria unificada sin GPU dedicada, útil para prototipos y herramientas de escritorio de búsqueda personal sobre correo o notas.
- Evaluación y filtrado de conjuntos de datos: puntuar pares pregunta-respuesta para detectar pares mal emparejados o de baja relevancia antes del entrenamiento de un modelo de ajuste.
- Reordenamiento en aplicaciones de comercio electrónico: ordenar resultados de búsqueda de catálogo por adecuación semántica a la consulta del usuario, aunque la evaluación pública no cubre este dominio y requeriría validación propia.

## Benchmarks y rendimiento

Los datos publicados en la model card provienen de una evaluación propia del autor de la conversión: dos conjuntos de 200 consultas, cada una reordenando 20 candidatos recuperados por `Vietnamese_Embedding_v2`, con el pasaje correcto siempre incluido. Solo se midió inglés. Las puntuaciones no son comparables con tableros públicos de referencia.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original | 563 MB | 99.4 | 88.0 | – |
| 8-bit | 158 MB | 99.4 | 88.0 | 1.0000 |
| 6-bit (este) | 123 MB | 99.5 | 87.8 | 0.9990 |

No se han publicado resultados de benchmarks en la información disponible para el modelo base en evaluaciones oficiales o comparables con otros rerankers.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 0,2 GB y la model card declara 123 MB en 6 bits; la memoria necesaria depende de la longitud de llegada de los pares y del tamaño de lote, con textos truncados a 512 tokens.
- GPU recomendadas: no se declara ninguna GPU de NVIDIA; el modelo está pensado para Apple Silicon (Mac con chip de Apple) mediante MLX. No hay estimaciones de latencia ni throughput publicadas.
- Cabida en GPU de consumo: no disponible para GPU de NVIDIA; para Apple Silicon sí cabe holgadamente en memoria unificada de cualquier Mac moderno, al ser 123 MB.
- Opciones de despliegue: MLX mediante `mlx-embeddings`, con dependencia de `huggingface_hub` para descargar el snapshot y `transformers` para el tokenizador. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-reranker-small-mlx-6bit (este) | 123 MB | 512 tokens | XQuAD en 99.5, SciFact 87.8 (evaluación propia, solo inglés) | Apache 2.0 | Hugging Face, formato MLX |
| multilingual-reranker-small-mlx-8bit | 158 MB | 512 tokens | XQuAD en 99.4, SciFact 88.0 | Apache 2.0 | Hugging Face, formato MLX |
| Horizon-Labs/multilingual-reranker-small (original) | 563 MB | 512 tokens según la evaluación del autor | XQuAD en 99.4, SciFact 88.0 | Apache 2.0 | Hugging Face, safetensors |
| Otros rerankers multilingües de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: el autor de este repositorio no tiene relación con los autores de `Horizon-Labs/multilingual-reranker-small`; para datos de entrenamiento, citación y limitaciones completas hay que consultar la página del modelo base.
- Evaluación muy limitada: las métricas publicadas cubren 200 consultas por conjunto, solo inglés, con 20 candidatos y siempre con el pasaje correcto incluido. No hay validación publicada en español, otros idiomas ni dominios distintos de XQuAD y SciFact.
- Sesgo de medición: el diseño de evaluación (búsqueda con el pasaje correcto garantizado) no refleja el rendimiento real en recuperación abierta ni en tableros de referencia.
- Salida como logits en bruto: el código de ejemplo no normaliza a 0-1; quienes necesiten probabilidades deben aplicar su propia transformación (por ejemplo, sigmoide) y, si mezclan candidatos de distintas consultas, normalizar dentro de cada una.
- Ventana de 512 tokens: los pasajes o consultas más largos se truncan; documentos extensos deben trocearse antes del reranking.
- Riesgo de alucinación relevante: el modelo puntúa pares, no genera texto, por lo que no alucina contenido, pero puede puntuar mal pares si la truncated text pierde el contexto necesario.
- Riesgo de sesgo lingüístico: la cobertura multilingüe se declara en los metadatos, pero no se han publicado métricas por idioma; la fiabilidad en idiomas distintos del inglés no está verificada.
- Dependencia de plataforma: el formato MLX solo es utilizable en equipos con chip de Apple (o con el framework MLX); no es directamente compatible con CUDA ni con runtimes estándar de Hugging Face.
- Licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos; verificar la licencia y condiciones del modelo base al redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/multilingual-reranker-small-mlx-6bit
- Modelo base: https://huggingface.co/Horizon-Labs/multilingual-reranker-small
- Variante 8-bit: https://huggingface.co/Tiendat88/multilingual-reranker-small-mlx-8bit
- Librería de ejecución: https://github.com/Blaizzy/mlx-embeddings
