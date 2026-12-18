# Younicorn/multilingual-e5-small-CT2

## Resumen

multilingual-e5-small-CT2 es una conversion a CTranslate2 del modelo de embeddings de frases intfloat/multilingual-e5-small, publicada por el usuario Younicorn. Se trata de un encoder basado en BERT disenado para generar representaciones vectoriales de texto multilingue, orientado a tareas de similitud semantica y recuperacion de informacion (pipeline sentence-similarity). El modelo original cubre mas de 90 idiomas y se usa habitualmente como componente de sistemas RAG, busqueda semantica y clustering de documentos.

La aportacion de esta ficha no es un nuevo entrenamiento, sino un empaquetado optimizado para inferencia: el repositorio incluye dos carpetas con pesos convertidos y cuantizados (float16 e int8_float16) que ocupan 264 MB y 148 MB respectivamente, con tipos de computo seleccionables en tiempo de carga. El autor reporta metricas de recuperacion (ndcg10) y throughput medidos en una NVIDIA RTX 4070 Ti, lo que facilita estimar costes de despliegue en produccion.

Su relevancia actual radica en que permite servir un modelo de embeddings multilingue con latencias bajas y huella de memoria reducida (377-557 MB en carga ligera) en GPU de consumo, manteniendo una calidad practicamente identica a la version float16 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) para sentence embeddings |
| Parametros totales | no disponible (modelo base: multilingual-e5-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | Multilingue: mas de 90 idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo subyacente es intfloat/multilingual-e5-small, un encoder BERT multilingue entrenado con objetivos de contraste para producir embeddings de frases y parrafos. La version publicada aqui es una conversion directa a CTranslate2, no un reentrenamiento: se conservan los pesos del modelo base y se reorganizan en dos carpetas con precisiones distintas. La carpeta float16/ puede cargarse con cualquiera de los tipos de computo soportados (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 para CPUs Intel), mientras que int8_float16/ ocupa la mitad del espacio y solo admite los tipos int8.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; esos datos pertenecen a la model card de intfloat/multilingual-e5-small y no se incluyen en esta ficha. La innovacion tecnica destacable de esta publicacion es el empaquetado dual con seleccion de tipo de computo en carga, que permite ajustar precision y rendimiento sin descargar variantes adicionales.

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica.
- Recuperacion de informacion (retrieval) multilingue, incluida la busqueda entre idiomas.
- Soporte de mas de 90 idiomas, con enfasis en pares de idiomas de la familia europea y asiatica.
- Compatible con el ecosistema Sentence Transformers y con el pipeline sentence-similarity de Hugging Face.
- Integracion con CTranslate2 para inferencia optimizada en CPU y GPU.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica multilingue en bases documentales: el modelo genera embeddings normalizados por idioma y permite recuperar documentos relevantes en consultas cruzadas (por ejemplo, consulta en espanol sobre corpus en ingles) gracias a su cobertura de mas de 90 idiomas.
- Sistemas RAG (Retrieval-Augmented Generation): actua como retriever en pipelines de generacion aumentada, indexando fragmentos de documentos y recuperando los mas similares a la pregunta del usuario antes de pasarlos al LLM.
- Clustering y deduplicacion de documentos: agrupa noticias, tickets o articulos por similitud semantica sin depender de coincidencia exacta de palabras, util en corpus multilingues.
- Moderacion y clasificacion de contenido: compara mensajes de usuario contra una lista de prototipos de categorias (spam, toxicidad, tematicas) mediante similitud coseno.
- Recomendacion de contenido: genera embeddings de items y usuarios para calcular afinidad semantica en sistemas de recomendacion basados en contenido.
- Deteccion de duplicados en pipelines de datos de entrenamiento: identifica pares casi identicos entre documentos en distintos idiomas antes de construir un dataset.
- Enrutamiento de consultas en atencion al cliente: clasifica la intencion del usuario comparando su mensaje con embeddings de intenciones predefinidas, con latencia baja gracias al throughput reportado (6845 queries/s en GPU con int8_float16).

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (retrieval bitext-fr-en, ndcg10) | Calidad (retrieval squad-en, ndcg10) | Velocidad (GPU) | Memoria en carga ligera |
|---|---|---|---|---|---|
| float16/ | 264 MB | 97,29 % | 87,20 % | 5879,9 queries/s | 557 MB |
| int8_float16/ | 148 MB | 97,15 % | 87,34 % | 6845,5 queries/s | 377 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo y no aplica ese tipo de evaluaciones.

## Requisitos de hardware

- VRAM estimada en carga ligera: 557 MB para float16/ y 377 MB para int8_float16/ (medido en proceso completo con CTranslate2 y CUDA; lotes mayores incrementan el consumo).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor midio en una RTX 4070 Ti (12 GB). Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna (incluso modelos con 4-6 GB de VRAM) y en CPUs con soporte para int16 (Intel).
- Opciones de despliegue: CTranslate2 (libreria nativa del repo), con soporte CUDA y CPU. No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Throughput estimado: 5879,9 queries/s (float16) y 6845,5 queries/s (int8_float16) en GPU con carga ligera. Latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-small-CT2 (este) | no disponible | no disponible | ndcg10 97,29 % (bitext-fr-en) / 87,20 % (squad-en) en float16 | MIT | CTranslate2, 70 descargas |
| intfloat/multilingual-e5-small (base) | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face, modelo original |
| Alternativas de la familia e5 (base/large) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada para contrastar con otros modelos de embeddings multilingues (por ejemplo, LaBSE, paraphrase-multilingual-MiniLM o multilingual-e5-large).

## Limitaciones y advertencias

- El modelo no es generativo: no puede usarse para chat, generacion de texto, codigo ni razonamiento.
- Riesgo de alucinacion no aplica directamente, pero la similitud semantica puede producir falsos positivos en recuperacion si los umbrales de coseno no se calibran.
- La longitud de contexto no esta documentada en esta ficha; el modelo base e5-small suele estar limitado a 512 tokens, pero no se confirma en la informacion proporcionada.
- La cobertura de idiomas es amplia pero desigual; el rendimiento en idiomas de bajos recursos puede ser inferior al de ingles o frances.
- La licencia MIT permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base intfloat/multilingual-e5-small (tambien MIT segun los metadatos).
- El repositorio tiene solo 70 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 2026-12-12) sin validacion comunitaria extensa.
- Las metricas reportadas por el autor se midieron en un unico hardware y con cargas ligeras; el rendimiento puede variar en otros entornos.
- La carpeta int8_float16/ solo admite tipos de computo int8, lo que limita la precision maxima si se necesita mayor exactitud.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-small-CT2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
