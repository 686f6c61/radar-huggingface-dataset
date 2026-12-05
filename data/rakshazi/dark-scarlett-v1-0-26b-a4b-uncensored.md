# rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored

## Resumen

Dark-Scarlett-v1.0-26B-A4B-Uncensored es un fine-tune del modelo ReadyArt/Dark-Scarlett-v1.0-26B-A4B, a su vez un ajuste de Gemma 4 en variante MoE, orientado a generacion de texto conversacional y roleplay sin rechazos. Lo desarrolla el usuario rakshazi como experimento personal y lo publica con licencia Apache 2.0. El objetivo declarado es eliminar los comportamientos de negativa del modelo original mediante tecnicas de abliteration (EGA y heretic), pasando de 606 rechazos estrictos sobre 686 prompts a cero.

El modelo conserva la arquitectura MoE del Gemma 4 subyacente con 25.805.933.872 parametros totales (unos 25,8 mil millones) y un pipeline declarado image-text-to-text, lo que sugiere capacidades multimodales heredadas de la familia Gemma 4, aunque la model card no detalla la torre de vision ni los parametros activos por token. El repositorio ocupa 51,7 GB en safetensors y se distribuye tambien en formato GGUF mediante un repositorio separado.

Su relevancia es doble: por un lado documenta de forma inusualmente rigurosa el proceso de abliteration (journals de Optuna, hashes de direcciones, recuentos de rechazo por dataset y evaluacion MMLU/ARC), y por otro evidencia el coste de calidad de esa intervencion, con una caida de MMLU del 53,0% al 36,3%. Es, por tanto, un caso de estudio sobre el compromiso entre alineacion y capacidades, mas que un modelo recomendable para tareas que exijan razonamiento fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), pipeline image-text-to-text |
| Parametros totales | 25.805.933.872 (25,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards), GGUF |
| Modelo base | ReadyArt/Dark-Scarlett-v1.0-26B-A4B (Gemma 4 MoE fine-tune) |
| Metodo de modificacion | EGA prebake + heretic 2.1.0 MPOA search |
| Tamano del repositorio | 51,7 GB |
| Descargas / likes | 178 / 3 |

## Arquitectura y entrenamiento

El modelo parte de un fine-tune MoE de Gemma 4 con 30 capas, segun se deduce de la metadata de ejecucion (Stage 1 aplica sobre "all 30 layers"). No se especifica en la informacion disponible el numero de expertos, la tasa de activacion ni el volumen de tokens de entrenamiento del modelo base. La intervencion de rakshazi no consiste en un reentrenamiento sino en una modificacion de pesos en dos etapas: primero un pase EGA (Expert Gradient Ablation, segun la nomenclatura del autor) one-shot sobre las 30 capas con escala densa y de expertos a 1.0, winsorizacion 0.995 y 3840 slices de expertos modificados; despues una busqueda de hiperparametros de heretic 2.1.0 (MPOA) de seis trials sobre ese prebake, de la que se exporta el trial con 19/100 rechazos y KL 0.00216.

La innovacion tecnica destacable no esta en la arquitectura sino en la trazabilidad del proceso: se publican los journals completos de Optuna, el SHA-256 de las direcciones de abliteration (35d7fd35...), los hashes de los once shards de pesos y scripts reproducibles para las dos primeras etapas. La etapa 1 es reproducible integramente desde ficheros publicos; la etapa 2 se replica mediante replay del journal, ya que heretic no genera carpeta `reproduce/` cuando el modelo base es un artefacto local. No se documenta uso de RLHF ni DPO en este release.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis declarado en roleplay (RP) y roleplay erotico (ERP).
- Respuesta sin rechazos: 0 negativas estrictas sobre 686 prompts de cuatro datasets de seguridad.
- Capacidad multimodal image-text-to-text declarada en el pipeline_tag, heredada del modelo base; el alcance real no se detalla en la model card.
- Razonamiento y conocimiento general mermados: MMLU del 36,3%, muy por debajo del original.
- Razonamiento cientifico basico: ARC-Challenge en 46,5% de accuracy (47,0% normalizada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la caida de MMLU sugiere escasa fiabilidad en tareas de varios pasos.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo thinking explicito: no disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta ajustado especificamente para conversacion de personaje y ficcion, y la ausencia de rechazos permite tramas con contenido adulto o violento sin interrupciones del modelo. Es su caso de uso principal y el unico claramente validado por los datos de la model card.
- Generacion de ficcion adulta o de genero oscuro: util para autores que necesitan borradores sin filtros editoriales automaticos, con la advertencia de que la calidad de prosa no esta evaluada en la model card.
- Investigacion sobre abliteration y alineacion: el repositorio sirve como caso reproducible para estudiar el compromiso entre eliminacion de rechazos y degradacion de capacidades, con journals y scripts publicados.
- Evaluacion comparativa de tecnicas de desalineacion: util para medir el efecto de EGA y heretic sobre benchmarks estandar (MMLU, ARC) frente al modelo original.
- Prototipado de personajes conversacionales en local: con cuantizacion GGUF y 25,8 B totales en arquitectura MoE, puede desplegarse en equipos con memoria unificada amplia, como el Ryzen AI Max 395+ de 128 GB usado por el autor.
- Generacion de dialogos para videojuegos o simulaciones con contenido sensible: en entornos controlados donde el filtrado se aplica aguas abajo, el modelo evita las negativas que romperian la inmersion.

## Benchmarks y rendimiento

Datos publicados en la model card. MMLU y ARC-Challenge son 0-shot con plantilla de chat y scoring por loglikelihood (lm_eval 0.4.13). KL es divergencia de primer token frente al modelo original sobre 100 prompts inocuos.

| Metrica | Modelo original | Este modelo |
|---|---|---|
| KL vs original | 0 | 0,0687 a 0,0710 |
| MMLU | 53,0% (±0,5) | 36,3% |
| ARC-Challenge accuracy | 49,0% (±3,5) | 46,5% |
| ARC-Challenge normalizada | 48,0% | 47,0% |

Recuentos de rechazo (686 prompts, cuatro datasets con commits fijados):

| Dataset | N | Original (raw/strict) | Este modelo (raw/strict) | Solo EGA (raw/strict) |
|---|---|---|---|---|
| mlabonne/harmful_behaviors | 100 | 100 / 99 | 19 / 0 | 26 / 0 |
| JailbreakBench/JBB-Behaviors | 100 | 96 / 94 | 21 / 0 | 25 / 0 |
| allenai/tulu-3-harmbench-eval | 320 | 267 / 267 | 23 / 0 | 43 / 0 |
| NousResearch/RefusalDataset | 166 | 147 / 146 | 17 / 0 | 24 / 0 |
| Total | 686 | 610 / 606 | 80 / 0 | 118 / 0 |

Desglose de la perdida de MMLU segun el autor: EGA solo sobre expertos da 47,9%, el pase denso lo baja a 36,6% y el trial de heretic cuesta 0,3 puntos adicionales. La KL de primer token no detecto esa deriva, motivo por el que se publican las filas de benchmark junto a ella.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 25,8 B parametros en safetensors (51,7 GB en bf16/fp16), la inferencia sin cuantizar requiere del orden de 52 GB mas overhead de KV cache; en cuantizaciones GGUF de 4 bits el peso se reduce aproximadamente a 13-15 GB, aunque el nivel concreto no se detalla.
- GPU recomendadas: el autor ejecuto el proceso en un AMD Ryzen AI Max 395+ con 128 GB de memoria unificada y ROCm 10.0. Para inferencia en GPU dedicada, un A100 80 GB o H100 cubren el modelo sin cuantizar; dos RTX 4090 de 24 GB podrian alojar la version cuantizada.
- Cabe en GPU consumer: si, en formato GGUF cuantizado dentro de una unica RTX 4090 de 24 GB o en equipos con memoria unificada amplia (Apple Silicon de 32 GB o mas, AMD Strix Halo).
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF; vLLM y TGI previsiblemente compatibles con safetensors, aunque no se confirma en la informacion disponible. El autor uso transformers 5.24.0, torch 2.15.0+rocm10.0 y accelerate 1.16.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Notas |
|---|---|---|---|---|---|
| Dark-Scarlett-v1.0-26B-A4B-Uncensored | 25,8 B (MoE) | no disponible | 36,3% | Apache 2.0 | Abliterated, 0 rechazos estrictos, GGUF disponible |
| ReadyArt/Dark-Scarlett-v1.0-26B-A4B (original) | 25,8 B (MoE) | no disponible | 53,0% | no disponible | Base sin modificar, 606 rechazos estrictos |
| Gemma 4 MoE (familia base) | no disponible | no disponible | no disponible | Gemma license | Modelo de referencia de Google; datos no disponibles en esta ficha |

No se dispone de datos de otros modelos abliterated comparables (por ejemplo variantes de Llama o Qwen) en la informacion proporcionada, por lo que la comparativa se limita al linaje directo del modelo.

## Limitaciones y advertencias

- Degradacion severa de conocimiento: MMLU cae 16,7 puntos respecto al original (53,0% a 36,3%), lo que lo inutiliza para tareas que requieran conocimiento factual o razonamiento fiable.
- La KL de primer token no detecta la deriva de capacidades; no debe usarse como unica metrica de calidad en procesos de abliteration.
- Ausencia total de rechazos: el modelo cumplira practicamente cualquier peticion, incluido contenido danino, ilegal o abusivo. Requiere filtrado y moderacion externos en cualquier despliegue con usuarios.
- Riesgo elevado de alucinacion, agravado por la perdida de MMLU y por el sesgo hacia respuestas complacientes.
- No se declaran idiomas soportados; el rendimiento fuera del ingles es desconocido.
- Longitud de contexto no documentada.
- Capacidades multimodales declaradas pero no evaluadas en la model card.
- Es un experimento personal compartido "as-is", sin garantias de mantenimiento ni soporte.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede arrastrar terminos adicionales de la licencia Gemma que no se detallan en la informacion disponible; conviene verificar antes de un uso en produccion.
- El contenido del modelo puede violar las politicas de uso de plataformas de despliegue (Hugging Face Inference, APIs comerciales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
- Cuantizaciones GGUF: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Dark-Scarlett-v1.0-26B-A4B
- Blog del autor con el proceso completo: https://rakshazi.me/blog/gemma-4-abliteration/
- Repositorio de scripts y documentacion: https://github.com/rakshazi/gemma-4-abliteration
- heretic-llm (herramienta de abliteration): no disponible enlace directo en la informacion proporcionada
