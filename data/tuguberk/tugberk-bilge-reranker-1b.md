# Tuguberk/Tugberk-Bilge-Reranker-1B

## Resumen

Tugberk-Bilge-Reranker-1B es un modelo cross-encoder de reordenamiento (reranker) para recuperacion de informacion en turco, desarrollado por el usuario Tuguberk sobre el modelo base BILGEM-AI/Bilge-embedding-1B. Su funcion es recibir un par consulta-documento y puntuar su relevancia, de modo que pueda reordenar los resultados de una primera fase de recuperacion (por ejemplo, busqueda vectorial o BM25) y mejorar la precision del ranking final.

El modelo cuenta con 1.268.060.160 parametros (aproximadamente 1,27 mil millones) y se distribuye en formato safetensors con codigo personalizado (custom_code), por lo que requiere confiar en la implementacion remota del repositorio al cargarlo con transformers. El repositorio ocupa 7,6 GB y el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en que cubre un nicho poco atendido: el reranking de alta calidad para turco, un idioma con menos recursos que el ingles en el ecosistema de recuperacion. La licencia es bilge-community-1.0, una licencia comunitaria propia que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (fine-tune de BILGEM-AI/Bilge-embedding-1B) |
| Parametros totales | 1.268.060.160 (aprox. 1,27 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (tamano del repo: 7,6 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: procesa conjuntamente la consulta y el documento candidato y produce una puntuacion de relevancia (tarea text-classification / text-ranking). Se obtiene mediante fine-tuning del modelo BILGEM-AI/Bilge-embedding-1B, un modelo de embeddings de 1B para turco, adaptado aqui a la tarea de ranking. Al ser un cross-encoder, la atencion se aplica sobre ambos textos a la vez, lo que suele ofrecer mayor precision que un bi-encoder a costa de un coste computacional mayor por par evaluado.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF o DPO, ni innovaciones tecnicas especificas. El modelo requiere codigo personalizado (custom_code), lo que implica que la implementacion de la arquitectura no es la estandar de transformers y se carga desde el propio repositorio.

## Capacidades

- Puntuacion de relevancia consulta-documento para reordenamiento de resultados de busqueda.
- Clasificacion de texto orientada a ranking (pipeline text-ranking).
- Integracion en pipelines de recuperacion en dos fases: recuperacion inicial (BM25 o vectorial) seguida de reranking con este modelo.
- Soporte de codigo personalizado en transformers (custom_code).
- Capacidad multilingue limitada al turco (idioma declarado: tr).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Busqueda empresarial en turco: reordenar los resultados de un indice vectorial o BM25 para que los documentos mas relevantes aparezcan primero, mejorando la precision de la busqueda interna en organizaciones turcohablantes.
- Sistemas de preguntas y respuestas (RAG) en turco: puntuar los fragmentos recuperados antes de pasarlos al modelo generador, reduciendo el ruido en el contexto y las alucinaciones.
- Atencion al cliente automatizada: seleccionar la respuesta o articulo de la base de conocimiento mas relevante para la consulta del usuario en turco antes de componer la respuesta.
- Busqueda legal o documental: priorizar expedientes, articulos o normativa turca relevante en consultas con vocabulario tecnico.
- E-commerce y catalogos: ordenar productos o fichas por relevancia frente a una consulta textual en turco.
- Evaluacion de calidad de recuperadores: usar el reranker como referencia para medir y comparar el rendimiento de distintos sistemas de recuperacion en turco.
- Filtrado de contenido en foros o comunidades: puntuar la relevancia de publicaciones frente a una consulta o tema de interes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 5 GB solo para pesos (1,27B x 4 bytes), mas activaciones; en fp16/bf16, unos 2,5-3 GB de pesos.
- La cuantizacion a 8 bits o 4 bits reduciria el requisito a aproximadamente 1,3 GB y 0,7 GB de pesos respectivamente, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060/4060, RTX 4090); A100 o H100 para despliegues de alto throughput con lotes grandes.
- Cabe en GPUs de consumo con 8 GB o mas en fp16; en 4 bits podria ejecutarse en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con codigo personalizado (custom_code); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en entornos CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Tugberk-Bilge-Reranker-1B | 1,27B | No disponible | Turco | bilge-community-1.0 | Cross-encoder, acceso gated, custom_code |
| BILGEM-AI/Bilge-embedding-1B | No disponible | No disponible | Turco | No disponible | Modelo base de embeddings (bi-encoder) |
| BGE-reranker (familia) | Variable (base/large) | No disponible | Multilingue | MIT (segun version) | Rerankers populares para ingles y multilingue; no especializados en turco |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia bilge-community-1.0: es una licencia comunitaria propia; deben revisarse sus terminos antes de cualquier uso comercial o redistribucion.
- Requiere codigo personalizado (custom_code): la carga implica ejecutar codigo del repositorio, lo que anade un riesgo de seguridad y dependencia de la implementacion del autor.
- Solo turco: no se garantiza rendimiento en otros idiomas.
- Longitud de contexto no documentada: no se conoce el maximo de tokens por par consulta-documento, lo que limita el diseno de pipelines con documentos largos.
- Al ser un cross-encoder, el coste de inferencia crece linealmente con el numero de documentos candidatos a reordenar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de sesgos y alucinaciones no evaluado en la informacion disponible; al ser un modelo de puntuacion, no genera texto, pero puede ordenar mal documentos ambiguos o fuera de dominio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Tuguberk/Tugberk-Bilge-Reranker-1B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
