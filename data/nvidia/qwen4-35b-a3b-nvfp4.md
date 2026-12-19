# nvidia/Qwen4-35B-A3B-NVFP4

## Resumen

NVIDIA Qwen4-35B-A3B-NVFP4 es la version cuantizada en precision NVFP4 (W4A4) del modelo Qwen4-35B-A3B de Alibaba, publicada por NVIDIA mediante su herramienta Model Optimizer. Se trata de un transformer autorregresivo con arquitectura Mixture of Experts (MoE) que acepta texto e imagenes como entrada y genera texto, con una ventana de contexto de hasta 1.048.576 tokens.

El checkpoint reduce el peso en disco de 113,65 GB (BF16) a 46,88 GB, manteniendo (y en algunos benchmarks superando ligeramente) las puntuaciones del modelo base en tareas de razonamiento, codigo, agentes de terminal y razonamiento multimodal. Esto lo convierte en una opcion atractiva para desplegar un MoE de gran tamano en infraestructura NVIDIA Blackwell con vLLM o SGLang, sin sacrificar calidad apreciable.

Su relevancia actual radica en que permite servir un modelo de 35B parametros totales con contexto de mas de un millon de tokens en un numero reducido de GPUs, gracias a la cuantizacion de los pesos enrutados de los expertos a NVFP4 y de la tabla de embeddings n-gram a FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 35B (segun nombre del modelo; incluye tabla de embeddings n-gram de 20,5B) |
| Parametros activos | No disponible (A3B sugiere ~3B activos, dato no confirmado en la model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en pesos y activaciones de expertos enrutados; FP8 E4M3 en tabla de embeddings n-gram; BF16 en el resto de pesos flotantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 46,88 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo con arquitectura Mixture of Experts, derivado de Qwen4-35B-A3B de Alibaba. La cuantizacion post-entrenamiento aplicada por NVIDIA Model Optimizer convierte los pesos y activaciones de los expertos enrutados a NVFP4 (4 bits, W4A4), mantiene la tabla de embeddings n-gram de 20,5B parametros en FP8 E4M3 con una escala compartida entre 128 shards, y deja el resto de pesos en BF16. El checkpoint resultante ocupa 46,88 GB frente a los 113,65 GB del modelo en BF16.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal. La evaluacion publicada se realizo con cuatro GPUs NVIDIA GB300 en paralelismo de expertos, con cache KV en BF16 y sin prediccion multi-token.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1.048.576 tokens.
- Razonamiento multimodal: acepta prompts con imagenes opcionales (entrada de texto e imagenes).
- Razonamiento de alto esfuerzo: la evaluacion usa `reasoning_effort=xhigh`, lo que indica soporte de modo de razonamiento configurable.
- Soporte de tool calling y function calling (SGLang incluye `--tool-call-parser qwen4`).
- Soporte de agentes y tareas multi-paso, evidenciado por resultados en Terminal-Bench 2.1 (tareas de agente en terminal).
- Generacion de codigo y resolucion de problemas cientificos (evaluado en SciCode).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Integracion con motores de inferencia vLLM y SGLang.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) gracias a su ventana extendida, lo que permite mantener historial completo de interacciones sin truncar.
- Agentes autonomos en terminal: con soporte de tool calling y resultados de 85,67 en Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos, depuran errores y operan entornos de linea de comandos.
- Generacion de codigo en produccion: su puntuacion de 46,27 en SciCode y el soporte de function calling permiten integrarlo en pipelines de CI/CD para generacion y revision de codigo cientifico y tecnico.
- RAG sobre documentacion extensa: la ventana de 1M tokens permite incluir corpus completos o multiples documentos largos en el prompt, reduciendo la dependencia de recuperacion fragmentada.
- Razonamiento multimodal en producto: al aceptar imagenes como entrada (MMMU-Pro de 73,36), puede usarse para analisis de capturas, diagramas tecnicos o documentos escaneados combinados con texto.
- Asistentes de investigacion cientifica: su rendimiento en GPQA Diamond (86,70) y AA-LCR (82,44) lo hace adecuado para responder preguntas de dominio experto y tareas de razonamiento largo.
- Despliegue economico de un MoE grande: la cuantizacion NVFP4 reduce el peso a 46,88 GB, permitiendo servir el modelo en un numero reducido de GPUs Blackwell en lugar de requerir un cluster mayor en BF16.

## Benchmarks y rendimiento

Puntuaciones medias (%), mayor es mejor. Evaluado con temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=xhigh y hasta 131.072 tokens nuevos. Baseline: Qwen4-35B-A3B.

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

La cuantizacion NVFP4 iguala o mejora ligeramente al BF16 en cinco de las seis metricas, con una caida minima de 0,30 puntos en MMMU-Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,88 GB en disco; a esto hay que sumar la cache KV (en BF16 en la evaluacion) y overhead del motor de inferencia. Con contexto de 1M tokens la cache KV puede ser muy voluminosa.
- GPU recomendadas: NVIDIA Blackwell (la model card indica compatibilidad con microarquitectura Blackwell). La evaluacion se hizo con cuatro NVIDIA GB300 con expert parallelism; SGLang se probo en una GB300 con `--tp 1` y `--tp 2` tambien funciona.
- Cabe en consumer GPU: no disponible; el modelo esta orientado a GPUs de datacenter Blackwell.
- Opciones de despliegue: vLLM (build con soporte Qwen4 y ModelOpt mixed-precision) y SGLang (nightly docker `lmsysorg/sglang:dev-cu13`). Ejemplo vLLM: `vllm serve nvidia/Qwen4-35B-NVFP4 --data-parallel-size 4 --enable-expert-parallel --max-model-len 393216`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Sistema operativo soportado: Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B (MoE) | 1.048.576 | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; checkpoint de 113,65 GB; mismas puntuaciones de referencia |
| NVIDIA Qwen4-35B-A3B-NVFP4 | 35B (MoE) | 1.048.576 | Apache 2.0 | Hugging Face | Version cuantizada NVFP4; 46,88 GB; requiere GPUs Blackwell |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan alternativas de la misma categoria en la informacion |

## Limitaciones y advertencias

- Sesgos: el modelo base fue entrenado con datos de internet que contienen lenguaje toxico y sesgos sociales; puede amplificar esos sesgos y responder de forma toxica ante prompts toxicos.
- Alucinacion: puede generar respuestas inexactas, omitir informacion clave o incluir texto irrelevante o redundante, incluso con prompts no ofensivos.
- Restricciones de hardware: la model card solo declara compatibilidad con NVIDIA Blackwell; no se garantiza funcionamiento en generaciones anteriores.
- Contexto e idioma: aunque el contexto es de 1M tokens, los idiomas soportados no estan documentados.
- Licencia: Apache 2.0 permite uso comercial y no comercial, pero el modelo no es propiedad de NVIDIA y se rige por los terminos del modelo base Qwen4-35B-A3B.
- Caveat de produccion: la integracion en sistemas de IA requiere pruebas adicionales con datos especificos del caso de uso, siguiendo la metodologia V-model, antes del despliegue.
- La cuantizacion NVFP4 depende de soporte de ModelOpt mixed-precision en el motor de inferencia; no todos los builds de vLLM o SGLang lo soportan.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
