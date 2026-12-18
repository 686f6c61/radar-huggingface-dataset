# nvidia/Qwen4-35B-NVFP4

## Resumen
NVIDIA Qwen4-35B-NVFP4 es la version cuantizada en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, un modelo de lenguaje autorregresivo con arquitectura transformer de mezcla de expertos (MoE). NVIDIA lo distribuye a traves de su herramienta Model Optimizer y esta pensado para desarrolladores que necesitan desplegar un modelo pre-cuantizado en sistemas de agentes, chatbots y pipelines de RAG.

La cuantizacion reduce el checkpoint de 113,65 GB en BF16 a 46,88 GB, manteniendo (y en algunos casos superando) las metricas del modelo base en los benchmarks publicados. El modelo soporta entradas de texto e imagen, con una longitud de contexto de hasta 1.048.576 tokens, y esta optimizado para GPUs NVIDIA Blackwell con los motores de inferencia vLLM y SGLang.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35.000 millones de parametros con contexto de un millon de tokens en hardware Blackwell con paralelismo de expertos, con una penalizacion de rendimiento practicamente nula respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en pesos y activaciones de expertos enrutados; FP8 E4M3 en la tabla de embeddings n-gram de 20,5B; BF16 en el resto de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura transformer autorregresiva con mezcla de expertos. NVIDIA aplica cuantizacion post-entrenamiento con Model Optimizer: los pesos y activaciones de los expertos enrutados se cuantizan a NVFP4 (W4A4), la tabla de embeddings n-gram de 20,5B parametros usa pesos FP8 E4M3 con una escala compartida entre 128 shards, y el resto de pesos flotantes permanecen en BF16. El checkpoint resultante ocupa 46,88 GB frente a los 113,65 GB del modelo en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto en contexto largo (hasta 1.048.576 tokens).
- Razonamiento multimodal: acepta prompts con imagenes opcionales y genera texto.
- Razonamiento avanzado: la evaluacion usa `reasoning_effort=xhigh`, lo que indica soporte de modo de razonamiento configurable.
- Soporte de tool calling y function calling: SGLang incluye `--tool-call-parser qwen4`.
- Soporte de agentes y tareas multi-paso: evaluado en Terminal-Bench 2.1 (tareas de agente en terminal).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con parser dedicado (`--reasoning-parser qwen4` en SGLang).

## Casos de uso
- Sistemas de agentes autonomos en terminal: el modelo obtiene 85,67 en Terminal-Bench 2.1, lo que lo hace adecuado para agentes que ejecutan comandos, editan ficheros y resuelven tareas de sistema en entornos controlados.
- RAG con documentos extensos: con 1.048.576 tokens de contexto, puede ingerir corpus completos (manuales tecnicos, expedientes, bases de codigo) sin necesidad de fragmentacion agresiva.
- Atencion al cliente multi-turno: el contexto largo permite mantener historiales extensos de conversacion y documentacion de referencia simultaneamente.
- Generacion y revision de codigo en produccion: con SciCode de 46,27 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision automatica de parches y generacion de tests.
- Analisis multimodal de documentos: al aceptar imagenes, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto (MMMU-Pro de 73,36).
- Evaluacion de instrucciones complejas: IFBench de 52,58 indica capacidad para seguir instrucciones detalladas y restricciones multiples en prompts largos.
- Despliegue en infraestructura Blackwell: al estar pre-cuantizado en NVFP4, reduce el footprint de memoria y facilita el servicio con paralelismo de expertos en GB300.

## Benchmarks y rendimiento

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

Evaluado con temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=xhigh y hasta 131.072 tokens nuevos. Baseline: Qwen4-35B-A3B.

## Requisitos de hardware
- Checkpoint en disco: 46,88 GB (NVFP4), frente a 113,65 GB en BF16.
- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de 46,88 GB requiere al menos esa capacidad mas la cache KV en BF16.
- GPU recomendadas: NVIDIA Blackwell (GB300). La evaluacion se realizo con cuatro GB300 con paralelismo de expertos; SGLang se probo en una GB300 con `--tp 1` y `--tp 2`.
- Compatibilidad con GPU consumer: no disponible; la model card solo declara compatibilidad con Blackwell.
- Motores de despliegue: vLLM (con soporte Qwen4 y ModelOpt mixed-precision) y SGLang (nightly `lmsysorg/sglang:dev-cu13`).
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Precuantizado | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-NVFP4 (NVIDIA) | 35B (MoE) | 1.048.576 | Apache 2.0 | Si (NVFP4) | GPQA 86,70; Terminal-Bench 85,67 |
| Qwen4-35B-A3B (BF16) | 35B (MoE) | 1.048.576 | Apache 2.0 | No | GPQA 86,53; Terminal-Bench 83,71 |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: el modelo base se entreno con datos de internet que contienen lenguaje toxico y sesgos sociales; puede amplificarlos ante prompts toxicos.
- Alucinacion: puede generar respuestas inexactas, omitir informacion clave o incluir texto irrelevante o redundante.
- Contexto e idiomas: el contexto maximo es de 1.048.576 tokens, pero no hay informacion sobre idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial y no comercial; el modelo es de terceros (Qwen) y NVIDIA solo lo cuantiza.
- Hardware: solo se declara compatibilidad con NVIDIA Blackwell; no se garantiza funcionamiento en generaciones anteriores.
- Cuantizacion: los pesos de expertos en NVFP4 pueden introducir degradaciones no capturadas por los benchmarks publicados en dominios fuera de los evaluados.
- Produccion: la model card recomienda testing iterativo con datos especificos del caso de uso antes del despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
