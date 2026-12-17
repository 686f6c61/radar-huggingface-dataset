# RepublicOfModders/DeepSeek-V4-Flash-Vision-Exp

## Resumen

DeepSeek-V4-Flash-Vision-Exp es un modelo multimodal experimental de la familia DeepSeek-V4, distribuido en el repositorio de Hugging Face `RepublicOfModders/DeepSeek-V4-Flash-Vision-Exp` bajo licencia MIT. La model card lo presenta como el primer modelo multimodal experimental de la familia DeepSeek-V4: parte de la arquitectura DeepSeek-V4-Flash y le incorpora módulos visuales y un entrenamiento continuado para habilitar comprensión de imágenes. El pipeline declarado es `image-text-to-text`, con soporte de entrada de texto e imagen y salida de texto.

El modelo está orientado a tareas de agente, tanto textuales como multimodales. La model card reporta mejoras sustanciales frente a DeepSeek-V4-Flash-0731 en benchmarks de agente multimodal (por ejemplo, ApexBench de 26,2 a 36,5 en Pass@1 y Agents' Last Exam de 25,2 a 27,3), manteniendo resultados comparables en tareas de agente solo texto. El repositorio ocupa 167,8 GB e incluye tokenizer, referencia de codificación de prompts e implementación mínima de inferencia en PyTorch.

La relevancia del modelo radica en su enfoque: un modelo de la familia V4 con capacidad visual integrada, pensado para agentes que combinan razonamiento, uso de herramientas y comprensión de imágenes, con soporte de decodificación especulativa DSpark y despliegue en vLLM y SGLang. No obstante, se trata de una versión experimental y el repositorio no publica detalles completos de arquitectura ni de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V4-Flash con modulos visuales (vision encoder y aligner); atencion DFlash, MoE, Hyper-Connections y ruta forward DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo usa MoE, pero no se publican cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 (segun tags del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (shards descritos por `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura se construye sobre DeepSeek-V4-Flash e incorpora un codificador visual y un aligner, segun la implementación de referencia incluida en el repositorio. La model card menciona explícitamente los componentes DFlash attention, MoE (mixture of experts), Hyper-Connections y la ruta forward DSpark, que también se utiliza como método de decodificación especulativa en vLLM (`--speculative-config` con `method: dspark` y 3 tokens especulativos). No se detalla el número de capas, dimensiones ocultas, número de expertos ni el tamaño del codificador visual.

En cuanto al entrenamiento, la model card indica que el modelo parte de DeepSeek-V4-Flash y pasa por un entrenamiento continuado para desbloquear capacidades de comprensión visual. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales más allá de las ya citadas (DSpark, DFlash attention, Hyper-Connections). El repositorio incluye una implementación mínima de inferencia en PyTorch que cubre el codificador visual, el aligner, la atención DFlash, el MoE, las Hyper-Connections y la ruta DSpark.

## Capacidades

- Generación de texto y razonamiento en tareas de agente, con modo de razonamiento configurable (`reasoning_parser` deepseek_v4 en vLLM).
- Comprensión de imágenes y entrada multimodal texto-imagen (`image-text-to-text`), con codificación de prompts en formato JSON estilo OpenAI y notación compacta `<image>path</image>`.
- Uso de herramientas y function calling: vLLM expone `--tool-call-parser deepseek_v4` y `--enable-auto-tool-choice`.
- Capacidades de agente multi-paso, evaluadas en benchmarks como Terminal Bench 2.1, NL2Repo, DeepSWE, Toolathlon-Verified, DSBench-Hard y AutomationBench.
- Capacidades de agente multimodal evaluadas en ApexBench, Agents' Last Exam, Chartography y ZeroBench.
- Decodificación especulativa DSpark con verificación adaptativa, pensada para acelerar la inferencia.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de automatización de terminal y desarrollo: el modelo obtiene 83,9 en Terminal Bench 2.1 y 59,3 en DeepSWE, por lo que es adecuado para agentes que ejecutan comandos, editan repositorios y resuelven tareas de ingeniería de software en entornos controlados.
- Generación y reparación de código a partir de repositorios: con 57,7 en NL2Repo, puede usarse en pipelines que traducen especificaciones en lenguaje natural a código dentro de un repositorio existente, integrado como agente con acceso a herramientas.
- Análisis de documentos con gráficos e imágenes: la capacidad multimodal y los resultados en Chartography (64,3) lo hacen apto para extraer datos de gráficas, tablas e infografías en flujos de análisis documental.
- Agentes que combinan visión y razonamiento multi-paso: con 36,5 en ApexBench (Pass@1) y 27,3 en Agents' Last Exam, puede emplearse en agentes que inspeccionan capturas de pantalla, diagramas o interfaces y deciden acciones posteriores.
- Asistentes de automatización de flujos con herramientas: los resultados en Toolathlon-Verified (75,9) y AutomationBench (25,7) lo sitúan como candidato para orquestación de llamadas a herramientas en entornos empresariales, siempre con validación humana.
- Evaluación de seguridad y ciberseguridad asistida: con 75,3 en Cybergym, puede integrarse en entornos de análisis de vulnerabilidades y pruebas de seguridad, con las cautelas habituales de un modelo experimental.
- Procesamiento de entradas mixtas texto-imagen en producción: el soporte de codificación de prompts en JSON estilo OpenAI y en notación TXT facilita su integración en servidores compatibles con la API de OpenAI desplegados con vLLM o SGLang.

## Benchmarks y rendimiento

La model card publica la siguiente comparativa frente a DeepSeek-V4-Flash-0731 y Opus-4.8:

| Benchmark | DeepSeek-V4-Flash-Vision-Exp | DeepSeek-V4-Flash-0731 | Opus-4.8 |
|---|---:|---:|---:|
| Terminal Bench 2.1 | 83,9 | 82,7 | 85,0 |
| NL2Repo | 57,7 | 54,2 | 69,7 |
| Cybergym | 75,3 | 76,7 | 78,3 |
| DeepSWE | 59,3 | 54,4 | 58,0 |
| Toolathlon-Verified | 75,9 | 70,3 | 76,2 |
| DSBench-Hard | 63,6 | 59,6 | 71,7 |
| AutomationBench (Public) | 25,7 | 25,1 | 27,2 |
| ApexBench (Pass@1) | 36,5 | 26,2† | 39,4 |
| Agents' Last Exam | 27,3 | 25,2† | 25,7 |
| Chartography | 64,3 | - | 65,0 |
| ZeroBench (Pass@5) | 35,0 | - | 34,0 |

Notas de la model card: los benchmarks de agente texto se evaluaron con el modo mínimo de DeepSeek Harness como framework de agente, con nivel de esfuerzo de razonamiento `max`, `temperature = 1.0` y `top_p = 0.95`. La marca † indica que DeepSeek-V4-Flash-0731 ignora los elementos multimodales de la entrada en ApexBench y Agents' Last Exam.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 167,8 GB en safetensors, pero el tamaño real de pesos y la VRAM necesaria no se detallan; los tags indican soporte de 8-bit y fp8, lo que reduce los requisitos frente a precisión completa.
- GPU recomendadas: la model card muestra un ejemplo de despliegue con vLLM en un nodo con 4×GB300 (`--tensor-parallel-size 4`), lo que sugiere que el modelo está pensado para GPUs de centro de datos de gran memoria.
- ¿Cabe en GPU de consumo? No hay información que lo confirme; por el tamaño del repositorio y el ejemplo de despliegue, no es esperable que quepa en GPUs de consumo sin cuantización agresiva no documentada.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:deepseekv4-flash-vision`, con `--kv-cache-dtype fp8`, `--block-size 256`, `--tensor-parallel-size 4`, parsers de tool calling y razonamiento, y decodificación especulativa DSpark) y SGLang (con `--speculative-algorithm DSPARK`). También se incluye una implementación mínima de inferencia en PyTorch en el propio repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-Vision-Exp | no disponible | no disponible | ApexBench 36,5; Terminal Bench 2.1 83,9 | MIT | Hugging Face (repo de terceros, 0 descargas) |
| DeepSeek-V4-Flash-0731 | no disponible | no disponible | ApexBench 26,2†; Terminal Bench 2.1 82,7 | no disponible | Referenciado en la model card |
| Opus-4.8 | no disponible | no disponible | ApexBench 39,4; Terminal Bench 2.1 85,0 | no disponible | Referenciado en la model card |

La comparativa se limita a los dos modelos citados en la model card; no se dispone de datos de parámetros, contexto ni licencia de las alternativas más allá de lo indicado.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental, por lo que su comportamiento en producción no está garantizado.
- Repositorio de terceros: el ID es `RepublicOfModders/DeepSeek-V4-Flash-Vision-Exp`, con 0 descargas y 0 likes en el momento de la consulta; no es el repositorio oficial de DeepSeek AI, lo que introduce riesgo sobre la integridad y procedencia de los pesos.
- Sin datos de entrenamiento: no se publican tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, lo que dificulta evaluar sesgos y riesgos de alucinación.
- Idiomas no disponibles: no se especifican los idiomas soportados.
- Contexto no disponible: no se indica la longitud máxima de contexto, relevante para agentes con historiales largos.
- Restricciones de licencia: la licencia es MIT, permisiva para uso comercial, pero al tratarse de un repositorio de terceros conviene verificar la procedencia de los pesos y posibles términos adicionales del modelo original.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks de agente no sustituyen a una evaluación de fiabilidad factual.
- Despliegue costoso: el ejemplo de vLLM requiere 4×GB300, lo que limita su uso a infraestructura de centro de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RepublicOfModders/DeepSeek-V4-Flash-Vision-Exp
- Receta de vLLM: https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp
- DeepSeek homepage: https://www.deepseek.com/
- DeepSeek Chat: https://chat.deepseek.com/
- DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
- Documentación de codificación de prompts: `encoding/README.md` (dentro del repositorio)
- Documentación de inferencia mínima: `inference/README.md` (dentro del repositorio)
