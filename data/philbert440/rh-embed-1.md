# philbert440/rh-embed-1

## Resumen

`rh-embed-1` es un modelo de embeddings multimodal (texto, codigo y vision) de 0,8B de parametros, desarrollado por philbert440 como pieza del ecosistema RivetHub Memory y companero del LLM `philbert440/rivet-1`. Se construye sobre el backbone `Qwen/Qwen3.5-0.8B-Base` (752,4M de parametros de texto y codigo mas una torre de vision nativa de 100,6M, 852.985.920 parametros totales) y su proposito principal es la recuperacion semantica de alta precision para memorias de agentes de codigo, codigo fuente, corpus BEIR y documentos visuales, todo en un unico modelo compacto bajo licencia Apache-2.0.

Su relevancia actual radica en dos decisiones tecnicas: el uso de representaciones Matryoshka (1024d / 512d / 256d) con instruction dropout de 0,30, que permite truncar dimensiones y operar con o sin prefijo de instruccion sin degradar el rendimiento; y un entrenamiento en dos fases donde la segunda congela al 100% el backbone de lenguaje y solo alinea la torre de vision, lo que garantiza deriva textual nula (`max_abs_diff = 0,00000000`, `min_cos = 0,99999994`). El resultado es un embedder que compite con `OpenEmbed-0.8B` y supera a `BGE-M3` en recuperacion de codigo, con vision nativa y licencia comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-0.8B-Base + torre de vision nativa con proyector) |
| Parametros totales | 852.985.920 (752,4M texto/codigo + 100,6M vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: `f16`, `q8_0`, `q6_k`, `q5_k_m`, `q4_k_m`; MLX: 8-bit y 4-bit; safetensors en precision completa |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (con `mmproj-f16` para vision), MLX |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B-Base` y anade una torre de vision nativa con proyector. El entrenamiento se divide en dos fases. La fase 1 cubre texto, codigo, BEIR y memoria de agentes mediante destilacion contrastiva Matryoshka en dimensiones de 1024, 512 y 256, con instruction dropout de 0,30 para que las consultas funcionen igual con o sin prefijo de prompt. La fase 2 realiza alineacion multimodal de vision con el texto congelado: el backbone de lenguaje completo (752,4M) queda con `requires_grad=False` y solo se entrena el encoder y proyector visual (`model.visual.*`, 100,6M) sobre documentos visuales, capturas de interfaz, diagramas y graficos.

El autor declara que el entrenamiento usa exclusivamente datos publicos y sinteticos de tipo clean-room, sin transcripciones privadas, y que todos los conjuntos externos de evaluacion estan bloqueados contra el conjunto de entrenamiento para evitar solapamiento. La innovacion principal es esa congelacion del backbone en la fase 2, que evita el deterioro de las representaciones textuales al incorporar vision.

## Capacidades

- Generacion de embeddings de texto y codigo para busqueda semantica y recuperacion.
- Embeddings multimodales de vision: documentos escaneados, capturas de interfaz, diagramas y graficos.
- Representaciones Matryoshka truncables a 1024, 512 y 256 dimensiones.
- Funcionamiento robusto sin prefijo de instruccion (modo `raw`), con rendimiento casi identico al modo instruido.
- Recuperacion especifica para memoria de agentes de codigo (suite `rh_clean`).
- Recuperacion sobre corpus BEIR y sobre benchmarks de codigo tipo CoIR (APPS, Text2SQL sintetico).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo; se usa como componente de recuperacion dentro de esos sistemas.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Memoria persistente de agentes de codigo: el modelo indexa fragmentos de conversacion, decisiones y contexto de repositorio en un almacen vectorial; con 0,8493 de nDCG@10 en la suite `rh_clean` es adecuado para recuperar el contexto relevante en cada turno de un agente.
- Busqueda semantica sobre documentacion tecnica y codigo fuente: con 0,6147 en Code-2 y 0,9083 en Text2SQL sintetico, sirve para localizar funciones, consultas SQL y fragmentos de codigo a partir de descripciones en lenguaje natural.
- RAG sobre documentos visuales: al incorporar vision nativa, permite indexar PDFs escaneados, capturas de pantalla e informes con tablas (44,31% de media en ViDoRe) y recuperarlos con consultas textuales.
- Recuperacion en pipelines de CI/CD para revision de codigo: el embedder puede alimentar un sistema que busque patrones o cambios previos similares en el historial del repositorio antes de aprobar un merge.
- Sistemas de atencion al cliente con base de conocimiento: indexacion de articulos y FAQ en 512 o 256 dimensiones para reducir coste de almacenamiento y latencia de busqueda, manteniendo 0,8200 y 0,7817 de nDCG@10 respectivamente.
- Clasificacion y deduplicacion de incidencias: comparar embeddings de tickets o issues para agrupar duplicados y enrutar al equipo correcto.
- Busqueda visual en catalogos o interfaces: indexar capturas de UI y diagramas para que un asistente localice la pantalla o el grafico relevante ante una consulta textual.
- Despliegue local en estaciones de trabajo: las exportaciones GGUF y MLX permiten ejecutar el modelo en Apple Silicon o con `llama.cpp` sin depender de la nube.

## Benchmarks y rendimiento

Gate 1: holdouts externos de texto y codigo y memoria de agentes zero-shot (nDCG@10).

| Modelo | Parametros | Licencia | Vision | Agent Memory (`rh_clean`) | Ext-5 Avg | Ext-5 @512d | BEIR-3 | Code-2 |
|---|---|---|---|---|---|---|---|---|
| `rh-embed-1` (inst) | 0,8B | Apache-2.0 | Si | 0,8493 | 0,5231 | 0,5064 | 0,4620 | 0,6147 |
| `rh-embed-1` (raw, sin prompt) | 0,8B | Apache-2.0 | Si | 0,8440 | 0,5223 | 0,5064 | 0,4623 | 0,6124 |
| `OpenEmbed-0.8B` | 0,8B | CC-BY-NC | Si | 0,7969 | 0,5138 | 0,5021 | 0,4879 | 0,5526 |
| `BGE-M3` | 0,57B | MIT | No | 0,8535 | 0,4497 | 0,4317 | 0,4522 | 0,4459 |
| `Qwen3-Embedding-0.6B` (raw) | 0,6B | Apache-2.0 | No | 0,6062 | 0,5682 | 0,5557 | 0,4841 | 0,6942 |
| `Qwen3-Embedding-0.6B` (inst) | 0,6B | Apache-2.0 | No | 0,8586 | 0,5827 | 0,5740 | 0,5014 | 0,7046 |
| `Qwen3-Embedding-4B` (referencia 5x mayor) | 4,0B | Apache-2.0 | No | 0,8540 | 0,6712 | 0,6493 | 0,5597 | 0,8384 |

Desglose por suite (nDCG@10):

| Suite | inst @ 1024d | inst @ 512d | inst @ 256d | raw @ 1024d |
|---|---|---|---|---|
| RivetHub Memory (`rh_clean`) | 0,8493 | 0,8200 | 0,7817 | 0,8440 |
| SciFact (BEIR) | 0,6346 | 0,6186 | 0,5754 | 0,6414 |
| NFCorpus (BEIR) | 0,3120 | 0,2990 | 0,2644 | 0,3018 |
| ArguAna (BEIR) | 0,4395 | 0,4383 | 0,4275 | 0,4435 |
| APPS (CoIR Code) | 0,3210 | 0,2795 | 0,2194 | 0,3075 |
| Synthetic-Text2SQL (CoIR Code) | 0,9083 | 0,8969 | 0,8588 | 0,9172 |

Fase 2: recuperacion multimodal (ViDoRe, nDCG@10, 300 elementos de test por suite).

| Modelo | Parametros | Licencia | ViDoRe Avg | DocVQA | InfoVQA | TabFQuAD | Deriva textual fase 2 |
|---|---|---|---|---|---|---|---|
| `rh-embed-1` (inst) | 0,8B | Apache-2.0 | 44,31% | 36,15% | 55,82% | 40,96% | `0,00000000` max diff (`min_cos 0,99999994`) |
| `rh-embed-1` (raw) | 0,8B | Apache-2.0 | 44,34% | 35,24% | 55,74% | 42,03% | `0,00000000` max diff |
| `OpenEmbed-0.8B` (ref) | 0,8B | CC-BY-NC | 63,01% | 53,73% | 78,91% | 56,40% | Entrenamiento conjunto (no comercial) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,0 GB en precision completa; con cuantizacion GGUF `q4_k_m` el peso ronda los 0,5 GB, con `f16` alrededor de 1,7 GB. La torre de vision anade el `mmproj-f16` correspondiente.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para texto en cuantizacion; para vision en `f16` se recomienda 4-6 GB. El autor publica una guia de despliegue local en V100.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4070 o RTX 4090, y tambien en Apple Silicon mediante las exportaciones MLX de 8 y 4 bits.
- Opciones de despliegue: `sentence-transformers`, `llama.cpp` (GGUF), MLX en Apple Silicon y el servicio gestionado RivetHub Cloud.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Agent Memory | Ext-5 Avg | Licencia |
|---|---|---|---|---|---|---|
| `rh-embed-1` | 0,8B | No disponible | Si | 0,8493 | 0,5231 | Apache-2.0 |
| `OpenEmbed-0.8B` | 0,8B | No disponible | Si | 0,7969 | 0,5138 | CC-BY-NC |
| `BGE-M3` | 0,57B | No disponible | No | 0,8535 | 0,4497 | MIT |
| `Qwen3-Embedding-0.6B` | 0,6B | No disponible | No | 0,8586 | 0,5827 | Apache-2.0 |

Frente a `OpenEmbed-0.8B`, `rh-embed-1` gana 0,93 puntos en Ext-5 y 5,24 puntos en memoria de agentes, con licencia comercial Apache-2.0 en lugar de CC-BY-NC, aunque pierde en ViDoRe (44,31% frente a 63,01%). Frente a `BGE-M3`, gana 7,34 puntos en Ext-5 y 16,88 en recuperacion de codigo, y anade vision. Frente a `Qwen3-Embedding-0.6B`, pierde en Ext-5 y Code-2 pero gana de forma notable en memoria de agentes en modo `raw` (0,8440 frente a 0,6062).

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- El rendimiento en ViDoRe es inferior al de `OpenEmbed-0.8B` (44,31% frente a 63,01%), por lo que no es la mejor opcion para recuperacion visual pura.
- En BEIR-3 (0,4620) y en APPS (0,3210) queda por debajo de `Qwen3-Embedding-0.6B` (0,5014 y 0,7046 respectivamente).
- La longitud de contexto no esta publicada; conviene verificar el limite real antes de indexar documentos largos.
- Al ser un modelo de embeddings, no genera texto ni ejecuta herramientas; su utilidad depende de un sistema de recuperacion externo.
- Riesgo de alucinacion no aplica directamente al modelo, pero si a los sistemas RAG que lo usan: la calidad de la respuesta final depende del LLM que consuma los fragmentos recuperados.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento son declarados por el autor como publicos y sinteticos; no hay auditoria independiente disponible.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/rh-embed-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- LLM companero: https://huggingface.co/philbert440/rivet-1
- Coleccion RivetHub Memory: https://huggingface.co/collections/philbert440/rivethub-memory
- Exportaciones GGUF: https://huggingface.co/philbert440/rh-embed-1-GGUF
- Exportacion MLX 8-bit: https://huggingface.co/philbert440/rh-embed-1-MLX-8bit
- Exportacion MLX 4-bit: https://huggingface.co/philbert440/rh-embed-1-MLX-4bit
- Pagina del modelo y benchmarks: https://rivethub.ai/rh-embed-1.html
- Guia local V100 y resultados de serving: https://philtompkins.com/models/rh-embed-1
- Documentacion de autoalojamiento: https://rivethub.dev/memory-service.html
- Aplicacion de escritorio y plugin T3: https://rivethub.io/download.html
- RivetHub Cloud: https://rivethub.cloud/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
