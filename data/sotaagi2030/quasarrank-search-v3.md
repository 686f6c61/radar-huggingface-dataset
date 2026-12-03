# SOTAagi2030/QuasarRank-Search-v3

## Resumen

QuasarRank-Search-v3 es un modelo de reranking basado en arquitectura cross-encoder, desarrollado por el usuario SOTAagi2030 y publicado en Hugging Face bajo licencia Apache 2.0. Su funcion es reordenar una lista de productos candidatos generada por un retriever de primera etapa: recibe pares (consulta, producto) y produce una puntuacion de relevancia que permite reordenar el shortlist antes de renderizar la pagina de resultados. No es un retriever: no indexa el catalogo ni puede operar sin una lista de candidatos previa.

El modelo se presenta como una evolucion de QuasarRank-v2, manteniendo el mismo formato de entrada y tokenizador, de modo que el codigo de serving existente puede intercambiar pesos sin cambios de interfaz. Segun la model card, fue entrenado sobre sesiones de busqueda anonimizadas por clics de una unica marketplace, muestreadas del trafico de 2024-2025.

La relevancia actual del modelo es limitada y muy especifica: se trata de un checkpoint de reranking para busqueda de producto con 38 descargas y 1 like en el momento de la consulta, sin datos publicos sobre arquitectura interna, numero de parametros, contexto real ni idiomas soportados. La informacion disponible procede exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer de par consulta-documento); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | truncamiento a 512 tokens (segun model card); contexto nativo no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe el modelo como un cross-encoder para reranking de pasajes orientado a busqueda de producto. Un cross-encoder procesa conjuntamente la consulta y el documento candidato, lo que permite modelar interacciones token a token entre ambos; el autor no detalla la columna vertebral (backbone) utilizada, el numero de capas ni el tamano del modelo. El checkpoint publicado se identifica como `qrank-r18-lr1e5-wd001`, lo que sugiere una configuracion de entrenamiento con learning rate 1e-5 y weight decay 0.001, pero no se aportan mas hiperparametros.

El entrenamiento se realizo sobre sesiones de busqueda anonimizadas por clics de una unica marketplace, correspondientes al muestreo de trafico de 2024-2025. No se especifica el volumen de datos, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; el modelo es de ranking, no generativo. La model card indica una latencia P95 de 43,6 ms y un "blend score" de 0.7348 calculado a partir de las cinco metricas de evaluacion, sin detallar la formula.

## Capacidades

- Reranking de pares (consulta, producto): puntua la relevancia de cada candidato para reordenar un shortlist de hasta 100 candidatos por consulta.
- Integracion en pipelines de busqueda de dos etapas: disenado para actuar como segunda etapa tras un retriever.
- Compatibilidad de interfaz con QuasarRank-v2: mismo formato de entrada y tokenizador, lo que permite sustituir pesos sin cambios en el codigo de serving.
- Puntuacion calibrada para ranking: las salidas estan pensadas para ordenar, no para interpretarse como probabilidades de compra.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo de ranking, no un LLM generativo.
- Capacidades multilingues: no disponibles; el entrenamiento se limita al trafico de una marketplace concreta.

## Casos de uso

- Reordenacion de resultados en busqueda de producto: tras un retriever de primera etapa que devuelve hasta 100 candidatos, QuasarRank-v3 puntua cada par y reordena el shortlist antes de renderizar la pagina; su latencia P95 de 43,6 ms lo hace viable en linea.
- Busqueda interna en catalogos de e-commerce: el modelo puede integrarse en el stack de busqueda de una tienda para mejorar el orden de los productos mostrados, siempre que el vocabulario del catalogo sea similar al de la marketplace de entrenamiento.
- Sustitucion de pesos sin cambios de interfaz: equipos que ya sirven QuasarRank-v2 pueden desplegar v3 cambiando unicamente el checkpoint, gracias a la compatibilidad de tokenizador y formato de entrada.
- Evaluacion A/B de mejoras de ranking: el modelo sirve como componente de ranking en experimentos controlados, comparando NDCG@10 y MRR@10 frente a la version anterior sobre trafico real.
- Filtrado previo en pipelines de recomendacion: dado un conjunto de productos candidatos para una consulta, el modelo puede priorizar los mas relevantes antes de etapas posteriores de personalizacion.
- Prototipado de sistemas de busqueda de dos etapas: util para equipos que necesitan un reranker listo para usar con licencia permisiva (Apache 2.0) en entornos de investigacion o desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split congelado `quasar-eval-2025q2`, con el tokenizador de serving y truncamiento a 512 tokens:

| Metrica | QuasarRank-v2 | QuasarRank-v3 |
|---|---|---|
| NDCG@10 | 0.7290 | 0.7489 |
| MRR@10 | 0.6715 | 0.6880 |
| Recall@50 | 0.8134 | 0.8312 |
| MAP@100 | 0.6902 | 0.7105 |
| Exact Match | 0.4975 | 0.5188 |

Datos adicionales del release: blend score de 0.7348 y latencia P95 de 43,6 ms. No se han publicado comparaciones con modelos externos ni resultados en benchmarks estandar de IR (BEIR, MS MARCO) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el numero de parametros no se publica y el repo aparece con 0.0 GB, lo que impide estimar requisitos.
- GPU recomendadas: no disponibles; la latencia P95 de 43,6 ms sugiere un modelo de tamano moderado, pero no hay datos para confirmar que quepa en GPU de consumo.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: al ser un modelo de `transformers` con licencia Apache 2.0, es compatible con frameworks de serving estandar (por ejemplo, Hugging Face TGI o endpoints compatibles), pero no se documentan integraciones concretas ni formatos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: latencia P95 de 43,6 ms segun la model card; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos publicos de arquitectura, parametros ni benchmarks estandar que permitan una comparacion rigurosa con otros rerankers cross-encoder (por ejemplo, los de la familia BGE o Cohere Rerank). La model card solo compara QuasarRank-v3 con su version anterior, QuasarRank-v2, sobre un split privado (`quasar-eval-2025q2`), por lo que la comparativa externa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| QuasarRank-Search-v3 | no disponible | truncamiento a 512 tokens | Apache 2.0 | Hugging Face (38 descargas) |
| Alternativas de reranking | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre el trafico de una unica marketplace: el vocabulario especifico y el comportamiento de stop-words pueden no transferirse a otros catalogos.
- Las puntuaciones estan calibradas solo para ranking; no deben interpretarse como probabilidades de compra.
- Las consultas de mas de 512 tokens se truncan, lo que puede degradar la relevancia en consultas largas.
- No es un retriever: no indexa el catalogo y no puede funcionar sin una lista de candidatos; se recomienda alimentarlo con un maximo de 100 candidatos por consulta.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones pueden ser poco fiables fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados, aunque al entrenar con trafico de una sola marketplace es probable que herede sesgos de popularidad y de idioma de esa plataforma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- Caveat para produccion: el repo aparece con 0.0 GB y sin pesos confirmados en la informacion disponible; conviene verificar la integridad del checkpoint antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SOTAagi2030/QuasarRank-Search-v3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
