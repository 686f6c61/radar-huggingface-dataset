# zooai/zen-reranker-8B-GGUF

## Resumen

Zen Reranker 8B GGUF (ID `zooai/zen-reranker-8B-GGUF`) es un modelo cross-encoder de reordenamiento (reranking) para puntuacion de relevancia y pipelines RAG, publicado por Zoo Labs Foundation como distribucion «Zoo Edition» derivada del modelo maestro `zenlm/zen-reranker-8B-GGUF`. El proyecto Zen LM esta co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una entidad 501(c)(3). El modelo se distribuye en formato GGUF, con 8.188.548.096 parametros (~8,19 B) y una licencia Apache-2.0.

Su proposito es puntuar pares consulta-documento en una segunda fase de recuperacion (cross-encoder reranking), donde un modelo generativo o bi-encoder propone candidatos y este modelo reordena y afina la precision. La etiqueta de pipeline es `text-classification`, con soporte de idiomas limitado a ingles y chino. El repositorio ocupa aproximadamente 5,0 GB, lo que resulta coherente con cuantizaciones del modelo de 8 B.

Resulta relevante dentro del ecosistema Zen porque ofrece un reranker de 8 B en GGUF ejecutable localmente con herramientas derivadas de llama.cpp, y por la disponibilidad bajo Apache-2.0, una licencia permisiva que facilita su integracion en produccion. Los metadatos del Hub indican que esta ficha se actualizo el 1 de enero de 2027 y registra 0 descargas y 0 likes en el momento de la captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (base Qwen3, derivado de `zenlm/zen-reranker-8B-GGUF`); arquitectura detallada no disponible |
| Parametros totales | 8.188.548.096 (~8,19 B) |
| Parametros activos | No aplica (no es MoE, segun los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en GGUF; el repositorio de 5,0 GB sugiere cuantizaciones de menor precision, sin confirmacion del autor) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Pipeline | text-classification |
| Modelo base | `zenlm/zen-reranker-8B-GGUF` (finetune) |
| Tamano del repositorio | ~5,0 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 8,19 B de parametros, segun el campo `base_model` y los tags que vinculan la arquitectura a Qwen3. Un cross-encoder procesa conjuntamente consulta y documento y emite una puntuacion de relevancia por par, a diferencia de un bi-encoder, que genera embeddings independientes; esto implica mayor coste por par pero mejor precision en la fase final de recuperacion.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF, DPO u otra tecnica de alineamiento. Tampoco consta informacion sobre innovaciones tecnicas especificas (por ejemplo, decodificacion especulativa o tecnicas de atencion lineal). La unica informacion de procedencia disponible es que se trata de un finetune derivado de `zenlm/zen-reranker-8B-GGUF`, distribuido bajo la denominacion «Zoo Labs Foundation Edition» para investigacion federada en zoo.network.

## Capacidades

- Reranking de documentos en pipelines RAG: puntuacion de relevancia consulta-documento mediante cross-encoding.
- Clasificacion de texto: el pipeline declarado es `text-classification`.
- Recuperacion de informacion (retrieval), segun los tags del modelo.
- Capacidad conversacional: el tag `conversational` aparece en los metadatos del Hub.
- Soporte multilingue limitado a ingles y chino.
- Distribucion en GGUF: pensada para inferencia local y en el runtime `hanzo-engine` (servicio con `hanzo-engine serve`).
- No disponible: soporte de tool calling, function calling, agentes, vision, audio, razonamiento multi-paso o modo de razonamiento extendido. La model card no menciona dichas capacidades.

## Casos de uso

- Reranking en pipelines RAG: usar el modelo en la segunda fase de recuperacion, tras un bi-encoder o busqueda hibrida, para reordenar los candidatos y afinar la precision antes de pasar el contexto a un modelo generativo (base para respuestas).
- Busqueda empresarial sobre documentacion interna: puntuar pares consulta-documento en un indice corporativo multilingue (ingles y chino) para mejorar la relevancia de resultados en buscadores internos.
- Filtrado de contexto para asistentes: reducir el numero de fragmentos que se inyectan en la ventana de contexto descartando los de menor puntuacion, reduciendo coste y ruido.
- Evaluacion de calidad de recuperacion: usar las puntuaciones del cross-encoder para detectar consultas mal atendidas y monitorizar la calidad del indice.
- Moderacion o clasificacion de relevancia en foros y bases de conocimiento: puntuar si un documento o respuesta es relevante respecto a una pregunta.
- Reordenamiento local en entornos sin conectividad o con requisitos de privacidad: ejecutarlo en formato GGUF con llama.cpp u Ollama en infraestructura propia.
- Integracion en servicios HTTP: servir el modelo con `hanzo-engine serve -m zooai/zen-reranker-8B-GGUF --port 36900` y exponer el endpoint a aplicaciones cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos completos en fp16 de un modelo de ~8,19 B requieren aproximadamente 16 GB; en cuantizaciones GGUF de menor precision (por ejemplo, 8 bits o 4 bits) el requisito baja, aunque el autor no publica cuantizaciones concretas ni requisitos confirmados. El repositorio de 5,0 GB sugiere al menos una variante en torno a 4-5 bits.
- GPU recomendadas: no disponible; no hay recomendacion del autor.
- GPU de consumo: probablemente ejecutable en GPU de consumo de 16-24 GB de VRAM (por ejemplo, RTX 4080/4090) en cuantizaciones reducidas, sin confirmacion oficial.
- Opciones de despliegue: runtime `hanzo-engine` (comando documentado en la model card) y, por formato GGUF, llama.cpp, Ollama o servidores compatibles con GGUF. No hay instrucciones especificas para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zooai/zen-reranker-8B-GGUF` (este modelo) | ~8,19 B | No disponible | GGUF | Apache-2.0 | HF (esta ficha), base `zenlm/zen-reranker-8B-GGUF` |
| `zenlm/zen-reranker-8B-GGUF` | ~8,19 B (misma base) | No disponible | GGUF | Apache-2.0 | HF |
| Otros rerankers de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos con el detalle necesario para comparar con alternativas de terceros (BGE Reranker, Cohere Rerank, etc.) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de reordenamiento: no es un modelo generativo; su uso previsto es puntuar pares consulta-documento, no redactar respuestas.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Longitud de contexto no publicada: no se puede dimensionar el numero maximo de tokens por par consulta-documento sin nueva informacion.
- Sin benchmarks publicados: imposible verificar calidad frente a alternativas con datos objetivos.
- Riesgo de alucinacion: aplica la advertencia general para modelos de clasificacion/scoring; las puntuaciones pueden ser erroneas en dominios fuera del entrenamiento.
- Licencia Apache-2.0: permisiva para uso comercial, pero el repositorio indica que hay un fichero `LICENSE` y `NOTICE` adicionales que deben revisarse.
- Sesgos conocidos: no disponible; no hay documentacion al respecto.
- Repositorio con 0 descargas y 0 likes en la captura: no existe validacion de la comunidad ni evidencia de uso en produccion.
- La ficha describe una distribucion derivada («Zoo Edition») de un modelo maestro; conviene comprobar si el maestro ha sido actualizado o si hay diferencias de pesos no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-reranker-8B-GGUF
- Modelo maestro: https://huggingface.co/zenlm/zen-reranker-8B-GGUF
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo network: https://zoo.network
- Runtime hanzo-engine: https://hanzo.sh
