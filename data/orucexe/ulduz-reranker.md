# orucexe/ulduz-reranker

## Resumen

Ulduz-Reranker es un cross-encoder de reordenamiento (reranker) multilingue de 214 millones de parametros, desarrollado por el usuario orucexe y publicado bajo licencia Apache-2.0. Su funcion es recibir un par consulta-documento y emitir una puntuacion de relevancia, lo que lo convierte en la segunda etapa tipica de un pipeline de recuperacion de informacion (retrieval): tras una busqueda inicial por similitud vectorial, el reranker refina el orden de los candidatos y mejora de forma notable la precision del top-k.

El modelo parte de `orucexe/ulduz-embed` (warm start) y utiliza la arquitectura `GteForSequenceClassification` con 12 capas, 12 cabezas de atencion, `num_labels=1` y RoPE configurado para 8.192 tokens de contexto. Emplea el tokenizador `orucexe/ulduz-tokenizer-128k` con un vocabulario de 131.072 entradas, lo que le permite cubrir con eficiencia textos largos y multilingues.

Es relevante porque ofrece un rendimiento competitivo frente a rerankers mucho mayores (BAAI/bge-reranker-v2-m3 de 568M o Qwen3-Reranker-0.6B de 600M) con un coste computacional sensiblemente menor, y porque incluye pesos en `safetensors` (bfloat16) y ONNX (fp16) listos para despliegue en CPU. Su foco principal es el azerbaiyano, con soporte declarado para ingles, turco y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GteForSequenceClassification` (transformer encoder, 12 capas, 12 cabezas, `num_labels=1`, RoPE a 8.192) |
| Parametros totales | 214.586.113 (~214M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), fp16 (ONNX); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Azerbaijano (az), ingles (en), turco (tr), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), ONNX (fp16) |

## Arquitectura y entrenamiento

Ulduz-Reranker es un cross-encoder basado en la arquitectura GTE adaptada a clasificacion de secuencias (`GteForSequenceClassification`). Procesa conjuntamente la consulta y el documento en una unica pasada de atencion, lo que le permite modelar interacciones cruzadas entre ambos textos y producir una puntuacion escalar de relevancia. El modelo consta de 12 capas y 12 cabezas de atencion, con embeddings posicionales rotatorios (RoPE) configurados para una ventana de 8.192 tokens. Se inicializa (warm start) a partir del modelo de embeddings `orucexe/ulduz-embed`, reutilizando su representacion linguistica y adaptandola a la tarea de ranking.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que el tokenizador asociado (`orucexe/ulduz-tokenizer-128k`) tiene un vocabulario de 131.072 entradas y que el modelo se evalua sobre un conjunto de benchmarks que incluyen azerbaiyano (`AZ-MIRAGE-1k`, `Belebele-AZ`), ingles (`Belebele-EN`, `SciFact`), recuperacion cientifica (`BRIGHT-LaTeX`) y busqueda de codigo (`CoSQA-Code`). Tambien se describe un modo de uso combinado con el modelo de embeddings (`Ulduz-Stack`) mediante una mezcla lineal de puntuaciones normalizadas con `α = 0.55`, que mejora los resultados del reranker por si solo.

## Capacidades

- Reordenamiento de documentos: puntua pares consulta-documento y permite reordenar candidatos de un retrieval inicial.
- Contexto largo: ventana de 8.192 tokens, adecuada para pasajes extensos o documentos tecnicos.
- Multilingue: cubre azerbaiyano, ingles, turco y ruso.
- Recuperacion cientifica y tecnica: evaluado en `SciFact` y `BRIGHT-LaTeX`.
- Busqueda de codigo: evaluado en `CoSQA-Code`.
- Integracion con sentence-transformers mediante `CrossEncoder`.
- Inferencia en CPU via ONNX Runtime (fp16), con paridad practica respecto a PyTorch (similitud coseno 1.0000).
- Combinacion con embeddings (`Ulduz-Stack`) para pipelines hibridos de recuperacion.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de ranking.

## Casos de uso

- Busqueda empresarial en azerbaiyano: reordenar los resultados de un buscador interno sobre documentos en azerbaiyano, aprovechando que el modelo esta optimizado para ese idioma y supera a alternativas mas grandes en `AZ-MIRAGE-1k`.
- Recuperacion aumentada (RAG) multilingue: usar el reranker como segunda etapa tras una busqueda vectorial con `ulduz-embed`, combinando ambas puntuaciones con `α = 0.55` para mejorar la calidad del contexto entregado al LLM.
- Busqueda de documentacion tecnica y cientifica: reordenar pasajes largos (hasta 8.192 tokens) en corpus como articulos o manuales, gracias a la ventana extendida y a la evaluacion en `SciFact` y `BRIGHT-LaTeX`.
- Busqueda de codigo en repositorios: puntuar fragmentos de codigo frente a consultas en lenguaje natural, apoyandose en su rendimiento en `CoSQA-Code`.
- Atencion al cliente con base de conocimiento: filtrar y ordenar articulos de ayuda relevantes antes de mostrarlos o pasarlos a un agente generativo, reduciendo respuestas irrelevantes.
- Despliegue en CPU sin GPU: servir el reranker en entornos con recursos limitados usando el modelo ONNX fp16 (430 MB), adecuado para microservicios o edge.
- Filtrado de candidatos en pipelines de comercio electronico o catalogos: reordenar productos o fichas recuperadas por similitud para mejorar la precision del top-3/top-5 mostrado al usuario.

## Benchmarks y rendimiento

Resultados en `AZ-MIRAGE-1k` (holdout en azerbaiyano):

| Modelo | Parametros | NDCG@10 | MRR@10 | Top-1 | R@3 | R@5 | R@10 |
|---|---|---|---|---|---|---|---|
| BAAI/bge-reranker-v2-m3 | 568M | 0.6178 | 0.5456 | 35.7% | 74.3% | 81.3% | 83.3% |
| Ulduz-Reranker | 214M | 0.6161 | 0.5438 | 34.8% | 74.2% | 80.9% | 83.1% |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | 0.5945 | 0.5173 | 32.8% | 70.0% | 78.0% | 82.8% |
| Qwen/Qwen3-Reranker-0.6B | 600M | 0.5936 | 0.5172 | 32.4% | 71.3% | 79.5% | 82.3% |

Frente a `ulduz-embed` sin reordenamiento (NDCG@10 = 0.4944, Top-1 = 20.7%, R@3 = 56.6%), el reranker aporta +0.1217 de NDCG@10, +14.1 puntos de Top-1 y +17.6 puntos de R@3.

Resultados agregados en 6 benchmarks oficiales (`AZ-MIRAGE-1k`, `Belebele-AZ`, `Belebele-EN`, `SciFact`, `BRIGHT-LaTeX`, `CoSQA-Code`):

| Modelo | Parametros | NDCG@10 | MRR@10 | Top-1 | R@3 | R@5 | R@10 |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3-Reranker-0.6B | 600M | 0.6748 | 0.6437 | 55.0% | 70.2% | 75.7% | 79.3% |
| Ulduz-Stack (Embed + Reranker, α=0.55) | 214M | 0.6534 | 0.6192 | 52.9% | 67.2% | 72.6% | 78.0% |
| BAAI/bge-reranker-v2-m3 | 568M | 0.6512 | 0.6184 | 53.2% | 66.8% | 71.5% | 77.2% |
| Ulduz-Reranker | 214M | 0.6425 | 0.6050 | 51.5% | 65.9% | 71.3% | 77.4% |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | 0.6344 | 0.5940 | 49.0% | 65.9% | 71.5% | 77.5% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,43 GB en bfloat16 (safetensors) y aproximadamente 0,43 GB en ONNX fp16, mas el coste de activaciones segun la longitud de secuencia (hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060/4060 en adelante) es suficiente; en entornos profesionales, A100 o H100 solo aportan ventaja por throughput agregado, no por necesidad de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), ONNX Runtime (CPU o GPU), y cualquier stack que cargue safetensors via `transformers`. No se documentan integraciones especificas con vLLM, TGI, llama.cpp ni Ollama (no aplicables a un cross-encoder de este tipo).
- Latencia y throughput: no se publican cifras concretas. El modelo ONNX fp16 (430 MB) esta pensado para inferencia en CPU con `CPUExecutionProvider`, y la model card verifica paridad con PyTorch (similitud coseno 1.0000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ulduz-Reranker | 214M | 8.192 | 0.6425 | Apache-2.0 | Hugging Face (safetensors + ONNX) |
| BAAI/bge-reranker-v2-m3 | 568M | no disponible | 0.6512 | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | no disponible | 0.6344 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 600M | no disponible | 0.6748 | Apache-2.0 | Hugging Face |

Ulduz-Reranker ofrece un NDCG@10 cercano al de modelos con 1,4 a 2,8 veces mas parametros, con la ventaja de un contexto declarado de 8.192 tokens y pesos ONNX para CPU.

## Limitaciones y advertencias

- Modelo de ranking exclusivamente: no genera texto ni soporta tool calling, agentes o vision.
- Cobertura linguistica limitada a azerbaiyano, ingles, turco y ruso; el rendimiento en otros idiomas no esta documentado.
- La model card no detalla el dataset de entrenamiento, el numero de tokens ni posibles sesgos; no se puede evaluar la representatividad de los datos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de puntuaciones poco fiables fuera del dominio de entrenamiento (por ejemplo, dominios muy tecnicos no representados en los benchmarks).
- El contexto maximo es de 8.192 tokens; documentos mas largos requieren truncado o fragmentacion, lo que puede degradar la calidad del ranking.
- Aunque la licencia es Apache-2.0 (permite uso comercial), conviene verificar la procedencia de los datos de entrenamiento del modelo base, no documentada en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; su adopcion y validacion externa son practicamente nulas.
- El uso combinado `Ulduz-Stack` requiere ajustar el parametro `α` (0.55 en la documentacion) y calibrar la normalizacion min-max de las puntuaciones para cada corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orucexe/ulduz-reranker
- Modelo base (embeddings): https://huggingface.co/orucexe/ulduz-embed
- Tokenizador: https://huggingface.co/orucexe/ulduz-tokenizer-128k
- BAAI/bge-reranker-v2-m3: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Alibaba-NLP/gte-multilingual-reranker-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Qwen/Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
