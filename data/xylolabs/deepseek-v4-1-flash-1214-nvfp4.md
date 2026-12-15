# Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es un checkpoint cuantizado en formato NVFP4 del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por Xylolabs sobre el modelo base de DeepSeek AI. Se trata de una conversión de precisión reducida que transcodifica sin pérdida los expertos enrutados (routed experts) del backbone desde MXFP4 a ModelOpt NVFP4, mantiene las tablas Engram en MXFP4 con bloques de 32, y deja intactos en bytes el mecanismo de atención, los expertos compartidos, las 3 capas MTP, el codificador de visión, los embeddings y la cabeza de salida.

El modelo base DeepSeek-V4.1-Flash-1214 es una versión mejorada de la familia DeepSeek-V4.1-Flash que, según su model card, alcanza un rendimiento global comparable a modelos open source varias veces más grandes, especialmente en tareas de agentes de código y razonamiento matemático de nivel investigación. El checkpoint NVFP4 reduce el repositorio de 510,30 GB a 428,99 GB repartidos en 48 shards, lo que facilita el despliegue en hardware con soporte nativo de FP4 (GPU Hopper/Blackwell y posteriores).

La relevancia de esta ficha radica en que permite evaluar rápidamente una variante cuantizada de un modelo frontera open source con licencia MIT, con métricas de fidelidad frente al checkpoint original (KL, acuerdo top-1, perplejidad) medidas en 2x NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados (MoE) y 3 capas MTP; backbone con atención estándar y tablas Engram |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, transcodificados desde MXFP4 vía ModelOpt), MXFP4 block-32 (tablas Engram), FP8/8-bit (etiquetas del repo), atención/expertos compartidos/MTP/visión/embeddings/head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer multimodal con mezcla de expertos (MoE) en el backbone, complementado con 3 capas MTP (multi-token prediction) y un codificador de visión para la entrada image-text-to-text. El checkpoint NVFP4 conserva byte a byte la atención, los expertos compartidos, las capas MTP, el codificador de visión, los embeddings y la cabeza de salida; únicamente se transcodifican los expertos enrutados del backbone desde MXFP4 a NVFP4 de ModelOpt, y las tablas Engram permanecen en MXFP4 con bloques de 32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

En cuanto a innovaciones técnicas, la model card del modelo base destaca el uso de parallel tool calling para reducir el número de rondas de llamadas a herramientas y el tiempo de espera, acortando de forma sustancial el tiempo de finalización de tareas de extremo a extremo en comparación con DeepSeek-V4.1-Flash-1017. También se menciona una mejora significativa en la frontera de Pareto rendimiento-tiempo real en tareas de código (DeepSWE v1.1) y de horizonte largo (Terminal-Bench 4.1). La cuantización NVFP4 se realizó con ModelOpt y se validó frente al checkpoint upstream en 2x NVIDIA H200 con PyTorch 2.15.0+cu132.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text).
- Razonamiento avanzado, incluyendo razonamiento matemático de nivel investigación (evaluado en THU-ResearchMath).
- Generación y edición de código en entornos de agente (evaluado con el harness de Claude Code en Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1).
- Soporte de tool calling y, específicamente, parallel tool calling para reducir rondas de llamadas a herramientas.
- Capacidades de agente y razonamiento multi-paso en tareas de horizonte largo.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Capacidades especiales: 3 capas MTP (multi-token prediction), codificador de visión, tablas Engram y modo de razonamiento (la evaluación incluye 7 prompts de razonamiento frente a 33 directos).

## Casos de uso

- Agentes de código autónomos: el modelo puede ejecutar tareas de terminal y edición de código en entornos reales, como demuestran los resultados en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1), integrándose en pipelines de CI/CD o en harnesses tipo Claude Code.
- Automatización de tareas de oficina y sistemas operativos: con OSWorld V2.1 (83,3), es adecuado para agentes que operan interfaces gráficas y aplicaciones de escritorio en flujos multi-paso.
- Investigación matemática asistida: THU-ResearchMath (65,7) indica capacidad para resolver problemas de matemáticas de nivel investigación, útil en herramientas de apoyo a investigadores y validación de demostraciones.
- Atención al cliente multimodal: al aceptar image-text-to-text, puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos, fotos de producto) en sistemas de soporte.
- Asistente de razonamiento con herramientas: el parallel tool calling reduce la latencia en flujos que requieren varias consultas a APIs o bases de datos, adecuado para asistentes empresariales con orquestación de herramientas.
- Despliegue en infraestructura con soporte FP4: al estar cuantizado en NVFP4 con 428,99 GB en 48 shards, es una opción para servir el modelo en clústeres con GPU Hopper/Blackwell donde el checkpoint original de 510,30 GB no cabe o resulta menos eficiente.
- Evaluación y benchmarking de cuantización: el checkpoint incluye métricas de fidelidad (KL, acuerdo top-1, perplejidad) frente al upstream, lo que lo convierte en referencia para estudiar el impacto de NVFP4 en modelos MoE grandes.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización NVFP4 frente al checkpoint upstream, medidos en 2x NVIDIA H200 (8.176 tokens por split; 40 prompts greedy: 33 directos, 7 de razonamiento):

| Split | KL vs upstream | Acuerdo top-1 | Perplejidad | PPL upstream |
|---|---|---|---|---|
| WikiText-2 | 0,085909 | 91,72% | 3,2216 | 3,1291 |
| Chat | 0,033501 | 93,43% | 6,4055 | 6,4227 |
| Held-out | 0,056709 | 91,88% | 8,2318 | 8,1447 |
| Media | 0,058706 | 92,34% | - | - |

Verificación de respuestas greedy: 40/40.

Benchmarks del modelo base DeepSeek-V4.1-Flash-1214 (no del checkpoint cuantizado) según la model card upstream:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Nota: los benchmarks de agentes de código se evaluaron con el harness de Claude Code. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matemáticas de nivel investigación. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 428,99 GB en disco (48 shards), por lo que la inferencia completa requiere un entorno multi-GPU de gran capacidad (la evaluación se realizó en 2x NVIDIA H200).
- GPU recomendadas: NVIDIA H200 (usadas en la evaluación); se requiere hardware con soporte nativo de NVFP4/FP4 (arquitecturas Hopper y posteriores, como Blackwell).
- ¿Cabe en consumer GPU? No disponible; por el tamaño del checkpoint (428,99 GB) no es esperable que quepa en una única GPU de consumo, aunque no se proporcionan datos concretos.
- Opciones de despliegue: la model card menciona la implementación de referencia de inferencia de DeepSeek-V4.1; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint NVFP4. Xylolabs ofrece formatos alternativos GGUF, MLX-4bit y MLX-3bit para otros entornos.
- Latencia y throughput estimados: no disponible. La model card del modelo base menciona mejoras en la frontera de Pareto rendimiento-tiempo real gracias al parallel tool calling, pero sin cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-NVFP4 (este) | no disponible | no disponible | MIT | Hugging Face (Xylolabs) | Cuantizado NVFP4, 428,99 GB, 48 shards |
| DeepSeek-V4.1-Flash-1214 (upstream) | no disponible | no disponible | MIT | Hugging Face (DeepSeek AI) | Checkpoint original, 510,30 GB |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face (DeepSeek AI) | Versión anterior; menor rendimiento en Terminal-Bench y SWE-sweep |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible | Comparado en benchmarks de la model card |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | Comparado en benchmarks de la model card |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como cualquier modelo generativo, existe riesgo, pero no se documenta en la información proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; deben respetarse los términos de `LICENSE` y `NOTICE` del upstream.
- Caveats para producción: el checkpoint está cuantizado en NVFP4, lo que introduce una degradación medible frente al upstream (KL medio 0,058706; acuerdo top-1 medio 92,34%; perplejidad ligeramente superior en WikiText-2 y held-out). Requiere hardware con soporte NVFP4 (Hopper/Blackwell o posterior) y un entorno multi-GPU por el tamaño del repositorio (428,99 GB). El recuento de parámetros del repo está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM. No se han publicado datos de benchmarks del checkpoint cuantizado en tareas de agente o matemáticas; los benchmarks de la model card corresponden al modelo base sin cuantizar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face (checkpoint NVFP4): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Formato GGUF de Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato MLX-4bit de Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit de Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- BENCHMARKS.md del checkpoint: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4/blob/main/BENCHMARKS.md
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
