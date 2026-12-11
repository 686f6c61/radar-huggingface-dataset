# ThakiCloud/ThakiEdu-Reranker-KO-v0.2

## Resumen

ThakiEdu-Reranker-KO-v0.2 es un cross-encoder de reordenación (reranking) especializado en artículos de derecho coreano, desarrollado por ThakiCloud. Se construye sobre XLM-RoBERTa de 24 capas y 567,7 millones de parámetros, con una única salida logit que puntúa la relevancia de un par consulta-documento. Continúa el entrenamiento desde ThakiEdu-Reranker-KO-v0.1, que a su vez deriva de `BAAI/bge-reranker-v2-m3`. El modelo se publica como "research preview" bajo licencia Apache 2.0 y está orientado exclusivamente al idioma coreano.

El problema que resuelve es concreto: en un pipeline de recuperación legal (retriever denso + BM25 + RRF), el reranker v0.1 mejoraba el recall@8 pero degradaba el recall@1. v0.2 corrige ese comportamiento re-minando los negativos duros desde la distribución real de candidatos en producción (respuestas erróneas del retriever denso ThakiEdu-Embedding-KO y artículos que confundían a v0.1). Sobre un holdout sellado de 800 preguntas, v0.2 eleva el recall@1 un +0,143 respecto al retriever denso solo y un +0,228 respecto a v0.1.

Es relevante ahora porque demuestra una práctica de evaluación rigurosa (holdout sellado, puertas preregistradas, intervalos de confianza por bootstrap pareado) aplicada a un dominio vertical como el legal coreano, con exportación ONNX FP32 verificada numéricamente contra PyTorch. El corpus de referencia es Legalize-KR v2, con 207.591 artículos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (XLM-RoBERTa, 24 capas, salida de un único logit) |
| Parametros totales | 567.755.777 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento y evaluación) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX). No se publica INT8 (una exportación INT8 de v0.1 invertía el orden de ranking) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), ONNX FP32 (`model_fp32.onnx` + datos externos `model_fp32.onnx_data`, opset 17) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa de 24 capas que procesa conjuntamente consulta y documento y emite un único logit de relevancia (mayor valor, mayor relevancia). La consulta se construye como `question + "\n" + passage[:1000]` y el documento como `"<nombre de la ley> 제<N>조 (<título>) <texto del artículo[:600]>"`, con truncado `longest_first` a 512 tokens. La generación de candidatos en producción combina BM25 y el retriever denso ThakiEdu-Embedding-KO-v0.1 mediante RRF hasta el top-50, que se pasa a este modelo.

El cambio de receta respecto a v0.1 es único y explícito: los negativos duros se re-minaron desde la distribución real de candidatos en servicio (respuestas top erróneas del retriever denso y artículos que v0.1 confundía). El checkpoint publicado corresponde a la semilla de entrenamiento 20261129, fijada de antemano. La evaluación se realizó sobre un holdout legal sellado de 800 preguntas (679 con artículo dorado presente en el corpus Legalize-KR v2), con solapamiento de pasajes nulo respecto al entrenamiento y puertas preregistradas antes de escribir el código de evaluación. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá del corpus legal citado.

## Capacidades

- Puntuación de relevancia consulta-documento para reordenación (reranking) de candidatos, con salida de un logit por par.
- Reordenación de artículos de leyes coreanas (estatutos) en pipelines de recuperación legal.
- Integración en pipelines híbridos: fusión RRF de orden denso y orden del reranker (receta recomendada F_r7).
- Inferencia en PyTorch (transformers) y en ONNX Runtime FP32 sobre CPU, con equivalencia numérica verificada frente a PyTorch.
- Compatible con text-embeddings-inference y endpoints según los tags del repositorio.
- Capacidad multilingüe: no disponible (entrenado y evaluado solo para coreano).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Búsqueda legal interna para despachos: dado un corpus de estatutos coreanos, el modelo reordena el top-50 de candidatos recuperados por BM25 y el retriever denso, elevando el recall@1 del 0,517 al 0,660 (o al 0,729 con la fusión F_r7), lo que reduce el tiempo que un abogado dedica a descartar artículos irrelevantes.
- Asistentes de consulta normativa: en un chatbot que responde preguntas sobre legislación coreana, el reranker garantiza que el artículo citado en la respuesta sea el correcto antes de la generación, mitigando citas erróneas de cláusulas.
- Verificación de citas en documentación jurídica: al integrarse en un pipeline de revisión, el modelo puntúa pares pregunta-artículo para comprobar que la referencia legal adjunta a un documento es la pertinente.
- Sistemas de gestión del conocimiento legal en empresas: indexación de normativa aplicable a cumplimiento (privacidad, tráfico, etc.) con reordenación de resultados para consultas de empleados no expertos.
- Evaluación de calidad de retrievers: al ser un cross-encoder con métricas publicadas sobre holdout sellado, sirve como componente de referencia para medir mejoras de nuevos retrievers densos en dominio legal coreano.
- Despliegue en infraestructura sin GPU: la exportación ONNX FP32 permite ejecutar la reordenación sobre CPU (aproximadamente 343 ms por par con 16 hilos y max_length 512), adecuada para volúmenes moderados o entornos con restricciones de hardware.
- Filtrado de candidatos en pipelines de respuesta a preguntas (RAG) legales: el modelo actúa como segunda etapa tras la recuperación, seleccionando los artículos que pasan al generador.

## Benchmarks y rendimiento

Evaluación principal sobre holdout sellado (800 preguntas, 679 con artículo dorado en el corpus; evaluado una sola vez):

| Orden final | recall@1 | recall@3 | recall@8 | recall@50 |
|---|---|---|---|---|
| Solo denso (ThakiEdu-Embedding-KO-v0.1) | 0,5169 | 0,7982 | 0,8498 | 0,8940 |
| RRF top-50 → reranker v0.1 | 0,4315 | 0,6951 | 0,8321 | 0,8969 |
| RRF top-50 → v0.2 (este modelo) | 0,6598 | 0,8218 | 0,8689 | 0,8969 |
| F_r5 (denso top-20 + v0.1, RRF) | 0,6289 | 0,8027 | 0,8689 | 0,8969 |
| F_r7 (denso top-20 + v0.2, RRF) — recomendado | 0,7290 | 0,8351 | 0,8733 | 0,8969 |

Bootstrap pareado (2000 remuestreos, IC 95 %), recall@1: v0.2 − denso +0,1429 [0,1031; 0,1826]; v0.2 − v0.1 +0,2283 [0,1929; 0,2651]; F_r7 − v0.2 +0,0692 [0,0442; 0,0943]; F_r7 − denso +0,2121 [0,1782; 0,2445]. Recall@8: v0.2 − denso +0,0191 [0,0044; 0,0339]; v0.2 − v0.1 +0,0368 [0,0206; 0,0560]. Las cuatro puertas preregistradas se superaron.

Evaluación secundaria en slices de desarrollo (no sellados):

| Orden final | B recall@1 | C recall@1 | B recall@8 | C recall@8 |
|---|---|---|---|---|
| Solo denso | 0,461 | 0,514 | 0,868 | 0,851 |
| RRF top-50 → v0.1 | 0,371 | 0,383 | 0,862 | 0,823 |
| RRF top-50 → v0.2 | 0,647 | 0,606 | 0,898 | 0,851 |

Rango entre semillas de v0.2 en recall@1: B 0,623–0,653; C 0,589–0,663. En el slice C, una semilla (20261130) dio v0.2 − denso +0,074 con IC 95 % que incluye 0, por lo que el tamaño del efecto depende de la semilla.

Equivalencia ONNX FP32 frente a PyTorch (holdout sellado, 148 consultas, 7.274 pares): diferencia máxima de logit 8,3e-05, acuerdo top-1 1,000, acuerdo de conjunto top-8 1,000, tau de Kendall media/mínima 1,000/1,000, y ninguna consulta con cambio de recall@1 o recall@8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 567,7 millones de parámetros en FP32, el peso de los pesos ronda los 2,3 GB; conviene añadir memoria para activaciones y lote según max_length 512.
- GPU recomendadas: no disponible. El modelo se publica con exportación ONNX FP32 orientada a CPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de parámetros es plausible en GPUs consumer con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPUExecutionProvider), text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Latencia estimada: aproximadamente 343 ms por par en CPU con 16 hilos y max_length 512 (medido en la comprobación de equivalencia ONNX); conviene ajustar el tamaño de lote en consecuencia. Throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Reranker-KO-v0.2 | 567,7 M | 512 tokens | Reranking legal coreano | Apache 2.0 | Hugging Face |
| ThakiEdu-Reranker-KO-v0.1 | No disponible | 512 tokens | Reranking legal coreano | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 (modelo base de la familia) | No disponible en la información | No disponible en la información | Reranking multilingüe | No disponible en la información | Hugging Face |

Los datos de rendimiento comparado entre estos modelos en la misma tarea solo están publicados para v0.1 y v0.2 dentro de este pipeline (ver sección de benchmarks); para bge-reranker-v2-m3 no se aportan métricas en la información disponible.

## Limitaciones y advertencias

- Modelo en estado "research preview": las afirmaciones de rendimiento se limitan a la evaluación descrita y no deben extrapolarse sin validación propia.
- El tamaño del efecto depende de la semilla de entrenamiento: en el slice C, una semilla dio un IC 95 % que incluye 0.
- Especializado exclusivamente en coreano y en dominio legal; su comportamiento fuera de ese idioma o dominio no está evaluado.
- Ventana de contexto de 512 tokens: los documentos se truncan (consulta a 1000 caracteres, artículo a 600), lo que puede descartar información relevante en textos largos.
- No se publica cuantización INT8; una exportación INT8 de v0.1 invertía el orden de ranking, por lo que la cuantización agresiva es un riesgo conocido en esta familia.
- Riesgo de alucinación: no aplica directamente a la generación de texto (el modelo solo puntúa), pero su uso como filtro en pipelines RAG puede propagar errores de recuperación si el artículo correcto no está en el top-50 de candidatos.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de `BAAI/bge-reranker-v2-m3` conviene verificar las condiciones de la cadena de modelos base antes de producción.
- La receta recomendada (F_r7) requiere implementar la fusión RRF con k=60 entre el orden denso top-20 y el orden del reranker sobre el top-50; usar el reranker solo no alcanza el mejor recall@1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.2
- Modelo base (v0.1): https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1
- Modelo de origen de la familia: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Tarjeta en coreano: [MODEL_CARD.ko.md](./MODEL_CARD.ko.md) (referenciada en la model card)
- Script de fusión RRF: `examples/rerank_fusion.py` (referenciado en la model card)
- Resumen de equivalencia ONNX: `onnx/onnx_equivalence.json` (referenciado en la model card)
- Manifiesto de release: `release_manifest.json` (referenciado en la model card)
