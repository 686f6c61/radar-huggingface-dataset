# QUASAR-QAT/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la colección de cuantizaciones en formato GGUF del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines y cuantizado por QUASAR-QAT. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 26.070.385.152 parámetros totales y capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite usarlo en tareas de visión y conversación multimodal.

La colección ofrece 12 tamaños de cuantización que abarcan desde 7,76 GB (IQ1_S) hasta 27,82 GB (Q8_0), todos con soporte de visión mediante proyectores multimodales separados (mmproj). El objetivo es permitir la ejecución completa en GPU —incluidas GPUs de consumo y Macs con Apple Silicon— usando cualquier build estándar de llama.cpp a partir de b12600, sin necesidad de tipos de cuantización propietarios como NVFP4.

Su relevancia actual radica en que combina un modelo MoE multimodal de 26.000 millones de parámetros con cuantizaciones que caben en GPUs de 10-32 GB, manteniendo métricas competitivas (96,8 en GSM8K con IQ3_XXS de 11,7 GB) y una divergencia KL inferior a la de otros publicadores de GGUF del mismo modelo en tamaños equivalentes. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, multimodal (visión + texto) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (K-quants e I-quants clásicos; sin NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyectores multimodales mmproj (Q8_0 y F16) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE con 26.070 millones de parámetros totales. La model card de la cuantización no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO. La model card menciona que el modelo base usa temperatura 1.0 y que el esfuerzo de razonamiento se controla mediante la plantilla de chat (nivel de esfuerzo de pensamiento de 0 a 1), lo que indica un modo de razonamiento configurable con etiquetas think.

La innovación técnica principal de esta publicación es la cuantización: todos los tensores usan tipos GGUF clásicos (K-quants e I-quants) para evitar que algún tensor caiga a CPU en builds antiguos de llama.cpp o en aplicaciones que empaquetan versiones anteriores. Según el autor, en pares de tamaño equivalente (dentro de 0,7 GB) la divergencia KL es entre un 6% y un 82% inferior a la de otros publicadores (Atomic Chat, bartowski, mudler, ISTA-DASLab, prithivMLmods, IsValorum, Lucebox, InterpreticAI, LM Studio), manteniendo la velocidad dentro del 3% respecto a los archivos de bartowski. No se dispone de información sobre el entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat.
- Procesamiento de imagen y texto (image-text-to-text) mediante proyectores mmproj (Q8_0 de 0,35 GB o F16 de 0,64 GB).
- Razonamiento con esfuerzo configurable (nivel 0-1 en la plantilla de chat, etiquetas think).
- Matemáticas: 96,4-97,3 en GSM8K en cuantizaciones de 11,7 a 21,8 GB.
- Generación de código: 93,9 en HumanEval+ y 81,0-82,5 en MBPP+ (Q5_K_M y Q6_K).
- Seguimiento de instrucciones: 91,1-91,7 en IFEval (prompt strict).
- Conocimiento y razonamiento: 82,0-82,1 en MMLU-Pro y 79,9-80,7 en GPQA-D.
- Ejecución completa en GPU en Metal (Apple Silicon), CUDA y Vulkan, y también en CPU.
- Compatible con endpoints y con el flag `--jinja` de llama-server.

## Casos de uso

- Asistente multimodal en local para Mac con Apple Silicon: con Q4_K_M (16,61 GB) o Q2_K (9,14 GB) el modelo cabe en 32 GB o 16 GB de memoria unificada respectivamente, permitiendo conversaciones con imágenes sin conexión a servicios en la nube.
- Atención al cliente con soporte de imágenes: el pipeline image-text-to-text permite que el usuario envíe capturas o fotos y el modelo responda en conversaciones multi-turno; la cuantización Q4_K_M mantiene 96,2% de coincidencia top-1 con el modelo sin cuantizar.
- Generación de código asistida en estaciones de trabajo con GPU de 24 GB: Q5_K_M (19,37 GB) o Q6_K (21,83 GB) ofrecen 93,9 en HumanEval+ y caben en RTX 3090/4090 o A6000, integrándose en flujos de autocompletado y revisión.
- Resolución de problemas matemáticos en producción: las cuantizaciones de 11,7 a 21,8 GB puntúan 96,4-97,3 en GSM8K, adecuadas para tutores automáticos o validación de ejercicios con verificación paso a paso.
- Evaluación y prototipado de agentes con razonamiento configurable: el nivel de esfuerzo de pensamiento (0-1) permite ajustar el coste de tokens de razonamiento según la tarea, útil en pipelines de multi-step reasoning.
- Despliegue en servidor con llama-server y API compatible: el flag `--jinja` y la compatibilidad con endpoints permiten exponer el modelo como servicio HTTP para aplicaciones internas, con selección de cuantización según la VRAM disponible (de 10 GB a 32 GB).
- Análisis de documentos con imágenes en entornos con GPU de consumo: IQ3_XXS (11,66 GB) cabe en GPUs de 16 GB y mantiene 93,1% de coincidencia top-1, suficiente para extracción de información de capturas y diagramas.

## Benchmarks y rendimiento

Resultados publicados en la model card (zero-shot, plantilla de chat, esfuerzo de pensamiento 0,7, hasta 8.192 tokens por pregunta, misma semilla por pregunta):

| Archivo | Tamano | GSM8K | MMLU-Pro | IFEval (prompt strict) | HumanEval+ | MBPP+ | GPQA-D (5 semillas) |
|---|---|---|---|---|---|---|---|
| Q6_K | 21,83 GB | 96,5 ± 0,5 | 82,1 ± 1,0 | 91,7 ± 1,2 | 93,9 ± 1,9 | 82,5 ± 2,0 | 79,9 ± 2,4 |
| Q5_K_M | 19,37 GB | 96,4 ± 0,5 | 82,0 ± 1,0 | 91,1 ± 1,2 | 93,9 ± 1,9 | 81,0 ± 2,0 | 80,7 ± 2,3 |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| GSM8K (IQ3_XXS, 11,66 GB) | 96,8 |
| GSM8K (Q8_0, 27,82 GB) | 96,9 |
| GSM8K (7 tamanos de 11,7 a 21,8 GB) | 96,4–97,3 |
| KLD wikitext (Q4_K_M) | 0,0079 |
| KLD chat (Q4_K_M) | 0,0201 |
| Coincidencia top-1 (Q4_K_M) | 96,2% |
| Coincidencia top-1 (Q8_0) | 97,5% |
| Decode tok/s en RTX A6000 (Q4_K_M) | 56,7 |
| Decode tok/s en RTX A6000 (Q8_0) | 50,5 |
| Decode tok/s en RTX A6000 (IQ1_S) | 62,4 |

No se han publicado resultados de benchmarks del modelo base sin cuantizar en la información disponible, ni comparativas con modelos de otros autores.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 10 GB (IQ1_S, 7,76 GB) hasta 32 GB (Q8_0, 27,82 GB). La model card indica los rangos: 10 GB GPU / 16 GB Mac para IQ1_S; 12 GB GPU / 16 GB Mac para IQ1_M, IQ2_XXS y Q2_K; 16 GB GPU / 24 GB Mac para IQ3_XXS y Q3_K_M; 20 GB GPU / 32 GB Mac para IQ4_XS, Q4_K_M y Q4_K_XL; 24 GB GPU / 32-36 GB Mac para Q5_K_M y Q6_K; 32 GB GPU / 48 GB Mac para Q8_0.
- GPU recomendadas: RTX A6000 (mediciones de velocidad publicadas: 50,5-62,7 tok/s de decodificación según cuantización); cualquier GPU con 10-32 GB de VRAM para CUDA; Apple Silicon con 16-48 GB de memoria unificada para Metal.
- Cabe en GPU de consumo: sí, desde IQ1_S (7,76 GB) en GPUs de 10 GB hasta Q8_0 (27,82 GB) en GPUs de 32 GB; Q2_K (9,14 GB) cabe en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (b12600 o superior), llama-server con `--jinja`, LM Studio (runtime b12600+), Ollama (0.40.18+), y llama.app mediante `llama serve -hf QUASAR-QAT/Inkling-2-Mini-GGUF:Q4_K_M`. Compatible con Metal, CUDA, Vulkan y CPU.
- Latencia y throughput: decodificación de 50,5 a 62,7 tok/s en RTX A6000 según el archivo (Q8_0 el más lento con 50,5; IQ1_M el más rápido con 62,7). Velocidad dentro del 3% de los archivos de bartowski en tamaños equivalentes. No se dispone de datos de latencia de prefill ni de throughput en otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada. La model card compara únicamente con otras publicaciones GGUF del mismo modelo base (Inkling 2 Mini) de otros publicadores:

| Publicador | Pares de mismo tamano | KLD inferior en QUASAR-QAT |
|---|---|---|
| Atomic Chat | 12 | 6–56% |
| bartowski | 6 | 8–56% |
| mudler | 6 | 22–66% |
| ISTA-DASLab | 4 | 13–46% |
| prithivMLmods | 4 | 26–61% |
| IsValorum | 2 | 50–65% |
| Lucebox | 2 | 60–82% |
| InterpreticAI | 1 | 56–61% |
| LM Studio | 1 | 56–61% |

La velocidad es equivalente (dentro del 3% de bartowski). No hay comparativas con modelos de otros autores (por ejemplo, otros MoE multimodales de tamaño similar) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; el modelo base tiene modo de razonamiento configurable, por lo que conviene fijar un límite de tokens de salida como sugiere la model card del modelo base.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada; no se puede confirmar el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; se debe conservar el aviso de licencia y el archivo LICENSE.
- Caveats para producción: las cuantizaciones de menor tamaño (IQ1_S a Q2_K) tienen divergencia KL notablemente mayor (0,0719-0,1199 en wikitext) y coincidencia top-1 de 86,2-89,0%, por lo que no son recomendables para tareas sensibles a la precisión; Q4_K_M o superiores mantienen coincidencia top-1 de 96,2-97,5%. El proyector de visión se descarga por separado salvo con `-hf`. Se requiere llama.cpp b12600 o superior (Ollama 0.40.18+ para el flujo de Ollama). La model card recomienda temperatura 1.0 y fijar un tope de tokens de salida.
- Los benchmarks publicados corresponden al modelo cuantizado con una configuración concreta (esfuerzo de pensamiento 0,7, hasta 8.192 tokens); el rendimiento puede variar con otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Instalador de llama.app: https://llama.app/install.sh
- Qwen4-35B-A3B GGUF (otro modelo del mismo autor): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Swift-Qwen4-35B-A3B GGUF (otro modelo del mismo autor): https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
