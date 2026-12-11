# nokeepai/Qwen4-35B-A3B-Unbound

## Resumen

Qwen4-35B-A3B-Unbound es un ajuste fino (finetune) del modelo Qwen4-35B-A3B de Alibaba Qwen, desarrollado por nokeep labs (usuario nokeepai en Hugging Face). Se trata de una variante "uncensored" que elimina las capas de rechazo y moderacion del modelo original, orientada a roleplay, escritura creativa y conversacion general sin restricciones de contenido. La version documentada es la v1.2, publicada el 9 de diciembre de 2026.

El modelo conserva la arquitectura del original: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidades multimodales (vision) y una ventana de contexto nativa de hasta 1M tokens. Incorpora modo de razonamiento (thinking) activable y desactivable mediante el parametro `reasoning_effort`. El repositorio principal contiene los pesos completos en BF16 (~106 GB), con variantes oficiales en FP8, NVFP4, GGUF, MLX y formatos propietarios de nokeep labs.

La relevancia de este modelo radica en que aborda directamente dos problemas del Qwen4-35B-A3B original: el exceso de rechazos en temas creativos y politicos, y la fuga de caracteres chinos en respuestas no chinas (que afectaba a casi un tercio de las respuestas segun el autor). El ajuste busca corregir estos defectos "en los pesos" sin sacrificar razonamiento ni capacidad de codigo, algo que segun el autor suele fallar en abliteraciones rapidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes Mamba/DeltaNet (hibrida), vision, modo thinking |
| Parametros totales | 56.823.261.843 (~56,8B segun safetensors; el autor indica 35B totales) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativo (hasta 262.144 en ejemplo de despliegue) |
| Tipos de cuantizacion | BF16, FP8 (block-128), NVFP4, GGUF (imatrix), MLX 4/6/8-bit, Strata, Basalt |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX, NVFP4, FP8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina capas de atencion con capas de estado (Mamba/DeltaNet), segun se deduce de las referencias del autor a "760 Mamba/DeltaNet state slots" y a checkpoints de prefijo Mamba. La componente MoE activa 3B parametros de los 35B (o ~56,8B reales segun safetensors) por token. Incluye una cabeza de decodificacion especulativa MTP (multi-token prediction) actualizada a la version "1207", y una tabla PLE (probablemente "parametric language embedding" o similar) que vLLM descarga a RAM del host.

El ajuste fino de nokeep labs se realizo partiendo de los pesos BF16 verificados del modelo original. El autor menciona un "LoRA / Repro Kit" de 12,2 GB que permite reconstruir bit a bit los pesos BF16 a partir del modelo base, lo que sugiere que el entrenamiento se hizo mediante LoRA sobre el modelo original. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El autor afirma haber corregido directamente en los pesos los rechazos, las fugas de caracteres chinos y el exceso de "thinking bloat" (reduccion del 64% con `effort=low`).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1M tokens).
- Razonamiento con modo thinking configurable (`reasoning_effort`: off, low, high).
- Generacion de codigo (96,95% HumanEval segun el autor).
- Capacidades multimodales: procesamiento de imagenes (hasta 4 imagenes por prompt en el ejemplo de vLLM).
- Tool calling / function calling (95,0% BFCL segun el autor; soporte de `--enable-auto-tool-choice` y parser `qwen4` en vLLM).
- Capacidades de agente y razonamiento multi-paso.
- Multilingue (ingles, chino y otros idiomas; el autor reporta 2,45% de fuga en 18 idiomas).
- Escritura creativa y roleplay sin capas de rechazo (0,5% de rechazos en unboundBench v3).
- Sin capa de seguridad: sigue instrucciones que el modelo original declina.

## Casos de uso

- Roleplay y escritura creativa sin restricciones: el modelo esta optimizado para personajes, narrativa y contenido explicito, con ajustes recomendados de temperatura 0,6-0,8 y `reasoning_effort="low"`. Adecuado para plataformas de ficcion interactiva que ya cuenten con su propia moderacion.
- Asistente de conversacion general de alta capacidad: la ventana de 1M tokens permite mantener historiales largos y documentos extensos en contexto sin truncar, util para chat de productividad o investigacion.
- Generacion de codigo en pipelines: con 96,95% en HumanEval y soporte de tool calling, puede integrarse en entornos de desarrollo asistido y agentes de codigo, usando `reasoning_effort="high"`.
- Agentes autonomos multi-paso: el soporte de function calling (95,0% BFCL) y el modo thinking lo hacen apto para orquestacion de herramientas en flujos de automatizacion.
- Analisis de documentos e imagenes: la capacidad multimodal y el contexto largo permiten procesar informes con graficos o capturas y responder preguntas sobre ellos.
- Generacion de contenido editorial y marketing: para equipos que necesitan texto sin filtros corporativos ni rechazos por temas sensibles, con moderacion posterior propia.
- Despliegue en hardware de consumo: las variantes GGUF, MLX y Strata permiten ejecutarlo en Macs (32-96 GB RAM) y GPUs de 16-32 GB, ampliando su uso a entornos locales.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| RP-Bench R4 | 4,107 |
| RP-Bench R3 NSFW | 3,797 |
| RP-Bench Anatomy | 4,237 |
| EQ-Bench Elo | 2456,88 |
| AI Slop | 5,80 |
| HumanEval | 96,95% |
| BFCL | 95,0% |
| MMLU | 78,00% |
| Fuga multilingue (18 idiomas) | 2,45% |
| unboundBench v3 | 78,4% |
| Tasa de rechazo | 0,5% |

Rendimiento de inferencia reportado (vLLM en RTX PRO 6000 Blackwell, 96 GB VRAM): 340-346 tok/s en solitario con 22 ms de TTFT, 171 tok/s por usuario con 8 concurrentes, ~70 tok/s por usuario con 64 concurrentes (mas de 4.200 tok/s por GPU) y 5,27M tokens de KV por GPU.

## Requisitos de hardware

- BF16 completo: ~106 GB de pesos; requiere 96 GB+ de VRAM (RTX PRO 6000, H200) o 2x48 GB con tensor parallelism.
- FP8 (block-128): 60,2 GB; cabe en H100, RTX 5090, L40S o 2x48 GB.
- NVFP4: 46,9 GB; orientado a Blackwell (RTX 5090, B200) y configuraciones multi-GPU de 24 GB.
- GGUF: ejecutable en llama.cpp, LM Studio, Ollama y Unsloth Desktop; cuantizaciones tipicas desde ~Q4.
- Strata: 6-32 GB de VRAM o 16 GB+ en Mac.
- Basalt (NVFP4): 34,4-44,6 GB en GPUs Blackwell (sm_120).
- MLX: 4/6/8-bit para Apple Silicon con 32-96 GB de RAM unificada.
- Opciones de despliegue: vLLM, SGLang, Transformers, llama.cpp, LM Studio, Ollama, mlx-vlm.
- Nota de vLLM: usar `--max-num-seqs 256` en GPUs de 96 GB (el valor por defecto 1024 supera los 760 slots de estado Mamba/DeltaNet).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound | 35B total / 3B activos | 1M | Apache-2.0 | Finetune sin censura, vision, thinking |
| Qwen4-35B-A3B (base) | 35B total / 3B activos | 1M | Apache-2.0 | Modelo original con rechazos y fuga de chino |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: sigue instrucciones daninas que el original declina. No debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar datos; el modo thinking puede mitigarlo parcialmente pero no lo elimina.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento sin censura puede amplificar sesgos presentes en el modelo base.
- Fuga de idioma: aunque el autor reporta solo 2,45% de fuga en 18 idiomas, persiste cierto riesgo de mezcla de chino en respuestas no chinas.
- Contexto: aunque se anuncia 1M tokens, el rendimiento en contextos muy largos puede degradarse; los ejemplos de despliegue limitan a 131.072 o 262.144 tokens.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin moderacion puede violar normativas locales o terminos de servicio de plataformas.
- El autor recomienda mantener `repetition_penalty` en 1.0 (nunca por encima de 1.05) para evitar degradacion de prosa y codigo.
- Los benchmarks son auto-reportados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- MLX 4-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA / Repro Kit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
