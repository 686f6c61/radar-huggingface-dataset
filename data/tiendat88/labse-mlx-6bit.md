# Tiendat88/LaBSE-mlx-6bit

## Resumen

LaBSE-mlx-6bit es una conversión comunitaria del modelo de embeddings multilingüe sentence-transformers/LaBSE a formato MLX con cuantización de 6 bits, publicada por el usuario Tiendat88. El objetivo es ejecutar búsqueda semántica y similitud de frases en Apple Silicon (Mac con chip de la serie M) mediante la librería mlx-embeddings, reduciendo el tamaño del repositorio de 1,88 GB (versión original en precisión completa) a 384 MB.

LaBSE (Language-agnostic BERT Sentence Embedding) es un transformer BERT de 471 millones de parámetros entrenado por Google para producir representaciones de frase alineadas entre más de 100 idiomas, lo que permite emparejar oraciones con el mismo significado en distintos idiomas. Esta versión cuantizada mantiene una correlación coseno de 0,9985 con los embeddings del modelo original y prácticamente idéntico rendimiento en las evaluaciones realizadas por el autor.

El modelo no genera texto: es un encoder que devuelve un vector denso por frase. Su relevancia práctica reside en ofrecer búsqueda semántica multilingüe en local sobre hardware Apple sin depender de servicios en la nube, con un coste de almacenamiento de 384 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer bidireccional, base de sentence-transformers/LaBSE) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base LaBSE publica ~471 M; dato no verificado en esta ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado en los ejemplos y evaluaciones del autor) |
| Tipos de cuantizacion | 6-bit MLX (existe tambien una variante 8-bit del mismo autor) |
| Idiomas soportados | Mas de 100 idiomas (af, sq, am, ar, hy, as, az, eu, be, bn, bs, bg, my, ca, ceb, zh, co, hr, cs, da, nl, en, eo, et, fi, fr, fy, gl, ka, de, el, gu, ht, ha, haw, he, hi, hmn, hu, is, ig, id, ga, it, ja, jv, kn, kk, km, rw, ko, ku, ky, lo, la, lv, lt, lb, mk, mg, ms, ml, mt, mi, mr, mn, ne, no, ny, or, fa, pl, pt, pa, ro, ru, sm, gd, sr, st, sn, si, sk, sl, so, es, su, sw, sv, tl, tg, ta, tt, te, th, bo, tr, tk, ug, uk, ur, uz, vi, cy, wo, xh, yi, yo, zu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX; incluye dense.safetensors con la capa de proyeccion) |

## Arquitectura y entrenamiento

LaBSE es un encoder BERT multilingüe entrenado con objetivos de emparejamiento bilingüe (translation language modelling) y codificación de frases dual-encoder, de forma que las representaciones de frases con el mismo significado en idiomas distintos quedan proximas en el espacio vectorial. Sobre la salida del encoder se aplica una capa de proyeccion densa por la que se obtiene el embedding final; en esta conversion, esa capa se distribuye como archivo separado (dense.safetensors) con peso y sesgo.

La cuantizacion a 6 bits se realizo con el framework MLX de Apple. No se han publicado en la informacion disponible detalles sobre el proceso exacto de cuantizacion (granularidad de grupo, escalas, tratamiento de capas sensibles) ni sobre datos de reentrenamiento o ajuste fino posteriores. El autor indica explicitamente que se trata de una conversion comunitaria no afiliada a los autores originales, y remite a la model card de sentence-transformers/LaBSE para los detalles de entrenamiento, limitaciones y cita del modelo base.

## Capacidades

- Generacion de embeddings de frase densos para similitud semantica y recuperacion de informacion.
- Similitud entre frases en mas de 100 idiomas, incluido emparejamiento cross-lingue (por ejemplo, consulta en un idioma contra documentos en otro).
- Recuperacion de pares de traduccion: el caso de uso para el que fue disenado el modelo base.
- Búsqueda semantica sobre corpus de frases y documentos cortos mediante distancia coseno.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No tiene modo de razonamiento (thinking) ni capacidades de vision o audio.
- Aplica una capa de proyeccion densa (dense.safetensors) tras el token CLS, con normalizacion L2 recomendada, segun el ejemplo de uso del autor.
- Soporte de ejecucion en Apple Silicon a traves de mlx-embeddings; no se indica soporte para CUDA, CPU generica ni otras librerias.

## Casos de uso

- Búsqueda semantica multilingüe en local: indexar un corpus de frases en distintos idiomas y recuperar las mas similares a una consulta, usando los 512 tokens de longitud maxima del encoder y la alineacion cross-lingue de LaBSE.
- Emparejamiento de traducciones y memoria de traduccion: detectar frases equivalentes o casi equivalentes entre corpus paralelos, que es el uso original del modelo.
- Deduplicacion de contenidos multilingües: detectar textos duplicados o parafraseados en un corpus antes de indexarlo, comparando embeddings por similitud coseno.
- Motor de busqueda de FAQs o base de conocimiento: dado un corpus de preguntas y respuestas de un servicio, encontrar la pregunta mas parecida a la del usuario aunque este formule en otro idioma.
- Filtro de relevancia previo a un pipeline de generacion aumentada (RAG): actuar como retriever barato de frases o pasajes cortos sobre Apple Silicon ante un modelo generativo que consuma los resultados.
- Clasificacion por vecindad de ejemplos: agrupar o etiquetar frases cortas comparandolas con un conjunto semilla de embeddings etiquetados, util en moderacion o triaje de tickets.
- Prototipos en Mac sin GPU dedicada: validar ideas de búsqueda semantica con mlx-embeddings antes de desplegar un modelo de embeddings mayor en servidor, gracias al repositorio de 384 MB.

## Benchmarks y rendimiento

El autor publica una comparacion de la variante 6-bit frente al modelo original y a su variante 8-bit, medida unicamente en vietnamita:

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (sentence-transformers/LaBSE) | 1,88 GB | 81,4 | 55,4 | – |
| LaBSE-mlx-8bit | 502 MB | 81,4 | 55,5 | 0,9999 |
| LaBSE-mlx-6bit | 384 MB | 81,7 | 55,3 | 0,9985 |

Notas del autor sobre la medicion: XQuAD vi usa 600 consultas sobre 240 documentos; Zalo Legal usa 400 consultas sobre 2.000 documentos muestreados de un corpus de 61.425. Los corpus muestreados producen puntuaciones mas altas que el corpus completo, por lo que los resultados no son comparables con ranking publicos. Los textos se truncaron a 512 tokens. No se han publicado resultados de benchmarks para otros idiomas ni pruebas estandar (MMLU, HumanEval, GSM8K no son aplicables a un modelo de embeddings).

## Requisitos de hardware

- Tamano del repositorio: 0,4 GB (384 MB segun el autor), lo que incluye los pesos en 6 bits y dense.safetensors.
- VRAM/unified memory estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; por el tamano de pesos, cabria esperar un consumo del orden de 1 GB o menos en un Mac, pero el dato no esta confirmado.
- GPU recomendadas: Apple Silicon (Mac con chip de la serie M), unico entorno declarado por el autor a traves de mlx-embeddings. No se indica soporte para CUDA.
- Cabe en hardware de consumo de Apple: si, al ser una conversion orientada especificamente a Mac con chip Apple.
- Opciones de despliegue: mlx-embeddings (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Uso: el ejemplo del autor requiere pip install mlx-embeddings, transformers (para el tokenizador) y huggingface_hub, y carga los pesos con mx.load y mlx_embeddings.load.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (XQuAD vi / Zalo Legal, nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentence-transformers/LaBSE (original) | 1,88 GB | 512 tokens | 81,4 / 55,4 | apache-2.0 | Hugging Face |
| Tiendat88/LaBSE-mlx-8bit | 502 MB | 512 tokens | 81,4 / 55,5 | apache-2.0 | Hugging Face |
| Tiendat88/LaBSE-mlx-6bit | 384 MB | 512 tokens | 81,7 / 55,3 | apache-2.0 | Hugging Face |

Ademas, el propio autor sugiere para búsqueda de documentos en vietnamita su modelo Tiendat88/Vietnamese_Embedding_v2-mlx-8bit, al ser LaBSE mas debil en busqueda de documentos largos. No se dispone de datos para comparar con otras alternativas multilingües en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no debe usarse para generacion de texto, razonamiento, codigo ni dialogot multi-turno.
- LaBSE esta disenado para emparejar frases de significado equivalente entre idiomas, no para recuperacion de documentos largos: el propio autor indica que su rendimiento es mucho peor en busqueda de texto largo (columna Zalo Legal: 55,3 frente a 81,7 en XQuAD).
- Las evaluaciones publicadas son exclusivamente en vietnamita; no hay datos de rendimiento en otros idiomas, incluido el castellano.
- Truncado a 512 tokens: los textos mas largos se recortan, lo que degrada la calidad de la recuperacion.
- Ojo con el pooling: el modelo usa el token CLS (primera posicion), no `text_embeds` de la libreria, que aplica mean pooling; usar `text_embeds` da resultados incorrectos.
- Conversion comunitaria por volsuntarios no afiliados a los autores originales, con 0 descargas y 0 likes en el momento de la consulta; sin garantias de mantenimiento.
- Solo probado en el entorno Apple/MLX; no hay soporte declarado para otros runtimes o aceleradores.
- La cuantizacion a 6 bits introduce una pequena deriva frente al original (coseno 0,9985); en aplicaciones con umbrales muy estrictos de similitud conviene validar contra el modelo original.
- Riesgo de sesgos heredados del modelo base LaBSE; consulte la model card de sentence-transformers/LaBSE.
- Licencia apache-2.0, la misma que el modelo base, con permisos de uso comercial segun dicha licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/LaBSE-mlx-6bit
- Modelo base: https://huggingface.co/sentence-transformers/LaBSE
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/LaBSE-mlx-8bit
- Alternativa recomendada para vietnamita: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
