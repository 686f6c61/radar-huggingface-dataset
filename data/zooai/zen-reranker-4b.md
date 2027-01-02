# zooai/zen-reranker-4B

## Resumen
`zooai/zen-reranker-4B` es un modelo de reranking (cross-encoder) de 4.021 millones de parametros publicado por Zoo AI / Zoo Labs Foundation como edicion derivada del maestro `zenlm/zen-reranker-4B`, desarrollado en el marco del proyecto Zen LM junto a Hanzo AI. Su funcion es puntuar pares consulta-documento para reordenar resultados en pipelines de busqueda y RAG, una de las fases mas criticas en precision de recuperacion.

Se presenta como "Zoo Labs Foundation Edition", una distribucion abierta orientada a investigacion DeAI/DeSci y evolucion federada en `zoo.network`. El modelo se publica bajo licencia Apache-2.0, en formato `safetensors` y con soporte de `transformers`, y sus tags indican que la arquitectura subyacente es Qwen3.

Es relevante ahora porque los rerankers basados en Qwen3 de 4B parametros estan emergiendo como alternativa abierta a los rerankers propietarios de tipo `cohere-rerank-v3` o `jina-reranker-v2`, con la flexibilidad de desplegarse en infraestructura propia con TEI, vLLM o endpoints compatibles. La ausencia de metricas publicadas en la ficha limita su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-style (Qwen3, segun tags), usado como cross-encoder de clasificacion |
| Parametros totales | 4.021.784.576 (~4,02B) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ ni cuantizaciones oficiales) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (via `transformers`); repo de 8,1 GB |
| Pipeline | text-classification |
| Modelo base | zenlm/zen-reranker-4B (finetune) |
| Libreria | transformers |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento
El modelo se deriva de `zenlm/zen-reranker-4B` y sus tags indican Qwen3 como familia arquitectonica. El uso declarado es `text-classification`, coherente con un cross-encoder que recibe consulta y pasaje concatenados y emite una puntuacion de relevancia. Los 4.021.784.576 parametros coinciden con un modelo denso de ~4B, tipico de la familia Qwen3 4B.

La model card no detalla el dataset de entrenamiento, el numero de tokens, la composicion de pares positivos/negativos, ni si se aplicaron tecnicas de RLHF, DPO o preferencias. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Se trata de una edicion de distribucion abierta con enfoque federado de investigacion, no de un informe tecnico completo.

## Capacidades
- Reranking de pares consulta-documento mediante cross-encoder para reordenar listas candidatas de busqueda o RAG.
- Scoring de relevancia utilizable en pipelines `text-classification` y en `text-embeddings-inference`.
- Compatible con endpoints tipo API (tag `endpoints_compatible`), lo que facilita su integracion como servicio.
- Soporte multilingue limitado a ingles y chino.
- No se documentan capacidades de vision, audio, tool calling, agentes, ni modos de razonamiento explicito.
- No se declara un modo "thinking" ni etiquetas think en la informacion disponible.

## Casos de uso
- Reordenado en RAG de produccion: tras una busqueda vectorial o BM25 que devuelve 50-200 candidatos, el modelo puntua cada par consulta-pasaje y deja los 5-10 mas relevantes para el LLM generador. Es adecuado porque reduce el ruido antes de la generacion y mejora la fidelidad de la respuesta.
- Busqueda empresarial sobre documentacion interna: se usa como segunda etapa en un motor hibrido (lexico + vectorial), puntuando con el modelo tan solo el top-K inicial. Su tamano de 4B permite desplegarlo en una GPU dedicada con altos QPS si la latencia por par es baja.
- Filtrado de respuestas en QA sobre dominios legales o medicos en ingles o chino: permite descartar pasajes con baja puntuacion antes de entregar una respuesta al usuario.
- Seleccion de articulos cientificos en pipelines de revision: dado un resumen de consulta, reordena abstracts recuperados por un indice vectorial; util en flujos DeSci dado el origen del proyecto.
- Duplicacion y diversidad en recomendadores: se puede usar para penalizar respuestas casi identicas y priorizar diversidad semantica mediante scoring cruzado.
- Evaluacion offline de motores de busqueda: generar puntuaciones por par para construir conjuntos de evaluacion con metricas tipo nDCG@10, MRR y Recall@K.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas sobre BEIR, MS MARCO, MMLU, HumanEval ni comparativas con otros rerankers.

## Requisitos de hardware
- VRAM estimada en inferencia: ~8 GB en bf16/fp16 para 4B parametros; en cuantizacion 8 bits ~4-5 GB; no hay cuantizaciones oficiales publicadas.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o similares para produccion; RTX 4090 24 GB como opcion sobrada para bf16.
- Cabe en GPU de consumo: si, en RTX 4080/4090 16-24 GB y en GPUs consumer con 8 GB o mas si se aplica cuantizacion.
- Despliegue: `text-embeddings-inference` (soportado segun tags), `transformers` (referencia), `vLLM` (posible al ser family Qwen3, aunque el uso de reranker requiere soporte cross-encoder), endpoints compatibles con hub. `llama.cpp`/`Ollama` no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen-reranker-4B | ~4,02B | no disponible | no disponible | Apache-2.0 | Hub de Hugging Face |
| zenlm/zen-reranker-4B (maestro) | ~4B | no disponible | no disponible | Apache-2.0 | Hub de Hugging Face |
| Otros rerankers Qwen3 4B de la coleccion Zen Reranker | no disponible | no disponible | no disponible | Apache-2.0 | Coleccion mencionada en la model card |
| Alternativas comerciales tipo Cohere Rerank v3 o Jina Reranker v2 | no aplica (cerrados) | no disponible en esta ficha | no disponible en esta ficha | propietaria | APIs gestionadas |

La comparativa es limitada porque la ficha no expone baseline de evaluacion propio ni compara tecnicamente con rivales. Solo se constata la existencia de una coleccion del autor "Zen Reranker Search Relevance".

## Limitaciones y advertencias
- Sesgos no documentados: al ser un modelo entrenado presumiblemente con datos de web y articulos, es esperable sesgo de dominio y cultural; la ficha no lo describe.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de falsos positivos en el scoring (favorecer pasajes con solapamiento lexico aparente).
- Contexto limitado: la longitud de contexto no se publica, aunque derivar de Qwen3 4B sugiere ventanas amplias; aun asi, la ficha no la declara.
- Idiomas oficiales limitados a ingles y chino; el multilingue parcial puede degradar en castellano o lenguas sin cobertura.
- Uso comercial: licencia Apache-2.0 permisiva, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si hay restricciones de atribucion o condiciones adicionales.
- Modelo de investigacion distribuido por una fundacion, con 0 descargas y 0 likes: menor validacion comunitaria y una edicion derivada de un maestro que puede divergir con el tiempo.
- El uso declarado es clasificacion/reranking; no esta pensado para generacion libre de texto ni para agentes, aunque los tags incluyan `text-generation` para describir la familia base.

## Enlaces
- Repositorio: https://huggingface.co/zooai/zen-reranker-4B
- Modelo base: https://huggingface.co/zenlm/zen-reranker-4B
- Archivos del maestro: https://huggingface.co/zenlm/zen-reranker-4B/tree/main
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red federada: https://zoo.network
- Perfil CEO (referencia de la model card): https://www.linkedin.com/in/antje-worring/
- Perfil CTO fundacional: https://www.linkedin.com/in/zeekay/
