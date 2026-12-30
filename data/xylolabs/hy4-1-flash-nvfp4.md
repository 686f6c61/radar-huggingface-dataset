# Xylolabs/Hy4.1-flash-NVFP4

## Resumen

Hy4.1-flash-NVFP4 es una cuantización en NVFP4 (4 bits, formato de coma flotante de NVIDIA) del modelo multimodal Hy4.1-flash de Tencent, realizada por Xylolabs. El modelo base es un MoE de 220 000 millones de parámetros totales (de los cuales 64 000 millones corresponden a tablas Engram) con 12 000 millones de parámetros activos por token, ventana de contexto de hasta 1 200 000 tokens y entrada nativa de texto e imagen. Esta versión cuantizada reduce el peso de los checkpoints a 164,9 GB y está pensada para servirse en vLLM con aceleración Blackwell/Hopper (FP4 nativo).

Su relevancia ahora es práctica: permite desplegar un modelo multimodal de clase 200B+ de una sola GPU H200 (94,1 GiB de VRAM más 64,7 GB de memoria principal para las tablas Engram), algo imposible con el checkpoint BF16 original. La cuantización se ha validado con divergencia KL frente al modelo BF16 (0,0179 en respuestas propias y 97,3 % de coincidencia top-1), lo que da una referencia objetiva de la pérdida de fidelidad.

Este lanzamiento corresponde a un modelo derivado y cuantizado, no al modelo original; todos los datos de arquitectura y capacidades provienen de la model card de Tencent/Hy4.1-flash que reproduce el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal: backbone de 42 capas (1 capa densa feed-forward + 41 capas MoE) con Identity Hyper-Connections (iHC) y codificador visual adaptado de SigLIP2-So400m |
| Parametros totales | 220B en el modelo base (155.914.313.789 parámetros reportados en los metadatos del Hub para el checkpoint cuantizado); 64B corresponden a tablas Engram |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens en el modelo base; la configuración de ejemplo en vLLM usa `--max-model-len 131072` |
| Tipos de cuantizacion | NVFP4 (esta versión); el autor ofrece además INT4, GGUF (IQ3_XXS, IQ3_S), MLX, EXL3, Sushi, Basalt y Strata |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | safetensors (NVFP4, librería vLLM) |
| Tamano del repositorio | 165,0 GB |
| Tipo de pipeline | image-text-to-text |
| Modelo base | tencent/Hy4.1-flash |

## Arquitectura y entrenamiento

El backbone lingüístico tiene 42 capas: una capa densa feed-forward seguida de 41 capas MoE, lo que explica la relación entre 220B totales y 12B activos por token. Las capas incorporan Identity Hyper-Connections (iHC) para el flujo de información entre capas. De los parámetros totales, 64B pertenecen a tablas Engram, que en la configuración de despliegue del autor se alojan en memoria principal (64,7 GB) y no en la GPU. El modelo es nativamente multimodal: acepta texto e imagen y genera texto, mediante un codificador visual adaptado de SigLIP2-So400m.

La cuantización NVFP4 fue generada con ModelOpt y requiere un build concreto de vLLM (commit `a8a0566`; la release 0.35.0 no carga el modelo). Se documenta además soporte de decodificación especulativa con el método `dfly` y 7 tokens especulativos, que eleva un único request de 102 a 141 tokens por segundo. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking, desactivable mediante `reasoning_effort: "no_think"` en el request.
- Comprensión de imágenes (image-text-to-text) con generación de respuestas en lenguaje natural.
- Soporte de tool calling y function calling, con parser `hy_v4` para herramientas y razonamiento y `--enable-auto-tool-choice` en vLLM.
- Uso orientado a agentes, incluyendo "computer use" (el modelo base lo destaca en sus mejoras clave) y razonamiento multi-paso.
- Desarrollo frontend, señalado como una de las mejoras clave del modelo base.
- Capacidades multilingües limitadas a inglés y chino.
- Ventana de contexto de hasta 1M tokens en el modelo base (131 072 tokens en la configuración de ejemplo de esta cuantización).
- Tablas Engram de 64B parámetros para memoria/recuperación de conocimiento declarativa.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo puede gestionar conversaciones multi-turno con capturas, documentos escaneados o fotos del usuario como entrada, y mantener contexto largo gracias a la ventana de 131 072 tokens en la configuración de despliegue recomendada (hasta 1M en el base).
- Agentes de computer use: con tool calling y parser `hy_v4`, el modelo puede encadenar acciones sobre interfaces y sistemas externos, útil en automatización de flujos de oficina descritos por el modelo base como "everyday knowledge work".
- Asistente de desarrollo frontend: el modelo base cita mejoras específicas en desarrollo frontend, por lo que se puede integrar en un servidor vLLM compatible con OpenAI para generar y revisar componentes e interfaces.
- Análisis de documentos con imagen: pipelines de extracción de información a partir de facturas, formularios o radiografías de pantalla, procesando la imagen y devolviendo texto estructurado en inglés o chino.
- Resumen y razonamiento sobre contextos extensos: análisis de repositorios, expedientes o libros completos aprovechando la ventana de hasta 1M tokens del modelo base, con modo thinking para tareas de razonamiento complejo y `no_think` para latencia baja.
- Investigación con decodificación especulativa: entornos de alta concurrencia (hasta `--max-num-seqs 16`) donde el método `dfly` con 7 tokens especulativos proporciona 141 tokens/s en un único request frente a 102 sin especulación.
- Despliegue en centros de datos sin Docker: `vllm serve` con las mismas opciones en un build con el commit `a8a0566`, útil en entornos gestionados donde no se permite Docker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo BF16 en H200:

| Cuantizacion | Tamano | KL respuestas propias | KL WikiText-2 | KL held-out | KL thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| **Xylolabs NVFP4** | 164.9 GB | **0.0179** | **0.0342** | **0.0346** | **0.0174** | **97.3%** |

Datos de rendimiento declarados por el autor: 102 tokens/s en un único request sin decodificación especulativa y 141 tokens/s con `dfly` y 7 tokens especulativos.

## Requisitos de hardware

- VRAM estimada para esta cuantización: 94,1 GiB en la GPU para los pesos y cachés, más 64,7 GB de memoria principal para las tablas Engram.
- GPU recomendada por el autor: una NVIDIA H200 es suficiente. El formato NVFP4 es nativo en la generación Blackwell; el reparto de memoria documentado es sobre Hopper (H200).
- Comparación con el resto de formatos del autor: la versión INT4 para vLLM necesita 90,4 GiB en GPU; para una tarjeta de 24 GB con 64 GB de RAM se recomienda `IQ3_XXS` en GGUF, y para 32 GB, `IQ3_S` (estimación calculada, no ejecutada). No cabe en tarjetas consumer de 24-32 GB en formato NVFP4.
- Opciones de despliegue: vLLM (librería declarada, imagen `vllm/vllm-openai:hy41-flash`; requiere el build con commit `a8a0566`, la release 0.35.0 no lo carga), SGLang citado en la documentación del modelo base, y GGUF para llama.cpp/Ollama en las versiones de menor precisión.
- Opciones relevantes de vLLM: `--attention-backend FLASHMLA_SPARSE`, `--max-model-len 131072`, `--max-num-seqs 16`, `--gpu-memory-utilization 0.92`, parsers `hy_v4` para herramientas y razonamiento.
- Latencia y throughput: 102 tokens/s por request sin especulación; 141 tokens/s con `dfly` y 7 tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Xylolabs/Hy4.1-flash-NVFP4 | 220B totales (155,9B en el checkpoint), 12B activos | 131K configurado (hasta 1M en el base) | Tencent Hy License 1.0 | NVFP4, vLLM, 164,9 GB |
| Xylolabs/Hy4.1-flash-INT4 | Mismos del base | 131K+ (mismo base) | Tencent Hy License 1.0 | INT4, vLLM, 90,4 GiB de VRAM |
| Xylolabs/Hy4.1-flash-GGUF (IQ3_XXS / IQ3_S) | Mismos del base | Mismo base | Tencent Hy License 1.0 | GGUF, llama.cpp/Ollama, apto para 24-32 GB |
| tencent/Hy4.1-flash (BF16) | 220B totales, 12B activos | Hasta 1M | Tencent Hy License 1.0 | BF16 safetensors |

Los datos de rendimiento comparativo entre estas versiones que no sean fidelidad KL y tamaño no están disponibles en la información proporcionada. No se conocen modelos de terceros comparables en los datos consultados.

## Limitaciones y advertencias

- Solo se admiten inglés y chino; otros idiomas pueden degradarse de forma no medida.
- Riesgo de alucinación inherente a un modelo de lenguaje de este tipo; no se documentan tasas de alucinación.
- La cuantización NVFP4 introduce una pérdida de fidelidad frente al BF16: KL de 0,0179 en respuestas propias, 0,0342 en WikiText-2, 0,0346 en held-out y 0,0174 en modo thinking, con 97,3 % de coincidencia top-1. No es un modelo equivalente bit a bit al original.
- Requiere un build específico de vLLM (commit `a8a0566`); la release 0.35.0 no carga el modelo, lo que complica el mantenimiento en producción.
- El formato NVFP4 requiere hardware con soporte adecuado; el despliegue documentado usa una H200 con 94,1 GiB de VRAM más 64,7 GB de RAM para las tablas Engram.
- La licencia es la Tencent Hy License, Version 1.0 ("other", no estándar); hay que revisar el archivo LICENSE y el NOTICE antes de cualquier uso comercial, ya que las condiciones no están resumidas en la información disponible.
- La ventana de contexto máxima del base es 1M tokens, pero la configuración de ejemplo de esta cuantización se limita a 131 072 tokens; usar longitudes mayores no está verificado por el autor en esta versión.
- Es un modelo cuantizado y derivado, no el checkpoint oficial de Tencent; conviene contrastar cualquier discrepancia de calidad con tencent/Hy4.1-flash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- Modelo base (Tencent): https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Guía de despliegue de Model Zoo: https://modelzoo.xylolabs.com/m/hy4.1-flash-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Commit de vLLM necesario: https://github.com/vllm-project/vllm/commit/a8a0566cc6225723bf522cc023754ee02259dda3
- Otras cuantizaciones del autor: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- INT4: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Benchmark de fidelidad de la cuantización: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4/blob/main/NOTICE
- Web oficial del modelo base: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
