# ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-GGUF

## Resumen
Qwen4-35B-A3B-Q2PLE-MTP-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por ThakiCloud. Se trata de un modelo de mezcla de expertos (MoE) de 35B parametros con aproximadamente 3B activos por token, orientado a generacion de texto conversacional en coreano e ingles. El artefacto ocupa 21,50 GB repartidos en dos shards GGUF y funciona sobre llama.cpp sin modificaciones.

La particularidad de esta build es que re-codifica seis tensores de expertos y la tabla PLE (tabla de n-gramas de 20,5B parametros) a partir de los pesos originales de Qwen, y ademas incluye la capa MTP (multi-token prediction) que permite activar decodificacion especulativa. El resto del cuerpo proviene de la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab.

Es relevante porque demuestra que un MoE de 35B puede correr en GPUs de consumo tras cuantizacion agresiva, y porque el autor publica una evaluacion comparativa honesta entre builds alternativas (qmint, AtomicChat, KarLexAI) que permite elegir con datos, no con marketing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con capa MTP para decodificacion especulativa |
| Parametros totales | 35B (56.376.690.560 parametros en metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (segun sufijo A3B) |
| Longitud de contexto | No especificada en la model card; el autor reporta inferencia con 4K y 40K tokens de contexto |
| Tipos de cuantizacion | GGUF IQ3_XXS (GSQ-RCO de ISTA-DASLab) con re-codificacion Q2PLE de 6 tensores de expertos y tabla PLE |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards, 21,50 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parametros totales y aproximadamente 3B activos por token mediante enrutamiento disperso a expertos. Ademas incorpora una tabla PLE (parametros adicionales de n-gramas de 20,5B elementos) que funciona como tabla de lookup y sirve para capturar patrones de corte superficial con coste de computo minimo. La model card menciona una capa MTP (multi-token prediction) publicada tras la actualizacion de Qwen del 7 de diciembre de 2026, que puede activarse para decodificacion especulativa en llama.cpp.

No se aportan datos en la model card sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. La cuantizacion de este artefacto es obra de ThakiCloud sobre la base GSQ-RCO IQ3_XXS de ISTA-DASLab: el autor re-codifica seis tensores de expertos y la tabla PLE desde los pesos originales de Qwen y añade la capa MTP. El resultado son dos shards GGUF estandar que llama.cpp carga sin parches, con soporte opcional de decodificacion especulativa usando el propio MTP como draft (longitud de draft 1 o 3). Se recomienda revisar RUNNING.md del repositorio para detalles de despliegue.

## Capacidades
- Generacion de texto conversacional en coreano e ingles.
- Razonamiento matematico: en pruebas del autor GSM8K marca 96,7% en esta build (BF16: 95,3%).
- Codigo: en HumanEval marca 92,7% (BF16: 93,9%).
- Instrucciones con formato en coreano: 82,7% en la prueba de 150 items del autor.
- Razonamiento multiple choice sobre conocimiento y matematicas (MMLU y KMMLU en el test hold-out).
- Decodificacion especulativa opcional mediante capa MTP integrada (draft length 1 o 3).
- Modo conversational segun pipeline_tag.
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan capacidad de vision, audio, tool calling explicito ni razonamiento multi-paso extendido; no disponibles en la informacion proporcionada.

## Casos de uso
- Atencion al cliente bilingue coreano-ingles: el modelo maneja conversaciones multi-turno en ambos idiomas y cabe en GPUs de consumo tras cuantizacion, lo que permite desplegar en local o en un nodo con una H200.
- Despliegue en local sobre llama.cpp para equipos sin GPUs de centros de datos: el modelo ocupa 21,5 GB en dos shards GGUF y funciona con llama.cpp sin modificaciones.
- Inferencia acelerada con decodificacion especulativa: la capa MTP integrada eleva el rendimiento de 167 a 218 tok/s en H200 NVL (un 30% de mejora) sin modelos draft externos.
- Evaluacion comparativa de builds GGUF: util como referencia para elegir entre cuantizaciones de Qwen4-35B-A3B, ya que el autor publica benchmarks frente a qmint, AtomicChat y KarLexAI.
- Generacion de codigo en pipelines de desarrollo en local (HumanEval 92,7%), con las limitaciones cuantitativas que se detallan mas abajo.
- Analisis de logs de una sola condicion: el modelo obtiene resultados comparables al BF16 en tareas de formato y aritmetica; para logs con varias condiciones en paralelo no es recomendable (ver limitaciones).
- Razonamiento matematico y problemas de palabra en coreano: en la prueba de 60 problemas el modelo iguala al BF16 (98,3%).

## Benchmarks y rendimiento
Los benchmarks publicados por el autor se ejecutaron con decoding greedy, thinking apagado, llama.cpp build ade310008647 en CPU, con MTP activado (draft length 1) salvo que se indique lo contrario.

Comparacion frente al BF16 original (542 prompts, 442 puntuables):

| | BF16 original | Esta build | Diferencia (IC 95%) |
|---|---:|---:|---|
| Tareas puntuadas (442) | 92,5% | 91,4% | −1,1 pp [−3,4, +1,1] |
| GSM8K (150) | 95,3% | 96,7% | +1,3 [−1,3, +4,0] |
| HumanEval (82) | 93,9% | 92,7% | −1,2 [−7,3, +4,9] |
| Instrucciones de formato en coreano (150) | 86,7% | 82,7% | −4,0 [−8,7, +0,7] |
| Problemas de palabra en coreano (60) | 98,3% | 98,3% | 0,0 [−5,0, +5,0] |
| Respuestas en coreano con scripts foraneos (310) | 27,1% | 38,7% | +11,6 [+5,2, +18,1] |

Multiple choice (1.702 preguntas, 4 ordenes de respuesta, MTP off):

| | BF16 original | Esta build | Diferencia |
|---|---:|---:|---|
| Todas las preguntas | 64,5% | 64,9% | +0,4 pp [−0,7, +1,5] |
| Encontrar valor valido en log con varias condiciones (80) | 79,4% | 60,6% | −18,8 [−24,1, −13,4] |
| Ajustar tarea en calendario (80) | 47,2% | 36,2% | −10,9 [−17,2, −4,7] |
| Juegos de palabras en ingles (345) | 77,1% | 83,7% | +6,6 [+4,4, +8,8] |

Hold-out fijo (2.000 preguntas MMLU y KMMLU, ejecutado una sola vez):

| | BF16 original | Esta build, MTP off | Esta build, MTP on |
|---|---:|---:|---:|
| Multiple choice (MMLU+KMMLU) | 64,9% | 65,6% (+0,7 pp) | no ejecutado |
| Tareas puntuadas (442) | 93,0% | 93,0% (±2,3 pp) | 92,1% (−0,9) |
| Respuestas coreanas con scripts foraneos (310) | 21,0% | 33,9% (+12,9) | 30,0% (+9,0) |

Rendimiento comparado con otras builds (mismas preguntas, llama.cpp ade310008647, MTP off):

| Build | Tamano | Multiple choice (1.702) | Diferencia vs esta | Tareas puntuadas | Scripts foraneos en coreano (310) | Lectura de logs condicionales (80) |
|---|---:|---:|---|---:|---:|---:|
| Esta (MTP off) | 21,50 GB | 64,9% | — | 92,1% | 34,5% | 60,6% |
| qmint QM-IQ3_S-2bitPLE | 21,42 GB | 64,2% | −0,7 [−1,7, +0,3] | 92,5% | 23,9% | 70,9% |
| AtomicChat AD-IQ1-Quality-v5 | 20,36 GB | 62,5% | −2,4 [−3,5, −1,4] | 91,9% | 28,4% | 63,8% |
| KarLexAI KLX-IQ1_S | 19,29 GB | 65,3% | +0,4 [−0,7, +1,4] | 94,8% | 17,1% | 63,4% |

Velocidad en una NVIDIA H200 NVL (todas las capas en GPU, 1 request a la vez, 24 prompts, 256 tokens nuevos):

| | Generacion | Tiempo por token (IC 95%) | Drafts aceptados |
|---|---:|---|---:|
| MTP off | 167 tok/s | 1,00 | — |
| MTP on, draft length 1 | 218 tok/s | 0,77 [0,75, 0,79] | 73% |
| MTP on, draft length 3 | 218 tok/s | 0,77 [0,70, 0,84] | 48% |

Segun el autor, los benchmarks anteriores son conjuntos de desarrollo propios o tomados de public benchmarks, no un test independiente; la comparacion por tarea se hizo tras ver los datos.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor reporta 14,3 GiB de pico con contexto 4K y 15,2 GiB con contexto 40K (medido con MTP off). El archivo en disco son 21,50 GB en dos shards GGUF, lo que sugiere que el modelo cabe casi completo en VRAM de una GPU de 24 GB pero no en 16 GB sin offload.
- GPU recomendadas: NVIDIA H200 NVL (referencia medida, 218 tok/s con MTP on, 167 tok/s MTP off), A100 40/80 GB, H100.
- GPUs de consumo: si cabe en RTX 4090 (24 GB), la estimacion de 14,3-15,2 GiB de pico con contexto 4K-40K lo hace viable, aunque con margen ajustado para contextos largos; en RTX 3090 (24 GB) idem. No recomendado en GPUs de 12 GB ni 16 GB salvo con offload de capas.
- Despliegue: llama.cpp (soporte nativo, sin parches, segun el autor), endpoints compatibles segun tag; no se documenta vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: 218 tok/s con MTP on (draft 1) en H200 NVL con todas las capas en GPU y 1 request; 167 tok/s con MTP off. Los tiempos por token se reportan como 0,77 (MTP on) y 1,00 (MTP off). En CPU solo se reporta la validacion de calidad, no throughput.

## Comparativa con modelos similares

| Modelo | Tamano | Multiple choice | Scripts foraneos en coreano | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Esta build (ThakiCloud Q2PLE-MTP) | 21,50 GB | 64,9% | 34,5% | Apache-2.0 | Hugging Face |
| qmint QM-IQ3_S-2bitPLE | 21,42 GB | 64,2% | 23,9% | no disponible en la informacion | Hugging Face |
| AtomicChat AD-IQ1-Quality-v5 | 20,36 GB | 62,5% | 28,4% | no disponible en la informacion | Hugging Face |
| KarLexAI KLX-IQ1_S | 19,29 GB | 65,3% | 17,1% | no disponible en la informacion | Hugging Face |
| BF16 original Qwen4-35B-A3B | no disponible | 64,5% | 27,1% | Apache-2.0 (del modelo base segun tag) | Hugging Face, Qwen |

Segun el propio autor, KarLexAI KLX-IQ1_S es 2,2 GB mas pequena, no muestra diferencia medible en precision multiple choice y tiene la mitad de respuestas coreanas con palabras foraneas. qmint QM-IQ3_S-2bitPLE tambien reduce notablemente los scripts foraneos (23,9% frente a 34,5%). Esta build destaca por incluir MTP y por perder menos en la lectura de logs condicionales (60,6% frente a 63,4% de KarLexAI), aunque pierde mucho respecto al BF16 en esa misma tarea.

## Limitaciones y advertencias
- Problema conocido y admitido por el autor: las respuestas en coreano contienen a menudo palabras chinas u otras lenguas extranjeras a mitad de frase. El BF16 original ya lo hace y la cuantizacion lo agrava (27,1% → 38,7% en el conjunto de desarrollo).
- Perdida severa en tareas de lectura de logs con varias condiciones (−18,8 pp en el desarrollo) y en ajuste de tareas en calendario (−10,9 pp). El autor recomienda explicitamente no confiar en esta build para leer tablas o registros con varias condiciones sin verificar el resultado.
- Las preguntas de tipo examen (MMLU/KMMLU) del hold-out no cubren lectura de logs condicionales, donde se observo la mayor perdida; no extrapolar el rendimiento del hold-out a esas tareas.
- Los benchmarks del autor no son un test independiente: los conjuntos de desarrollo son propios o tomados de public benchmarks y la comparacion por tarea se hizo tras ver los datos.
- La ventana de contexto no se especifica en la model card; solo se mide VRAM a 4K y 40K. No asumir un limite concreto sin verificar.
- Idiomas soportados limitados a coreano e ingles; no hay soporte documentado de castellano.
- El autor advierte que esta no es la mejor build de su tamano y recomienda revisar otras alternativas (KarLexAI, qmint) antes de elegir.
- Consumo: se han detectado perdidas de hasta 3 puntos en algunas tareas dificiles de precisar; el autor reconoce que no puede excluir diferencias de esa magnitud.
- Licencia Apache-2.0 en este artefacto; las builds comparadas no tienen licencia documentada en la informacion disponible.
- No se documenta soporte de tool calling, agentes, vision ni audio; si el caso de uso los requiere, hay que verificar antes.

## Enlaces
- Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build base (ISTA-DASLab, GSQ-RCO IQ3_XXS): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Alternativa qmint: https://huggingface.co/qmint-ai/Qwen4-35B-A3B-GGUF
- Alternativa AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Alternativa KarLexAI: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- Model card en coreano (referenciada): ./MODEL_CARD.ko.md
- Guia de ejecucion (referenciada): ./RUNNING.md
- Papers citados en tags (arXiv, sin datos adicionales en la informacion proporcionada): arxiv:2604.18556 y arxiv:2605.00649
