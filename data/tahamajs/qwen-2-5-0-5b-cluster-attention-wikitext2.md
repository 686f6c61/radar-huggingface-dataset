# tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-cluster-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 M de parametros, 24 capas, D=896, 14 cabezas de consulta y 2 de clave/valor) publicado por `tahamajs` dentro del proyecto NeuralOps Attention Surgery Zoo de Hoosha AI. El modelo sustituye la atencion GQA softmax nativa de 18 de las 24 capas del decoder (75 %) por el operador disperso `cluster_attention`, conservando las 6 capas restantes como anclas de atencion GQA original.

El objetivo no es ofrecer un asistente conversacional competitivo, sino servir de punto de medida controlado para comparar arquitecturas de atencion subcuadraticas sobre un backbone pequeno. Tras la cirugia, el autor aplica una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), lo que reduce la perplejidad de 440.626,27 (estado posterior al transplante) a 1.045,39 en el split de validacion.

Es relevante ahora como referencia metodologica: el checkpoint incluye telemetria completa de la cirugia, el particionado hibrido 3:1 de capas y el protocolo de destilacion, ademas de un leaderboard publico con las demas variantes del zoo. Sus 535.364.224 parametros lo hacen ejecutable en GPU de consumo, lo que facilita reproducir experimentos de atencion dispersa sin infraestructura grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 hibrido: 18/24 capas con `cluster_attention` (familia `sparse`, clase `ClusterAttention`) y 6/24 capas (indices 3, 7, 11, 15, 19, 23) con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.364.224 (metadatos del Hub); el backbone base declara 494 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el backbone Qwen2.5-0.5B soporta contexto largo, pero la evaluacion se hizo a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo publica pesos completos en FP16 (1021,18 MB) mas un adaptador |
| Idiomas soportados | Ingles (`en` en la model card); la metadata del Hub marca idiomas como "no disponibles" |
| Licencia | MIT (enlace a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`) |
| Formato de pesos | Safetensors (FP16, 1021,18 MB) mas adaptador; libreria de carga `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, con 494 M de parametros, 24 bloques de decoder, dimension oculta D=896, 14 cabezas de consulta, 2 cabezas de clave/valor (GQA), dimension de cabeza 64 y RoPE con theta igual a 1.000.000. La cirugia aplica una proporcion determinista `hybrid_3_1`: las capas con indices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22 se reemplazan por `cluster_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas 3, 7, 11, 15, 19 y 23 mantienen la atencion GQA softmax original para preservar el enrutamiento global y las cabezas de recuperacion. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14, sin proyecciones de salida duplicadas. El operador admite mascara causal, gestion de GQA y dispatch en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento posterior consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cacheo offline de representaciones de NeuralOps y 0 MB de VRAM del profesor durante el ajuste. La etapa 1, de alineacion de subespacio con backbone congelado, consume el 30 % del presupuesto y 114 pasos, y solo entrena modulos de atencion y layer norms con pesos maestros en FP32 y AMP FP16 con `GradScaler`; embeddings, MLPs y `lm_head` permanecen congelados. No se declara el numero total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva causal, con soporte de mascara causal y de GQA en el operador `cluster_attention`.
- Modelizacion de lenguaje de dominio general como tarea principal del checkpoint.
- Uso como banco de pruebas de atencion subcuadratica y dispersa dentro del Attention Surgery Zoo.
- Palanca de recuperacion: las 6 capas GQA nativas actuan como anclas de atencion softmax para el enrutamiento contextual global.
- Compatibilidad con RoPE (theta = 1.000.000), heredada del backbone Qwen2.5-0.5B.
- Dispatch de kernel en tres niveles (CUDA, Triton, PyTorch), orientado a ejecucion en GPU de consumo.
- Capacidades de chat, waypoint conversacional y `tool calling` heredadas del backbone: no declaradas explicitamente para este checkpoint en la informacion disponible.
- Capacidades de vision, audio o modo *thinking*: no disponibles en este checkpoint; la model card no las menciona.

## Casos de uso

- Investigacion comparativa de atencion dispersa: el checkpoint aislа una unica variable (18 de 24 capas con `cluster_attention`) sobre el mismo backbone, de modo que puede compararse directamente frente a las otras variantes del leaderboard del Attention Zoo con la misma receta de destilacion.
- Reproduccion de protocolos de destilacion en GPU unica: la telemetria documenta el entrenamiento completo en una RTX 3090 de 24 GB con cacheo offline de representaciones, lo que permite validar la metodologia en hardware de consumo antes de escalar a modelos mayores.
- Evaluacion de perplejidad sobre WikiText-2: la model card declara la metrica exacta (1.045,39 en `wikitext-2-raw-v1`, split de validacion, longitud 512, `batch_size=8`, `grad_accum=4`), y este valor sirve como base reproductible para comparar cirugias alternativas de atencion.
- Pruebas de integracion de operadores personalizados: al cargar con la libreria `neuralops`, el checkpoint sirve para verificar el adapter `QwenAttentionAdapter`, la expansion de cabezas KV y el dispatch CUDA/Triton/PyTorch en un decorrido end-to-end.
- Estudio de coste de recuperacion tras cirugia: la diferencia entre 440.626,27 de perplejidad zero-shot y 1.045,39 tras destilacion cuantifica cuanto presupuesto de ajuste exige un cambio arquitectonico de esta magnitud, util para planificar presupuestos de cirugia en modelos mayores.
- Generacion de texto en ingles integrada en herramientas de texto-generation del Hub: el pipeline declarado es `text-generation`, por lo que puede cargarse como modelo causal estandar para experimentos de continuacion o generacion condicionada a un prompt, siempre asumiendo el deterioro de calidad respecto al backbone.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (`verified: false` en el Hub). Evaluados sobre WikiText-2 (`wikitext-2-raw-v1`, split de validacion) a longitud de secuencia 512, `batch_size=8` y `grad_accum=4` en una NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`, GQA softmax causal) | 15,38 | Referencia exacta del backbone |
| Perplejidad zero-shot del estudiante tras la cirugia (pre-destilacion) | 440.626,27 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad post-destilacion (metrica principal del checkpoint) | 1.045,39 | Indicada en el `model-index` como "WikiText-2 Post-KD Perplexity" |
| Delta absoluto de perplejidad | -439.580,89 | Mejora aportada por la destilacion |
| Reduccion relativa de perplejidad | 99,76 % | Recuperacion frente al pico post-cirugia |

| Comparacion | Perplejidad WikiText-2 (val, len 512) |
|---|---|
| Padre/original `Qwen/Qwen2.5-0.5B` (profesor) | 15,38 |
| `qwen-2.5-0.5b-cluster-attention-wikitext2` (estudiante destilado) | 1.045,39 |

No hay datos publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos completos en FP16 de 1021,18 MB, por lo que el modelo cabe con holgura por debajo de 4 GB de VRAM incluyendo overhead de inhibiciones KV y activaciones, siempre que se use longitud de contexto moderada.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la plataforma documentada para destilacion; cualquier GPU de consumo con al menos 4 GB es candidata para inferencia.
- Cabe en GPU de consumo: si, dado el tamano (1,3 GB de repo, 1021,18 MB en FP16); no se publican medidas de latencia por GPU.
- Opciones de despliegue: la carga esta declarada con la libreria `neuralops` (operador `cluster_attention` con dispatch CUDA/Triton/PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y las claves GGUFs no aparecen en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-cluster-attention-wikitext2` | 535.364.224 | no disponible | 1.045,39 (post-destilacion, val, len 512) | MIT | Hub, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | no disponible en la informacion proporcionada | 15,38 (val, len 512) | no disponible en la informacion proporcionada | Hub, ecosistema Transformers |
| Otras variantes del Attention Surgery Zoo (`Hooshaai/neuralops-results`) | no disponible | no disponible | no disponible (en leaderboard, no citadas en la informacion) | MIT para el proyecto NeuralOps | Hub + Spaces leaderboard |
| Alternativas de ~0,5 B de la misma categoria (p. ej. otros backbones Qwen, SmolLM) | no disponible | no disponible | no disponible | no disponible | no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Perplejidad muy superior a la del profesor en WikiText-2: 1.045,39 frente a 15,38, aproximadamente 68 veces peor en la metrica declarada. El modelo no es apto para produccion de texto de calidad sin un reentrenamiento o destilacion adicional.
- Los resultados tienen `verified: false` en el `model-index`: son mediciones autoinformadas por el autor, no validadas de forma independiente.
- El estado pre-destilacion tenia perplejidad 440.626,27, lo que indica que la cirugia rompe la funcion de atencion de forma severa y exige el protocolo de destilacion completo para recuperar un comportamiento minimamente util.
- Solo declara ingles (`en`); no hay soporte multilingue verificado y la metadata del Hub marca idiomas como no disponibles.
- Riesgo alto de alucinacion y degradacion de coherencia en generaciones largas, derivado de la perplejidad reportada.
- No se documenta longitud de contexto efectiva tras la cirugia; la evaluacion solo cubre secuencias de 512 tokens, y no hay garantia de comportamiento en contextos mas largos ni de compatibilidad con el contexto nominal del backbone.
- No hay datos sobre sesgos, evaluaciones de seguridad ni filtrado de datos de entrenamiento; el dataset de destilacion declarado es WikiText-2, que sesga hacia estilo enciclopedico en ingles.
- Caveat de despliegue: la carga requiere la libreria `neuralops` para el operador `cluster_attention`; no basta con un entorno Transformers estandar salvo que se reimplemente el operador.
- La licencia declarada es MIT, sin restricciones conocidas para uso comercial, pero no se aclara la licencia del backbone `Qwen/Qwen2.5-0.5B` en la informacion disponible, por lo que conviene verificarla antes de uso comercial derivado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-cluster-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repo de NeuralOps (codigo y licencia): https://github.com/tahamajs/NeuralOps
- Implementacion del operador `cluster_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas en bruto: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
