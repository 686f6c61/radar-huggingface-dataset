# Tiendat88/F2LLM-v2-80M-mlx-8bit

## Resumen

F2LLM-v2-80M-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de embeddings codefuse-ai/F2LLM-v2-80M, publicada por el usuario Tiendat88 como conversion comunitaria no afiliada a los autores originales. El modelo resuelve tareas de similitud semantica y recuperacion de texto (pipeline `sentence-similarity`) generando vectores densos normalizados a partir de la ultima posicion de token, con 512 tokens de truncado en los ejemplos de uso.

La relevancia practica de esta variante es su tamano: ocupa 85 MB de pesos en el repositorio, frente a los 160 MB de la version original, lo que permite ejecutar busqueda semantica e indexado de embeddings sobre Apple Silicon con la libreria `mlx-embeddings` mediante un consumo de memoria moderado. Declara soporte de mas de 80 idiomas en los metadatos, aunque las unicas metricas publicadas se midieron exclusivamente en ingles.

Es un modelo base de tipo Qwen3 (segun los tags del repositorio) orientado a embeddings, licenciado bajo Apache 2.0, con formato safetensors y libreria `mlx`. Cada texto se convierte en un vector denso de dimension no especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags del repo); pooling de ultimo token y normalizacion L2 |
| Parametros totales | 80M (segun el nombre del modelo); recuento no verificado en la informacion disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | IllegalArgumentException: no disponible; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante comunitaria de 6 bits |
| Idiomas soportados | 80+ idiomas, entre ellos en, zh, ru, es, fr, de, ar, nl, vi, hi, ko, ja, it, id, pt, pl, tr, da, th, sv, fa, uk, cs, no, el, ca, ro, fi, bg, tl, gl, my, hy, km, ne, hu, eu, he, lo, sw, az, lv, si, sk, tg, et, lt, ms, hr, is, sl, sr, ur, bn, af, ta, ka, te, ml, mn, nn, kk, cy, mr, sq, nb, mk, jv, kn, eo, la, gu, uz, am, oc, be, mg, vo, pa, lb, ht, br, ga, xh, tt, bs, yo |
| Licencia | Apache 2.0 (misma que el modelo original) |
| Formato de pesos | safetensors (cuantizacion MLX de 8 bits) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada a 8 bits de codefuse-ai/F2LLM-v2-80M para el framework MLX de Apple. Segun los tags del repositorio, la arquitectura base corresponde a la familia Qwen3. La extraccion de embeddings se realiza tomando el estado oculto de la ultima posicion de token (last-token pooling) y normalizando el vector resultante con norma L2, tal como se indica en la model card y en el codigo de ejemplo.

No se dispone de datos sobre el entrenamiento del modelo original en la informacion proporcionada: no se indican numero de tokens, composicion del corpus, ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion afecta a los pesos (8 bits), y la model card reporta una similitud coseno de 0,9999 respecto al modelo original, con degradacion minima en las metricas publicadas. El modelo esta pensado para generacion de embeddings mediante la libreria `mlx-embeddings`, instalable con `pip install mlx-embeddings`.

## Capacidades

- Generacion de embeddings densos de texto para similitud semantica y recuperacion de informacion (pipeline `sentence-similarity`).
- Recuperacion de pasajes relevante para una consulta mediante similitud coseno; el ejemplo de la model card usa el prefijo "Instruct: Given a question, retrieve passages that can help answer the question." sobre la consulta.
- Soporte multilingue declarado de 80+ idiomas, incluyendo espanol, catalan, euskera, gallego, arabe, chino, coreano, hindi, etc.
- Ejecucion en Apple Silicon mediante MLX con un tamaño de 85 MB de pesos.
- Cuantizacion de 8 bits con similitud coseno de 0,9999 respecto al original.
- No se declaran capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones nativas de macOS: integrar el modelo con `mlx-embeddings` para indexar documentos y consultar por similitud coseno sin salir del entorno Apple, aprovechando los 85 MB de huerco de pesos.
- Atencion al cliente con recuperacion aumentada (RAG): generar embeddings de pasajes de base de conocimiento y recuperar los relevantes para cada consulta, con la ventaja de soportar 80+ idiomas declarados.
- Clasificacion y deduplicacion de textos: calcular la similitud coseno entre pares de textos (por ejemplo, tickets de soporte) para agrupar duplicados o clasificar por vecino mas cercano.
- Filtrado de articulos y recomendaciones en un portal de noticias: comparar el embedding de cada articulo con el perfil de interes del usuario para ordenar contenido.
- Moderacion y deteccion de casi-duplicados en foros: indexar mensajes y detectar respuestas repetitivas o spam mediante umbrales de similitud.
- Clustering tematico de encuestas abiertas: agrupar respuestas de texto libre por similitud de embeddings antes de analizarlas, apropiado por su bajo coste de memoria y soporte multilingue.
- Busqueda en aplicaciones educativas o de documentacion tecnica: el prefijo "Instruct:" de la model card permite formatear consultas de pregunta-respuesta para recuperar pasajes relevantes, con textos truncados a 512 tokens.

## Benchmarks y rendimiento

| Modelo | Tamano de pesos | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (codefuse-ai/F2LLM-v2-80M) | 160 MB | 96,0 | 67,6 | – |
| MLX 8-bit (este modelo) | 85 MB | 95,8 | 67,6 | 0,9999 |
| MLX 6-bit (variante comunitaria) | 65 MB | 96,1 | 67,5 | 0,9978 |

Notas de evaluacion segun la model card: XQuAD en se midio con 600 preguntas sobre 240 documentos; SciFact con 300 preguntas sobre 2.000 documentos muestreados de un corpus de 5.183. Los corpus marcados como muestreados obtienen puntuaciones mas altas que sobre el corpus completo, por lo que los resultados no son comparables con rankings publicos. Los textos se truncaron a 512 tokens y solo se midio en ingles.

## Requisitos de hardware

- VRAM estimada: aproximadamente 85 MB para los pesos en 8 bits, mas el overhead de activaciones. El tamaño del repositorio es de 0,1 GB, lo que encaja con esa cifra.
- GPU recomendadas: hardware Apple Silicon (chips M de Apple), al ser un formato MLX; el uso en GPU NVIDIA o AMD no esta contemplado en la model card.
- Cabe en cualquier GPU consumer y en equipos Apple Silicon de gama baja, con un consumo de memoria muy inferior al de los modelos de embeddings de mayor tamaño.
- Opciones de despliegue: `mlx-embeddings` es la libreria indicada en la model card (`pip install mlx-embeddings`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| F2LLM-v2-80M-mlx-8bit (este modelo) | 80M (segun nombre) | Truncado a 512 tokens en los ejemplos | XQuAD en 95,8 / SciFact 67,6; coseno 0,9999 con el original | Apache 2.0 | Hugging Face, MLX |
| F2LLM-v2-80M original | 80M (segun nombre) | Truncado a 512 tokens en los ejemplos | XQuAD en 96,0 / SciFact 67,6 | Apache 2.0 | Hugging Face |
| F2LLM-v2-80M-mlx-6bit | 80M (segun nombre) | Truncado a 512 tokens en los ejemplos | XQuAD en 96,1 / SciFact 67,5; coseno 0,9978 | Apache 2.0 | Hugging Face, MLX |

No se dispone de alternativas de otras familias de modelos de embeddings en la informacion proporcionada para una comparativa adicional.

## Limitaciones y advertencias

- Conversion comunitaria: no esta afiliada a los autores originales, por lo que conviene validar la fidelidad del proceso de cuantizacion en el caso de uso concreto.
- Las metricas publicadas se midieron unicamente en ingles; no hay datos cuantitativos de calidad para espanol ni para el resto de los 80+ idiomas declarados.
- Los corpus de evaluacion (XQuAD en y SciFact) estan marcados como muestreados, de modo que las puntuaciones no son comparables con rankings publicos.
- Truncado a 512 tokens en los ejemplos de uso: los documentos largos pueden perder informacion relevante.
- El modelo es exclusivamente de embeddings: no genera texto, no soporta tool calling ni capacidades de vision o audio.
- No se dispone de informacion sobre sesgos conocidos ni sobre datos de entrenamiento del modelo original.
- Riesgo de alucinacion: no aplica directamente al no ser un modelo generativo, aunque la recuperacion semantica puede devolver pasajes irrelevantes si el umbral de similitud no se calibra.
- Licencia Apache 2.0, compatible con uso comercial, sujeto a las obligaciones de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/F2LLM-v2-80M-mlx-8bit
- Modelo base: https://huggingface.co/codefuse-ai/F2LLM-v2-80M
- Variante 6 bits: https://huggingface.co/Tiendat88/F2LLM-v2-80M-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
