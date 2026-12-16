# nex-agi/Nex-N3-266B-Base

## Resumen

Nex N3-266B-Base es el checkpoint base post-annealing de la familia Nex N3-266B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por nex-agi (Shanghai Innovation Institute, SII). Cuenta con 265,4B de parametros totales y 13,8B de parametros activos por token, y se ha entrenado desde cero sobre 15,8T de tokens en dos meses, incluyendo una etapa final de annealing con contexto de 1M sobre 400B de tokens. Su arquitectura se basa en la de DeepSeek-V4-Flash con indexador aprendido y atencion dispersa (sparse attention), con 43 capas de transformer (3 densas y 40 MoE).

El modelo resuelve el problema de disponer de un checkpoint base de gran escala, con ventana de contexto de 1.048.576 tokens y licencia Apache 2.0, pensado para ser usado como punto de partida de post-entrenamiento (SFT/RL) y evaluacion. Es relevante ahora porque ofrece una ventana de 1M tokens con un coste de inferencia por token muy contenido (13,8B activos) y porque, segun la model card, supera a modelos con aproximadamente cuatro veces mas parametros activos (como Nemotron-3-Ultra-Base, 550B-A55B) en evaluaciones con receta Tiny-SFT.

Se trata de un modelo crudo sin alineamiento ni moderacion, por lo que no es apto para uso conversacional directo sin un post-entrenamiento y salvaguardas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexN3ForCausalLM (`model_type: nex_n3`), MoE sobre arquitectura DeepSeek-V4-Flash con indexador aprendido y atencion dispersa |
| Parametros totales | 265,4B |
| Parametros activos | 13,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

Datos adicionales de arquitectura: 43 capas (3 densas + 40 MoE), hidden size 4.096, FFN intermedio 14.336 (densa) / 2.048 (experto), 256 expertos enrutados (6 activos) + 1 compartido por capa MoE, patron de atencion 2 SWA (ventana 128) seguido de 21 CSA / 20 HCA alternas, 64 cabezas con head dim 512, indexador aprendido de 64 cabezas con head dim 128 y top-512, conexion residual Identity HC (expansion rate 4), activacion SwiGLU, normalizacion RMSNorm y vocabulario de 129.280 tokens.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo MoE con atencion dispersa aprendida. Respecto a la arquitectura DeepSeek-V4-Flash de la que parte, sustituye las tres primeras capas MoE con enrutado hash por capas densas SwiGLU, reemplaza Sinkhorn mHC por Identity HC (tasa de expansion 4) y omite el modulo MTP (multi-token prediction). El patron de atencion combina 2 capas de sliding-window attention (ventana 128) con 21 capas CSA y 20 capas HCA alternadas, apoyadas en un indexador aprendido de 64 cabezas (head dim 128, top-512) que selecciona que posiciones atender en contexto largo.

El entrenamiento se realizo desde cero sobre 15,8T de tokens en dos meses, con una progresion de longitud de contexto: 7,5T tokens a 64K, 4,9T a 256K, 3,0T a 1M y una etapa final de annealing de 400B tokens a 1M con decaimiento coseno de learning rate. Este checkpoint corresponde al estado post-annealing (15,8T tokens); para pre-entrenamiento continuado con annealing personalizado antes del decaimiento de LR, la model card remite al checkpoint pre-annealing `nex-agi/Nex-N3-266B-Phase3` (15,4T tokens, LR constante). La model card indica que se aplico cribado de contaminacion mediante sondas de recitacion L3 continuation, con una tasa media de recitacion del 0,35% y ningun benchmark por encima del 5%.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino como checkpoint base.
- Razonamiento y resolucion de problemas en evaluacion prompted (plain-text completion con `lm-evaluation-harness`).
- Capacidades agenticas en entornos reales tras Tiny-SFT: la model card reporta el mejor resultado en 5 de 6 benchmarks agenticos reales.
- Programacion y generacion de codigo, con resultados reportados en KernelBench (Fast@1.2 del 73,6% y speedup geometrico de 2,60x tras Tiny-SFT).
- Demostracion de teoremas formales (la model card menciona una seccion de math formal theorem proving).
- Contexto muy largo de hasta 1M tokens, habilitado por atencion dispersa con indexador aprendido.
- No es un modelo instruct ni tiene alineamiento de seguridad: no incluye tool calling, function calling ni modo thinking de serie; estas capacidades dependerian del post-entrenamiento que se le aplique.

## Casos de uso

- Post-entrenamiento propio (SFT/RL): el uso principal declarado por el autor es servir de base para SFT y RL. Un equipo puede partir de este checkpoint post-annealing para ajustar instrucciones o preferencias sin repetir el coste de pre-entrenamiento de 15,8T tokens.
- Analisis de documentos muy largos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada, usando la atencion dispersa para mantener coste de inferencia acotado (13,8B activos).
- Investigacion en atencion dispersa y contextos largos: al implementar indexador aprendido con top-512 y patrones CSA/HCA, es una plataforma para estudiar recuperacion de informacion en ventanas de 1M tokens y comparar tecnicas de sparse attention.
- Evaluacion de tecnicas de post-entrenamiento: la publicacion del dataset Tiny-SFT (receta de una epoca, ~10B tokens, 7 dominios, hiperparametros fijos) permite reproducir y comparar recetas de SFT sobre un mismo base checkpoint.
- Generacion de codigo en pipelines internos: tras un SFT ligero, los resultados reportados en KernelBench (73,6% Fast@1.2, 2,60x de speedup) lo hacen candidato para tareas de optimizacion de kernels y generacion de codigo tecnico, siempre con revision humana.
- Agentes en entornos reales: los resultados en 5 de 6 benchmarks agenticos tras Tiny-SFT lo situan como base para construir agentes de multiples pasos, aunque requerira tool calling implementado en el post-entrenamiento.
- Demostracion formal de teoremas: la model card reporta evaluacion en theorem proving, por lo que puede usarse como base para asistentes matematicos formales tras ajuste especifico.
- Procesamiento bilingue ingles-chino: util para traduccion tecnica, atencion al cliente o analisis documental en mercados que combinen ambos idiomas.

## Benchmarks y rendimiento

La model card reporta resultados agregados y remite a figuras para el detalle por tarea. Los datos numericos explicitos disponibles son:

| Evaluacion | Resultado | Notas |
|---|---|---|
| Base prompted (media, 4 modelos de 12B-15B activos) | 80,63 (puesto #1) | Protocolo unificado `lm-evaluation-harness`, plain-text completion, `temperature=0` |
| Tiny-SFT general (media) | 76,30 (puesto #1, 12 de 18 tareas ganadas) | Receta Tiny-SFT de una epoca (~10B tokens, 7 dominios, sin RL) |
| Tiny-SFT agentico | #1 en 5 de 6 benchmarks | Supera a Nemotron-3-Ultra-Base (550B-A55B) en las 6 tareas |
| KernelBench (Tiny-SFT) | Fast@1.2 73,6% / speedup geometrico 2,60x | Reportado en la model card |
| Tasa de recitacion (contaminacion) | 0,35% media, 0 benchmarks >5% | Sondas L3 continuation |

No se proporcionan en la informacion disponible los valores individuales por benchmark (MMLU, HumanEval, GSM8K, etc.); la model card los presenta en figuras (`eval_base.png`, `eval_tinysft_general.png`, `eval_tinysft_agentic.png`) que no estan transcritos en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 531,6 GB en BF16; con 265,4B parametros totales, la inferencia en BF16 requiere del orden de cientos de GB de memoria, aunque el coste computacional por token corresponde a 13,8B activos.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, el despliegue en BF16 no cabe en GPU consumer y requiere nodos multi-GPU de clase centro de datos (A100/H100 o equivalentes); no se especifican configuraciones exactas.
- GPU consumer: no cabe en su forma BF16; no se detallan opciones de cuantizacion en la informacion disponible.
- Opciones de despliegue: la model card indica `transformers` con `custom_code` y etiqueta `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|
| Nex N3-266B-Base | 265,4B / 13,8B | 1M | #1 en media base prompted (80,63) y Tiny-SFT general (76,30); supera a Nemotron-3-Ultra-Base en 6 benchmarks agenticos | Apache 2.0 |
| Nemotron-3-Ultra-Base | 550B / 55B | no disponible | Referencia de comparacion en la model card; queda por detras en Tiny-SFT general y agentico | no disponible |
| DeepSeek-V4-Flash | no disponible | no disponible | Arquitectura base de la que deriva Nex N3 | no disponible |
| Nex N3-266B-Phase3 | 265,4B / 13,8B | 1M | Checkpoint pre-annealing (15,4T tokens, LR constante) de la misma familia | Apache 2.0 |

La model card situa a Nex N3-266B-Base como el mejor de cuatro modelos base de 12B-15B activos re-evaluados bajo protocolo unificado, y lo compara favorablemente con Nemotron-3-Ultra-Base (550B-A55B, aproximadamente 4x parametros activos). Los datos concretos de los otros dos modelos de la comparativa no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Modelo base crudo sin instruction tuning, sin alineamiento de seguridad y sin moderacion de contenido: no es apto para uso conversacional directo ni despliegue de usuario final sin SFT/RL y salvaguardas externas.
- Riesgo de alucinacion y de generar contenido inapropiado o inseguro, dado que no existe filtrado ni alineamiento.
- Sesgos desconocidos: no se documentan analisis de sesgo en la informacion disponible; el entrenamiento se limita a ingles y chino, por lo que el rendimiento en otros idiomas no esta garantizado.
- Contexto de 1M tokens: aunque soportado, el rendimiento efectivo en el extremo de la ventana depende de la atencion dispersa y no se detallan metricas especificas de recuperacion a 1M.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de alineamiento traslada al desplegador la responsabilidad de seguridad y cumplimiento.
- Requiere `custom_code` en transformers, lo que implica confiar en codigo remoto del repositorio al cargar el modelo.
- El coste de infraestructura para inferencia en BF16 es elevado (repositorio de 531,6 GB); no se ofrecen pesos cuantizados oficiales.
- Para pre-entrenamiento continuado con annealing propio debe usarse el checkpoint Phase3, no este post-annealing.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nex-agi/Nex-N3-266B-Base
- Checkpoint pre-annealing: https://huggingface.co/nex-agi/Nex-N3-266B-Phase3
- Informe tecnico (arXiv): https://arxiv.org/pdf/2612.19608
- Repositorio GitHub: https://github.com/sii-nex/Nex-N3-266B-Base
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-PretrainData
- Dataset Tiny-SFT: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-Tiny-SFT
- Space interactivo (L0 a L5 Evolution Explorer): https://huggingface.co/spaces/nex-agi/Nex-N3-266B-Base-PretrainData
