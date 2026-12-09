# nvidia/Nemotron-3.5-Embed-8B-BF16

## Resumen

Nemotron-3.5-Embed-8B-BF16 es un modelo de embeddings densos desarrollado por NVIDIA, disenado para recuperacion multimodal y multilingue de documentos. A diferencia de un LLM generativo, su salida es un vector de tamano fijo que representa la entrada; acepta como documento una pagina de imagen, texto o una combinacion imagen-texto, y como consulta unicamente texto. Esto lo hace adecuado para pipelines de RAG y busqueda semantica sobre corpus heterogeneos donde conviven PDFs escaneados, capturas de tablas y graficos, y fragmentos de texto.

El modelo parte de una arquitectura transformer de 8.381.155.328 parametros (8,38B) en precision BF16. El componente de lenguaje se inicializa desde nvidia/Nemotron-3-Embed-8B-BF16 y permanece congelado durante el ajuste fino, mientras que el codificador visual y el proyector multimodal se inicializan y entrenan a partir de mistralai/Ministral-3-8B-Instruct-2512-BF16. Al congelar el LLM, el modelo conserva exactamente el mismo espacio de embeddings de texto que Nemotron-3-Embed-8B y anade capacidades de recuperacion de imagenes sin degradar la precision de recuperacion textual.

Su relevancia actual radica en que cubre la recuperacion visual de documentos (paginas con tablas, graficos e infografias) manteniendo evaluacion en 34 idiomas para texto y 18 para imagen, con licencia OpenMDW-1.1 que permite uso comercial. El modelo esta pensado para indexar un corpus completo y almacenar los vectores en una base de datos vectorial junto al contenido original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (bi-encoder con codificador visual y proyector multimodal) |
| Parametros totales | 8.381.155.328 (8,38B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (variante oficial); existe version NVFP4 del mismo modelo |
| Idiomas soportados | 34 idiomas evaluados en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi); 18 idiomas evaluados en imagen (ar, bn, zh, en, fa, fi, fr, de, hi, id, ja, ko, ru, es, sw, te, th, yo) |
| Licencia | OpenMDW-1.1 (el modelo base Ministral-3-8B-Instruct-2512-BF16 se rige por Apache 2.0) |
| Formato de pesos | safetensors (BF16); variante NVFP4 disponible |
| Entradas | Texto (string) e imagen (RGB); consultas solo texto, documentos imagen, texto o imagen+texto |
| Resolucion de imagen | longest_edge por defecto de 1.120 pixeles, ampliable |
| Libreria | sentence-transformers, transformers, vLLM |
| Tamano del repositorio | 16,8 GB |
| Fecha de publicacion | 20/10/2026 |

## Arquitectura y entrenamiento

El modelo es un bi-encoder transformer. La parte de lenguaje se hereda de Nemotron-3-Embed-8B-BF16 y se mantiene congelada, de modo que ambos modelos comparten espacio de embeddings y producen vectores de texto identicos. La parte visual se inicializa desde el modelo Ministral-3-8B-Instruct-2512-BF16 y se conecta mediante un proyector multimodal. Durante el ajuste fino solo se entrenaron el codificador visual y el proyector, sobre conjuntos de datos de imagenes y de pares imagen-texto. Esta estrategia de congelacion preserva la precision de recuperacion textual del modelo original y anade recuperacion de imagenes sin reentrenar el LLM.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo se presenta como un codificador de embeddings, no como un generador, por lo que no emplea decodificacion especulativa ni modos de razonamiento. La innovacion principal es la reutilizacion del espacio de embeddings de texto existente para anadir modalidad visual, lo que permite mezclar documentos textuales e imagenes en el mismo indice vectorial.

## Capacidades

- Generacion de embeddings densos de tamano fijo a partir de texto, imagen o combinacion imagen-texto.
- Recuperacion visual de documentos: paginas con texto, tablas, graficos e infografias.
- Recuperacion textual multilingue evaluada en 34 idiomas.
- Recuperacion de imagenes multilingue evaluada en 18 idiomas.
- Busqueda semantica sobre corpus heterogeneos (texto y documentos escaneados) en un unico espacio vectorial.
- Soporte para flujos de RAG y RAG agentico.
- Integracion con sentence-transformers, transformers y vLLM.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo; su funcion es la codificacion para recuperacion.

## Casos de uso

- RAG sobre documentacion corporativa mixta: indexar PDFs escaneados, capturas de tablas y fragmentos de texto en una misma base vectorial, de modo que una consulta textual recupere tanto paginas de imagen como chunks de texto.
- Busqueda semantica en bases de conocimiento multilingues: al estar evaluado en 34 idiomas para texto, permite que una consulta en espanol recupere documentos en ingles, arabe o japones dentro del mismo indice.
- Recuperacion de informes financieros con tablas y graficos: el modelo embebe la pagina como imagen, evitando depender de OCR imperfecto sobre tablas complejas.
- Atencion al cliente sobre manuales y catalogos tecnicos: indexar manuales con diagramas e infografias y recuperar la pagina relevante ante una consulta del usuario.
- Sistemas de busqueda en archivos historicos o escaneos: documentos sin capa de texto se indexan directamente como imagen, sin pipeline OCR previo.
- Asistentes agenticos con recuperacion multimodal: integrar el modelo en un agente que consulte una base vectorial mixta y combine resultados de texto e imagen antes de responder.
- Deduplicacion y agrupacion semantica de documentos: usar los embeddings para detectar paginas o fragmentos duplicados o similares en un corpus grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma resultados de estado del arte en multiples benchmarks de recuperacion multilingue y multimodal, y remite al technical report (arXiv:2612.02850) y al blog de NVIDIA para los detalles numericos, pero no se incluyen cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,8 GB solo para los pesos, mas memoria para activaciones y procesamiento de imagenes; en la practica se recomienda al menos 24 GB para inferencia comoda.
- GPU recomendadas: A100, H100 y GPUs profesionales con 24 GB o mas de VRAM.
- GPU de consumo: el modelo en BF16 no cabe en GPUs de 8-12 GB; en GPUs de 24 GB (por ejemplo, RTX 4090) es viable en BF16, y la variante NVFP4 reduce los requisitos para hardware compatible con FP4.
- Despliegue: sentence-transformers, transformers y vLLM; la variante NVFP4 esta pensada para aceleracion en hardware NVIDIA compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Idiomas evaluados | Licencia |
|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-BF16 | 8,38B | Texto + imagen | 34 (texto), 18 (imagen) | OpenMDW-1.1 |
| Nemotron-3.5-Embed-1B-BF16 | 1B (aproximado) | Texto + imagen | no disponible | OpenMDW-1.1 |
| Nemotron-3-Embed-8B-BF16 | 8B (aproximado) | Texto | no disponible | no disponible |

La comparativa con modelos de otros proveedores no esta disponible en la informacion proporcionada. La variante de 1B del mismo modelo es la alternativa natural cuando los requisitos de VRAM o latencia son restrictivos, a costa de menor capacidad de representacion.

## Limitaciones y advertencias

- Las consultas solo admiten texto; no se pueden realizar busquedas con una imagen como consulta.
- El rendimiento fuera de los idiomas evaluados no esta garantizado, aunque el modelo puede soportar idiomas adicionales.
- Al ser un modelo de embeddings, no genera respuestas ni razona; cualquier flujo de pregunta-respuesta requiere un LLM generativo adicional.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar sus terminos completos; el modelo base Ministral se rige por Apache 2.0.
- No se dispone de informacion sobre sesgos, tasas de alucinacion en recuperacion ni comportamiento en dominios especializados.
- La resolucion de imagen por defecto (longest_edge de 1.120 pixeles) puede ser insuficiente para documentos con tipografia muy pequena; es ampliable pero incrementa el coste computacional.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de chunking en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Variante 1B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Variante 1B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-NVFP4
- Variante 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Modelo de texto base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Modelo base Ministral: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Blog de NVIDIA: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Technical report: https://arxiv.org/abs/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
