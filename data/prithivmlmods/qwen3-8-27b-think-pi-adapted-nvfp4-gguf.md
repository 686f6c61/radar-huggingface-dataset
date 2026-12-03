# prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4-GGUF

## Resumen

Qwen3.8-27B-think-pi-adapted-NVFP4-GGUF es una compilación cuantizada en NVFP4 del checkpoint Qwen3.8-27B-think-pi-adapted, publicado por el usuario prithivMLmods. El modelo original se construye fusionando el adaptador LoRA `harness-hub/Qwen3.8-27B-think-pi-adapted` sobre `Qwen/Qwen3.8-27B`, y está orientado a tareas de ingeniería de software y operación de terminal como columna vertebral del agente de programación pi. El adaptador se entrenó con aprendizaje por refuerzo AsyncGRPO en entornos Harbor/OpenEnv.

La relevancia de esta ficha concreta está en la cuantización: se ha aplicado NVIDIA Model Optimizer PTQ con el preset `mlp_only`, 512 muestras de calibración de `mlabonne/open-perfectblend`, longitud de secuencia 2048 y semilla 42, excluyendo de la cuantización `lm_head`, los componentes visuales, los tensores MTP y la atención lineal, que se conservan en BF16. El resultado es un GGUF de 30,1 GB que aprovecha los Tensor Cores FP4 nativos de las GPU Blackwell (RTX PRO 6000, RTX 50-series, B200, B300) y que incluye decodificación especulativa MTP integrada en los propios pesos.

El modelo es multimodal (pipeline image-text-to-text), con 27.320.698.240 parámetros reales, licencia Apache 2.0 e idioma declarado inglés. Su interés práctico reside en desplegar un agente de código de 27B con capacidades de razonamiento y visión en hardware Blackwell con un consumo de VRAM medido de 27,77 GiB, manteniendo velocidades de generación de 85,80 tokens/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MTP (Multi-Token Prediction) y atención lineal; detalles completos de capas no disponibles |
| Parametros totales | 27.320.698.240 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la prueba publicada; contexto máximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (preset `mlp_only`, PTQ con NVIDIA Model Optimizer); mmproj en BF16; MTP, lm_head, visión y atención lineal en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo principal NVFP4 de 30,1 GB + mmproj-bf16 de 931 MB); también existen variantes BF16 Transformers, NVFP4 ModelOpt y GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer multimodal con capacidad de procesamiento de imagen y texto, al que se le ha incorporado un adaptador LoRA entrenado mediante AsyncGRPO (variante asíncrona de Group Relative Policy Optimization) sobre entornos Harbor/OpenEnv. Los datasets citados en la model card son `harness-hub/scale800-harbor`, `harness-hub/harness-adapters`, `harness-hub/termgrade-train-harbor` y `ai-and/termgrade-environments`, orientados a tareas de terminal y evaluación de código. El adaptador se fusionó en los pesos base para producir el checkpoint standalone `Qwen3.8-27B-think-pi-adapted`, que actúa como backbone del agente pi.

La innovación técnica principal de esta compilación es la cuantización NVFP4 con exclusión selectiva de módulos sensibles: `lm_head`, torre visual, cabezas MTP y atención lineal permanecen en BF16, mientras el resto de capas MLP se comprime a FP4. Además, el GGUF integra MTP con decodificación especulativa nativa (`--spec-type draft-mtp`, `draft_n_max=2`), lo que evita necesitar un modelo borrador separado y acelera la inferencia local. La calibración PTQ se realizó con 512 muestras de `mlabonne/open-perfectblend` a longitud 2048.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (`--reasoning on`).
- Codificación y resolución de tareas de ingeniería de software: el adaptador reporta 76,5% en SWE-bench Pro (Hard 51) y 57,5% en Terminal-Bench 2.1.
- Operación de terminal y ejecución de comandos en entornos tipo Harbor/OpenEnv.
- Comprensión de imagen y vídeo mediante el proyector multimodal mmproj-bf16.
- Soporte de agentes y razonamiento multi-paso (entrenado con GRPO/AsyncGRPO para tareas de agente).
- Decodificación especulativa MTP integrada en los pesos para acelerar la generación.
- Capacidades multilingües limitadas: solo inglés declarado.
- Compatible con tool calling y function calling por herencia de la familia Qwen3, aunque no se detalla explícitamente en la model card.

## Casos de uso

- Agente de programación autónomo: el modelo puede resolver issues de repositorios y generar parches verificables, apoyándose en su entrenamiento específico con SWE-bench Pro y en el modo thinking para descomponer el problema en pasos.
- Automatización de terminal y DevOps: ejecuta secuencias de comandos, interpreta salidas y corrige errores en entornos Harbor/OpenEnv, adecuado por su entrenamiento en Terminal-Bench.
- Asistente de código en IDE con contexto largo: con 16.384 tokens de contexto puede mantener conversaciones multi-turno sobre fragmentos de código extensos y documentación asociada.
- Revisión de código asistida por visión: gracias al proyector multimodal puede analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces para diagnosticar problemas.
- Generación de tests y documentación técnica: el modo thinking permite razonar sobre casos límite antes de emitir el código de prueba.
- Despliegue local en estaciones de trabajo Blackwell: con 27,77 GiB de VRAM pico cabe en una RTX PRO 6000 de 96 GB y permite inferencia privada sin depender de la nube.
- Pipelines de CI/CD con verificación automática: integrable vía llama.cpp para ejecutar comprobaciones de código y generar informes en formato estructurado.

## Benchmarks y rendimiento

Resultados reportados por el autor del adaptador original (no reevaluados en esta compilación NVFP4):

| Benchmark | Resultado | Notas |
|---|---|---|
| SWE-bench Pro (Hard 51) | 76,5% | Medido en Qwen3.8-27B-think-pi-adapted, no en NVFP4 |
| Terminal-Bench 2.1 | 57,5% | Medido en Qwen3.8-27B-think-pi-adapted, no en NVFP4 |

Rendimiento de inferencia medido en esta compilación (RTX PRO 6000 Blackwell Server Edition, 96 GB VRAM, llama-cli, Flash Attention on, KV cache q8_0, MTP con draft_n_max=2, contexto 16.384, 5 ejecuciones):

| Métrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 176,54 tokens/s |
| Velocidad media de generación | 85,80 tokens/s |
| Tiempo total de pared | 75,8 s |
| VRAM pico | 27,77 GiB |
| Utilización GPU pico | 98% |
| Capas offloaded | 99 (`-ngl 99`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 27,77 GiB pico medidos con contexto de 16.384, KV cache q8_0 y 99 capas offloaded.
- GPU recomendadas: NVIDIA Blackwell con soporte FP4 nativo, como RTX PRO 6000 (96 GB), B200, B300 y RTX 50-series.
- En GPU consumer: viable en RTX 50-series con VRAM suficiente (el archivo pesa 30,1 GB más 931 MB del proyector); no es compatible de forma óptima con arquitecturas anteriores sin soporte FP4.
- Opciones de despliegue: llama.cpp / llama-cli (probado), llama-cpp con servidor, text-generation-inference y transformers (variantes BF16 y NVFP4 ModelOpt disponibles).
- Latencia y throughput: 85,80 tokens/s de generación y 176,54 tokens/s de prompt processing en la configuración probada; el rendimiento variará según prompt, build y ajustes de runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted-NVFP4-GGUF | 27,3B | 16.384 (probado) | Apache 2.0 | GGUF NVFP4 | Especializado en agentes de código y terminal, multimodal |
| Qwen3.8-27B-think-pi-adapted (BF16) | 27,3B | no disponible | Apache 2.0 | safetensors | Checkpoint original sin cuantizar, referencia de calidad |
| Qwen3.8-27B-think-pi-adapted-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Misma base en cuantización GGUF estándar, sin requisito Blackwell |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (SWE-bench Pro, Terminal-Bench 2.1) se midieron en el adaptador original y no se han reevaluado en esta compilación NVFP4; la cuantización puede degradar ligeramente el rendimiento.
- Solo se declara soporte de inglés; el rendimiento en castellano no está garantizado.
- La cuantización NVFP4 requiere hardware Blackwell para aprovechar los Tensor Cores FP4; en otras GPU el rendimiento puede ser inferior o la compatibilidad limitada.
- Riesgo de alucinación inherente a modelos de 27B en tareas de código; conviene validar los parches generados con tests automatizados.
- El modo thinking incrementa el consumo de tokens y la latencia; debe gestionarse en producción.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.8-27B puede tener términos adicionales que conviene revisar antes de uso comercial.
- El repositorio tiene pocas descargas (727) y un solo like, lo que sugiere validación comunitaria limitada.
- El contexto probado es de 16.384 tokens; no se especifica el máximo nativo, por lo que contextos mayores no están verificados en esta compilación.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4-GGUF
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Variante BF16: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-bf16
- Variante NVFP4 ModelOpt: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-NVFP4
- Variante GGUF: https://huggingface.co/prithivMLmods/Qwen3.8-27B-think-pi-adapted-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Log de pruebas NVFP4: https://huggingface.co/buckets/prithivMLmods/qwen3-8-27b-think-pi-adapted-nvfp4-12-02-2026/tree/session_20261202_020934_IST
