# twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4

## Resumen

Nemotron-3.5-Rerank-8B-pulsar-k4 es un contenedor de inferencia listo para servir del modelo de reranking Nemotron-3.5-Rerank-8B de NVIDIA, cuantizado a EXL3 de 4.0 bits por peso y empaquetado para el motor pulsar desarrollado por twaggs88. El contenedor incluye únicamente el tronco de texto del modelo original (se excluyen la torre de visión y el proyector multimodal), junto con la cabeza de puntuación en BF16 tal como la distribuye NVIDIA. Resuelve la tarea de reranking de recuperación de información: dado un par consulta-documento, devuelve una puntuación de relevancia, lo que permite reordenar los resultados de un sistema de búsqueda híbrida.

La relevancia actual de esta ficha reside en dos aspectos. Por un lado, ofrece una alternativa de despliegue en GPUs de gama Turing (sm_75), como la Quadro RTX 5000, donde otros motores de cuantización de alto rendimiento no siempre están disponibles. Por otro, el autor documenta la fidelidad numérica frente al modelo original en BF16, con diferencias de puntuación de entre -0,006 y +0,032 en pares de hasta 5.100 tokens, lo que permite evaluar el coste real de la cuantización a 4 bits en una tarea sensible a la calibración de umbrales.

El contenedor ocupa 4,8 GB en disco (4,5 GB según la model card) y consume aproximadamente 5,7 GB de memoria de GPU. El modelo base es Ministral-3-8B-Instruct-2512 de Mistral AI, con licencia Apache-2.0, mientras que los pesos derivados de NVIDIA se distribuyen bajo OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral 3), con cabeza de puntuación para reranking; solo tronco de texto |
| Parametros totales | 7,95B en el contenedor (8,38B en el modelo NVIDIA original; el resto corresponde a las partes de visión omitidas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens por par consulta-documento |
| Tipos de cuantizacion | EXL3 4.0 bpw en lineales del decodificador; cabeza de puntuación, embeddings y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B-Instruct-2512: Apache-2.0) |
| Formato de pesos | safetensors empaquetados en contenedor pulsar (EXL3); requiere código personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El contenedor parte de nvidia/Nemotron-3.5-Rerank-8B-BF16, un reranker construido sobre el transformer decoder Ministral-3-8B-Instruct-2512 de Mistral AI. La arquitectura conserva las capas de atención (q/k/v/o) y las MLP (gate/up/down) del decodificador, cuantizadas a EXL3 4.0 bpw, mientras que la cabeza de puntuación, el embedding de tokens y las normas se mantienen en BF16 tal como las distribuye NVIDIA. La torre de visión y el proyector multimodal del modelo original se han eliminado: este contenedor es exclusivamente de texto.

La cuantización se realizó con exllamav3 1.6.4, empleando 250 filas de calibración de 2.048 tokens y el codebook `mul1`, y posteriormente se reempaquetó byte a byte en el contenedor de pulsar. El autor incluye un archivo `SHA256SUMS` para verificar la integridad de todos los ficheros. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; la model card del contenedor no los detalla.

## Capacidades

- Reranking de pares consulta-documento: devuelve una puntuación de relevancia (sigmoide del logit de la cabeza) y permite recuperar el logit en bruto con `"raw_scores": true`.
- Integración con pipelines de recuperación: API compatible con la forma de Cohere y Jina en `POST /v1/rerank`, con parámetro `top_n`.
- Procesamiento de documentos largos: hasta 16.384 tokens por par consulta-documento.
- Ordenación estable: el orden de los documentos se mantiene inalterado respecto al modelo original en BF16.
- Despliegue en GPUs Turing (sm_75), además de arquitecturas más recientes.
- Capacidades multimodales: no incluidas (torre de visión y proyector omitidos).
- Tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reranking en búsqueda híbrida empresarial: reordenar los mejores resultados de un buscador híbrido (BM25 + embeddings) para mejorar el MRR. El autor reporta una subida de MRR de 0,80 a 0,93 sobre 22 preguntas de sus documentos internos, un conjunto pequeño pero representativo del uso previsto.
- Atención al cliente con base de conocimiento: dado un corpus de artículos de soporte, el modelo puntúa la relevancia de cada fragmento recuperado antes de pasarlo a un LLM generador, reduciendo el contexto irrelevante y el coste de tokens.
- Búsqueda documental legal o técnica: con pares de hasta 16.384 tokens, permite reranking de fragmentos largos (contratos, manuales, especificaciones) sin truncar agresivamente.
- Sistemas RAG en producción con GPUs de gama media: al consumir unos 5,7 GB de VRAM, cabe junto a otros componentes (embedding y parsing) en una única tarjeta de 16 GB, como demuestra el autor con tres contenedores en una Quadro RTX 5000.
- Filtrado de candidatos en pipelines de recuperación multi-etapa: usar el reranker como segunda etapa tras un retriever denso o disperso, con umbrales calibrados específicamente para esta escala de puntuaciones (0,06-0,17 para pasajes relevantes).
- Evaluación de calidad de recuperación: al conservar el orden de documentos del modelo BF16 y ofrecer diferencias de puntuación acotadas, sirve para comparar configuraciones de retrieval sin reentrenar.
- Despliegue en infraestructura heredada: organizaciones con GPUs Turing que no pueden usar motores de cuantización más recientes encuentran aquí una vía de servir un reranker de 8B.

## Benchmarks y rendimiento

| Comparacion | Diferencia maxima de puntuacion | Orden de documentos |
|---|---|---|
| Mismos pesos EXL3 en f32 sobre CPU (referencia del motor) | 0,0029 | sin cambios |
| Modelo original en BF16 ejecutado en f32 (coste de la cuantizacion a 4 bits) | -0,006 a +0,032 | sin cambios |

| Metrica | Resultado |
|---|---|
| MRR de documentos (mejores 30 resultados de busqueda hibrida, 22 preguntas) | 0,80 sin reranker; 0,93 con reranker |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BEIR, MTEB) en la información disponible. Las puntuaciones de relevancia son bajas en términos absolutos: pasajes relevantes puntúan entre 0,06 y 0,17, y los no relacionados alrededor de 0,02, por lo que los umbrales deben recalibrarse.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,7 GB de memoria de GPU para el contenedor completo (4,8 GB en disco, 4,5 GB según la model card).
- GPU validadas: Quadro RTX 5000 (Turing, sm_75) es la única arquitectura en la que el autor declara haber servido el modelo.
- GPUs compatibles por arquitectura: cualquier GPU con soporte sm_75 o superior, compilando pulsar con `CUDA_ARCH` adecuado; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6 GB de VRAM efectiva; el autor ejecuta tres contenedores (rerank, embed y parse) en 12,6 GB de una tarjeta de 16 GB.
- Opciones de despliegue: `pulsar-server` compilado desde la rama `dev` (commit `5139ba62` o posterior); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-8B-pulsar-k4 (este) | 7,95B (texto) | 16.384 tokens por par | EXL3 4.0 bpw en contenedor pulsar | OpenMDW-1.1 | Hugging Face, 96 descargas |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8,38B | no disponible | BF16 safetensors | OpenMDW-1.1 | Hugging Face (modelo original) |
| Nemotron-3.5-Embed-pulsar-k4 (ElytronSystems) | no disponible | no disponible | EXL3 en contenedor pulsar | no disponible | Hugging Face (contenedor hermano para embeddings) |
| Nemotron-3.5-Parse-pulsar-f16 (ElytronSystems) | no disponible | no disponible | F16 en contenedor pulsar | no disponible | Hugging Face (contenedor hermano para parsing) |

No se dispone de datos de rendimiento comparativo con otros rerankers (por ejemplo, de la familia BGE o Cohere Rerank) en la información proporcionada.

## Limitaciones y advertencias

- Puntuaciones absolutas bajas: los pasajes relevantes puntúan entre 0,06 y 0,17, por lo que umbrales calibrados para otros rerankers (por ejemplo, 0,1) descartan la mayoría de resultados buenos.
- Solo texto: la torre de visión y el proyector multimodal se han eliminado; no admite entradas de imagen.
- Idiomas: la model card no especifica qué idiomas soporta el modelo.
- Fidelidad de la cuantización: aunque el orden de documentos se mantiene, las diferencias de puntuación de hasta 0,032 respecto a BF16 pueden afectar a umbrales muy ajustados.
- Validación limitada: el autor solo ha servido el modelo en Turing (sm_75); no hay evidencia publicada en Ampere, Hopper ni Ada.
- Dependencia de código personalizado: requiere compilar pulsar desde la rama `dev`, lo que añade riesgo de cambios incompatibles en el futuro.
- Licencia: OpenMDW-1.1 impone condiciones propias; deben revisarse antes de un uso comercial. El modelo base Ministral-3-8B-Instruct-2512 es Apache-2.0, pero los pesos derivados de NVIDIA no.
- Conjunto de evaluación pequeño: la mejora de MRR se midió sobre 22 preguntas, insuficiente para generalizar a otros dominios.
- Riesgo de alucinación: no aplica directamente a la tarea de reranking, pero el modelo no genera texto y no debe usarse como generador.
- Sesgos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Modelo base Ministral: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Contenedor hermano de embeddings: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4
- Contenedor hermano de parsing: https://huggingface.co/ElytronSystems/Nemotron-3.5-Parse-pulsar-f16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
