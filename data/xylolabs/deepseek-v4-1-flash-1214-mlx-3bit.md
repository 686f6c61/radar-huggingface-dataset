# Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, empaquetada por Xylolabs para ejecucion en hardware Apple Silicon. El modelo base, desarrollado por DeepSeek AI, es un modelo multimodal de tipo image-text-to-text orientado a tareas de razonamiento, programacion y uso de herramientas, con un total de 112.073.615.154 parametros segun los metadatos del Hub.

El empaquetado cuantiza los expertos enrutados del backbone a 3 bits afines (group_size=64) y las tablas Engram a 4 bits afines (group_size=32), mientras que las proyecciones densas, los pesos MTP, el codificador de vision, los embeddings y la cabeza de salida permanecen sin perdida. El repositorio ocupa 381,1 GB repartidos en 48 shards, y el checkpoint sin las tablas Engram ocupa 240,16 GiB.

Es relevante porque permite ejecutar un modelo de 112.000 millones de parametros en formato MLX con una degradacion medida y documentada frente al checkpoint original: un acuerdo Top-1 medio del 89,10 % y una divergencia KL media de 0,093899 sobre WikiText-2, chat y texto reservado. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), backbone con expertos enrutados y tablas Engram; incluye codificador de vision y pesos MTP |
| Parametros totales | 112.073.615.154 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines en expertos enrutados (group_size=64); 4 bits afines en tablas Engram (group_size=32); proyecciones densas, MTP, codificador de vision, embeddings y cabeza sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato oMLX (omlx_deepseek_v41 v1), 48 shards, 381,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora tablas Engram, un mecanismo de memoria o conocimiento externo propio de la familia DeepSeek-V4.1. El checkpoint cuantizado conserva sin perdida las proyecciones densas, los pesos MTP (multi-token prediction), el codificador de vision, los embeddings y la cabeza de salida, y solo reduce la precision de los expertos enrutados y de las tablas Engram. Esta distribucion selectiva de la cuantizacion busca minimizar el impacto en la calidad manteniendo una reduccion sustancial del tamano.

El modelo base se presenta como una version mejorada de DeepSeek-V4.1-Flash-1017. Segun la documentacion, mantiene una longitud de salida comparable pero emplea llamadas a herramientas en paralelo para reducir el numero de rondas de llamadas y el tiempo de espera, acortando el tiempo total de finalizacion de tareas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento en las evaluaciones del autor (7 de 40 prompts de prueba son de razonamiento).
- Programacion y tareas de agente de codigo, evaluadas con el harness de Claude Code.
- Razonamiento matematico de nivel investigacion (benchmark THU-ResearchMath).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, con codificador de vision).
- Uso de herramientas y llamadas a funciones en paralelo, con reduccion de rondas de llamada.
- Capacidades de agente en entornos de escritorio y terminal (OSWorld V2.1, Terminal-Bench).
- Prediccion multi-token (MTP) habilitada en el runtime oMLX.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion en terminal: el modelo obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que es adecuado para tareas de edicion de codigo y resolucion de incidencias en entornos de linea de comandos con el harness de Claude Code.
- Automatizacion de tareas de escritorio: con 83,3 en OSWorld V2.1, puede operar interfaces graficas y flujos de trabajo de escritorio en pipelines de agentes.
- Razonamiento matematico asistido: con 65,7 en THU-ResearchMath, sirve para resolver problemas matematicos de nivel investigacion y apoyar tareas de analisis tecnico.
- Asistencia cientifica y de investigacion: con 46,5 en Terminal-Bench Science 0.1, puede apoyar flujos de trabajo cientificos en terminal.
- Analisis de imagenes y documentos: al ser un modelo image-text-to-text con codificador de vision sin cuantizar, puede describir imagenes y responder preguntas sobre contenido visual.
- Ejecucion local en Apple Silicon: el formato MLX con cuantizacion de 3 bits permite desplegar el modelo en equipos con memoria unificada de Apple, sin depender de GPUs NVIDIA.
- Agentes con uso intensivo de herramientas: las llamadas en paralelo reducen el numero de rondas y el tiempo de espera, lo que lo hace adecuado para tareas multi-paso con muchas invocaciones de herramientas.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 frente a modelos comparables, segun la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Evaluacion de la cuantizacion frente al checkpoint original, medida en 2x NVIDIA H200 con PyTorch 2.15.0+cu132 sobre 8.176 tokens por split y 40 prompts codiciosos:

| Split | KL vs original | Acuerdo Top-1 | Perplejidad | PPL original |
|---|---|---|---|---|
| WikiText-2 | 0,127641 | 89,31 % | 3,2752 | 3,1291 |
| Chat | 0,055957 | 90,77 % | 6,4838 | 6,4227 |
| Reservado | 0,098099 | 87,22 % | 8,3429 | 8,1447 |
| Media | 0,093899 | 89,10 % | - | - |

La comprobacion de respuestas codiciosas fue de 40/40.

## Requisitos de hardware

- El checkpoint ocupa 381,1 GB en disco (48 shards); sin las tablas Engram ocupa 240,16 GiB.
- La cuantizacion de 3 bits esta disenada para el runtime oMLX sobre Apple Silicon, con memoria unificada del sistema como recurso principal; no se proporciona una estimacion de VRAM para GPU.
- La evaluacion de calidad se realizo en 2x NVIDIA H200 con la implementacion de referencia en PyTorch, no con el checkpoint MLX.
- Opciones de despliegue: oMLX (0.8.6rc2+ o HEAD con soporte deepseek_v41 y MTP habilitado). El autor indica que no es compatible con mlx-lm estandar (sin capas Engram) ni con mlx-vlm (disposicion de hiperconexion diferente).
- Existen otros formatos del mismo modelo publicados por Xylolabs: GGUF, NVFP4 y MLX-4bit.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-3bit | 112.073.615.154 | no disponible | MIT | MLX safetensors | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | MIT | safetensors | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | safetensors | Hugging Face |
| DeepSeek-V4.1-Flash-1214-MLX-4bit | no disponible | no disponible | MIT | MLX safetensors | Hugging Face |

Frente al original, la version de 3 bits reduce el tamano a costa de una perdida medida de calidad (acuerdo Top-1 medio del 89,10 %). Frente a la version MLX-4bit del mismo autor, la de 3 bits ocupa menos espacio pero conserva menos fidelidad; no se dispone de cifras comparativas de la variante de 4 bits en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce degradacion medible: la perplejidad en WikiText-2 sube de 3,1291 a 3,2752 y el acuerdo Top-1 baja al 89,31 % en ese split.
- Requiere el runtime oMLX especifico; no funciona con mlx-lm ni mlx-vlm estandar, lo que limita las opciones de despliegue.
- El tamano del repositorio (381,1 GB) exige almacenamiento y memoria unificada considerables.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no documentado en la informacion disponible.
- La licencia MIT permite uso comercial, pero el empaquetado cuantizado lleva copyright de Jiyong Youn (hletrd) y Xylolabs Inc., ademas de la licencia del modelo base.
- Los benchmarks del modelo base se evaluaron con el harness de Claude Code y THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua, lo que dificulta la reproduccion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Version NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Version MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
