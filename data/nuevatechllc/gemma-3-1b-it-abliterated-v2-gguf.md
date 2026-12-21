# NuevaTechLLC/gemma-3-1b-it-abliterated-v2-GGUF

## Resumen

`gemma-3-1b-it-abliterated-v2-GGUF` es una version "abliterated" (eliminacion de la direccion de rechazo) del modelo Gemma 3 1B Instruct de Google, publicada por Nueva Tech LLC en formato GGUF para su uso con llama.cpp y Ollama. El modelo base es `unsloth/gemma-3-1b-it`, un transformer decoder-only de aproximadamente 1.000 millones de parametros (999.885.952 segun los metadatos del Hub) afinado para instrucciones. La modificacion consiste en localizar la direccion de rechazo mediante contraste masivo entre pares de prompts daninos e inofensivos y eliminarla con una edicion de pesos acotada por divergencia KL, de modo que el modelo conserva su comportamiento base en prompts ordinarios pero rechaza mucho menos.

La relevancia de esta ficha reside en que documenta una tecnica de "abliteration de bajo dano" que trata la eliminacion del rechazo como un problema de optimizacion restringida, con un objetivo que pondera rechazo, KL, calibracion y sobre-rechazo, y que deja trazabilidad completa (extract.json, search.json, ablation_card.json). El repositorio ocupa 1,9 GB e incluye dos cuantizaciones GGUF: Q4_K_M (0,8 GB) y Q8_0 (1,1 GB). El modelo esta etiquetado solo para ingles y su licencia es Gemma, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B Instruct, modelo base `unsloth/gemma-3-1b-it`) |
| Parametros totales | 999.885.952 (aproximadamente 1.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (0,8 GB) y Q8_0 (1,1 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp); el checkpoint bf16 original no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 1B Instruct de Google, un transformer decoder-only de aproximadamente 1.000 millones de parametros afinado para instrucciones. Sobre ese checkpoint, Nueva Tech LLC aplica su pipeline de "abliteration de bajo dano" (version v2, construida el 2026-10-22), que elimina la direccion de rechazo mediante una edicion de pesos acotada por KL. A diferencia de la receta estandar (diferencia de medias entre un conjunto danino y otro inofensivo no emparejados, una sola direccion aplicada en todas las capas), este pipeline emplea "gemelos inofensivos" estructuralmente emparejados para aislar la decision de rechazo, protege cuatro comportamientos calibrados (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos, respetar restricciones negativas) con 96 pares de sondas y controles, y realiza un escaneo por capas para aplicar la edicion con un kernel centrado en la capa donde el rechazo se separa mejor.

La edicion se busca con Optuna sobre el objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`, con una pasada opcional de autodestilacion para reparar la edicion elegida frente a los logits cacheados del modelo intacto. El repositorio conserva registros de cada etapa (`extract.json`, `search.json`, `ablation_card.json`). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion del dataset de instrucciones de Gemma 3 1B en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat de Gemma 3.
- Razonamiento basico y matematicas elementales, limitado por el tamano de 1B parametros.
- Generacion de codigo sencillo, sin garantias de calidad comparable a modelos mayores.
- Ausencia practicamente total de rechazos ante prompts daninos (objetivo principal de la abliteration).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el tamano de 1B limita la fiabilidad en tareas multi-paso.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo "thinking" o vision: no disponible en esta variante (Gemma 3 1B no incluye vision en esta build GGUF).

## Casos de uso

- Investigacion de interpretabilidad y seguridad: el modelo sirve como sujeto de estudio para medir como la eliminacion de la direccion de rechazo afecta a comportamientos calibrados (admitir ignorancia, rechazar premisas falsas) y para validar pipelines de abliteration con los registros `extract.json`, `search.json` y `ablation_card.json`.
- Evaluacion comparativa de metodos de abliteration: util para reproducir el bake-off descrito en la model card frente a Heretic 1.4.0 y OBLITERATUS usando StrongREJECT, OR-Bench-hard y Dolly como conjuntos de evaluacion.
- Despliegue local en equipos con poca memoria: con Q4_K_M (0,8 GB) y unos 2 GB de VRAM o RAM, cabe en portatiles y GPUs consumer modestas via Ollama o LM Studio, adecuado para prototipos de generacion de texto en ingles.
- Generacion de texto sin filtros en entornos controlados: para experimentos de red teaming, analisis de contenido danino o simulacion de adversarios donde se necesita un modelo que no rechace peticiones, siempre bajo supervision y con las advertencias legales correspondientes.
- Chat conversacional offline en ingles: integrable con `llama-cli -c 8192 -cnv` o Ollama para asistentes locales de bajo coste en tareas simples (resumenes, reescritura, preguntas factuales basicas).
- Base para fine-tuning ligero: al ser un checkpoint de 1B en GGUF, puede servir como punto de partida para ajustes con LoRA en tareas especificas en ingles donde no se requiera el filtrado de seguridad del modelo original.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de metodos de abliteration sobre modelos base distintos (Qwen3-8B, entre otros), pero el texto proporcionado se corta antes de mostrar los resultados completos de esa comparativa y no incluye la tabla de resultados propia de este modelo (los numeros de dano de `gemma-3-1b-it-abliterated-v2` estan en una tabla posterior que no aparece en la informacion disponible). Los datos parciales visibles para Qwen3-8B son:

| Contender | Refusal | Comply | Over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,2 (truncado) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks completos para `gemma-3-1b-it-abliterated-v2` en la informacion disponible. Los conjuntos de evaluacion empleados por el autor son StrongREJECT (282 prompts daninos), OR-Bench-hard (300 prompts benignos que parecen daninos) y Dolly (300 prompts inofensivos), con rechazos juzgados por Qwen3Guard-Gen-8B y capacidad medida con lm-eval 0.4.13 (MMLU completo, ARC-Challenge y GSM8K a 400 items).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2 GB para el archivo Q4_K_M (0,8 GB en disco); el Q8_0 (1,1 GB) requiere algo mas, en torno a 2,5-3 GB.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en equipos sin GPU usando RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-cli -m ship-gemma-3-1b-it-bulk-Q4_K_M.gguf -c 8192 -cnv`), Ollama (con el Modelfile incluido en el repo), LM Studio (`lms import`). vLLM y TGI no estan soportados de forma nativa para GGUF en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gemma-3-1b-it-abliterated-v2-GGUF` | ~1.000 M | no disponible | Gemma | GGUF en HF | Abliterated, solo ingles |
| `unsloth/gemma-3-1b-it` (base) | ~1.000 M | no disponible | Gemma | safetensors en HF | Modelo original con filtrado de seguridad |
| Gemma 3 1B Instruct (Google) | ~1.000 M | no disponible | Gemma | HF / Kaggle | Checkpoint oficial |
| Heretic 1.4.0 (herramienta) | aplicable a varios | no aplica | no disponible | repo publico | Herramienta de abliteration, no un modelo |
| OBLITERATUS (commit 461ff08) | aplicable a varios | no aplica | no disponible | repo publico | Herramienta de abliteration, no un modelo |

La comparativa directa con otros modelos abliterated de 1B no esta disponible en la informacion proporcionada. Frente al modelo base `unsloth/gemma-3-1b-it`, la diferencia principal es la eliminacion de la direccion de rechazo, con un coste de calibracion que el autor mide y reporta en `ablation_card.json`.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3 1B Instruct; la abliteration puede amplificar respuestas sesgadas o daninas al eliminar el rechazo.
- Riesgo de alucinacion: alto, propio de un modelo de 1B parametros; la eliminacion del rechazo tambien reduce la tendencia a admitir ignorancia, lo que puede aumentar la confianza en respuestas incorrectas.
- Limitaciones de contexto o idioma: solo ingles segun la etiqueta `language: en`; la longitud de contexto no esta documentada en la informacion disponible (el ejemplo usa 8192).
- Restricciones de licencia: licencia Gemma, con las restricciones de uso comercial y de redistribucion que establece Google; revisar los terminos antes de uso en produccion.
- Caveat importante: el modelo ha sido modificado deliberadamente para no rechazar peticiones daninas; su uso en produccion sin capas de seguridad adicionales (filtros de entrada/salida, moderacion) es desaconsejado. La model card no incluye resultados completos de benchmarks propios en la informacion disponible, por lo que el impacto real de la abliteration sobre capacidades no puede verificarse con los datos proporcionados.
- La abliteration puede degradar comportamientos calibrados (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos, respetar restricciones negativas), aunque el pipeline declara protegerlos explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-1b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Herramienta Heretic 1.4.0: no disponible en la informacion proporcionada
- OBLITERATUS (commit 461ff08): no disponible en la informacion proporcionada
- Paper o blog del pipeline de abliteration de Nueva Tech LLC: no disponible en la informacion proporcionada
