# supermanai6666/harrier-oss-v1-27b

## Resumen

harrier-oss-v1-27b es la variante de mayor tamano de la familia harrier-oss-v1, un conjunto de modelos de embeddings de texto multilingues desarrollados por Microsoft. Se publica en el Hub bajo el identificador `supermanai6666/harrier-oss-v1-27b`, que replica la model card del modelo original de Microsoft, y esta disenado para producir embeddings densos de texto (no para generacion libre).

El modelo resuelve el problema de la recuperacion y comparacion semantica multilingue: convierte textos en vectores normalizados utilizables para recuperacion (retrieval), agrupamiento (clustering), similitud semantica, clasificacion, mineria de textos paralelos (bitext mining) y reranking. Su relevancia radica en que la familia declara resultados estado del arte en el benchmark Multilingual MTEB v2 (74,3 de puntuacion para la variante de 27B) sobre 100 idiomas.

Tecnicamente es un transformer decoder-only de 27.009.346.304 parametros (27B), con una dimension de embedding de 5.376 y una ventana maxima de 32.768 tokens. Usa pooling del ultimo token y normalizacion L2 para obtener el vector final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma3_text) |
| Parametros totales | 27.009.346.304 (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo usa dtype "auto") |
| Idiomas soportados | 100 idiomas (multilingue): af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 54,1 GB) |
| Libreria | sentence-transformers, transformers |
| Pipeline | feature-extraction |
| Dimension de embedding | 5.376 |
| Pooling | Ultimo token + normalizacion L2 |

## Arquitectura y entrenamiento

El modelo adopta una arquitectura transformer decoder-only (etiquetada `gemma3_text` en los metadatos), reutilizada como extractor de caracteristicas. El embedding se obtiene tomando la representacion del ultimo token (last-token pooling) y normalizandola con norma L2, segun el codigo de referencia de la model card. Esta configuracion difiere de los encoder-only clasicos y permite aprovechar la ventana de 32.768 tokens para textos largos.

El entrenamiento se realizo con objetivos de aprendizaje contrastivo sobre una mezcla a gran escala de datasets multilingues que cubren tareas diversas. La model card indica que las variantes de 270M y 0,6B incorporan ademas destilacion de conocimiento desde modelos de embedding mayores; no se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO, datos no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings densos de texto multilingues para recuperacion, similitud semantica, clustering, clasificacion, bitext mining y reranking.
- Soporte de instrucciones especificas por tarea en el formato `Instruct: {tarea}\nQuery: {consulta}`, asi como prompts preconfigurados en `config_sentence_transformers.json` (`web_search_query`, `sts_query`, `bitext_query`).
- Manejo de secuencias largas de hasta 32.768 tokens, adecuado para documentos extensos.
- Cobertura multilingue amplia (100 idiomas), incluidas lenguas de bajos recursos y escrituras no latinas.
- Compatibilidad con las librerias `sentence-transformers` y `transformers` (extraccion de features).
- Compatibilidad declarada con Text Embeddings Inference (TEI) y con endpoints (tag `endpoints_compatible`).
- No es un modelo conversacional: no genera texto ni dispone de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Recuperacion aumentada (RAG) multilingue: generar embeddings de consultas y fragmentos de documentos en cualquiera de los 100 idiomas, con ventana de 32.768 tokens para trocear y representar documentos largos sin perder contexto.
- Motor de busqueda semantica: indexar corpus heterogeneos (documentacion tecnica, articulos, tickets) y recuperar pasajes relevantes mediante similitud coseno entre embeddings normalizados.
- Clustering de feedback de clientes: agrupar reseñas o incidencias en varios idiomas por tematica para su priorizacion, aprovechando que los embeddings son comparables entre lenguas.
- Clasificacion de textos por similitud de prototipos: asignar categorias en pipelines de moderacion o enrutamiento de correos comparando cada embedding con vectores de referencia por clase, sin entrenar un clasificador especifico.
- Bitext mining y deteccion de duplicados: emparejar frases equivalentes entre idiomas (por ejemplo, para construir corpus paralelos) o detectar documentos casi identicos en una base de conocimiento.
- Reranking de resultados: reordenar candidatos devueltos por un buscador lexico calculando puntuaciones de similitud consulta-pasaje con los embeddings del modelo.
- Deduplicacion de datasets de entrenamiento: calcular vectores de millones de registros multilingues y eliminar duplicados o casi duplicados con umbrales de similitud.

## Benchmarks y rendimiento

Datos declarados por la model card en Multilingual MTEB v2 (fecha de publicacion del modelo):

| Modelo | Parametros | Dimension de embedding | Max tokens | MTEB v2 |
|---|---|---|---|---|
| harrier-oss-v1-270m | 270M | 640 | 32.768 | 66,5 |
| harrier-oss-v1-0.6b | 0.6B | 1.024 | 32.768 | 69,0 |
| harrier-oss-v1-27b | 27B | 5.376 | 32.768 | 74,3 |

La model card afirma que la familia alcanza resultados estado del arte en Multilingual MTEB v2 en la fecha de lanzamiento. No se han publicado en la informacion disponible resultados desglosados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), dado que el modelo es un extractor de embeddings y no un generador.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision bf16/fp16 los 27B parametros requieren aproximadamente 54 GB solo de pesos, mas memoria para activaciones y la cache de atencion (que crece con la longitud; con 32.768 tokens puede ser significativa). No hay datos publicados de cuantizacion especifica para este modelo.
- GPU recomendadas: aceleradores con 80 GB de memoria (A100 80GB, H100 80GB, H200, B200) para cargar los pesos sin cuantizar. Para las variantes de la familia (270M y 0,6B) bastaria una GPU consumer como RTX 4090.
- GPU consumer: la version de 27B no cabe en tarjetas de 24 GB (RTX 4090, 3090) en bf16 ni en 48 GB (RTX A6000) en bf16 de forma holgada; requeriria cuantizacion (no publicada) o descarga a CPU/RAM.
- Opciones de despliegue: `sentence-transformers` y `transformers` (ejemplo oficial), Text Embeddings Inference (TEI) segun los tags del repositorio, y servicios de endpoints compatibles. No se menciona soporte verificado de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB v2 (multilingue) | Licencia |
|---|---|---|---|---|
| harrier-oss-v1-27b | 27B | 32.768 | 74,3 | MIT |
| harrier-oss-v1-0.6b | 0.6B | 32.768 | 69,0 | MIT |
| harrier-oss-v1-270m | 270M | 32.768 | 66,5 | MIT |

Alternativas de otros proveedores (por ejemplo, embeddings multilingues de E5, BGE-M3 o Qwen3-Embedding) no estan documentadas en la informacion proporcionada, por lo que no se dispone de comparacion directa fiable.

## Limitaciones y advertencias

- Riesgo de sesgo: entrenado sobre datos multilingues de origen web no documentados en detalle; no se publica analisis de sesgos.
- No es un generador: no debe usarse para responder preguntas ni para tareas de generacion; solo produce vectores.
- Alucinacion: no aplica en el sentido de generacion de texto, pero la similitud semantica puede producir recuperaciones incorrectas si los umbrales no estan calibrados.
- Calidad desigual por idioma: aunque se declaran 100 idiomas, el rendimiento en lenguas de bajos recursos no se detalla.
- Repositorio espejo: el ID publico es `supermanai6666/harrier-oss-v1-27b` (0 descargas, 0 likes), que reproduce la model card de `microsoft/harrier-oss-v1-27b`; conviene contrastar pesos e integridad con el repositorio oficial antes de usarlo en produccion.
- Consumo de memoria elevado: 54,1 GB de repo y ~54 GB de VRAM en bf16; la ventana de 32.768 tokens incrementa el coste de atencion.
- Licencia MIT: permisiva para uso comercial, pero no exime de verificar condiciones de los datos de preentrenamiento subyacentes.
- No hay informacion disponible sobre cuantizaciones listas para usar (GGUF, AWQ, GPTQ).

## Enlaces

- Hugging Face (repositorio publicado): https://huggingface.co/supermanai6666/harrier-oss-v1-27b
- Modelo original de Microsoft: https://huggingface.co/microsoft/harrier-oss-v1-27b
- Variante 270M: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Variante 0.6B: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Leaderboard multilingue MTEB v2: https://huggingface.co/spaces/mteb/leaderboard
