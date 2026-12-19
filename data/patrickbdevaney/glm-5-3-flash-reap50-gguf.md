# patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF

## Resumen

GLM-5.3-Flash-REAP50-GGUF es una redistribución cuantizada en formato GGUF del modelo multimodal GLM-5.3-Flash de zai-org, publicada por el usuario patrickbdevaney. La particularidad principal es que se ha aplicado una poda de expertos (REAP, saliency pruning) que elimina la mitad de los expertos enrutados de cada capa MoE: de 288 expertos se conservan 144, lo que reduce el modelo a aproximadamente 164.900 millones de parámetros totales frente a los 321.000 millones del modelo original.

El objetivo es doble: hacer viable la ejecución de un modelo MoE de gran tamaño en una única máquina con 128 GB de memoria unificada (por ejemplo, un Jetson AGX Thor), y ofrecer cinco niveles de cuantización GGUF (de 67,2 a 92,5 GiB) junto con un proyector de visión para entrada de imágenes. El modelo está orientado a código y matemáticas, y el propio autor advierte de un defecto conocido: bucles de repetición en prompts de conocimiento general e instrucciones, por lo que recomienda usar cuantizaciones sin podar en 2 bits para uso conversacional o multilingüe.

Es relevante ahora porque demuestra que la poda de expertos combinada con cuantización agresiva permite desplegar modelos MoE de escala fronteriza en hardware de escritorio o edge con memoria unificada, aunque con compromisos medibles en calidad. Requiere un fork específico de llama.cpp, ya que el formato de metadatos `glm5-next` no es compatible con llama.cpp estándar, LM Studio ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con poda REAP; multimodal imagen-texto (proyector de visión) |
| Parámetros totales | 164.907.253.550 (metadatos del Hub); modelo base de 321B antes de la poda |
| Parámetros activos | No disponible (no se especifica el número de parámetros activos tras la poda) |
| Longitud de contexto | 32.768 tokens (KV cache estimada para 32K); needle-in-a-haystack verificado a 2.000, 8.000 y 32.000 tokens |
| Tipos de cuantización | Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M; proyector de visión en F16 |
| Idiomas soportados | No disponible (la model card no lista idiomas; el autor recomienda cuantizaciones sin podar para uso multilingüe) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-5.3-Flash, un transformer MoE multimodal de 321.000 millones de parámetros con 288 expertos enrutados por capa MoE. Esta redistribución aplica poda de saliencia REAP (expert pruning) que reduce los expertos enrutados a 144 por capa (50% de poda), dando lugar a un modelo de 164,9 mil millones de parámetros totales. Se incluye un proyector de visión en F16 (`mmproj-GLM-5.3-Flash-REAP50-F16.gguf`, 1,1 GB) para soportar entrada de imágenes.

La poda se realizó sobre el padre en FP8, y el autor reporta una concordancia top-1 del 84,25% con el modelo sin podar sobre 241.516 tokens de validación (código 91,9%, matemáticas 92,0%, prosa general 58,0%). En generación emparejada con una build NVFP4 de la misma máscara v2, se retuvo el 94,8% de HumanEval+ (145 vs 153 de 164), pero MMLU-Pro cayó de 84 a 44 sobre 100 e IFBench de 56 a 32 sobre 100. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF/DPO. La cuantización emplea imatrix y los archivos usan metadatos `glm5-next` propios de un fork de llama.cpp.

## Capacidades

- Generación de texto y razonamiento, con rendimiento destacado en código y matemáticas según las métricas del autor.
- Capacidad multimodal imagen-texto: entrada de imágenes mediante el proyector de visión F16 (pipeline image-text-to-text).
- Soporte de contexto largo: ventana de 32.768 tokens, con needle-in-a-haystack 3/3 a 2K, 8K y 32K tokens en Q4_K_M.
- Capacidades multilingües: no disponibles de forma fiable tras la poda; el autor recomienda cuantizaciones sin podar para uso multilingüe.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Decodificación MTP (multi-token prediction): el tag `mtp` aparece en las etiquetas del repo, pero no se detallan sus características.

## Casos de uso

- Generación de código en producción: el modelo retiene el 91,9% de concordancia top-1 en código y el 94,8% de HumanEval+ frente al modelo sin podar, por lo que es adecuado para autocompletado, generación de funciones y revisión de código en pipelines de CI/CD donde se disponga de 128 GB de memoria unificada.
- Razonamiento matemático y resolución de problemas: con un 92,0% de concordancia top-1 en matemáticas y mejora de +0,8 puntos frente a cuantizaciones sin podar en estudios de bytes emparejados, encaja en tareas de cálculo simbólico, verificación de derivaciones y tutoría matemática.
- Análisis de documentos con imágenes: el proyector de visión permite procesar gráficos, diagramas y capturas junto con texto, útil para extracción de información de informes técnicos o gráficas en un flujo de trabajo local.
- Despliegue en edge con memoria unificada: los archivos IQ3_M (72,1 GB) y Q3_K_M (78,8 GB) están pensados para máquinas de 128 GB como el Jetson AGX Thor, permitiendo inferencia local sin GPU dedicada de gran VRAM.
- Procesamiento de contexto largo: con 32K tokens verificados en needle-in-a-haystack, sirve para resumir o consultar documentos extensos, contratos o bases de código en una sola pasada.
- Investigación sobre poda de expertos: el repo y su estudio de bytes emparejados permiten reproducir y comparar estrategias de poda REAP frente a cuantización agresiva en modelos MoE.
- Evaluación de cuantizaciones GGUF: los cinco niveles publicados permiten medir el compromiso entre tamaño (67,2 a 92,5 GiB), velocidad de decodificación y calidad en hardware concreto.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| Concordancia top-1 con modelo sin podar | 0,8425 global | Padre FP8, 241.516 tokens de validación |
| Concordancia top-1 en código | 0,919 | Mismo conjunto |
| Concordancia top-1 en matemáticas | 0,920 | Mismo conjunto |
| Concordancia top-1 en prosa general | 0,580 | Mismo conjunto |
| HumanEval+ (generación emparejada) | 145 de 164 (94,8% retenido) | Build NVFP4 de la máscara v2 vs modelo sin podar |
| MMLU-Pro | 44 de 100 | Build NVFP4 vs 84 del modelo sin podar |
| IFBench | 32 de 100 | Build NVFP4 vs 56 del modelo sin podar |
| Needle-in-a-haystack (Q4_K_M) | 3/3 a 2K, 8K y 32K tokens | Medición propia del autor |
| Decodificación en Jetson AGX Thor (IQ3_M) | 2,99 tok/s (`-ngl 24`), 3,79 tok/s (`-ngl 36`) | Medición propia del autor |

Nota: los archivos GGUF no han sido evaluados con el mismo protocolo de concordancia top-1; las cifras de HumanEval+, MMLU-Pro e IFBench corresponden a una build NVFP4 de la misma máscara, no a los GGUF publicados.

## Requisitos de hardware

- VRAM/RAM estimada: entre ~76 GB (IQ3_M) y ~104 GB (Q4_K_M) de RAM+VRAM combinadas, según el autor (estimaciones no medidas: tamaño de archivo + mmproj + ~3 GB de KV cache a 32K).
- GPU recomendadas: el autor ha probado en Jetson AGX Thor de 128 GB de memoria unificada; existen recetas investigadas (no probadas) para DGX Spark, RTX 50/40/30, multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni similares; requiere al menos ~76 GB de memoria combinada, lo que apunta a máquinas con memoria unificada de 128 GB o configuraciones multi-GPU.
- Opciones de despliegue: exclusivamente el fork de llama.cpp del autor (rama `glm5-next-reap50-gguf-v1`), con `llama-mtmd-cli`; llama.cpp estándar, LM Studio y Ollama no se espera que carguen estos archivos (conclusión basada en lectura del código fuente, no en pruebas). `llama-server` no ha sido probado.
- Latencia y throughput: 2,99 tok/s con `-ngl 24` y 3,79 tok/s con `-ngl 36` en Jetson AGX Thor con IQ3_M; Q4_K_M solo decodifica en CPU (`-ngl 99` agotó la memoria en Thor).
- Requiere pasar dos flags `--override-kv` para los tokens de parada (`eot_token_id=154827`, `eom_token_id=154829`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-REAP50-GGUF (este) | 164,9B (321B podado al 50%) | 32K | Top-1 84,25%; HumanEval+ 94,8% retenido; MMLU-Pro 44/100 | MIT | Requiere fork de llama.cpp |
| Unsloth GLM-5.3-Flash UD-Q2_K_XL | 321B (sin podar) | No disponible | Top-1 87,25%; general 83,1; multilingüe 83,7 | No disponible | llama.cpp estándar, 101 GiB |
| Unsloth GLM-5.3-Flash UD-IQ2_XXS | 321B (sin podar) | No disponible | Top-1 86,05%; general 81,1; multilingüe 82,5 | No disponible | llama.cpp estándar |
| GLM-5.3-Flash REAP-216 (25% podado) | No disponible | No disponible | Top-1 85,44%; general 79,2; multilingüe 77,3; matemáticas +0,8 y finanzas +1,1 frente a sin podar | No disponible | 102,2 GiB |

Según el estudio de bytes emparejados del autor, las cuantizaciones sin podar de Unsloth superan a la versión podada al 50% en texto general y multilingüe, mientras que la podada solo lidera de forma significativa en matemáticas y finanzas.

## Limitaciones y advertencias

- Defecto conocido: bucles de repetición en prompts de conocimiento general e instrucciones; la build NVFP4 de la misma máscara alcanzó el límite de tokens en el 44-72% de los prompts de conocimiento general e instrucción. El autor espera el mismo comportamiento en estos GGUF, aunque no lo ha medido. Es imprescindible fijar un límite de tokens.
- Caída notable en MMLU-Pro (44 vs 84) e IFBench (32 vs 56) frente al modelo sin podar, lo que limita su uso en tareas de instrucción y conocimiento general.
- Concordancia top-1 en prosa general de solo 0,580, muy inferior a la de código (0,919) y matemáticas (0,920).
- Multilingüe degradado: el autor recomienda cuantizaciones sin podar para uso multilingüe.
- Compatibilidad restringida: requiere un fork específico de llama.cpp; llama.cpp estándar, LM Studio y Ollama no se espera que funcionen. `llama-server` no ha sido probado.
- Las cifras de RAM+VRAM son estimaciones no medidas; el tamaño de 32K de contexto asume ~3 GB de KV cache.
- Licencia MIT: permite uso comercial, pero el modelo base y los archivos derivados deben verificarse contra las condiciones del modelo original de zai-org.
- Riesgo de alucinación no cuantificado en la información disponible; el comportamiento de bucle agrava el riesgo en producción.
- Los archivos GGUF no han sido evaluados con el protocolo de concordancia top-1 aplicado al padre FP8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp (rama `glm5-next-reap50-gguf-v1`)
- Recetas de portabilidad: https://github.com/patrickbdevaney/glm-5.3-reap/tree/main/PORTING
- Estudio de bytes emparejados: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-prune-vs-quant-matched-bytes
- Cuantizaciones sin podar de Unsloth: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Modelo relacionado del autor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Paper referenciado en etiquetas: arxiv:2510.13999
