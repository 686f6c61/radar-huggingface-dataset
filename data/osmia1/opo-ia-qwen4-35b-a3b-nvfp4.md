# OSMIA1/OPO-IA-Qwen4-35B-A3B-NVFP4

## Resumen

OPO-IA-Qwen4-35B-A3B-NVFP4 es una reproducción en Hugging Face del checkpoint cuantizado NVFP4 que NVIDIA publica para el modelo Qwen4-35B-A3B de Qwen (Alibaba). El modelo no fue entrenado por OSMIA1 ni por NVIDIA: se trata de una versión post-entrenamiento cuantizada con NVIDIA Model Optimizer sobre el modelo base multimodal Qwen4-35B-A3B, de arquitectura transformer con mezcla de expertos (MoE) y una ventana de contexto declarada de hasta 1.048.576 tokens.

La relevancia de esta versión reside en la compresión: de 113,65 GB en BF16 se pasa a un checkpoint de 46,88 GB mediante pesos y activaciones en NVFP4 (W4A4) para los expertos enrutados, FP8 E4M3 para la tabla de embeddings n-gram de 20,5B parámetros y BF16 para el resto de pesos. Según la model card, esta reducción se consigue sin degradar los benchmarks frente al modelo base en BF16, lo que interesa especialmente a quien despliegue agentes, RAG o chat sobre hardware NVIDIA Blackwell.

El formato NVFP4 está orientado al ecosistema CUDA y Blackwell y se sirve con vLLM o SGLang, con soporte de tool calling y parser de razonamiento propios de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (Mixture of Experts); arquitectura de red declarada como "Other: Mixture Of Experts" |
| Parametros totales | El identificador indica 35B; el dato exacto de parametros totales y activos no esta detallado en la informacion disponible (si se cita una tabla de embeddings n-gram de 20,5B parametros) |
| Parametros activos | No disponible (el sufijo A3B del nombre sugiere 3B activos, sin confirmacion en la ficha) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos MoE enrutados; FP8 E4M3 en tabla de embeddings n-gram (escala unica compartida entre 128 shards); BF16 en el resto de pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 46,9 GB); libreria declarada: Model Optimizer |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo con mezcla de expertos desarrollado por Qwen (Alibaba), que acepta texto e imagenes como entrada y produce texto como salida. No hay detalle publico en la ficha sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO del modelo base; la unica referencia apunta a la model card de Qwen4-35B-A3B.

La innovacion tecnica de esta variante es la cuantizacion post-entrenamiento con NVIDIA Model Optimizer: los pesos y activaciones de los expertos enrutados se llevan a NVFP4 (4 bits), la gran tabla de embeddings n-gram de 20,5B parametros se mantiene en FP8 E4M3 con una escala compartida entre 128 shards y el resto de capas flotantes permanece en BF16. El resultado es un checkpoint mixto de 46,88 GB frente a 113,65 GB en BF16. La evaluacion se hizo con cuatro GPU NVIDIA GB300, paralelismo de expertos, cache KV en BF16 y sin multi-token prediction.

## Capacidades

- Generacion de texto y razonamiento en cascada con nivel de esfuerzo de razonamiento configurable (`reasoning_effort=xhigh` en las evaluaciones).
- Razonamiento multimodal: acepta prompts con imagenes opcionales y evaluaciones de razonamiento multimodal (MMMU-Pro).
- Codigo y tareas de terminal: SciCode y Terminal-Bench 2.1 evaluan generacion de codigo cientifico y tareas de agente en terminal.
- Tool calling y function calling: SGLang expone `--tool-call-parser qwen4`.
- Agentes multi-paso: el parser de razonamiento `--reasoning-parser qwen4` y el contexto de hasta 1.048.576 tokens lo habilitan para tareas agenticas de largo alcance.
- Seguimiento de instrucciones (IFBench) y tareas de contexto largo (AA-LCR).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de terminal y automatizacion de operaciones: el modelo esta evaluado especificamente en Terminal-Bench 2.1 (85,67 con NVFP4) y admite tool calling, por lo que puede ejecutar comandos y encadenar pasos en pipelines de automatizacion.
- RAG de corpus extensos: con hasta 1.048.576 tokens de contexto puede ingerir documentacion completa sin troceado agresivo, lo que simplifica la recuperacion en bases de conocimiento grandes.
- Asistentes de codigo en produccion: su rendimiento en SciCode (46,27) y el soporte de tool calling permiten integrarlo en flujos de generacion y revision de codigo dentro de CI/CD.
- Atencion al cliente multi-turno: el contexto largo y la cuantizacion NVFP4 reducen el coste por token en despliegues con muchas conversaciones concurrentes.
- Analisis multimodal de documentos: al aceptar imagenes ademas de texto, sirve para extraer informacion de capturas, graficos o paginas escaneadas combinadas con texto (MMMU-Pro 73,36).
- Investigacion y prototipado de agentes: como checkpoint pre-cuantizado listo para vLLM y SGLang, permite iterar sobre patrones de razonamiento y agentes sin repetir la cuantizacion.
- Despliegue en infraestructura Blackwell: equipos con GB300 pueden servir el modelo con paralelismo de expertos y cache KV en BF16 sin conversion adicional.

## Benchmarks y rendimiento

Puntuaciones medias (%), mayor es mejor. Evaluado con `temperature=1.0`, `top_p=0.95`, `top_k=20`, `reasoning_effort=xhigh` y hasta 131.072 tokens nuevos. Baseline: Qwen4-35B-A3B.

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K) ni comparativas con modelos de terceros.

## Requisitos de hardware

- El checkpoint ocupa 46,88 GB en disco, frente a 113,65 GB del modelo base en BF16; el repositorio de Hugging Face mide 46,9 GB.
- Almacenamiento de pesos en VRAM: al menos 47 GB solo para pesos, mas cache KV en BF16 y overhead de runtime; la model card no publica el consumo exacto de memoria por GPU.
- GPU recomendadas: NVIDIA Blackwell, con la evaluacion realizada en cuatro NVIDIA GB300 con paralelismo de expertos.
- Viabilidad en GPU de consumo: no disponible; el formato NVFP4 requiere microarquitectura Blackwell y no hay datos de ejecucion en RTX 4090 u otras GPU consumer.
- Motores de despliegue: vLLM y SGLang. vLLM necesita una build con soporte de Qwen4 y de precision mixta ModelOpt; SGLang lee la configuracion de precision mixta del propio checkpoint y no requiere flag `--quantization`.
- Configuracion de servicio documentada:
  - `vllm serve nvidia/Qwen4-35B-NVFP4 --data-parallel-size 4 --enable-expert-parallel --max-model-len 393216`
  - `sglang serve --model-path nvidia/Qwen4-35B-A3B-NVFP4 --tp 1 --trust-remote-code --reasoning-parser qwen4 --tool-call-parser qwen4`
- La configuracion SGLang se probo en una sola NVIDIA GB300 con `lmsysorg/sglang:nightly-dev-cu13-20261214-42783e2d`; `--tp 2` tambien funciona.
- Latencia y throughput estimados: no disponibles.
- Sistema operativo soportado: Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-NVFP4 | 35B (nombre); 20,5B en embeddings n-gram | 1.048.576 tokens | GPQA Diamond 86,70; Terminal-Bench 2.1 85,67; MMMU-Pro 73,36 (NVFP4) | Apache 2.0 | Hugging Face; 69 descargas, 0 likes |
| Qwen4-35B-A3B (BF16) | 35B (nombre); checkpoint de 113,65 GB | 1.048.576 tokens | GPQA Diamond 86,53; Terminal-Bench 2.1 83,71; MMMU-Pro 73,66 (BF16) | Apache 2.0 | Hugging Face (modelo base) |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B (nombre); checkpoint de 46,88 GB | 1.048.576 tokens | Mismos resultados NVFP4 que esta reproduccion | Apache 2.0 | Hugging Face (original de NVIDIA) |
| OSMIA1/OPO-IA-Qwen4-35B-A3B-NVFP4 | Reproduccion del checkpoint NVFP4 de NVIDIA | 1.048.576 tokens | Sin evaluacion propia publicada en la ficha | Apache 2.0 | Hugging Face |

Las tres variantes comparen el mismo modelo base y una ventana de contexto identica; la diferencia esta en la precision de pesos y en el tamano del checkpoint (46,88 GB frente a 113,65 GB).

## Limitaciones y advertencias

- Es una re-subida (reupload) del checkpoint `nvidia/Qwen4-35B-A3B-NVFP4`, no un modelo entrenado por OSMIA1; conviene verificar la integridad del repositorio antes de usarlo en produccion y preferir el original de NVIDIA si no hay motivo para usar la copia.
- El modelo base fue entrenado con datos extraidos de internet que contienen lenguaje toxico y sesgos sociales; puede amplificarlos y responder de forma toxica ante prompts toxicos.
- Riesgo de alucinacion y de respuestas inexactas, explicitamente advertido en la model card (la seccion de limitaciones aparece truncada en la informacion disponible).
- No hay informacion sobre idiomas soportados ni sobre el rendimiento en idiomas distintos del ingles y el chino.
- Restricciones de licencia: Apache 2.0, uso comercial y no comercial permitido; se recomienda revisar terminos del modelo base Qwen4-35B-A3B.
- Dependencia de hardware NVIDIA Blackwell (GB300 para la evaluacion); en arquitecturas anteriores el formato NVFP4 puede no ser ejecutable o requerir rutas de fallback no documentadas.
- La ventana de servicio en vLLM se fijo en 393.216 tokens (`--max-model-len`), muy por debajo de los 1.048.576 teoricos, por coste de memoria de la cache KV en BF16.
- La cuantizacion se evaluo con cuatro GPU y paralelismo de expertos; el rendimiento en configuraciones mas pequenas solo se documento con `--tp 1` y `--tp 2` en SGLang, sin cifras publicadas.
- La model card transmitida aparece truncada al final, por lo que puede haber limitaciones adicionales no recogidas aqui.
- El recuento de parametros del repositorio no esta verificado; el sufijo 35B-A3B del nombre no debe tomarse como dato confirmado de parametros totales y activos.
- Advertencia de la propia ficha: la integracion en sistemas de IA requiere pruebas adicionales con datos del caso de uso antes del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-NVFP4
- Checkpoint original de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer (repositorio): https://github.com/NVIDIA/Model-Optimizer
- vLLM (repositorio): https://github.com/vllm-project/vllm
- SGLang (repositorio): https://github.com/sgl-project/sglang
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Discord del autor (citado en la model card): https://discord.gg/hKrYsatX9X
