# ThakiCloud/ThakiEdu-Reranker-KO-v0.1

## Resumen

ThakiEdu-Reranker-KO-v0.1 es un cross-encoder de reordenación (reranker) especializado en candidatos a artículos de derecho coreano, desarrollado por ThakiCloud. Se construye por ajuste fino continuado sobre `BAAI/bge-reranker-v2-m3`, del que hereda la arquitectura XLM-RoBERTa de 24 capas con una única salida logit, y se distribuye como research preview con licencia Apache-2.0.

El modelo resuelve un problema muy concreto de los pipelines de recuperación aumentada (RAG) sobre normativa: dado un pool de candidatos generado por BM25 y búsqueda densa con fusión RRF, reordena esos artículos para que la respuesta correcta quede dentro del top-8. Según la model card, en su pipeline de referencia eleva recall@8 entre +0,15 y +0,20 respecto al reranker anterior, con intervalos de confianza al 95 % que excluyen el cero.

Es relevante ahora porque demuestra una práctica poco habitual: documentar explícitamente que el modelo mejora el recall@8 pero degrada el top-1 cuando se aplica sobre un embedding distinto del usado en entrenamiento. Con 567,8 millones de parámetros y 512 tokens de entrada, es un componente ligero y desplegable en CPU, pensado como etapa intermedia de un sistema de búsqueda legal, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder XLM-RoBERTa, 24 capas, salida de un único logit |
| Parametros totales | 567.755.777 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por par (pregunta/pasaje, artículo) |
| Tipos de cuantizacion | ONNX FP32 publicado; exportación INT8 descartada por el autor (invertía rangos, acuerdo top-1 de 0,833) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model_fp32.onnx` + `model_fp32.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa de 24 capas que recibe pares (consulta o pasaje, artículo) y emite una puntuación escalar de relevancia. Se inicializa desde `BAAI/bge-reranker-v2-m3` y se somete a entrenamiento continuado en cinco iteraciones (r1 a r5) con negativos duros del mismo estatuto, sobre 281 grupos de entrenamiento. La fuente de datos es el corpus AI Hub «금융 법률 문서 기계독해» (71610), y el texto normativo procede del Centro Nacional de Información Legal de Corea (obra pública).

La innovación técnica destacable no está en la arquitectura, sino en la disciplina de evaluación: el autor publica comparativas por slices (A y C, 175 consultas resolubles cada una), con bootstrap emparejado, y advierte de que la receta posterior r6a resultó inestable entre semillas (top-1 entre −0,14 y +0,11), por lo que este checkpoint podría corresponder a una semilla favorable. No se menciona RLHF ni DPO; es un ajuste supervisado de clasificación de pares.

## Capacidades

- Puntuación de relevancia de pares (consulta, artículo) con salida logit única; mayor puntuación indica mayor relevancia.
- Reordenación de candidatos en pipelines de recuperación léxica y densa (BM25 + embedding + RRF).
- Manejo de texto legal coreano con estructura de artículos (제1조, 제2조).
- Entrada truncada a 512 tokens con `truncation="longest_first"`.
- Exportación ONNX FP32 con equivalencia numérica verificada frente a PyTorch (diferencia máxima ~1e-5, Kendall τ 1,0).
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador de pares.

## Casos de uso

- Búsqueda normativa en asistentes legales: tras generar candidatos con BM25 y búsqueda densa (top-50), el modelo reordena y se seleccionan los 8 primeros artículos para que el LLM generador los cite; su entrenamiento con negativos del mismo estatuto reduce confusiones entre artículos vecinos.
- RAG sobre corpus legislativo coreano: integrado como etapa intermedia entre el retriever y el generador, mejora la probabilidad de que la norma correcta esté en el contexto entregado al modelo, con recall@8 de 0,806 a 0,823 según el embedding usado.
- Sistemas de preguntas y respuestas sobre estatutos: permite responder consultas que apuntan a un artículo concreto dentro de un pool medio de ~236 artículos por estatuto, un escenario de alta densidad de distractores similares.
- Verificación de citas legales: dado un pasaje y una lista de artículos candidatos, el reranker puntúa la coincidencia para descartar referencias erróneas antes de la revisión humana.
- Despliegue en CPU para servicios internos: con latencia p50 de 376 ms para 1 consulta × 10 documentos en 8 hilos, es viable en entornos sin GPU para volúmenes moderados.
- Componente de evaluación de retrievers: sirve para medir la calidad del pool de candidatos de distintos embeddings comparando recall@8 antes y después del reordenamiento.
- Filtrado previo en pipelines de cumplimiento normativo: prioriza artículos relevantes antes de un análisis humano o de un modelo mayor, reduciendo el coste de contexto.

## Benchmarks y rendimiento

Evaluación sobre Legalize-KR v2 (207.591 artículos), pool restringido al estatuto al que apunta el pasaje, slices A y C con 175 consultas resolubles cada una. «R3» = BM25 + RRF denso top-50 → reranker.

| Embedding | Reranker | Slice | Recall@1 | Recall@8 |
|---|---|---|---|---|
| r2 (anterior) | reranker anterior r4 | A / C | 0,360 / 0,360 | 0,657 / 0,640 |
| r2 | este modelo (r5) | A / C | 0,440 / 0,429 | 0,806 / 0,811 |
| ThakiEdu-Embedding-KO | reranker anterior r4 | A / C | 0,354 / 0,371 | 0,646 / 0,623 |
| ThakiEdu-Embedding-KO | este modelo (r5) | A / C | 0,429 / 0,383 | 0,823 / 0,823 |

Mejora frente al reranker anterior: recall@8 entre +0,15 y +0,20, con intervalo de confianza al 95 % (bootstrap emparejado) que excluye el cero en ambos embeddings y ambas slices. El cambio de embedding solo aporta +0,01 a +0,02 de recall@8 (IC incluye el cero).

## Requisitos de hardware

- VRAM estimada: ~2,3 GB en FP32 para los 567,8 M de parámetros; el repo ocupa 4,6 GB por incluir pesos safetensors y ONNX FP32 duplicados.
- Cabe en cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) y en inferencia CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para volúmenes pequeños basta CPU.
- Despliegue: transformers (PyTorch), ONNX Runtime con el export FP32, y Text Embeddings Inference (tag `text-embeddings-inference`).
- Latencia conocida: CPU, 8 hilos, texto sintético corto, 1 consulta × 10 documentos, p50 de 376 ms.
- No se recomienda exportar a INT8: el autor documenta que su export INT8 invertía rangos (acuerdo top-1 de 0,833).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| ThakiEdu-Reranker-KO-v0.1 | 567,8 M | 512 tokens | Cross-encoder coreano legal | Apache-2.0 | Recall@8 0,806-0,823 en su pipeline |
| BAAI/bge-reranker-v2-m3 | No disponible en la informacion | No disponible en la informacion | Cross-encoder multilingue | Apache-2.0 | Modelo base; sin ajuste específico al dominio legal coreano |
| ThakiEdu-Reranker-KO r4 (anterior) | No disponible en la informacion | No disponible en la informacion | Cross-encoder coreano legal | No disponible en la informacion | Recall@8 0,640-0,657; superado por esta versión |

No se dispone de datos de benchmarks de `bge-reranker-v2-m3` ni del reranker r4 en la información proporcionada, por lo que la comparación cuantitativa se limita a las cifras del pipeline del propio autor.

## Limitaciones y advertencias

- Entrenado con una sola semilla; la receta posterior r6a resultó inestable entre semillas (top-1 entre −0,14 y +0,11), por lo que este checkpoint podría ser una semilla favorable.
- Todas las slices de evaluación son consultas de desarrollo reutilizadas en diagnósticos internos, no un holdout sellado; el solapamiento con pasajes de entrenamiento se comprobó y es 0.
- El pool de recuperación está restringido al estatuto al que apunta el pasaje (media ≈236 artículos); no se midió el reordenamiento sobre los 207.591 artículos completos.
- Sobre ThakiEdu-Embedding-KO el modelo degrada el top-1 (recall@1 denso de 0,49-0,51 baja a 0,38-0,43): fue entrenado con candidatos del embedding anterior y no debe usarse como etapa por defecto tras el nuevo embedding.
- No evaluado en dominios distintos del legal ni en idiomas distintos del coreano.
- Solo se publica ONNX FP32; la cuantización INT8 invierte rangos y no es fiable.
- Los datos de AI Hub no se redistribuyen y no pueden reutilizarse fuera del solicitante original; el repositorio no contiene datos crudos ni reprocesados.
- Es un research preview con 20 descargas y 0 likes: sin validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1
- Model card en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Manifiesto de integridad: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1/blob/main/release_manifest.json
- Export ONNX: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1/tree/main/onnx
- Corpus AI Hub (financiero y legal, referencia 71610): https://www.aihub.or.kr
- Centro Nacional de Información Legal de Corea: https://www.law.go.kr
