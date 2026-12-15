# Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por Xylolabs. El modelo base, desarrollado por DeepSeek AI, es un modelo de lenguaje y visión de tipo imagen-texto a texto, con 112.073.615.154 parámetros en los pesos según los metadatos del Hub y un checkpoint original de 381,07 GB distribuido en 48 shards (240,16 GiB sin las tablas Engram). Esta versión reduce el tamaño mediante cuantización selectiva para ejecutarse en hardware Apple Silicon con el framework MLX.

El modelo resuelve tareas de razonamiento, generación de código, uso de herramientas y comprensión de imágenes, con especial énfasis en agentes de codificación y tareas de horizonte largo. Su relevancia actual radica en que permite ejecutar localmente un modelo de más de 100.000 millones de parámetros en equipos con memoria unificada de Apple, algo inviable con los pesos en precisión completa, manteniendo una fidelidad alta respecto al checkpoint original (89,10 % de acuerdo top-1 de media y 40/40 respuestas correctas en la comprobación greedy).

La cuantización aplica 3 bits afines (group_size=64) a los expertos enrutados del backbone, 4 bits afines (group_size=32) a las tablas Engram, y mantiene sin pérdida las proyecciones densas, los pesos MTP, el codificador de visión, los embeddings y la cabeza de salida. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto a texto) con expertos enrutados y tablas Engram; detalles completos no disponibles |
| Parametros totales | 112.073.615.154 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines (group_size=64) en expertos enrutados; 4 bits afines (group_size=32) en tablas Engram; capas densas, MTP, visión, embeddings y cabeza sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), formato oMLX (`omlx_deepseek_v41` v1), 48 shards, 381,1 GB |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La información disponible indica que emplea expertos enrutados (arquitectura de mezcla de expertos) junto con tablas Engram, y que incorpora pesos MTP (multi-token prediction). La model card del modelo base menciona una mejora sustancial en la frontera de Pareto entre rendimiento y tiempo de reloj en tareas de codificación (DeepSWE v1.1) y de horizonte largo (Terminal-Bench 4.1), atribuida al uso de llamadas a herramientas en paralelo que reducen los viajes de ida y vuelta y el tiempo de espera. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

Esta cuantización concreta no modifica la arquitectura: solo reduce la precisión de los pesos de los expertos enrutados a 3 bits y de las tablas Engram a 4 bits, dejando intactas las proyecciones densas, el codificador de visión, los embeddings, la cabeza de salida y los pesos MTP. La evaluación frente al checkpoint original se realizó en 2 GPU NVIDIA H200 con PyTorch 2.15.0+cu132 y la implementación de referencia de DeepSeek-V4.1, sobre WikiText-2, chat y texto reservado (8.176 tokens por partición; 40 prompts greedy: 33 directos y 7 de razonamiento).

## Capacidades

- Generación de texto y razonamiento, incluyendo modo de razonamiento (etiquetas think) según los 7 prompts de razonamiento de la evaluación.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con codificador de visión conservado sin pérdida.
- Generación de código y tareas de agente de codificación, evaluado con el harness de Claude Code.
- Uso de herramientas y llamadas a funciones en paralelo, con reducción de viajes de ida y vuelta en tareas de agente.
- Razonamiento matemático de nivel investigación (evaluado en THU-ResearchMath).
- Tareas de horizonte largo y uso de ordenador (OSWorld V2.1).
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de codificación en local: el modelo puede ejecutar tareas de edición y resolución de problemas de software (SWE-sweep, Terminal-Bench) en un Mac con MLX, aprovechando el soporte de llamadas a herramientas en paralelo para reducir el tiempo de finalización de tareas.
- Automatización de tareas de horizonte largo: con un rendimiento de 83,3 en OSWorld V2.1, es adecuado para agentes que operan interfaces y completan flujos de varios pasos en un entorno de escritorio.
- Asistente de investigación matemática: su puntuación de 65,7 en THU-ResearchMath lo hace útil para exploración y verificación de problemas matemáticos de nivel investigación en entornos con privacidad de datos.
- Análisis de imágenes y documentos: al conservar el codificador de visión sin pérdida, puede procesar capturas, diagramas y documentos escaneados junto con texto para extraer información estructurada.
- Desarrollo asistido en equipos Apple Silicon: al estar en formato MLX, se integra en flujos de trabajo locales de macOS sin depender de servicios en la nube, útil para prototipado y pruebas de agentes.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización a 3 bits frente a las versiones GGUF, NVFP4 y MLX-4bit del mismo modelo base en tareas de código y razonamiento.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el harness de Claude Code permiten integrarlo en revisiones automatizadas de código, aunque requiere hardware con memoria unificada suficiente.

## Benchmarks y rendimiento

Evaluación de la cuantización frente al checkpoint original (2x NVIDIA H200, PyTorch 2.15.0+cu132, 8.176 tokens por partición, 40 prompts greedy):

| Split | KL vs upstream | Acuerdo top-1 | Perplejidad | PPL upstream |
|---|---|---|---|---|
| WikiText-2 | 0,127641 | 89,31 % | 3,2752 | 3,1291 |
| Chat | 0,055957 | 90,77 % | 6,4838 | 6,4227 |
| Held-out | 0,098099 | 87,22 % | 8,3429 | 8,1447 |
| Media | 0,093899 | 89,10 % | - | - |

Comprobación greedy de respuestas: 40/40.

Benchmarks del modelo base DeepSeek-V4.1-Flash-1214 (no de la cuantización):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Los benchmarks de agente de codificación se evaluaron con el harness de Claude Code. THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matemáticas de nivel investigación.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 381,1 GB en 48 shards; el checkpoint sin tablas Engram son 240,16 GiB. La inferencia requiere memoria unificada suficiente para cargar los pesos cuantizados, además de la caché KV.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (memoria unificada); no se indica compatibilidad con GPU NVIDIA para esta versión concreta.
- GPU de consumo: no cabe en GPU de consumo convencionales con 24 GB; requiere equipos Apple con memoria unificada de gran capacidad (no se especifica el mínimo exacto).
- Opciones de despliegue: framework MLX con formato oMLX (`omlx_deepseek_v41` v1); existen versiones alternativas del mismo modelo en GGUF, NVFP4 y MLX-4bit publicadas por Xylolabs.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-3bit (este) | 112,07 B | no disponible | MIT | MLX 3 bits | Cuantización de 3 bits para Apple Silicon |
| DeepSeek-V4.1-Flash-1214-MLX-4bit | 112,07 B | no disponible | MIT | MLX 4 bits | Mayor precisión, mayor tamaño |
| DeepSeek-V4.1-Flash-1214-GGUF | 112,07 B | no disponible | MIT | GGUF | Compatible con llama.cpp y Ollama |
| DeepSeek-V4.1-Flash-1214-NVFP4 | 112,07 B | no disponible | MIT | NVFP4 | Orientado a GPU NVIDIA |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | no disponible | Versión anterior; peor rendimiento en Terminal-Bench (39,2 frente a 61,1) |

Los modelos comparables de la misma categoría (Minimax M4, Kimi K3.1 Pro, GPT 6.2 Sol, Claude Opus 5.5) aparecen en los benchmarks del modelo base, pero no se dispone de sus parámetros, contexto ni licencia en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: perplejidad de 3,2752 frente a 3,1291 en WikiText-2 y acuerdo top-1 del 87,22 % en texto reservado; puede afectar a tareas sensibles a la precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas para esta versión.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede confirmar el soporte de ventanas largas en esta cuantización.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el modelo base también es MIT.
- El formato MLX limita el despliegue a entornos Apple Silicon; para GPU NVIDIA u otros entornos deben usarse las versiones GGUF o NVFP4.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- La evaluación de la cuantización se realizó con la implementación de referencia en PyTorch sobre H200, no en MLX sobre Apple Silicon; el rendimiento real en el hardware objetivo puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Versión NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Versión MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
