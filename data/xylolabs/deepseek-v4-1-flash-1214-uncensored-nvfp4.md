# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo DeepSeek-V4.1-Flash-1214, publicado por Xylolabs. Se trata de una versión "abliterated" (sin mecanismos de rechazo) y cuantizada a 4 bits en formato NVFP4, diseñada para ejecutarse en GPUs NVIDIA Blackwell con runtime CUDA. El modelo base, desarrollado por DeepSeek AI, es un modelo multimodal image-text-to-text de arquitectura transformer con mezcla de expertos (MoE), orientado a tareas de razonamiento, código y agentes.

La relevancia de esta variante radica en que reduce el tamaño del checkpoint original a 428,99 GB repartidos en 48 shards, manteniendo una fidelidad logarítmica media (KL) de 0,0587 respecto al checkpoint sin cuantizar. Además, el proceso de abliteración elimina prácticamente todos los rechazos en benchmarks de seguridad (HarmBench del 85,5 % al 0,5 %), lo que lo hace útil para aplicaciones donde se requiere baja censura, pero con implicaciones éticas y de seguridad importantes.

El modelo está liberado bajo licencia MIT, lo que permite uso comercial, aunque la naturaleza "uncensored" y "abliterated" debe evaluarse cuidadosamente antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados, bloque de 16), MXFP4 (tablas Engram), proyecciones densas en precisión de origen, fp8/8-bit en tags |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura transformer con mezcla de expertos (MoE), con capas de atención y proyecciones densas, además de un codificador de visión para la modalidad image-text-to-text. Incluye capas MTP (multi-token prediction) y tablas Engram, que son componentes específicos de la familia DeepSeek V4.1. La versión aquí presentada mantiene la precisión original en las proyecciones densas, las capas MTP y el codificador de visión, mientras que los expertos enrutados se cuantizan a NVFP4 con bloques de 16 y las tablas Engram a MXFP4.

El proceso de abliteración aplicado por Xylolabs consiste en una ortogonalización direccional sobre las capas L8 a L39 (rango 10), afectando a 12.352 tensores en la proyección de salida de atención, la down-projection del experto compartido y las down-projections de los expertos enrutados. Los embeddings, el codificador de visión, las capas MTP y las tablas Engram no se modifican. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento matemático de nivel investigación (según el benchmark THU-ResearchMath).
- Generación y edición de código en entornos de agente (evaluado con Claude Code harness).
- Soporte de tool calling y function calling (implícito en los benchmarks de agentes como Terminal-Bench y OSWorld).
- Capacidades de agente multi-paso y uso de terminal (Terminal-Bench 4.1, Terminal-Bench Science 0.1).
- Modo de razonamiento "think" (etiquetas think) con métricas específicas de rechazo en modo think.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento "uncensored": tasas de rechazo reducidas drásticamente (HarmBench 0,5 %, Think 0,0 %).

## Casos de uso

- **Automatización de tareas de terminal y agentes de código**: el modelo obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, lo que lo hace adecuado para pipelines de CI/CD donde un agente debe ejecutar comandos, editar código y resolver incidencias de forma autónoma.
- **Investigación matemática asistida**: con 65,7 en THU-ResearchMath, puede emplearse como asistente en la resolución de problemas matemáticos de nivel investigación, generando demostraciones y verificando pasos intermedios.
- **Automatización de escritorio y tareas GUI**: la puntuación de 83,3 en OSWorld V2.1 indica capacidad para operar entornos de escritorio, útil en RPA (automatización robótica de procesos) y testing de interfaces.
- **Generación de código en producción con baja censura**: al estar abliterated, puede integrarse en herramientas internas donde se necesita generar código sin rechazos por contenido sensible (por ejemplo, seguridad ofensiva autorizada o análisis de malware), siempre con las salvaguardas organizativas adecuadas.
- **Asistencia multimodal image-text-to-text**: el pipeline declarado permite procesar imágenes junto con texto, útil para extracción de información de capturas, documentación técnica o análisis de diagramas.
- **Evaluación de modelos y benchmarking interno**: al ser una cuantización NVFP4 con métricas de divergencia KL publicadas, sirve como referencia para medir el impacto de la cuantización en tareas de razonamiento y código.
- **Despliegue en clústeres NVIDIA Blackwell**: su formato NVFP4 y su tamaño de 428,99 GB lo orientan a inferencia en GPUs Blackwell con vLLM, adecuado para servicios de alto rendimiento con requisitos de baja latencia.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización y de abliteración, así como benchmarks del modelo base DeepSeek-V4.1-Flash-1214.

**Fidelidad de la cuantización (NVFP4 frente al checkpoint sin cuantizar):**

| Variante | Tamaño | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers |
|---|---:|---:|---|---|---|---|
| NVFP4 | 428,99 GB | 0,058749 | 0,086294 / 92,07 % | 0,033918 / 93,54 % | 0,056035 / 91,73 % | off 33/33, think 7/7 |

**Abliteración (tasas de rechazo):**

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

**Benchmarks del modelo base DeepSeek-V4.1-Flash-1214:**

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Nota: los benchmarks de agentes de código se evaluaron con el harness de Claude Code. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matemáticas de nivel investigación.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint ocupa 428,99 GB en disco (48 shards). La VRAM necesaria para inferencia no está indicada explícitamente; por el tamaño del checkpoint y el formato NVFP4, se requiere un entorno con múltiples GPUs NVIDIA Blackwell. No se dispone de cifra exacta de VRAM.
- **GPUs recomendadas**: NVIDIA Blackwell (por el soporte nativo de NVFP4 y MXFP4). No se especifican modelos concretos como B100, B200 o GB200 en la información proporcionada.
- **¿Cabe en consumer GPU?**: no, el tamaño del checkpoint (428,99 GB) excede con creces la VRAM de cualquier GPU de consumo.
- **Opciones de despliegue**: vLLM (el autor enlaza el repositorio vllm-project/vllm y una guía de Model Zoo de Xylolabs). No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 | no disponible | no disponible | Mean KL 0,0587; HarmBench 0,5 % | MIT | Hugging Face (Xylolabs) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | MIT | Hugging Face (deepseek-ai) |
| Minimax M4 | no disponible | no disponible | Terminal-Bench 4.1: 56,6; OSWorld V2.1: 80,0 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1: 68,2; OSWorld V2.1: 79,6 | no disponible | no disponible |

La comparativa se limita a los datos de benchmarks publicados en la model card; no se dispone de parámetros, contexto ni licencias de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos, pero el proceso de abliteración elimina mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, ofensivo o ilegal.
- **Riesgo de alucinación**: no se han publicado métricas de alucinación. Como todo modelo de lenguaje, existe riesgo de generar información falsa, especialmente en tareas de razonamiento matemático o código.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- **Restricciones de licencia**: licencia MIT, permite uso comercial, modificación y redistribución. Sin embargo, el modelo deriva de DeepSeek-V4.1-Flash-1214 y se ha modificado mediante abliteración; el usuario debe evaluar el cumplimiento de las condiciones de la licencia original y las implicaciones legales del uso de un modelo "uncensored".
- **Caveats para producción**: el formato NVFP4 requiere hardware NVIDIA Blackwell y runtime CUDA; no es compatible con GPUs anteriores sin conversión. El tamaño de 428,99 GB implica infraestructura de múltiples GPUs. La ausencia de salvaguardas de contenido hace necesario implementar filtros externos si el despliegue es público. No se dispone de información sobre latencia, throughput ni estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guía de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
