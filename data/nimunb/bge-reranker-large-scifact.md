# nimunb/bge-reranker-large-scifact

## Resumen

nimunb/bge-reranker-large-scifact es un modelo cross-encoder de reordenación (reranking) obtenido mediante fine-tuning de BAAI/bge-reranker-large sobre el conjunto de datos BeIR/scifact. Su función es puntuar pares (consulta, documento) para reordenar resúmenes de artículos científicos según su relevancia respecto a una afirmación científica, dentro de un pipeline de verificación de claims basado en RAG. El autor lo publica como parte de un proyecto de verificación científica con recuperación aumentada y ajuste fino.

El modelo parte de la arquitectura XLM-RoBERTa en configuración large, con 559.891.457 parámetros totales (aproximadamente 560 millones) y pesos en formato safetensors. El repositorio ocupa 2,3 GB, lo que corresponde a pesos en precisión completa (fp32). La longitud máxima de entrada empleada durante el entrenamiento fue de 512 tokens, coherente con la ventana nativa de la arquitectura base.

Es relevante porque demuestra un patrón habitual en la comunidad: reutilizar un reranker multilingüe ya entrenado y especializarlo en un dominio concreto (literatura científica) con un coste de cómputo bajo (una sola época, 3.676 tripletas). No obstante, se trata de un artefacto de investigación con escasa validación publicada: no hay métricas de rendimiento medidas y el autor declara explícitamente que no evaluó nDCG antes ni después del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa large (transformer) |
| Parametros totales | 559.891.457 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento; ventana nativa de XLM-RoBERTa) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | BAAI/bge-reranker-large |
| Dataset de ajuste | BeIR/scifact |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe como entrada el par concatenado (afirmación, resumen científico) y produce una puntuación escalar de relevancia. La arquitectura subyacente es XLM-RoBERTa en variante large, con una cabeza de clasificación para ranking, heredada de BAAI/bge-reranker-large. Al ser un cross-encoder, la atención se calcula de forma conjunta sobre ambos textos, lo que permite modelar interacciones finas entre consulta y documento a costa de no poder precomputar representaciones de documentos.

El ajuste fino se realizó sobre las afirmaciones de entrenamiento de SciFact, un corpus de verificación de afirmaciones científicas, con las siguientes hiperparámetros declarados por el autor: 1 época, learning rate 1e-5, batch size 2 con 4 pasos de acumulación de gradiente (batch efectivo de 8), max_length 512, 2 negativos duros y 2 negativos aleatorios por consulta, semilla 42 y uso de todo el conjunto de entrenamiento (use_all_train: True). El total de tripletas de entrenamiento fue de 3.676. El autor indica que las afirmaciones de test de SciFact nunca se usaron para entrenamiento ni selección de modelo, lo que evita fuga de datos, pero también implica que no hay métricas de validación publicadas.

## Capacidades

- Reordenación de pares (afirmación, resumen) mediante puntuación de relevancia en un pipeline de recuperación en dos fases.
- Verificación de afirmaciones científicas: identificar resúmenes que apoyan o contradicen una afirmación.
- Búsqueda semántica especializada en literatura científica en inglés.
- Integración como etapa de reranking tras un retriever bi-encoder (por ejemplo, BGE-M3 o similares) en arquitecturas RAG.
- Procesamiento de entradas de hasta 512 tokens, suficiente para resúmenes científicos típicos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de ranking, no generativo.
- Capacidad multilingüe limitada al inglés en la práctica, pese a que la arquitectura base XLM-RoBERTa es multilingüe.

## Casos de uso

- Verificación de afirmaciones científicas en un pipeline RAG: dado un claim, recuperar resúmenes candidatos con un bi-encoder y reordenarlos con este cross-encoder para seleccionar la evidencia más relevante antes de pasarla a un LLM generador.
- Asistentes de revisión bibliográfica: priorizar artículos de un corpus indexado según su relevancia respecto a una hipótesis formulada por el investigador.
- Moderación de contenido científico en foros: detectar si una afirmación divulgada tiene respaldo en la literatura recuperada.
- Filtrado de evidencia en sistemas de preguntas y respuestas biomédicas: reducir falsos positivos del retriever antes de la generación.
- Construcción de datasets de pares (claim, evidencia) etiquetados: usar las puntuaciones del modelo para pre-anotar y priorizar revisión humana.
- Evaluación comparativa de retrievers: emplear el reranker como juez de relevancia en experimentos de recuperación sobre SciFact.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que el nDCG@3 en el conjunto held-out no se midió ni antes ni después del ajuste, y que el modelo se entrenó sobre todas las afirmaciones de entrenamiento. No hay datos de MMLU, HumanEval, GSM8K ni métricas de recuperación (nDCG, MRR, Recall) publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2-2,5 GB solo para pesos, más overhead de activaciones; en la práctica, 4-6 GB con batch pequeño y max_length 512.
- En fp16/bf16: aproximadamente 1,1-1,3 GB de pesos; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para uso en producción con batching; A100/H100 no son necesarias salvo para throughput muy alto.
- Cabe en GPU de consumo: sí, en todas las RTX modernas con 8 GB o más; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: Hugging Face Transformers (AutoModelForSequenceClassification), Text Embeddings Inference (TEI) para reranking, vLLM no aplica (no es generativo), llama.cpp no soporta cross-encoders de este tipo de forma nativa; ONNX Runtime como alternativa.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa de la arquitectura, un cross-encoder de 560M parámetros procesa pares a decenas de pares por segundo en una RTX 4090 con batch moderado, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| nimunb/bge-reranker-large-scifact | 559,9 M | 512 | en | no disponible | Fine-tune de 1 época sobre SciFact, sin métricas publicadas |
| BAAI/bge-reranker-large | ~560 M | 512 | multilingüe | MIT (según el modelo base original) | Modelo base, entrenado a gran escala; referencia de partida |
| BAAI/bge-reranker-base | ~278 M | 512 | multilingüe | MIT | Alternativa más ligera, menor coste de inferencia |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22,7 M | 512 | en | Apache 2.0 | Mucho más pequeño y rápido, menor calidad en dominios especializados |

La comparación de rendimiento con alternativas no está disponible: no hay métricas publicadas para este checkpoint que permitan situarlo frente al modelo base ni frente a otros rerankers en SciFact.

## Limitaciones y advertencias

- Ausencia total de métricas: el autor no midió nDCG@3 ni ninguna otra métrica, por lo que no hay evidencia cuantitativa de que el fine-tuning mejore al modelo base.
- Riesgo de sobreajuste: 1 época sobre 3.676 tripletas con batch efectivo de 8 y uso de todo el conjunto de entrenamiento, sin conjunto de validación para selección.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor; el modelo base BAAI/bge-reranker-large tiene licencia MIT, pero el checkpoint derivado no la declara.
- Dominio restringido: entrenado exclusivamente sobre SciFact (literatura científica en inglés); su comportamiento fuera de ese dominio es incierto.
- Idioma: solo inglés; aunque la arquitectura base es multilingüe, el ajuste puede degradar el rendimiento en otros idiomas.
- Ventana de 512 tokens: los documentos más largos deben truncarse, con posible pérdida de evidencia relevante.
- Riesgo de sesgo heredado del corpus SciFact y del modelo base, no evaluado.
- Escasa adopción (30 descargas, 0 likes) y fecha de creación futura en los metadatos (2026-12-03), lo que sugiere un artefacto de proyecto personal sin validación comunitaria.
- No apto para generación de texto ni para tareas fuera de ranking de pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nimunb/bge-reranker-large-scifact
- Modelo base: https://huggingface.co/BAAI/bge-reranker-large
- Dataset BeIR/scifact: https://huggingface.co/datasets/BeIR/scifact
- Paper de BGE reranker (BAAI): https://arxiv.org/abs/2402.03216
- Paper de SciFact (Wadden et al.): https://arxiv.org/abs/2004.14974
- Repositorio BeIR: https://github.com/beir-cellar/beir
