# philbert440/rh-embed-1

## Resumen

`rh-embed-1` es un modelo de embeddings multimodales (texto, codigo e imagen) de 0,8B parametros desarrollado por philbert440 como parte de la coleccion RivetHub Memory. Se construye sobre el backbone de texto y codigo `Qwen/Qwen3.5-0.8B-Base` (752,4M de parametros) al que se anade una torre de vision nativa de 100,6M de parametros, alcanzando 852.985.920 parametros totales. Su proposito principal es la busqueda semantica de alta precision en memorias de agentes de codigo, documentos visuales, BEIR y recuperacion de codigo.

El modelo se entrena en dos etapas: una primera de destilacion contrastiva con soporte Matryoshka (1024d / 512d / 256d) y dropout de instruccion (0,30), y una segunda de alineacion multimodal con el backbone de texto completamente congelado, garantizando cero deriva textual (max_abs_diff = 0.00000000, min_cos = 0.99999994). Se distribuye bajo licencia Apache-2.0, lo que lo hace apto para uso comercial, a diferencia de alternativas como OpenEmbed-0.8B (CC-BY-NC).

Es relevante ahora porque ofrece embeddings multimodales en un tamano compacto con licencia permisiva, compite con BGE-M3 y Qwen3-Embedding-0.6B en recuperacion de texto y codigo, y anade capacidad de vision que ninguno de esos dos modelos posee, todo ello con exportaciones a GGUF, MLX y despliegue via SentenceTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-0.8B-Base) + torre de vision nativa con proyector |
| Parametros totales | 852.985.920 (752,4M texto+codigo + 100,6M vision) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, q8_0, q6_k, q5_k_m, q4_k_m (GGUF); MLX 8-bit y 4-bit |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte del backbone `Qwen/Qwen3.5-0.8B-Base` (752,4M de parametros para texto y codigo) y le anade una torre de vision nativa de 100,6M de parametros con proyector. El entrenamiento se realiza en dos etapas sobre datos 100% publicos y sinteticos (cero transcripciones privadas). La etapa 1 se centra en texto, codigo, BEIR y memoria de agentes mediante destilacion contrastiva con soporte Matryoshka en dimensiones 1024d, 512d y 256d, aplicando un dropout de instruccion de 0,30 para que las consultas funcionen igual con o sin prefijo de prompt. La etapa 2 congela el 100% del backbone de lenguaje (requires_grad=False) y alinea unicamente el encoder de vision y el proyector (`model.visual.*`) sobre documentos visuales, capturas de UI, diagramas y graficos.

La innovacion tecnica destacable es la garantia de cero deriva textual tras la alineacion multimodal: el autor reporta max_abs_diff = 0.00000000 y min_cos = 0.99999994, lo que significa que anadir vision no degrada en absoluto los embeddings de texto. Ademas, la robustez sin instruccion es notable: la variante sin prefijo (raw) obtiene 0,5223 en Ext-5 frente a 0,5231 con instruccion, y 0,8440 en Agent Memory.

## Capacidades

- Generacion de embeddings de texto y codigo para busqueda semantica y recuperacion.
- Embeddings multimodales de vision: documentos visuales, capturas de UI, diagramas y graficos.
- Soporte Matryoshka: dimensiones de salida de 1024, 512 y 256 sin reentrenar.
- Funcionamiento con y sin prefijo de instruccion (instruction dropout 0,30).
- Recuperacion orientada a memoria de agentes (agent memory) para sistemas de codigo.
- Recuperacion sobre benchmarks BEIR y CoIR (codigo).
- Salida compatible con la libreria sentence-transformers (feature-extraction).
- Exportaciones para llama.cpp (GGUF) y Apple Silicon (MLX).
- No se documentan capacidades de tool calling, agentes multi-paso ni audio.

## Casos de uso

- Memoria de agentes de codigo: indexar historiales de decisiones y fragmentos de codigo de un agente para recuperar contexto relevante en cada paso, aprovechando su rendimiento de 0,8493 nDCG@10 en Agent Memory.
- Busqueda semantica en documentacion tecnica: generar embeddings de manuales y articulos para un motor de busqueda interna, con buen rendimiento en BEIR (SciFact 0,6346, ArguAna 0,4395).
- Recuperacion de codigo en IDE o CI/CD: indexar repositorios y recuperar funciones o fragmentos relevantes a partir de consultas en lenguaje natural, con 0,6147 nDCG@10 en Code-2.
- Recuperacion de documentos visuales: indexar capturas de pantalla de UI, diagramas y graficos para busqueda multimodal, con 44,31% en ViDoRe y 55,82% en InfoVQA.
- RAG sobre informes con tablas: usar la torre de vision para recuperar paginas de TabFQuAD (40,96%) y alimentar un generador con el contexto correcto.
- Deduplicacion y clustering semantico: calcular embeddings de grandes corpus de texto y codigo para agrupar o eliminar duplicados, usando las dimensiones Matryoshka reducidas (256d) para ahorrar memoria.
- Despliegue en dispositivos Apple Silicon: usar las exportaciones MLX 4-bit/8-bit para ejecutar el embedder localmente en un Mac sin GPU dedicada.
- Servicio de memoria gestionado o autoalojado: integrarse con RivetHub Cloud o con la documentacion de self-hosting para construir un servicio de memoria para agentes.

## Benchmarks y rendimiento

Gate 1 — recuperacion de texto y codigo (nDCG@10):

| Modelo | Params | Licencia | Vision | Agent Memory | Ext-5 Avg | Ext-5 @512d | BEIR-3 | Code-2 |
|---|---|---|---|---|---|---|---|---|
| `rh-embed-1` (inst) | 0,8B | Apache-2.0 | Si | 0,8493 | 0,5231 | 0,5064 | 0,4620 | 0,6147 |
| `rh-embed-1` (raw) | 0,8B | Apache-2.0 | Si | 0,8440 | 0,5223 | 0,5064 | 0,4623 | 0,6124 |
| `OpenEmbed-0.8B` | 0,8B | CC-BY-NC | Si | 0,7969 | 0,5138 | 0,5021 | 0,4879 | 0,5526 |
| `BGE-M3` | 0,57B | MIT | No | 0,8535 | 0,4497 | 0,4317 | 0,4522 | 0,4459 |
| `Qwen3-Embedding-0.6B` (raw) | 0,6B | Apache-2.0 | No | 0,6062 | 0,5682 | 0,5557 | 0,4841 | 0,6942 |
| `Qwen3-Embedding-0.6B` (inst) | 0,6B | Apache-2.0 | No | 0,8586 | 0,5827 | 0,5740 | 0,5014 | 0,7046 |
| `Qwen3-Embedding-4B` | 4,0B | Apache-2.0 | No | 0,8540 | 0,6712 | 0,6493 | 0,5597 | 0,8384 |

Desglose por suite (nDCG@10):

| Suite | inst @ 1024d | inst @ 512d | inst @ 256d | raw @ 1024d |
|---|---|---|---|---|
| RivetHub Memory (rh_clean) | 0,8493 | 0,8200 | 0,7817 | 0,8440 |
| SciFact (BEIR) | 0,6346 | 0,6186 | 0,5754 | 0,6414 |
| NFCorpus (BEIR) | 0,3120 | 0,2990 | 0,2644 | 0,3018 |
| ArguAna (BEIR) | 0,4395 | 0,4383 | 0,4275 | 0,4435 |
| APPS (CoIR Code) | 0,3210 | 0,2795 | 0,2194 | 0,3075 |
| Synthetic-Text2SQL (CoIR Code) | 0,9083 | 0,8969 | 0,8588 | 0,9172 |

Stage 2 — recuperacion multimodal (ViDoRe, nDCG@10, 300 items por suite):

| Modelo | Params | Licencia | ViDoRe Avg | DocVQA | InfoVQA | TabFQuAD | Deriva textual |
|---|---|---|---|---|---|---|---|
| `rh-embed-1` (inst) | 0,8B | Apache-2.0 | 44,31% | 36,15% | 55,82% | 40,96% | 0.00000000 max diff |
| `rh-embed-1` (raw) | 0,8B | Apache-2.0 | 44,34% | 35,24% | 55,74% | 42,03% | 0.00000000 max diff |
| `OpenEmbed-0.8B` | 0,8B | CC-BY-NC | 63,01% | 53,73% | 78,91% | 56,40% | no disponible |
| `Qwen3-VL-Embedding-2B` | 2,0B | Apache-2.0 | 62,40% | 44,85% | 83,11% | 59,24% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en f16 el modelo ocupa aproximadamente 1,7 GB de pesos (852,9M parametros); en q4_k_m alrededor de 0,5 GB, mas overhead de activaciones y del proyector de vision.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para f16; A100, H100 o RTX 4090 para lotes grandes y alto throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) y tambien en CPU via llama.cpp.
- Opciones de despliegue: SentenceTransformers (Python), llama.cpp con los GGUF (`f16`, `q8_0`, `q6_k`, `q5_k_m`, `q4_k_m`, `mmproj-f16`), MLX en Apple Silicon (8-bit y 4-bit), y RivetHub Cloud gestionado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Vision | Agent Memory | Ext-5 | Code-2 | Licencia |
|---|---|---|---|---|---|---|---|
| `rh-embed-1` | 0,8B | no disponible | Si | 0,8493 | 0,5231 | 0,6147 | Apache-2.0 |
| `OpenEmbed-0.8B` | 0,8B | no disponible | Si | 0,7969 | 0,5138 | 0,5526 | CC-BY-NC |
| `BGE-M3` | 0,57B | no disponible | No | 0,8535 | 0,4497 | 0,4459 | MIT |
| `Qwen3-Embedding-0.6B` | 0,6B | no disponible | No | 0,8586 | 0,5827 | 0,7046 | Apache-2.0 |

`rh-embed-1` destaca frente a OpenEmbed-0.8B por su licencia comercial y su mejor rendimiento en Agent Memory (+5,24 puntos) y Code-2, aunque queda por detras en ViDoRe (44,31% frente a 63,01%). Frente a BGE-M3 gana en Ext-5 (+7,34 puntos) y Code-2 (+16,88 puntos) y anade vision. Frente a Qwen3-Embedding-0.6B pierde en Ext-5 y Code-2, pero gana claramente en Agent Memory (0,8493 frente a 0,6062 en la variante raw) y aporta capacidad multimodal.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- La recuperacion multimodal (ViDoRe 44,31%) esta muy por debajo de alternativas como OpenEmbed-0.8B (63,01%) y Qwen3-VL-Embedding-2B (62,40%), por lo que para vision pura puede no ser la mejor opcion.
- El rendimiento en recuperacion de codigo general (Code-2 0,6147) es inferior al de Qwen3-Embedding-0.6B (0,7046) y muy inferior al de Qwen3-Embedding-4B (0,8384).
- En suites BEIR concretas como NFCorpus el rendimiento es bajo (0,3120), lo que sugiere debilidad en ciertos dominios cientificos.
- Riesgo de alusionacion: como modelo de embeddings, no genera texto, pero los resultados de recuperacion pueden ser imprecisos en dominios fuera de su distribucion de entrenamiento.
- La longitud de contexto no esta documentada, lo que dificulta planificar el troceado de documentos largos.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones de los datos de entrenamiento sinteticos y publicos declarados por el autor.
- El modelo tiene 0 likes y un volumen de descargas moderado (1032), por lo que la validacion comunitaria es limitada.
- La garantia de cero deriva textual se refiere a la alineacion de la etapa 2; no implica que el modelo sea inmune a sesgos de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/rh-embed-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo complementario (LLM de memoria y decision): https://huggingface.co/philbert440/rivet-1
- Coleccion RivetHub Memory: https://huggingface.co/collections/philbert440/rivethub-memory
- Exportaciones GGUF: https://huggingface.co/philbert440/rh-embed-1-GGUF
- Exportacion MLX 8-bit: https://huggingface.co/philbert440/rh-embed-1-MLX-8bit
- Exportacion MLX 4-bit: https://huggingface.co/philbert440/rh-embed-1-MLX-4bit
- Pagina del modelo y benchmarks: https://rivethub.ai/rh-embed-1.html
- Documentacion de self-hosting: https://rivethub.dev/memory-service.html
- Descarga de la app de escritorio y plugin T3: https://rivethub.io/download.html
- RivetHub Cloud: https://rivethub.cloud/
- llama.cpp: https://github.com/ggml-org/llama.cpp
