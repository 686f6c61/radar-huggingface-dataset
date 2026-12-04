# omkar334/reranker-ModernBERT-base-gooaq-lora

## Resumen

El modelo `omkar334/reranker-ModernBERT-base-gooaq-lora` es un reranker de tipo cross-encoder construido sobre `answerdotai/ModernBERT-base` mediante un adaptador LoRA. Lo desarrolla el usuario de Hugging Face omkar334 y su funcion es puntuar la relevancia de pares consulta-documento para reordenar los resultados de un sistema de recuperacion de informacion. Se trata de un experimento comparativo: el autor entrena dos variantes (LoRA y fine-tuning completo) con la misma receta sobre GooAQ y publica ambas para contrastar el equilibrio entre coste de entrenamiento y rendimiento final.

La relevancia del modelo es metodologica mas que de rendimiento. Con solo 9,8 millones de parametros entrenables de los 159 millones totales (un 6,1 %), el adaptador LoRA alcanza un nDCG@10 medio de 0,5205 en tres subconjuntos de NanoBEIR, frente al 0,4047 del fine-tuning completo. El autor advierte explicitamente de que el checkpoint no es un reranker de ultima generacion: queda por debajo de `cross-encoder/ms-marco-MiniLM-L6-v2` (0,6072 de media) en esas mismas pruebas.

El modelo esta pensado para ingles, se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema sentence-transformers. Solo se almacenan el adaptador y la cabeza de clasificacion; el modelo base se descarga al cargar. Es, por tanto, una pieza util para quien quiera reproducir el flujo PEFT aplicado a reranking o partir de un adaptador ligero sobre ModernBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre ModernBERT-base (transformer encoder bidireccional) con adaptador LoRA y cabeza de clasificacion |
| Parametros totales | 159 M (modelo base); 9,8 M entrenables en el adaptador (6,1 %) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ModernBERT-base soporta hasta 8192 tokens, pero el autor no lo declara en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA + cabeza); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe el par (consulta, documento) de forma conjunta y produce una puntuacion de relevancia, en lugar de generar embeddings independientes como haria un bi-encoder. La base es ModernBERT-base, un encoder transformer con atencion bidireccional completa optimizado para secuencias largas. Sobre esa base se aplica un adaptador LoRA con `r=64`, `lora_alpha=128`, `lora_dropout=0.1` y modulos objetivo `Wqkv` y `Wo`, ademas de guardar la cabeza de clasificacion (`classifier`, `head`). El entrenamiento usa `BinaryCrossEntropyLoss` con `pos_weight=5`.

Los datos de entrenamiento son los primeros 100 000 pares del dataset `sentence-transformers/gooaq`, con 1000 pares reservados para validacion y 5 negativos duros minados por pregunta mediante `static-retrieval-mrl-en-v1`. Se entrena una sola epoca, con batch de 64, precision bf16, semilla 12 y una unica ejecucion, con tasa de aprendizaje de 2e-4. Los scripts de entrenamiento (LoRA y fine-tuning completo) estan publicados en el repositorio de sentence-transformers. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado con pares positivos y negativos minados.

## Capacidades

- Puntuacion de relevancia consulta-documento para reranking en pipelines de recuperacion (retrieve-and-rerank).
- Reordenacion de candidatos recuperados por un retriever de primera etapa (el autor evalua con top-100 y con 30 candidatos minados).
- Clasificacion binaria de relevancia mediante la cabeza entrenada con BinaryCrossEntropyLoss.
- Integracion directa con `sentence_transformers.CrossEncoder` y su API `predict`.
- Entrenamiento eficiente en parametros: el adaptador ocupa una fraccion minima del modelo y permite reutilizar la base congelada.
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Segunda etapa de un pipeline RAG: tras recuperar los 50-100 documentos mas similares con un bi-encoder, el cross-encoder reordena y se conservan los 3-5 mejores para el prompt del LLM generador. El modelo es adecuado por su bajo coste de adaptador y su integracion nativa con sentence-transformers.
- Busqueda documental interna en ingles: reordenar resultados de un buscador corporativo sobre articulos o FAQs, aprovechando la cabeza de clasificacion entrenada con pares pregunta-respuesta de GooAQ.
- Filtrado de candidatos en sistemas de pregunta-respuesta: dado un conjunto de pasajes candidatos, puntuar cada par pregunta-pasaje y descartar los que queden por debajo de un umbral, reduciendo el ruido antes de la generacion.
- Base para experimentos de PEFT en reranking: sirve como punto de partida reproducible para comparar LoRA frente a fine-tuning completo con la misma receta, semilla y datos, tal como hace el autor.
- Prototipado rapido en entornos con recursos limitados: al almacenar solo el adaptador, el repositorio es muy ligero y el modelo base se descarga una vez y se reutiliza entre variantes.
- Evaluacion de estrategias de minado de negativos: el checkpoint permite medir como afectan los negativos duros minados con `static-retrieval-mrl-en-v1` al rendimiento final en un conjunto de validacion propio.
- Docencia y formacion: ejemplo completo y documentado de entrenamiento de un cross-encoder con LoRA, con scripts publicados y metricas de referencia.

## Benchmarks y rendimiento

NanoBEIR nDCG@10 con reranking sobre top-100:

| Modelo | MSMARCO | NFCorpus | NQ | Media |
|---|---|---|---|---|
| ModernBERT-base LoRA (este modelo) | 0,6209 | 0,4004 | 0,5404 | 0,5205 |
| ModernBERT-base fine-tuning completo (`omkar334/reranker-ModernBERT-base-gooaq-bce`) | 0,4447 | 0,3749 | 0,3946 | 0,4047 |

GooAQ held-out dev nDCG@10 (reranking de 30 candidatos minados, medido al final del entrenamiento): LoRA 0,7663; fine-tuning completo 0,7740.

El autor senala que las cifras de NanoBEIR proceden de una recarga en fp32 del checkpoint guardado y que la reevaluacion de los mismos pesos varia ligeramente: la media del fine-tuning completo oscilo entre 0,3957 y 0,4067, y la del modelo LoRA entre 0,5205 y 0,5209. Como referencia externa, `cross-encoder/ms-marco-MiniLM-L6-v2` obtiene 0,6072 de media en las mismas pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp32 ronda los 0,64 GB de pesos (159 M de parametros); en fp16 aproximadamente 0,32 GB. El adaptador anade solo 9,8 M de parametros. La VRAM real dependera del tamano de batch y de la longitud de las secuencias de entrada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para inferencia en fp16 o fp32; una RTX 4090 o una A100/H100 permiten lotes grandes y mayor throughput, pero no son necesarias para uso individual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, incluso con lotes moderados.
- Opciones de despliegue: `sentence_transformers.CrossEncoder` es la via documentada por el autor; tambien es posible cargarlo con `transformers` y `peft` para integrarlo en servicios propios. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NanoBEIR nDCG@10 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `omkar334/reranker-ModernBERT-base-gooaq-lora` (este modelo) | 159 M (9,8 M entrenables) | no disponible | 0,5205 | Apache 2.0 | Hugging Face |
| `omkar334/reranker-ModernBERT-base-gooaq-bce` | 159 M (todos entrenables) | no disponible | 0,4047 | Apache 2.0 | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | no disponible | no disponible | 0,6072 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de otros rerankers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el checkpoint no es un reranker de ultima generacion: queda por debajo de `cross-encoder/ms-marco-MiniLM-L6-v2` en la media de NanoBEIR.
- Entrenamiento con una unica semilla y una sola ejecucion, lo que limita la robustez estadistica de las conclusiones.
- Entrenado exclusivamente con GooAQ y evaluado en tres subconjuntos de NanoBEIR; la generalizacion a otros dominios no esta medida.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no aplica directamente al ser un modelo de puntuacion, pero si puede producir puntuaciones poco calibradas fuera de la distribucion de entrenamiento.
- El adaptador requiere descargar el modelo base `answerdotai/ModernBERT-base` al cargar; no es un checkpoint autonomo.
- No se han documentado sesgos especificos; al entrenarse sobre GooAQ puede heredar los sesgos de ese corpus de preguntas y respuestas.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-lora
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Variante con fine-tuning completo: https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-bce
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/gooaq
- Documentacion de CrossEncoder en sentence-transformers: https://sbert.net/docs/cross_encoder/usage/usage.html
