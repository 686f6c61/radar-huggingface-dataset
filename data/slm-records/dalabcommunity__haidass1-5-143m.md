# SLM-Records/DALabCommunity__Haidass1.5-143M

## Resumen
Haidass1.5-143M es un modelo de lenguaje pequeno (SLM) bilingue ingles-chino de 143 millones de parametros desarrollado por DALabCommunity y distribuido en el repositorio SLM-Records. Se trata de un modelo preentrenado desde cero sobre aproximadamente 400.000 millones de tokens de texto en ingles y chino, con una arquitectura basada en Qwen3 (transformer denso con GQA, RoPE y SwiGLU). Su principal singularidad tecnica es que todo el proceso de entrenamiento se ha ejecutado en el ecosistema Huawei Ascend: 8 servidores Atlas A2 con NPU 910B y el framework MindSpeed-LLM v2.3.0.

El modelo se posiciona como una referencia para la investigacion en modelos pequenos entrenados sobre hardware no-NVIDIA. Segun la model card, alcanzo el cuarto puesto en el ranking publico OpenSLM Leaderboard (29 de agosto de 2026) y el segundo puesto en el Tiny-ML-Leaderboard (12 de agosto de 2026), siendo el primer modelo multilingue del OpenSLM Leaderboard entrenado integramente en el ecosistema Ascend. Su relevancia actual radica en que demuestra que un pipeline completo de preentrenamiento a escala de 400B tokens es viable sobre Ascend 910B, con un vocabulario bilingue propio de 64.000 tokens y una ventana de contexto de 4.096 tokens.

El modelo no esta afinado para instrucciones ni alineado con RLHF: es un modelo base (pretrained) pensado para investigacion, fine-tuning y experimentos de annealing. Se publica bajo licencia Apache 2.0 con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso) |
| Parametros totales | 143.071.296 (~143M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

Detalle arquitectonico adicional declarado por el autor:

| Parametro | Valor |
|---|---|
| Capas | 30 |
| Hidden size | 576 |
| Cabezas de atencion | 9 |
| Cabezas KV (GQA) | 3 |
| Dimension de cabeza | 64 |
| Tamano intermedio FFN | 1.536 |
| Vocabulario | 64.000 |
| Embeddings atados | Si |
| Activacion | SwiGLU (SiLU) |
| Normalizacion | RMSNorm (eps=1e-6) |
| Codificacion posicional | RoPE (theta=100.000) |
| Precision de entrenamiento | BF16 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3 en una configuracion compacta: 30 capas, hidden size de 576, 9 cabezas de atencion y 3 cabezas KV mediante Grouped-Query Attention (GQA), con un FFN SwiGLU de 1.536 unidades intermedias. Emplea RMSNorm con eps=1e-6, RoPE con theta=100.000 y atado de embeddings de palabra (tie word embeddings), lo que reduce el numero de parametros unicos. El tokenizador es un vocabulario bilingue propio de 64.000 tokens entrenado especificamente para ingles y chino.

El preentrenamiento cubre aproximadamente 400B tokens, frente a los ~100B de la version anterior Haidass-143M-v1, e introduce una estrategia de entrenamiento multi-etapa con mezclas de datos distintas en cada fase. Las fuentes de datos son openbmb/Ultra-FineWeb (incluyendo las variantes en y zh), mlfoundations/dclm-baseline-1.0-parquet, HuggingFaceTB/finemath (finemath-4plus), openbmb/Ultra-FineWeb-L3 y HuggingFaceTB/cosmopedia. La configuracion usa batch global de 128, secuencia de 4.096 tokens, optimizador AdamW (beta1=0,9, beta2=0,95), learning rate pico de 1,5e-3 con decaimiento hasta 0, weight decay de 1e-5 y clipping de gradiente de 2,0. Todo el pipeline se ejecuta con MindSpeed-LLM v2.3.0 sobre NPU Huawei Ascend 910B. No se menciona RLHF, DPO ni ninguna fase de alineacion posterior.

## Capacidades
- Generacion de texto autoregresiva en ingles y chino a partir de un prompt de continuacion.
- Modelado de lenguaje bilingue: el tokenizador y los datos cubren ingestas equivalentes en ingles y chino.
- Razonamiento basico de sentido comun y comprension lectora limitada, acorde a los 143M de parametros (ver benchmarks).
- Aritmetica y matematicas elementales: los datos incluyen finemath-4plus, aunque el tamano del modelo limita la profundidad de razonamiento numerico.
- Capacidad de continuacion de codigo y texto tecnico heredada de DeepSeek/Ultra-FineWeb, sin evaluacion especifica publicada.
- Base para fine-tuning supervisado (SFT) y experimentos de annealing o continuacion de preentrenamiento.
- No dispone de chat template ni modo de instrucciones: no soporta tool calling, function calling ni uso como agente entrenado de forma nativa.
- No dispone de capacidades de vision, audio ni razonamiento multi-paso entrenado.

## Casos de uso
- Investigacion sobre dinamicas de entrenamiento en NPU: el modelo sirve como referencia reproducible para estudiar convergencia, escalado y mezclas de datos con MindSpeed-LLM sobre Ascend 910B, documentando una trayectoria de 100B a 400B tokens.
- Experimentos de fine-tuning en dominios bilingues: al ser un modelo base denso y pequeno, es viable aplicar SFT sobre corpus propios (atencion al cliente, clasificacion, resumen) con costes de computo muy reducidos.
- Evaluacion comparativa de modelos pequenos: su inclusion en leaderboards como OpenSLM y Tiny-ML-Leaderboard lo convierte en un punto de referencia para medir el efecto del hardware y del pipeline de datos en modelos de menos de 150M de parametros.
- Docencia y laboratorios de NLP: permite ejecutar preentrenamiento, evaluacion con lm-evaluation-harness y ajuste en recursos academicos (una sola GPU consumer o una NPU) sin necesidad de infraestructura de gran escala.
- Servicio de inferencia en el borde o en local: con 143M de parametros y ventana de 4.096 tokens, puede desplegarse en entornos con poca VRAM para tareas de completado de texto, generacion de borradores o autocompletado bilingue.
- Generacion de texto auxiliar en aplicaciones de bajo riesgo: continuaciones de texto, parafraseo simple o generacion de descripciones cortas en ingles y chino, siempre con supervision humana por la ausencia de alineacion.
- Base para estudios de cuantizacion y destilacion: su tamano permite medir perdida de calidad al cuantizar a int8/int4 o destilar hacia modelos mas pequenos en pipelines academicos.

## Benchmarks y rendimiento
Resultados publicados por el autor en la model card, evaluados con lm-evaluation-harness en modo zero-shot:

| Benchmark | Haidass1.5-143M (zero-shot) |
|---|---|
| ARC-Easy | 59,09 |
| ARC-Challenge | 28,33 |
| PIQA | 68,72 |
| HellaSwag | 40,54 |
| OpenBookQA | 31,2 |
| Winogrande | 51,78 |
| agi_eval | 25,93 |

No se han publicado en la informacion disponible resultados de benchmarks en chino (C-Eval, CMMLU), de matematicas (GSM8K) ni de codigo (HumanEval), ni comparativas numericas frente a modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16 los pesos ocupan aproximadamente 0,29 GB (143M x 2 bytes); con overhead de KV cache y activaciones, menos de 1 GB. Cuantizado a int8 se situa en torno a 0,14 GB y a int4 en torno a 0,07 GB por pesos, cifras estimadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien es ejecutable en CPU. No requiere A100, H100 ni equivalente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, y funciona en modo CPU.
- Opciones de despliegue: el repositorio combina safetensors con arquitectura Qwen3, por lo que puede cargarse con transformers. Para llama.cpp, Ollama o TGI seria necesaria una conversion previa a GGUF o a un formato soportado; no hay artefactos GGUF publicados en la informacion disponible. La evaluacion oficial se realizo con lm-evaluation-harness y la inferencia de referencia con el framework MindSpeed-LLM sobre Ascend 910B.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, en una GPU consumer se espera una generacion muy rapida (decenas a centenares de tokens por segundo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Haidass1.5-143M | ~143M | 4.096 | zh, en | Apache 2.0 | ARC-E 59,09; HellaSwag 40,54; PIQA 68,72 |
| Haidass-143M-v1 | ~143M | no disponible | zh, en | no disponible | no disponible en la informacion (predecesor, ~100B tokens) |
| Alternativas equivalentes (p. ej. Qwen3-0.6B, SmolLM2-135M) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de benchmarks de terceros, por lo que la comparativa cuantitativa frente a otros SLM de la misma franja (menos de 150M de parametros) no esta disponible. La diferencia principal de Haidass1.5-143M frente a otros modelos de la categoria es su entrenamiento integro sobre Ascend 910B con MindSpeed-LLM.

## Limitaciones y advertencias
- Escala muy reducida: con 143M de parametros, el razonamiento, la coherencia de largo alcance y la factualidad estan claramente limitados; la propia model card lo advierte.
- No es un modelo de instrucciones: no tiene chat template ni fine-tuning supervisado, por lo que las respuestas a preguntas directas seran continuaciones de texto, no dialogos alineados.
- Sin alineacion: no se ha aplicado RLHF ni DPO, por lo que puede emitir contenido no deseado, sesgado o inseguro sin filtros.
- Riesgo de alucinacion elevado por tamano y por la ausencia de alineacion; no debe usarse en produccion sin supervision humana y validacion.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura linguistica restringida a chino e ingles; el rendimiento en castellano u otras lenguas no esta garantizado ni evaluado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los sesgos heredados de las fuentes (Ultra-FineWeb, dclm, finemath, cosmopedia) no se han documentado.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y aviso de cambios; no hay restricciones adicionales declaradas.
- Caveat de produccion: la model card lo define como modelo de investigacion, y el pipeline completo, la metodologia de datos y el framework MindEval estan anunciados como proximos lanzamientos, no disponibles aun.
- Los resultados de los leaderboards citados (4.º en OpenSLM, 2.º en Tiny-ML-Leaderboard) proceden de la model card y no de un registro independiente incluido en la informacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/DALabCommunity__Haidass1.5-143M
- Model card original: https://huggingface.co/DALabCommunity/Haidass1.5-143M
- README en chino: https://huggingface.co/DALabCommunity/Haidass1.5-143M/blob/main/README_ZH.md
- OpenSLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Tiny-ML-Leaderboard: https://huggingface.co/spaces/Glint-Research/Tiny-ML-Leaderboard
- Dataset openbmb/Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset openbmb/Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset mlfoundations/dclm-baseline-1.0-parquet: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
