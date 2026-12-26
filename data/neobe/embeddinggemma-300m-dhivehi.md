# Neobe/embeddinggemma-300m-dhivehi

## Resumen

EmbeddingGemma-300m Dhivehi es un modelo de embeddings de frases obtenido mediante ajuste fino de google/embeddinggemma-300m (arquitectura gemma3_text) para el idioma dhivehi, escrito en alfabeto thaana (tag de idioma `dv`). Lo publica el usuario Neobe en Hugging Face y esta orientado a similitud de frases, extraccion de caracteristicas, busqueda y recuperacion aumentada por generacion (RAG), incluyendo emparejamiento bilingue dhivehi-ingles.

El modelo cuenta con 302.863.104 parametros segun los metadatos del Hub (el autor lo describe como 308M), genera vectores de 768 dimensiones y requiere aproximadamente 1,2 GB de memoria de GPU segun la model card. Su proposito principal es cubrir un hueco: los modelos multilingues genericos rinden muy por debajo en dhivehi, mientras que este ajuste mejora de forma marcada la recuperacion en ese idioma (MRR@10 de 0,739 frente a 0,420 del modelo base) y la correspondencia dhivehi-ingles (precisions top-1 de 0,977 y 0,975 frente a 0,440 y 0,451 del base).

Es relevante ahora por su distribucion abierta bajo los terminos de Gemma, su integracion directa con sentence-transformers y text-embeddings-inference, y porque sirve como pieza de recuperacion para informacion en dhivehi o documentos legales locales consultados desde preguntas en ingles. Se recomienda usar su version BidirLM-1B Dhivehi del mismo autor si se necesita mayor calidad a costa de unos 2 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), modelo de embeddings de frases |
| Parametros totales | 302.863.104 (metadatos del Hub; la model card indica 308M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card recomienda ejecutar en float32 o bfloat16 y no en float16 |
| Idiomas soportados | Dhivehi (dv, thaana) e ingles (en) |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | Safetensors (libreria sentence-transformers; compatible con text-embeddings-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un transformer de tipo gemma3_text orientado a embeddings de frases, y se ajusta como modelo de tipo sentence-transformers con salida de vectores de 768 dimensiones. La model card no detalla configuraciones de capas, atencion ni funciones de pooling; solo indica la dimension de salida y una recomendacion de precision (float32 o bfloat16 en lugar de float16). El repositorio ocupa 1,3 GB.

El ajuste fino se realizo sobre pares de textos relacionados en dhivehi e ingles: noticias, preguntas y respuestas, leyes, entradas de diccionario, Wikipedia, texto web, transliteraciones y frases paralelas. La model card indica que los datos de test se excluyeron del entrenamiento y lista los conjuntos publicos usados, entre ellos wikimedia/wikipedia (dhivehi), d3b4g/dhivehi-corpus, cis-lmu/GlotCC-V1, HuggingFaceFW/fineweb-2 y varios conjuntos de alakxender (QA, resumenes, cuentos, pares paralelos dhivehi-ingles, traducciones y transliteraciones). No se informa del numero de tokens, del la composicion exacta del dataset ni del uso de RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases con vectores de 768 dimensiones para similitud y recuperacion.
- Recuperacion de documentos en dhivehi (busqueda de noticias y recuperacion para RAG).
- Emparejamiento de frases dhivehi-ingles y ingles-dhivehi mediante la instruccion de prompt `"BitextMining"` en ambos lados.
- Preguntas en ingles sobre texto legal en dhivehi (recuperacion cross-lingua).
- Funciones `encode_query` y `encode_document` propias de sentence-transformers para distinguir consulta y documento.
- Compatibilidad con busqueda hibrida junto a BM25, que segun el autor incrementa la calidad.
- No es un modelo generativo: no produce texto, codigo, matematicas ni admite tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda de noticias en dhivehi: indexar titulares y articulos y usar `encode_document` para los documentos y `encode_query` para la consulta; el modelo alcanza MRR@10 de 0,739 en este escenario frente a 0,420 del base.
- RAG sobre normativa maldiva con preguntas en ingles: vectorizar fragmentos legales en dhivehi y recuperar por consulta en ingles (nDCG@10 de 0,227 frente a 0,023 del base), apoyando respuestas con una ventana corta de contexto del modelo generador.
- Motor de busqueda hibrida: combinar las puntuaciones del modelo con BM25; segun la model card, la MRR@10 en noticias en dhivehi sube de 0,739 a 0,767.
- Deduplicacion y clustering de textos dhivehi: calcular similitudes entre pares a partir de los embeddings de 768 dimensiones para agrupar noticias, entradas de diccionario o contenidos web repetidos.
- Minería de pares paralelos dhivehi-ingles: usar `prompt_name="BitextMining"` en ambos lados para seleccionar candidatos de traduccion con precisiones top-1 de 0,977 y 0,975.
- Sistemas de preguntas frecuentes y atencion al cliente en dhivehi: almacenar respuestas existentes como documentos e identificar la mas cercana a la pregunta del usuario mediante similitud coseno.
- Busqueda sobre diccionarios y transliteraciones: indexar entradas y variantes transliteradas para localizar terminos y sus equivalentes en ingles o en alfabeto latino.

## Benchmarks y rendimiento

Resultados publicados por el autor (no son resultados oficiales de MTEB):

| Test | Este modelo | Modelo base |
|---|---:|---:|
| Busqueda de noticias en dhivehi, titular a articulo (MRR@10) | 0,739 | 0,420 |
| NTREX-128 dhivehi-ingles / ingles-dhivehi (accuracy top-1) | 0,977 / 0,975 | 0,440 / 0,451 |
| Preguntas en ingles sobre texto legal en dhivehi (nDCG@10) | 0,227 | 0,023 |
| Busqueda solo en ingles, NanoBEIR (nDCG@10) | 0,488 | 0,656 |

## Requisitos de hardware

- Memoria de GPU: aproximadamente 1,2 GB segun la model card (para el modelo en float32; el uso en bfloat16 puede reducir la huella).
- Recomendacion del autor: precision float32 o bfloat16; evita float16.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM, incluidas RTX 3060 o superiores; tambien puede ejecutarse en CPU con sentence-transformers.
- Unidades de mayor rendimiento como A100 o H100 permiten batching grande y alto throughput, aunque no son necesarias.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles (la repo tiene los tags correspondientes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-300m Dhivehi (este) | 302,9M | No disponible | MRR@10 0,739 en noticias dhivehi; NTREX-128 top-1 0,977/0,975 | Gemma Terms of Use | Hugging Face, 0 descargas |
| google/embeddinggemma-300m (base) | ~300M | No disponible | MRR@10 0,420; NTREX-128 top-1 0,440/0,451; NanoBEIR ingles 0,656 | Gemma Terms of Use | Hugging Face |
| BidirLM-1B Dhivehi (Neobe) | 1B (segun descripcion) | No disponible | Mayor calidad segun el autor, sin cifras publicadas | No disponible | Hugging Face |

## Limitaciones y advertencias

- La busqueda solo en ingles rinde peor que el modelo base (0,488 frente a 0,656 en NanoBEIR); para contenido exclusivamente ingles debe usarse el modelo original.
- Las preguntas legales largas obtienen mejores resultados con modelos de mayor tamano, como admite el propio autor.
- Riesgo de alucinacion y sesgos: al ser un modelo de embeddings no genera texto, pero puede devolver similitudes espurias en textos fuera de dominio o en dhivehi informal; se recomienda validar con busqueda hibrida.
- Longitud de contexto no publicada; el rendimiento en documentos muy largos no esta documentado.
- Restricciones de licencia: la distribucion se rige por Gemma Terms of Use y Gemma Prohibited Use Policy, que imponen condiciones al uso comercial que deben revisarse antes de produccion.
- Modelo recien publicado (creado el 2026-12-26) con cero descargas y sin resultados de MTEB oficiales; el soporte y el mantenimiento no estan garantizados.
- La cuantizacion no esta documentada y el autor desaconseja float16, lo que limita las optimizaciones habituales de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neobe/embeddinggemma-300m-dhivehi
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Alternativa del mismo autor: https://huggingface.co/Neobe/BidirLM-1B-dhivehi
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/d3b4g/dhivehi-corpus, https://huggingface.co/datasets/cis-lmu/GlotCC-V1, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/alakxender/dhivehi-qa-dataset, https://huggingface.co/datasets/alakxender/dhivehi-qa-dataset-01, https://huggingface.co/datasets/alakxender/dhivehi-summaries, https://huggingface.co/datasets/alakxender/dhivehi-stories, https://huggingface.co/datasets/alakxender/dhivehi-english-parallel, https://huggingface.co/datasets/alakxender/dhivehi-english-translations, https://huggingface.co/datasets/alakxender/dhivehi-english-pairs-with-metadata, https://huggingface.co/datasets/alakxender/dhivehi-transliteration-pairs, https://huggingface.co/datasets/alakxender/dhivehi-translit-mixed
