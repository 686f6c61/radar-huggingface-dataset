# RosiCZ/Qwen3.5-9B-pruned-cz-en-GGUF

## Resumen

Qwen3.5-9B-pruned-cz-en-GGUF es una version podada del vocabulario del modelo Qwen3.5-9B (desarrollado por el equipo Qwen y distribuido en formato GGUF por Unsloth) preparada por el usuario RosiCZ. El objetivo es reducir el diccionario del tokenizador byte-level BPE de 248.077 a 91.008 tokens asignados (una reduccion del 63,3%) conservando unicamente los tokens relevantes para checo y ingles, junto con tokens de bytes, especiales y dependencias de merges BPE. El resultado son ficheros GGUF mas pequenos (4,59 GiB en Q4_K_M y 14,74 GiB en BF16) sin ningun paso de entrenamiento adicional.

La relevancia de esta ficha radica en que ejemplifica una tecnica de optimizacion de despliegue: podar el vocabulario de un modelo grande para dos idiomas concretos reduce el peso del checkpoint y el coste de almacenamiento y de inferencia en CPU/GPU modestas, a cambio de perder cobertura multilingue. El modelo conserva la arquitectura, la plantilla de chat y la normalizacion del original, por lo que sigue siendo compatible con llama.cpp y con el pre-tokenizador `qwen35`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, pre-tokenizador `qwen35` en llama.cpp) |
| Parametros totales | 7.908.393.984 (~7,9 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | 4.096 tokens en los ejemplos de ejecucion de la model card (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q4_K_M y BF16 (GGUF); el checkpoint Safetensors podado se distribuye en BF16 |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint Safetensors BF16 en el pipeline de poda |
| Tamano del repositorio | 20,8 GB |
| Vocabulario asignado | 91.008 tokens (frente a 248.077 del original) |
| Modelo base | unsloth/Qwen3.5-9B (revision 005429cee5cb648998cf2b70eebdd83175989c9a) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B original: un transformer decoder-only con tokenizador byte-level BPE, normalizacion NFC y plantilla de chat propia. No se ha realizado ningun entrenamiento adicional: la poda es una transformacion puramente estructural sobre el checkpoint Safetensors en CPU, con cero pasos de entrenamiento. El pipeline consistio en tokenizar un corpus C4 en checo (60 MiB) e ingles (20 MiB) —83.886.801 bytes UTF-8 en total—, recolectar los IDs de token observados, conservar tokens de byte y especiales, retener las dependencias de merges BPE de los tokens seleccionados, alinear el tamano del vocabulario a un multiplo de 128 y remapear los IDs. A continuacion se seleccionaron las filas correspondientes de la matriz de embeddings de entrada y de la proyeccion de salida (91.008 filas de ancho 4.096 cada una).

La exportacion a GGUF se realizo con el conversor de llama.cpp usando el pre-tokenizador `qwen35` y normalizacion NFC, y la cuantizacion Q4_K_M se aplico con `llama-quantize` sobre el GGUF BF16 derivado del mismo checkpoint podado. No se mencionan en la informacion disponible innovaciones como decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO especificas de esta version podada.

## Capacidades

- Generacion de texto conversacional en checo e ingles.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU-Pro).
- Razonamiento en cadena de pensamiento (chain-of-thought) en modo few-shot, con la plantilla de chat de Qwen y etiquetas think deshabilitables.
- Generacion de codigo, JSON, numeros y puntuacion: el pipeline de poda incluyo ejemplos pequenos de estos dominios para no perder esos tokens.
- Compatibilidad con la plantilla de chat original de Qwen (modo conversacional).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada (el pipeline solo exporta el modelo de texto).

## Casos de uso

- Despliegue en CPU de bajo coste para asistencia conversacional en checo e ingles: el GGUF Q4_K_M ocupa 4,59 GiB y puede ejecutarse con `llama-server` en CPU con contexto de 4.096 tokens, lo que permite servir un chatbot bilingue en servidores sin GPU.
- Evaluacion de tecnicas de poda de vocabulario: el repositorio documenta el pipeline completo (corpus C4, seleccion de tokens, remapeo de embeddings y proyeccion de salida) y sirve como referencia reproducible para investigadores que quieran aplicar la misma tecnica a otros idiomas.
- Prototipado rapido de aplicaciones en checo: al conservar los tokens especificos del checo, el modelo mantiene una tokenizacion mas eficiente que el original para ese idioma, reduciendo el numero de tokens por palabra y acelerando la generacion.
- Razonamiento con cadena de pensamiento en entornos con memoria limitada: el modo few-shot chain-of-thought alcanzo 62,14% en la muestra de MMLU-Pro con BF16 GGUF y llama.cpp Vulkan, adecuado para tareas de analisis en equipos con GPU integrada (AMD Radeon 8060S en la evaluacion del autor).
- Generacion de codigo y JSON en pipelines de extraccion de datos: el vocabulario conserva tokens de codigo, JSON, numeros y puntuacion, por lo que puede usarse para tareas estructuradas en ingles y checo.
- Integracion en flujos de trabajo con llama.cpp y servidores compatibles con la API de OpenAI: la model card indica `endpoints_compatible`, lo que facilita conectar el modelo a clientes existentes mediante `llama-server`.
- Fine-tuning ligero posterior sobre el checkpoint Safetensors podado: al reducir el vocabulario en un 63,3%, el checkpoint BF16 baja de 17,98 GiB a 15,58 GiB, lo que reduce los requisitos de memoria para ajuste fino en GPUs de gama alta.

## Benchmarks y rendimiento

La model card publica resultados sobre una muestra de 140 preguntas del split `test` de MMLU-Pro en ingles (10 preguntas de cada uno de 14 materias, muestreo con `random.Random(20261208)`). No se han publicado resultados de benchmarks completos del modelo podado frente al original en la misma muestra.

| Modelo y runtime | Prompting | Correctas | Precision en la muestra |
|---|---|---:|---:|
| Pruned BF16 GGUF, llama.cpp Vulkan | Few-shot chain-of-thought | 87 / 140 | 62,14% |
| Pruned BF16 GGUF, llama.cpp Vulkan | Zero-shot direct answer | 74 / 140 | 52,86% |
| Pruned Q4_K_M GGUF, llama.cpp Vulkan | Zero-shot direct answer | 72 / 140 | 51,43% |
| Pruned BF16 Safetensors, Transformers CPU | Zero-shot direct answer | 74 / 140 | 52,86% |

El intervalo de confianza aproximado al 95% (bootstrap estratificado con 20.000 remuestreos) para el resultado few-shot chain-of-thought es de 55,00–69,29%. La diferencia entre Q4_K_M y BF16 en zero-shot es de -1,43 puntos porcentuales (intervalo emparejado al 95%: -5,71 a +2,86 puntos). La latencia mediana observada con el servidor ya cargado fue de 0,50 s para Q4_K_M y 1,52 s para BF16, en un AMD Radeon 8060S con llama.cpp build `b13029`, un slot de peticion y contexto de 4.096 tokens. Qwen reporta 82,5% MMLU-Pro para el modelo original sin podar, pero la model card advierte que estimar el efecto de la poda requiere una linea base evaluada en las mismas preguntas y con los mismos ajustes de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GiB para Q4_K_M (fichero de 4,59 GiB) y unos 15 GiB para BF16 (fichero de 14,74 GiB), mas el margen del contexto KV.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M (por ejemplo RTX 3060, RTX 4060, RTX 4090 sobrada); para BF16 se recomienda RTX 4090 (24 GB), A100 o H100.
- Cabe en GPU de consumo: si, Q4_K_M cabe en GPUs de 8 GB; BF16 requiere al menos 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-quantize`), y cualquier runtime compatible con GGUF y arquitectura `qwen35`; la model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: latencia mediana de 0,50 s (Q4_K_M) y 1,52 s (BF16) por peticion en AMD Radeon 8060S con llama.cpp Vulkan y contexto de 4.096 tokens; throughput no disponible.
- Ejecucion en CPU: documentada en la model card con `llama-server -m ... -c 4096 -ngl 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-pruned-cz-en (este) | ~7,9 mil millones | 4.096 en ejemplos (nativo no disponible) | 62,14% (muestra de 140, few-shot CoT, BF16) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B original (unsloth/Qwen3.5-9B) | ~7,9 mil millones | no disponible | 82,5% (reportado por Qwen, evaluacion completa) | Apache-2.0 | Safetensors y GGUF en Hugging Face |
| Qwen3.5-9B-GGUF sin podar (unsloth) | ~7,9 mil millones | no disponible | no disponible en la informacion | Apache-2.0 | GGUF en Hugging Face |

La comparativa directa con modelos de otros desarrolladores no esta disponible en la informacion proporcionada. La diferencia principal frente al original es el vocabulario (91.008 frente a 248.077 tokens) y el tamano de los ficheros (un 12-13% menor), a cambio de perder cobertura de idiomas distintos de checo e ingles.

## Limitaciones y advertencias

- Cobertura linguistica restringida: el vocabulario podado solo conserva tokens para checo e ingles; el rendimiento en otros idiomas (incluido el espanol) se degradara de forma significativa, ya que muchos tokens de esos idiomas se han eliminado.
- La evaluacion publicada se basa en una muestra pequena (140 preguntas de MMLU-Pro), por lo que las cifras tienen un intervalo de confianza amplio (55,00–69,29% en few-shot).
- No hay una linea base del modelo original evaluada en las mismas preguntas y ajustes, por lo que no se puede cuantificar con precision el coste de la poda.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta version podada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es de Qwen y se recomienda revisar los terminos del modelo original.
- Requiere una build de llama.cpp que soporte la arquitectura `qwen35`; versiones antiguas no cargaran el GGUF.
- El repositorio ocupa 20,8 GB, aunque cada fichero individual es mas pequeno que el del modelo sin podar.
- El contexto de 4.096 tokens es el usado en los ejemplos de la model card; el contexto nativo del modelo base no se detalla en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RosiCZ/Qwen3.5-9B-pruned-cz-en-GGUF
- Checkpoint fuente (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B
- Model card original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF sin podar de Unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/tree/main
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Codigo de evaluacion MMLU-Pro: https://github.com/TIGER-AI-Lab/MMLU-Pro
- Documentacion del servidor de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/server
- Resultados de benchmarks de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B#benchmark-results
