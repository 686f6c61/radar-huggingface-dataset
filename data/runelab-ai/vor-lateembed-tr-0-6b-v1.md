# runelab-ai/Vor-LateEmbed-TR-0.6B-v1

## Resumen
Vör-LateEmbed-TR v1 (ID `runelab-ai/Vor-LateEmbed-TR-0.6B-v1`) es un modelo de recuperacion de informacion en turco basado en interaccion tardia (late interaction) al estilo ColBERT, con representaciones multi-vector y puntuacion MaxSim. Lo desarrolla RuneLab.ai como un ajuste fino (fine-tune con LoRA) del modelo `perplexity-ai/pplx-embed-v2-late-0.6b`, y esta orientado a busqueda semantica y generacion aumentada por recuperacion (RAG) sobre corpus en turco y mixtos turco-ingles. Segun su model card, el modelo cuenta con 594,5 millones de parametros (340,2 millones si se excluye la tabla de embeddings de tokens) y mantiene la misma interfaz y longitud de tokens que su modelo base.

El problema que resuelve es la baja calidad de recuperacion en turco de los retrievers multilingues genericos, que suelen rendir mejor en ingles. Al comparar cada token de la consulta con cada token del pasaje, la interaccion tardia conserva el detalle de terminos exactos y documentos largos que se pierde al comprimir un pasaje en un unico vector. Su relevancia actual radica en que mejora al modelo base en los cinco conjuntos de evaluacion oficiales en turco que se midieron, con una ganancia media de +1,62 nDCG@10, sin aumentar el tamano del modelo ni cambiar la API.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y espacio de repositorio de 2,4 GB. No es un modelo generativo: su unica funcion es la recuperacion y el reranking, por lo que debe desplegarse junto a un indice multi-vector o como etapa de reordenacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con interaccion tardia (multi-vector, ColBERT, MaxSim); modelo base Qwen3.5 segun las etiquetas del repo |
| Parametros totales | 594,5 millones (340,2 millones sin la tabla de embeddings de tokens) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card indica la misma longitud de tokens que el modelo base, sin cifra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Tamano del repositorio | 2,4 GB |
| Modelo base | perplexity-ai/pplx-embed-v2-late-0.6b |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de interaccion tardia: en lugar de producir un vector por documento, genera un vector por token tanto para la consulta como para el pasaje y calcula la relevancia mediante MaxSim, que suma, para cada token de la consulta, el maximo producto escalar frente a los tokens del pasaje. Esta estrategia, propia de la familia ColBERT, permite una recuperacion mas fina que los embeddings de vector unico, a costa de requerir un indice multi-vector.

El entrenamiento consiste en un ajuste fino mediante LoRA del modelo `perplexity-ai/pplx-embed-v2-late-0.6b` (con pesos base de la arquitectura etiquetada como `qwen3_5`). Los datos de entrenamiento no se detallan en la informacion disponible; en la model card aparecen como conjuntos de evaluacion SciFact-TR, ArguAna-TR, FiQA-TR, SciDocs-TR y NFCorpus-TR, ademas de XQuAD (configuracion tr) y NanoBEIR-en. No consta en la informacion proporcionada si se emplearon etapas de RLHF ni el numero exacto de tokens de entrenamiento.

## Capacidades
- Recuperacion de pasajes en turco mediante interaccion tardia con puntuacion MaxSim.
- Reordenacion (reranking) de candidatos obtenidos por otro retriever o por un indice multi-vector.
- Busqueda semantica sobre colecciones mixtas turco-ingles.
- Integracion con la libreria `sentence-transformers`.
- Capacidad en ingles y en documentos visuales (ViDoRe) en el mismo nivel que el modelo base, segun la model card.
- No soporta generacion de texto, chat, tool calling ni razonamiento multi-paso: es un modelo de recuperacion, no un modelo de lenguaje.

## Casos de uso
- Motor de busqueda empresarial en turco: indexar los documentos de la organizacion como multiples vectores por token y recuperar pasajes relevantes con MaxSim, aprovechando la mejora frente al modelo base en los conjuntos oficiales en turco.
- RAG sobre corpus turcos: usar el modelo como retriever de primera fase o como reordenador de los candidatos devueltos por un retriever de vector unico, de modo que el LLM generador reciba pasajes mas pertinentes.
- Asistente de documentacion tecnica turca o mixta: con los 594,5 millones de parametros y la misma API que el modelo base, se puede desplegar en servidores modestos y reutilizar la infraestructura existente volviendo a indexar el corpus.
- Reordenacion en comercio electronico o catalogos: para consultas con terminos exactos (referencias, modelos, marcas), la comparacion token a token evita perder detalle en documentos largos como fichas de producto.
- Investigacion en recuperacion turca: punto de partida publico bajo Apache 2.0 para estudiar interaccion tardia en turco y reproducir los resultados de TurkColBERT.
- Atencion al ciudadano o bases normativas en turco: recuperar articulos o fragmentos concretos de textos largos donde la coincidencia de terminos especificos es critica; debe limitarse a sugerencia y no tomarse como asesoramiento legal sin revision humana.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (tarea de recuperacion, metrica nDCG@10, division test; los valores de SciFact-TR a NFCorpus-TR son medias por conjunto). Segun la model card, las cinco primeras filas corresponden a TurkColBERT; la comparacion con el modelo base se obtiene del texto de la model card, no como cifra por conjunto en el model-index.

| Conjunto | nDCG@10 Vor v1 | nDCG@10 base (segun model card) | Diferencia |
|---|---|---|---|
| SciFact-TR | 71,23 | no disponible | +1,04 (dentro del ruido, segun el autor) |
| ArguAna-TR | 42,03 | no disponible | +0,18 (dentro del ruido, segun el autor) |
| FiQA-TR | 31,46 | no disponible | +2,96 |
| SciDocs-TR | 14,48 | no disponible | +1,86 |
| NFCorpus-TR | 31,66 | no disponible | +2,09 |
| Media TurkColBERT (5 conjuntos) | 38,17 | 36,54 | +1,62 (IC 95% bootstrap emparejado: +1,27 a +2,00) |
| XQuAD-TR (recuperacion de pasajes) | 97,49 | 97,04 | +0,45 |
| NanoBEIR English (media de 6) | 70,20 | 69,10 | +1,10 |
| ViDoRe | 99,04 | 99,08 | -0,04 |

Todos los resultados del model-index estan marcados con `verified: false`, es decir, no han sido verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 594,5 millones de parametros en safetensors y un repo de 2,4 GB, los pesos en fp32 ocuparian aproximadamente 2,4 GB y en fp16 unos 1,2 GB; el indice multi-vector anade almacenamiento proporcional al numero de tokens indexados.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamano, encajaria en tarjetas de consumo actuales, pero no hay datos de referencia.
- Opciones de despliegue: `sentence-transformers` (libreria oficial declarada). No consta soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito funcional: necesita un indice multi-vector o un pipeline de reordenacion; no sirve como embedding de vector unico sin cambios en el indice.

## Comparativa con modelos similares
En la informacion disponible solo aparecen como referencias el modelo base y una mencion a un modelo legal turco de la misma casa; no hay cifras detalladas de alternativas.

| Modelo | Parametros | Contexto | nDCG@10 TurkColBERT (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vör-LateEmbed-TR v1 | 594,5M | no disponible | 38,17 | Apache 2.0 | Hugging Face |
| perplexity-ai/pplx-embed-v2-late-0.6b (base) | no disponible | no disponible | 36,54 | no disponible | Hugging Face (base declarada) |
| Kenning Turkish Legal | no disponible | no disponible | no disponible | no disponible | pagina de RuneLab (embedding legal de vector unico) |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto ni conversaciones; usarlo fuera de recuperacion o reranking no es su proposito.
- No es un reemplazo directo de un modelo de embedding de vector unico: genera un vector por token y requiere indice multi-vector o reordenacion; adoptarlo implica reindexar el corpus.
- Las ganancias en SciFact-TR (+1,04) y ArguAna-TR (+0,18) estan dentro del ruido segun la propia model card; FiQA-TR obtiene un nDCG@10 de 31,46 y SciDocs-TR de 14,48, cifras bajas en terminos absolutos.
- Riesgo de resultados poco relevantes o incorrectos en dominios fuera de los evaluados; la model card excluye explicitamente tomar decisiones medicas, legales o financieras sin revision humana.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Consumo de memoria y latencia mayores que un modelo de vector unico equivalente, al almacenar y comparar multiples vectores por documento (no hay cifras publicadas).
- Todos los benchmarks declarados estan sin verificar (`verified: false`).
- Riesgo de alucinacion no aplicable en sentido estricto por no ser generativo, pero los pasajes devueltos pueden ser irrelevantes si la consulta o el corpus quedan fuera de dominio; la calidad de la respuesta final en un RAG dependera del LLM generador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/runelab-ai/Vor-LateEmbed-TR-0.6B-v1
- Pagina del modelo (EN): https://runelab.ai/en/models/vor-lateembed-tr
- Pagina del modelo (TR): https://runelab.ai/models/vor-lateembed-tr
- Catalogo de modelos de RuneLab: https://runelab.ai/en/models/
- Articulo sobre RAG (EN): https://runelab.ai/en/blog/post/how-rag-finds-answers
- Articulo sobre RAG (TR): https://runelab.ai/blog/post/rag-yanitlari-nasil-bulur
- Modelo legal turco mencionado (Kenning Turkish Legal): https://runelab.ai/en/models/kenning-turkish-legal
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
