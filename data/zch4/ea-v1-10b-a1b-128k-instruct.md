# zch4/EA-v1-10B-A1B-128K-Instruct

## Resumen

EA-v1-10B-A1B-128K-Instruct es un checkpoint experimental de tipo instruct publicado por el desarrollador independiente zch4 bajo el paraguas de la familia Expert-Attention Transformer (EA v1). Se trata de un modelo de lenguaje disperso (MoE) entrenado desde cero, con 10.340 millones de parametros totales y aproximadamente 923 millones de parametros activos sin contar embeddings (1.079 millones con embeddings atados). Su rasgo diferencial es una ventana de contexto nativa de 131.072 tokens (128K) y una arquitectura de atencion-experto poco convencional que sustituye parcialmente el calculo de atencion por enrutamiento de expertos sobre ventanas solapadas del estado oculto.

El modelo es el resultado de un post-entrenamiento en tres fases: un preentrenamiento sobre 1,01 billones de tokens, un SFT de 2 epocas con modo hibrido de razonamiento y un ajuste final mediante RLVR (reinforcement learning with verifiable rewards) con tres ramas PPO/GRPO independientes que se fusionan con la tecnica TIES en tres vias. Segun el autor, es un artefacto de investigacion orientado a estudiar arquitecturas MoE dispersas, escalado de contexto largo y fusion de pesos tras RL, no un modelo de frontera.

Su relevancia actual radica en que ofrece, con licencia Apache-2.0, un punto de comparacion abierto para arquitecturas MoE de ratio de activacion muy bajo (menos del 10% de los parametros totales) y contexto de 128K, ademas de documentar de forma honesta sus limitaciones en tareas de agentes de codigo multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bloques MoE de atencion-experto (Expert-Attention Transformer, EA v1) |
| Parametros totales | 10.338.680.576 (10,34B) |
| Parametros activos | 0,923B sin embeddings; 1,079B con embeddings atados |
| Longitud de contexto | 131.072 tokens (128K) nativos |
| Tipos de cuantizacion | no disponible (solo se documenta bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 20,7 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura EA v1 organiza cada bloque Transformer como `x += Attn(RMSNorm(x))` seguido de `x += FFN(MoE(RMSNorm(x)))`. La innovacion principal es el modulo de atencion-experto circular con solapamiento a medias: el estado oculto normalizado de 1024 dimensiones se divide en 4 ventanas circulares de 512 dimensiones con paso 256, de modo que cada cabeza enruta de forma independiente dentro de su propio pool de 400 expertos GELU (proyeccion 512 -> 1024 -> 512, `top_k=8`, `router_dim=32`, sesgo de balanceo de carga sin perdida auxiliar y puertas softmax en FP32). Las salidas se recompone promediando las posiciones solapadas y se pasan por una FFN GELU residual de 1024 -> 1024 -> 1024. Los expertos se agrupan en pools compartidos entre capas: cada 4 capas comparten un pool, con 6 pools en total sobre 24 capas.

El modelo usa 24 capas, atencion GQA con 8 cabezas de consulta y 2 de clave/valor (`head_dim=128`), RoPE con `theta=8.000.000`, vocabulario Qwen3 de 151.936 tokens con embedding y cabeza LM atados. El preentrenamiento cubre 1,01 billones de tokens (aproximadamente 98 tokens por parametro total, sin destilacion de profesor). El post-entrenamiento incluye un SFT de 2 epocas en modo hibrido de razonamiento y tres ramas RLVR con enrutador congelado: PPO-60 (matematicas e instrucciones verificables), PPO-v3-s100 (codigo, herramientas y matematicas) y AgentBnd-s40 (GRPO sobre decisiones de llamada a herramienta, aclaracion y absto). Las tres se fusionan con TIES en tres vias para producir este checkpoint final.

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla de chat propia.
- Modo de razonamiento conmutables: `enable_thinking=True` activa cadenas de razonamiento (etiquetas think); `False` da respuestas directas y concisas.
- Razonamiento matematico y resolucion de problemas aritmeticos y de nivel escolar (GSM8K, MATH-500).
- Generacion de codigo de un solo turno (HumanEval+, MBPP+).
- Tool calling y function calling de un solo turno (BFCL Live, When2Call).
- Decisiones de agente acotadas: llamar a herramienta, pedir aclaracion o abstenerse.
- Recuperacion en contexto largo nativo de 128K (prueba NIAH en configuraciones simple y multi-aguja).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Recuperacion sobre documentos largos: el modelo puede ingerir hasta 128K tokens de contexto nativo, lo que permite resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada sin troceado.
- Asistente conversacional bilingue ingles-chino: su plantilla de chat y su entrenamiento SFT/RLVR lo hacen util para atencion al cliente o soporte interno en entornos donde se mezclan ambos idiomas.
- Razonamiento matematico asistido: con `enable_thinking=True` puede resolver problemas de GSM8K o MATH-500 en un pipeline educativo o de validacion de respuestas, aunque con precisiones por debajo del 60% en GSM8K.
- Generacion de codigo de un solo turno en herramientas de desarrollo: integrable en editores o asistentes que generan funciones o parches pequenos, con la advertencia de que no es apto para edicion de repositorios multi-turno.
- Enrutamiento de herramientas en agentes ligeros: sus puntuaciones en BFCL Live (49,78%) y When2Call (38,67%) permiten usarlo como capa de decision de llamada a herramienta en agentes de bajo coste computacional gracias a sus 0,92B parametros activos.
- Investigacion sobre arquitecturas MoE y contexto largo: sirve como referencia abierta para estudiar el equilibrio entre atencion y FFN, el escalado de contexto y la fusion de pesos RLVR en un modelo reproducible con Apache-2.0.
- Clasificacion y extraccion de informacion en textos largos: la ventana de 128K y el modo sin razonamiento permiten procesar lotes de documentos para etiquetado o extraccion estructurada con latencia contenida.

## Benchmarks y rendimiento

Resultados publicados por el autor (`T=1.0, top_p=0.95, top_k=20`; modo Think-OFF a `T=0.0`):

| Modelo | C-Eval | CMMLU | MMLU-Redux | GSM8K (OFF/ON) | MATH-500 (OFF/ON) | IFEval (OFF/ON) | HumanEval+ | MBPP+ | BFCL Live | When2Call | 128K NIAH (SN/MN/ST/MT) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SFT-2ep | 49,11% | 47,95% | 51,01% | 55,65% / 55,12% | 43,80% / 43,80% | 58,60% / 56,38% | 28,05% | 29,89% | 40,39% | 30,00% | 100/96/68/72 |
| PPO-60 | 49,18% | 48,25% | 50,96% | 55,72% / 56,94% | 43,40% / 44,20% | 60,26% / 63,59% | 28,66% | 29,63% | 43,01% | 32,67% | 100/100/72/68 |
| Instruct (TIES_3way) | 50,67% | 48,01% | 51,14% | 55,72% / 54,13% | 44,60% / 44,80% | 60,63% / 59,70% | 29,27% | 32,28% | 49,78% | 38,67% | 100/96/64/72 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 20,7 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB y, para contexto de 128K, 40-80 GB segun lote y configuracion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para contexto largo; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen muy ajustado para secuencias largas.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) para contextos moderados; en GPUs de 16 GB requeriria cuantizacion, para la que no se documentan formatos oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico camino documentado por el autor); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tener 0,92B parametros activos, el coste por token deberia ser bajo en comparacion con modelos densos de 10B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EA-v1-10B-A1B-128K-Instruct | 10,34B / 0,92B | 128K | Apache-2.0 | Hugging Face, requiere `trust_remote_code` | Experimental, benchmarks modestos |
| Qwen3-30B-A3B | 30B / 3B aprox. | 128K (segun version) | Apache-2.0 | Hugging Face, ampliamente soportado | Mayor capacidad, ecosistema maduro |
| Mixtral 8x7B | 46,7B / 12,9B | 32K | Apache-2.0 | Hugging Face, vLLM, llama.cpp | Mas parametros activos, contexto menor |
| DeepSeek-V2-Lite | 15,7B / 2,4B | 32K | Licencia propia | Hugging Face | MoE con atencion MLA, contexto menor |

La comparativa directa con estos modelos no es posible en terminos de rendimiento porque el autor no publica resultados frente a ellos; los datos de la tabla anterior solo comparan variantes internas de la familia EA v1.

## Limitaciones y advertencias

- Checkpoint de investigacion: el propio autor lo describe como un artefacto para estudiar MoE dispersas y no como un modelo de frontera; el preentrenamiento de 1,01T tokens es limitado y no hubo destilacion.
- Agentes de codigo multi-turno: el autor reporta tasas de exito del 0-5% en 20 tareas de edicion de repositorios (OpenCode/OpenHands) incluso tras SFT multi-harness, por lo que no es apto para flujos de trabajo de ingenieria de software autonomos.
- Alucinacion: no se documentan evaluaciones de veracidad ni tasas de alucinacion; al ser un modelo pequeno y con entrenamiento limitado, el riesgo es alto en dominios especializados.
- Sesgos: no se publican analisis de sesgos; el entrenamiento se limita a ingles y chino, lo que puede introducir sesgos culturales y de dominio.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- Soporte de herramientas: no se confirma compatibilidad con vLLM, llama.cpp u otros motores, lo que complica el despliegue a escala.
- Contexto: aunque la ventana es de 128K, los resultados NIAH multi-aguja caen al 64-72% en algunas configuraciones, por lo que la recuperacion fiable en contextos muy largos no es perfecta.

## Enlaces

- Hugging Face: https://huggingface.co/zch4/EA-v1-10B-A1B-128K-Instruct
- Codigo y scripts de entrenamiento y evaluacion: https://github.com/zch4321/expert-attention-transformer
- Checkpoint Base: https://huggingface.co/zch4/EA-v1-10B-A1B-128K-Base
- Checkpoint SFT: https://huggingface.co/zch4/EA-v1-10B-A1B-128K-SFT
