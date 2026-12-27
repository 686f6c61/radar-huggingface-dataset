# SarveshHalbe/Llama-DistillRank-1B

## Resumen
Llama-DistillRank-1B es un reranker de 1.235 millones de parametros (1B) para busqueda y RAG, desarrollado por Sarvesh Halbe. Recibe una consulta y una lista de pasajes y devuelve una puntuacion de relevancia para cada uno. Deriva por fine-tuning del reranker `nvidia/llama-nemotron-rerank-1b-v2`, a su vez construido sobre Llama 3.2 1B, y ha sido destilado de forma offline imitando las puntuaciones de un reranker teacher de 4B, ZeRank-2.

Su relevancia radica en el compromiso entre coste y precision: frente al teacher de 4B reduce el uso de memoria en GPU de 9,4 GB a 3,6 GB y el tiempo de reranking de 100 pasajes en una RTX 4070 Ti de 4,44 s a 1,05 s, con una perdida acotada de nDCG. Esta orientado a flujos de recuperacion de informacion en ingles con textos limitados a 512 tokens, y su licencia (OpenMDW 1.1 y Llama 3.2 Community, juntas) lo restringe a investigacion y aprendizaje no comerciales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama bidireccional (`llama_bidirec`), con cabeza de clasificacion de secuencia; requiere codigo personalizado (`trust_remote_code=True`) |
| Parametros totales | 1.235.816.448 (aproximadamente 1,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento indicado en la model card) |
| Tipos de cuantizacion | no disponible (la model card usa bfloat16; no se documentan formatos adicionales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 y Llama 3.2 Community License (ambas aplican) |
| Formato de pesos | Safetensors |
| Tarea | Text-ranking / reranker |
| Modelo base | nvidia/llama-nemotron-rerank-1b-v2 |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento
El modelo es un transformer Llama de 1,24B con atencion bidireccional (`llama_bidirec`), adaptado como clasificador de secuencias: puntua pasajes condicionados por la consulta y utiliza el ultimo logit como score de relevancia. No es un modelo generativo, sino un reranker de cross-encoder. Requiere cargar el codigo remoto de NVIDIA, heredado del modelo base.

El entrenamiento es una destilacion offline: el modelo student aprende a reproducir las puntuaciones que el teacher ZeRank-2 (4B) asigna a listas de pasajes. Se utilizaron 30.000 preguntas del conjunto de entrenamiento publicado con el articulo "On-Policy Distillation Meets Off-Policy GRPO" (dataset `anonymousauthor01/emnlp-2026-ifr-train-val-set`), manteniendo la mezcla de fuentes del original. Se realizo una unica pasada sobre los datos y se almacenaron los pesos en precision completa. La model card indica que el modelo es la semilla 0 y que la misma receta promedia 0,499 en el test principal sobre tres semillas.

## Capacidades
- Reranking de pasajes para una consulta en ingles, devolviendo una puntuacion ordinal (no calibrada como probabilidad).
- Integracion en pipelines de busqueda y RAG, con dependencia de `transformers` y `trust_remote_code=True`.
- Acepta listas de pasajes por consulta, procesandolas en lote con padding y truncamiento a 512 tokens.
- Idoneo para reranking de candidatos recuperados por BM25 (evaluado sobre los 100 primeros resultados).
- Capacidad multilingue: no; unicamente ingles.
- Tool calling, agentes, generacion de texto, vision, audio, modo razonamiento: no disponibles; es un modelo especificamente de scoring.

## Casos de uso
- Reranking en un pipeline RAG: tras recuperar con BM25 o un modelo de embeddings los 100 pasajes candidatos, se aplica este modelo para reordenarlos por relevancia antes de construir el contexto. El coste de inferencia (1,05 s para 100 pasajes en una RTX 4070 Ti) lo hace viable en produccion con baja latencia.
- Busqueda empresarial sobre documentacion en ingles: permite reordenar resultados de un motor de busqueda lexico mejorando nDCG@10 en dominios como TREC DL 2019 (0,657 a 0,707) y TREC DL 2020 (0,601 a 0,681) frente al modelo base.
- Despliegue en hardware modesto: con 3,6 GB de VRAM en bfloat16 (y acuerdo con el tamano de pesos de 1,24B), cabe en GPUs de consumo como la RTX 4070 Ti, por lo que puede ejecutarse en estaciones de trabajo o entornos self-hosted sin GPU de datacenter.
- Investigacion academica sobre destilacion: el modelo y la receta documentan un metodo de destilacion offline reproducible, con codigo en `github.com/sarvesh-halbe/distill-rank`, util como baseline en estudios de distilacion de rerankers.
- Evaluacion de sistemas de recuperacion: sirve para obtener puntuaciones ordenables de pasajes y comparar configuraciones de recuperacion dentro de conjuntos de test como Natural Questions o HotpotQA.
- Prototipado rapido de busqueda interna: mediante Text Embeddings Inference (`text-embeddings-inference` esta entre los tags) o endpoints compatibles, se puede montar un microservicio de reranking para validar la utilidad del reordenamiento antes de invertir en modelos mayores.

## Benchmarks y rendimiento
Los resultados publicados por el autor comparan el modelo con su base y con el teacher. La metrica nDCG mide la cercania al orden optimo (0 a 1).

| Test | Metrica | Modelo base | Este modelo | ZeRank-2 4B (teacher) |
|---|---|---|---|---|
| Harder MAIR-11 (test principal) | nDCG@6 | 0,452 | 0,495 | 0,551 |
| TREC DL 2019 | nDCG@10 | 0,657 | 0,707 | 0,751 |
| TREC DL 2020 | nDCG@10 | 0,601 | 0,681 | 0,716 |
| Natural Questions | nDCG@10 | 0,525 | 0,554 | 0,560 |
| HotpotQA | nDCG@10 | 0,754 | 0,746 | 0,715 |

Notas del autor: el test principal usa MAIR-11 con pasajes negativos mas dificiles extraidos de busqueda BM25; los tests de busqueda reordenan los 100 primeros pasajes de BM25. Sobre tres semillas la receta promedia 0,499 en el test principal. En HotpotQA el modelo supera al teacher, mientras que en el resto queda por debajo de el y por encima del base (salvo el caso citado).

## Requisitos de hardware
- VRAM estimada: 3,6 GB en bfloat16 para reranking de 100 pasajes, segun la model card.
- GPUs recomendadas: RTX 4070 Ti (medicion oficial del autor, 1,05 s para 100 pasajes); cualquier GPU de consumo con 4 GB o mas de VRAM deberia ser suficiente, aunque no se aportan mediciones adicionales.
- Cabe en GPU de consumo: si, al ser un modelo de 1,24B en bfloat16.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`, tal como figura en el ejemplo de la model card); aparece el tag `text-embeddings-inference`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,05 s para reordenar 100 pasajes en una RTX 4070 Ti, frente a 4,44 s del teacher de 4B; consumo de memoria de 3,6 GB frente a 9,4 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (MAIR-11 nDCG@6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-DistillRank-1B (este modelo) | 1,24B | 512 tokens | 0,495 | OpenMDW 1.1 + Llama 3.2 Community (no comercial) | Hugging Face, 0 descargas |
| nvidia/llama-nemotron-rerank-1b-v2 (base) | 1B | no disponible | 0,452 | no disponible en la informacion | Hugging Face |
| ZeRank-2 (teacher) | 4B | no disponible | 0,551 | no disponible en la informacion | Hugging Face |

El modelo ofrece un punto intermedio: mejora al base de 1B en todos los test salvo HotpotQA, y se acerca al teacher de 4B con un 25% de los parametros y alrededor de un 38% de la memoria GPU.

## Limitaciones y advertencias
- Solo ingles; el texto se trunca a 512 tokens, por lo que pasajes o consultas mas largos pierden informacion.
- Las puntuaciones no son probabilidades calibradas; solo sirven para ordenar pasajes de una misma consulta.
- En las pruebas del autor, una mejor clasificacion no se tradujo claramente en mejores respuestas RAG frente al modelo base con un modelo de lenguaje pequeno.
- Los conjuntos TREC usados para evaluar son pequenos (43 y 54 preguntas), por lo que las metricas tienen alta varianza.
- No se ha probado en sesgo ni seguridad.
- Licencia y datos: aproximadamente el 49% de las preguntas de entrenamiento provienen de fuentes construidas sobre MS MARCO, cuyos terminos permiten solo investigacion no comercial; el conjunto de entrenamiento no declara licencia. El autor comparte el modelo para investigacion y aprendizaje no comercial.
- Aplican conjuntamente OpenMDW 1.1 y Llama 3.2 Community License; es necesario revisar ambas antes de cualquier uso.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de terceros al cargar el modelo.
- Es un proyecto independiente no respaldado por NVIDIA ni por ZeroEntropy.
- Repositorio reciente (creado el 26-12-2026) con 0 descargas y 0 likes en el momento de la consulta; la comunidad aun no lo ha validado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SarveshHalbe/Llama-DistillRank-1B
- Repositorio de codigo y resultados: https://github.com/sarvesh-halbe/distill-rank
- Paper del metodo y los datos: https://arxiv.org/abs/2609.01947
- Codigo del artefacto del paper: https://github.com/vigneshprabhakar1998/emnlp-2026-artifact-release
- Modelo base: https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2
- Teacher (ZeRank-2): https://huggingface.co/zeroentropy/zerank-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Licencia Llama 3.2 Community: https://www.llama.com/llama3_2/license/
- Aviso de MS MARCO: https://microsoft.github.io/msmarco/Notice
