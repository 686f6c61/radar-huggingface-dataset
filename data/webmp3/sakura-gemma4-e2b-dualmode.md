# webmp3/Sakura-Gemma4-E2B-DualMode

## Resumen

Sakura Gemma 4 E2B DualMode es un prototipo de investigacion publicado por el usuario webmp3 que combina en un unico backbone dos funcionalidades habitualmente separadas: generacion de texto autoregresiva y generacion de embeddings densos para recuperacion (retrieval). El modelo parte de `google/gemma-4-E2B-it` como columna vertebral compartida y anade un adaptador LoRA y una cabeza de proyeccion que permiten obtener vectores de 768 dimensiones sin cargar un segundo modelo de embeddings en memoria. La destilacion se realiza desde `google/embeddinggemma-2`, que actua unicamente como profesor durante el entrenamiento y no se fusiona en los pesos ni se requiere en tiempo de ejecucion.

La propuesta resulta relevante para stacks de RAG local donde tipicamente conviven un generador y un embedder. DualMode reduce el coste de memoria en aproximadamente 267,4 M de parametros (unos 510 MB en BF16) frente a mantener EmbeddingGemma 2 de forma independiente. El sobrecoste anadido sobre el checkpoint base es minimo: 3.555.328 parametros (6,78 MB en BF16), lo que representa un 0,0694 % de los 5.123 B parametros almacenados del modelo original.

Se trata de una version Phase 3 / v0.2, con una Phase 2 / v0.1 conservada en el historial git del repositorio. El autor la posiciona explicitamente como prototipo de investigacion y modelo comunitario, sin vinculacion oficial con Google, y advierte que no es un reemplazo directo de EmbeddingGemma 2 ni es compatible a nivel de indice con los vectores que este produce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B-it) con modo dual: atencion causal para generacion y atencion bidireccional para embeddings |
| Parametros totales | 5.123 B almacenados en el checkpoint base; 2.257 B densos de texto; sobrecoste del adaptador de 3.555.328 parametros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento y evaluacion limitados a 128 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe version GGUF con parche de llama.cpp) |
| Idiomas soportados | en, de |
| Licencia | gemma |
| Formato de pesos | Safetensors (adaptador + runtime Python) y GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de Gemma 4 E2B-it, que comparte claves y valores (K/V) entre sus ultimas 20 capas: las capas 15 a 34 leen las K/V de capas anteriores. Esa particularidad condiciona el diseno del adaptador. En modo generacion, el adaptador se bypassa por completo y el comportamiento es identico bit a bit al de Gemma 4 original. En modo embedding se activa atencion bidireccional, un LoRA de rango 16 (alpha 32) aplicado solo a `q_proj` y `o_proj` en las capas 15 a 33 (38 modulos), se toma el estado oculto tras la capa 33 (hidden_states[34], antes de la normalizacion final), se aplica mean pooling sobre los tokens validos, una proyeccion lineal 1536 a 768 sin sesgo y normalizacion L2. El modelo soporta MRL, de modo que los vectores pueden truncarse a 768, 512, 256 o 128 dimensiones.

El desglose de parametros anadidos es: cabeza de embedding Linear(1536 a 768, sin bias) con 1.179.648 parametros (2,25 MB en BF16) y LoRA de 2.375.680 parametros (4,53 MB en BF16). La eleccion de solo `q_proj` y `o_proj` en las capas 15 a 33 responde a que el LoRA sobre `k_proj` y `v_proj` en esas capas no tiene efecto por el sharing de K/V, y la capa 34 queda despues del estado oculto que se agrupa. La Phase 2 (rango 8, q/k/v/o, capas 27 a 34) contenia modulos muertos por este motivo. La destilacion se realiza desde EmbeddingGemma 2 con prompts diferenciados: `task: search result | query: ` para consultas y `title: <title> | text: ` para documentos. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo Generate, con comportamiento identico al de Gemma 4 E2B-it.
- Generacion de embeddings densos de 768 dimensiones en modo Embed para recuperacion semantica.
- Soporte de MRL (Matryoshka Representation Learning): vectores truncables a 512, 256 y 128 dimensiones.
- Recuperacion densa (dense retrieval) para pipelines de RAG.
- Similitud semantica entre frases (sentence-similarity).
- Feature extraction mediante el pipeline de transformers.
- Capacidades multilingues limitadas a ingles y aleman segun los metadatos.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- RAG local con un unico modelo residente: el mismo backbone genera la respuesta y produce los vectores de recuperacion, eliminando la necesidad de cargar EmbeddingGemma 2 en paralelo y ahorrando unos 510 MB en BF16.
- Busqueda semantica en corpus cientificos: los resultados en SciFact (Recall@10 de 0,8733 y MRR de 0,7097) lo hacen utilizable para recuperacion de articulos en dominios academicos en ingles.
- Recuperacion en dominios biomedicos y de nutricion: NFCorpus alcanza MRR de 0,3262 y Recall@10 de 0,482, adecuado para busquedas exploratorias donde se tolera menor precision que con el profesor.
- Sistemas con restricciones de memoria en GPU consumer: el adaptador de 6,78 MB permite anadir retrieval a un despliegue existente de Gemma 4 E2B sin rehacer el stack.
- Indexacion con vectores truncados: gracias a MRL, se pueden usar vectores de 256 o 128 dimensiones para reducir el tamano del indice a costa de calidad, util en despliegues con almacenamiento limitado.
- Prototipado e investigacion en destilacion de embeddings: sirve como referencia para estudiar la transferencia de un profesor de retrieval a un backbone generativo con LoRA de bajo rango.
- Aplicaciones en aleman e ingles: busqueda documental bilingue dentro de esos dos idiomas, los unicos declarados.

## Benchmarks y rendimiento

Evaluacion externa fuera de dominio (subconjunto de 500 documentos, maximo 128 tokens, comparacion profesor EmbeddingGemma 2 frente a este modelo sobre los mismos textos):

| Benchmark | MRR profesor | MRR este modelo | MRR vs profesor | nDCG@10 profesor / este | nDCG vs profesor |
|---|---:|---:|---:|---:|---:|
| MTEB SciFact test (300 consultas) | 0,8971 | 0,7097 | 79,1 % | 0,9137 / 0,7413 | 81,1 % |
| MTEB NFCorpus test (249 consultas) | 0,4609 | 0,3262 | 70,8 % | 0,3099 / 0,1906 | 61,5 % |

Detalle en SciFact (estudiante a estudiante): Recall@1 0,6233, Recall@5 0,8067, Recall@10 0,8733. En espacio cruzado: consulta del estudiante contra documentos del profesor, MRR 0,7190; consulta del profesor contra documentos del estudiante, MRR 0,7517. En NFCorpus: Recall@1 0,241, Recall@5 0,418, Recall@10 0,482. Como referencia, la Phase 2 (v0.1) obtenia en SciFact un MRR de 0,0380, es decir, un 4,2 % del profesor. El profesor a 512 tokens alcanza MRR 0,935 en SciFact, por encima de las cifras mostradas aqui, que se limitan a 128 tokens.

## Requisitos de hardware

- El checkpoint base Gemma 4 E2B-it almacena 5.123 B parametros; el adaptador anade solo 6,78 MB en BF16, por lo que el requisito de VRAM lo domina el backbone.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; depende de la cuantizacion del backbone base, que no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU consumer: no confirmado en la informacion disponible; el reducido tamano del adaptador sugiere que, si el backbone base cabe, el modo embedding no anade presion significativa de memoria.
- Opciones de despliegue: transformers (libreria declarada), runtime Python propio del repositorio y llama.cpp mediante la version GGUF con un parche pequeno.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura Gemma 4 E2B DualMode | 5.123 B almacenados + 3,56 M de adaptador | no disponible (evaluado a 128 tokens) | Generacion + embeddings 768d en un backbone | gemma | Hugging Face, Safetensors y GGUF |
| google/embeddinggemma-2 | 271,00 M (516,89 MB en BF16) | no disponible | Solo embeddings | gemma | Hugging Face |
| google/gemma-4-E2B-it | 5.123 B almacenados | no disponible | Solo generacion | gemma | Hugging Face |

Frente a EmbeddingGemma 2, este modelo pierde entre un 21 % y un 29 % de MRR en los benchmarks externos, pero evita cargar un segundo modelo y aporta generacion en el mismo backbone. Frente a Gemma 4 E2B-it, anade retrieval con un sobrecoste de 6,78 MB y sin alterar la generacion. No se dispone de comparacion con otros modelos duales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion: el propio autor lo califica como tal, no como producto listo para produccion.
- No es un reemplazo directo de EmbeddingGemma 2 y no es compatible a nivel de indice con sus vectores; hay que reindexar con este modelo si se migra.
- Calidad de retrieval inferior al profesor: 79,1 % de MRR en SciFact y 70,8 % en NFCorpus, con nDCG en NFCorpus al 61,5 %.
- Entrenamiento y evaluacion limitados a 128 tokens; no se documenta comportamiento en contextos largos.
- Idiomas restringidos a ingles y aleman.
- Licencia Gemma: conviene revisar los terminos de uso comercial asociados a la licencia Gemma antes de desplegar.
- Riesgo de alucinacion en modo generacion heredado del modelo base Gemma 4 E2B-it; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La version GGUF requiere un parche de llama.cpp, lo que anade complejidad de despliegue.
- El repositorio es de caracter comunitario, sin soporte oficial de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Sakura-Gemma4-E2B-DualMode
- Version GGUF: https://huggingface.co/webmp3/Sakura-Gemma4-E2B-EmbeddingGemma2-DualMode-GGUF (el autor indica que el enlace estara activo cuando el repositorio sea publico)
- Modelo base de generacion: https://huggingface.co/google/gemma-4-E2B-it
- Profesor de embeddings: https://huggingface.co/google/embeddinggemma-2
