# XiaomiMiMo/MiMo-V2.5-Pro

## Resumen

MiMo-V2.5-Pro es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por XiaomiMiMo (Xiaomi), con 1,02 billones de parametros totales y 42.000 millones de parametros activos por token. Emplea una arquitectura de atencion hibrida que intercala Sliding Window Attention (SWA) y Global Attention (GA) en una proporcion 6:1 con ventana deslizante de 128 tokens, lo que reduce el almacenamiento de KV-cache en casi 7 veces manteniendo el rendimiento en contexto largo. Incorpora tres modulos ligeros de Multi-Token Prediction (MTP) que triplican la velocidad de salida en inferencia.

El modelo esta disenado especificamente para tareas agenticas, ingenieria de software compleja y tareas de horizonte largo, sosteniendo trayectorias de miles de llamadas a herramientas con una ventana de contexto de hasta 1 millon de tokens. Se entreno sobre 27 billones de tokens en precision mixta FP8 con longitud de secuencia nativa de 32k, y su post-entrenamiento combina SFT, RL agentico a gran escala y Multi-Teacher On-Policy Distillation (MOPD).

Es relevante ahora porque ofrece capacidades de nivel frontier en un paquete de pesos abiertos bajo licencia MIT, y porque su evaluacion en contexto largo (GraphWalks) muestra una degradacion mucho menor que su predecesor: a 1M de tokens mantiene 0,37 en BFS y 0,62 en Parents, frente al colapso a 0,00 de la version V2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (SWA + Global Attention, ratio 6:1, ventana 128) y 3 modulos MTP |
| Parametros totales | 1.023.182.841.600 (1,02T) |
| Parametros activos | 42B |
| Longitud de contexto | 1M tokens (modelo instruct); 256K en la variante Base |
| Tipos de cuantizacion | Pesos publicados en FP8 (E4M3) mixto; otras cuantizaciones no disponibles en la informacion proporcionada |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con atencion hibrida: intercala capas de Sliding Window Attention con ventana de 128 tokens y capas de Global Attention en proporcion 6:1, apoyandose en un sesgo de attention sink aprendible para preservar el rendimiento en contexto largo. Esta combinacion reduce el KV-cache aproximadamente 7 veces respecto a atencion global completa. Sobre el modelo se anaden tres modulos MTP con FFN densas que permiten predecir varios tokens por paso, triplicando la velocidad de decodificacion y acelerando el rollout durante el entrenamiento por RL.

El pre-entrenamiento se realizo sobre 27 billones de tokens en precision mixta FP8 (E4M3) con longitud de secuencia nativa de 32k, y la ventana se extiende hasta 1M de tokens. El post-entrenamiento combina Supervised Fine-Tuning (SFT), RL agentico a gran escala y Multi-Teacher On-Policy Distillation (MOPD). La model card no detalla la composicion exacta del dataset de entrenamiento ni los detalles de alineacion (RLHF/DPO) mas alla de las tecnicas citadas.

## Capacidades

- Generacion de texto y razonamiento general, con resultados destacados en MMLU (89,4), MMLU-Redux (92,8) y BBH (88,4).
- Razonamiento matematico: GSM8K 99,6, MATH 86,2, AIME 24&25 37,3.
- Generacion y comprension de codigo: HumanEval+ 75,6, MBPP+ 74,1, LiveCodeBench v6 39,6.
- Ingenieria de software agentica: SWE-Bench (AgentLess) 35,7.
- Soporte de tool calling y function calling, orientado a trayectorias de miles de llamadas a herramientas.
- Capacidades agenticas y razonamiento multi-paso de horizonte largo con alta adherencia a instrucciones.
- Contexto largo robusto: ventana de 1M tokens con rendimiento medido en GraphWalks hasta esa longitud.
- Multilingue limitado a ingles y chino; GlobalMMLU 83,6 y C-Eval 91,5.
- Modo de decodificacion acelerada mediante MTP (hasta 3x en velocidad de salida).
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software: resolucion de issues y parcheo de repositorios reales, apoyandose en SWE-Bench (AgentLess) 35,7 y en la capacidad de mantener trayectorias largas con tool calling.
- Pipelines de CI/CD con agente autonomo: el modelo puede encadenar miles de llamadas a herramientas (compilar, ejecutar tests, leer logs) sin perder coherencia gracias al contexto de 1M tokens.
- Analisis de repositorios completos: ingestión de bases de codigo extensas en una sola ventana para tareas de revision, refactorizacion o documentacion, aprovechando la atencion hibrida que reduce el KV-cache.
- Atencion al cliente automatizada multi-turno: conversaciones de larga duracion con historial extenso, donde el contexto de 1M tokens evita truncamientos y la ventana deslizante reduce coste de memoria.
- Razonamiento matematico y cientifico asistido: resolucion de problemas tipo MATH y GSM8K en entornos educativos o de investigacion, con resultados medidos de 86,2 y 99,6 respectivamente.
- Procesamiento de documentos largos en chino e ingles: analisis de contratos, informes o expedientes extensos con C-Eval 91,5 y GlobalMMLU 83,6 como referencia de calidad bilingue.
- Evaluacion de trayectorias de busqueda y grafos: tareas de razonamiento sobre estructuras largas (GraphWalks), util para benchmarking interno de agentes.
- Despliegue self-hosted en infraestructura propia: la licencia MIT permite uso comercial e integracion en productos sin restricciones de redistribucion.

## Benchmarks y rendimiento

Resultados del modelo Base (segun model card):

| Categoria | Benchmark | Setting | MiMo-V2.5-Pro Base | MiMo-V2.5 Base | DeepSeek-V4-Pro Base | DeepSeek-V4-Flash Base | Kimi-K2 Base |
|---|---|---|---|---|---|---|---|
| Parametros | Activos / Totales | - | 42B / 1,02T | 15B / 310B | 49B / 1,6T | 13B / 284B | 32B / 1,04T |
| General | BBH | 3-shot | 88,4 | 87,2 | 87,5 | 86,9 | 88,7 |
| General | MMLU | 5-shot | 89,4 | 86,3 | 90,1 | 88,7 | 87,8 |
| General | MMLU-Redux | 5-shot | 92,8 | 89,8 | 90,8 | 89,4 | 90,2 |
| General | MMLU-Pro | 5-shot | 68,5 | 65,8 | 73,5 | 68,3 | 69,2 |
| General | DROP | 3-shot | 86,3 | 83,7 | 88,7 | 88,6 | 83,6 |
| General | ARC-Challenge | 25-shot | 97,2 | 96,5 | - | - | 96,2 |
| General | HellaSwag | 10-shot | 89,8 | 88,6 | 88,0 | 85,7 | 94,6 |
| General | WinoGrande | 5-shot | 85,6 | 84,7 | 81,5 | 79,5 | 85,3 |
| General | TriviaQA | 5-shot | 81,3 | 80,7 | 85,6 | 82,8 | 85,1 |
| General | GPQA-Diamond | 5-shot | 66,7 | 58,1 | - | - | 48,1 |
| Math | GSM8K | 8-shot | 99,6 | 83,3 | 92,6 | 90,8 | 92,1 |
| Math | MATH | 4-shot | 86,2 | 67,7 | 64,5 | 57,4 | 70,2 |
| Math | AIME 24&25 | 2-shot | 37,3 | 36,9 | - | - | 31,6 |
| Code | HumanEval+ | 1-shot | 75,6 | 71,3 | - | - | 84,8 |
| Code | MBPP+ | 3-shot | 74,1 | 70,9 | - | - | 73,8 |
| Code | LiveCodeBench v6 | 1-shot | 39,6 | 35,5 | - | - | 26,3 |
| Code | SWE-Bench (AgentLess) | 3-shot | 35,7 | 30,8 | - | - | 28,2 |
| Chinese | C-Eval | 5-shot | 91,5 | 88,6 | 93,1 | 92,1 | 92,5 |
| Chinese | CMMLU | 5-shot | 90,2 | 88,2 | 90,8 | 90,4 | 90,9 |
| Multilingual | GlobalMMLU | 5-shot | 83,6 | 77,4 | - | - | 80,7 |

Evaluacion de contexto largo (GraphWalks, segun model card): a 512k tokens obtiene 0,56 en BFS y 0,92 en Parents; a 1M tokens, 0,37 en BFS y 0,62 en Parents. La version V2 Pro colapsa a 0,00 en ambos subtests a 1M.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1033,4 GB en FP8 (E4M3). En precision FP8 se requiere aproximadamente 1 TB de VRAM agregada; no se dispone de datos de cuantizaciones de menor precision en la informacion proporcionada.
- GPU recomendadas: despliegue multi-GPU con H100 (80 GB) o A100 (80 GB); el modelo no cabe en una sola GPU consumer.
- GPU consumer: no viable en RTX 4090 ni similares por el tamano total de parametros; requeriria cuantizaciones extremas no documentadas.
- Opciones de despliegue: transformers (libreria indicada, con custom_code); soporte de vLLM, llama.cpp, Ollama o TGI no confirmado en la informacion proporcionada.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que los tres modulos MTP triplican la velocidad de salida en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros activos/totales | Contexto | MMLU | GSM8K | SWE-Bench (AgentLess) | Licencia |
|---|---|---|---|---|---|---|
| MiMo-V2.5-Pro | 42B / 1,02T | 1M | 89,4 | 99,6 | 35,7 | MIT |
| DeepSeek-V4-Pro | 49B / 1,6T | no disponible | 90,1 | 92,6 | no disponible | no disponible |
| DeepSeek-V4-Flash | 13B / 284B | no disponible | 88,7 | 90,8 | no disponible | no disponible |
| Kimi-K2 | 32B / 1,04T | no disponible | 87,8 | 92,1 | 28,2 | no disponible |

MiMo-V2.5-Pro destaca en matematicas (GSM8K 99,6 y MATH 86,2, por encima de los comparados) y en SWE-Bench AgentLess (35,7), mientras que DeepSeek-V4-Pro lidera en MMLU-Pro (73,5) y Kimi-K2 en HumanEval+ (84,8). Los datos de contexto de los modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otras lenguas no esta documentado.
- Riesgo de alucinacion: no se documentan tasas especificas de alucinacion en la informacion proporcionada.
- Sesgos: no se detallan evaluaciones de sesgo o seguridad en la model card.
- Contexto: aunque soporta 1M tokens, el rendimiento en GraphWalks decae a 0,37 (BFS) a esa longitud, por lo que tareas de recuperacion precisa en contextos muy largos pueden degradarse.
- Requisitos de infraestructura: 1 TB de pesos en FP8 exige despliegue multi-GPU; no es viable en hardware consumer.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las dependencias de custom_code y las obligaciones de atribucion.
- Datos de entrenamiento: no se detalla la composicion del dataset ni los detalles de alineacion, lo que limita la evaluacion de riesgos en produccion.
- Idiomas y dominios no cubiertos: sin soporte declarado de vision o audio; usos multimodales no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Pro
- ModelScope: https://modelscope.cn/models/XiaomiMiMo/MiMo-V2.5-Pro
- Variante Base en Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.5-Pro-Base
- Blog oficial: https://mimo.xiaomi.com/mimo-v2-5-pro
- Plataforma API: https://platform.xiaomimimo.com/
- Xiaomi MiMo Studio: https://aistudio.xiaomimimo.com
- Repositorio GitHub MiMo: https://github.com/XiaomiMiMo/MiMo
- Repositorio MiMo-V2-Flash: https://github.com/XiaomiMiMo/MiMo-V2-Flash
- Discord: https://discord.gg/kKC2kNnQEX
- Telegram: https://t.me/+3T-I0pekOVIyNDBl
- Reddit: https://www.reddit.com/r/XiaomiMiMo_Official/
