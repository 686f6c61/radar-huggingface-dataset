# Xylolabs/Ling-3.2-air-MLX-8bit

## Resumen
Ling-3.2-air-MLX-8bit es una cuantizacion en 8 bits del modelo base inclusionAI/Ling-3.2-air, publicada por Xylolabs el 13 de diciembre de 2026 y actualizada el 26 de diciembre de 2026. Se distribuye en formato MLX (safetensors) para su uso con la libreria `mlx-lm`, lo que la hace directamente ejecutable en hardware Apple Silicon y en el backend CUDA de MLX. El modelo base es un MoE hibrido de 124B parametros totales y 5,5B activos con arquitectura denominada `bailing_hybrid`, probablemente una combinacion de atencion lineal y MLA con mezcla de expertos.

El modelo base Ling-3.2-air, de inclusionAI, esta orientado a automatizacion de flujos de trabajo, razonamiento sobre documentos profesionales y tareas de terminal. Segun la model card, mejora sustancialmente a su predecesor en AutomationBench-AA (de 15,7% a 61%), GDP.pdf (de 8,4% a 16%), AA-Briefcase v1.1 (Elo de 987 a 1340) y Terminal-Bench 4.0 (de 0% a 27%), con una puntuacion de 23 en el Artificial Analysis Intelligence Index v5.0.1.

Esta variante 8-bit ocupa 134,287 GB en disco y mantiene una fidelidad muy alta respecto al modelo en BF16: KL media de 0,013633 y una tasa de acierto top-1 del 96,11% en WikiText-2, 96,73% en chat y 95,75% en texto retenido. Es relevante porque permite ejecutar un modelo de 124B parametros en un Mac con memoria unificada suficiente, sin renunciar practicamente a precision respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (`bailing_hybrid`), 35 capas KDA + 7 capas Gated MLA (proporcion 5:1), 2 capas densas |
| Parametros totales | 124B (modelo base); tamano de repo de esta cuantizacion: 134,3 GB |
| Parametros activos | 5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante); existen variantes 3, 4 y 6 bits de Xylolabs |
| Idiomas soportados | no disponible en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

Detalles adicionales de arquitectura del modelo base: 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 32 cabezas de atencion, tamano oculto 2560, tamano intermedio de experto 768, tamano intermedio denso 6144 y vocabulario de 157184 tokens.

## Arquitectura y entrenamiento
El modelo base utiliza una arquitectura MoE hibrida con 44 capas transformadoras en total: 35 capas de KDA (kernelized linear attention/deltanet, segun la denominacion de la model card) y 7 capas de Gated MLA, manteniendo una proporcion 5:1 entre atencion lineal y atencion multi-head latente. Ademas, incorpora 2 capas densas. La mezcla de expertos utiliza 512 expertos enrutados con 8 activados por token y 1 experto compartido, lo que da un ratio de activacion relativamente bajo (5,5B activos sobre 124B totales).

La model card indica que Ling-3.2-air comparte la misma arquitectura multimodal nativa que Ling-3.0-flash-VL, pero esta cuantizacion es text-only. La model card menciona tambien un sidecar MTP (Multi-Token Prediction) para decodificacion especulativa en oMLX (`model-mtp.safetensors`, 3,29 GB), y SGLang ofrece decodificacion especulativa NEXTN junto con optimizaciones de decodificacion para Hopper. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El codigo del modelo incluido aplica los SwiGLU clamps definidos en `config.json`.

## Capacidades
- Generacion de texto en modo conversacional (`conversational`).
- Razonamiento sobre documentos profesionales, segun las evaluaciones Harvey LAB-AA y GDP.pdf.
- Automatizacion de flujos de trabajo: AutomationBench-AA del modelo base alcanza el 61%.
- Tareas de terminal y ejecucion asistida: Terminal-Bench 4.0 con 27% de tasa de exito.
- Analisis cuantitativo de datos: destacado por la model card en evaluaciones especializadas.
- Razonamiento legal: tasa de exito de criterios del 87,7% en Harvey LAB-AA v1.1.
- Decodificacion especulativa mediante sidecar MTP (NEXTN en SGLang, oMLX para MLX).
- Edicion de codigo y flujos de agente asistido, segun el uso recomendado en la guia rapida (prompt para agente de codigo que ejecute el modelo en mlx-lm).
- Soporte multimodal nativo en el modelo base (Ling-3.2-air), no incluido en esta cuantizacion text-only.

## Casos de uso
- Automatizacion de flujos de trabajo documentales: el modelo base logra un 61% en AutomationBench-AA frente al 15,7% del predecesor, lo que lo hace adecuado para pipelines que procesan y ejecutan tareas encadenadas sobre documentos profesionales en un entorno local.
- Analisis legal asistido: la tasa de exito de criterios del 87,7% en Harvey LAB-AA v1.1 permite usarlo como apoyo en revision de contratos o extraccion de clausulas, siempre con revision humana por el riesgo de alucinacion.
- Automatizacion de terminal y agentes de codigo: con 27% en Terminal-Bench 4.0 y soporte de decodificacion especulativa, es viable para agentes que ejecutan comandos y editan ficheros en pipelines de desarrollo.
- Analisis cuantitativo y financiero: la model card destaca su rendimiento en analisis cuantitativo de datos; puede emplearse para extraer metricas de informes y generar resumenes estructurados.
- Despliegue local en Mac con memoria unificada alta: al estar en formato MLX 8-bit con 134,3 GB de pesos, se ejecuta mediante `mlx-lm` en estaciones de trabajo Apple Silicon con suficiente RAM unificada (por ejemplo, Mac Studio Ultra de 192 GB o mas), preservando el 96% de fidelidad top-1 respecto a BF16.
- Evaluacion e investigacion en entornos sin GPU NVIDIA: el formato MLX con backend CUDA de MLX permite reproducir experimentos en Apple Silicon y en GPUs CUDA sin depender de SGLang ni vLLM.
- Integracion con oMLX y decodificacion especulativa: el sidecar MTP (`model-mtp.safetensors`, 3,29 GB) permite acelerar la decodificacion auto-regresiva con prediccion multi-token.

## Benchmarks y rendimiento

La model card de Xylolabs proporciona una medicion de fidelidad frente a BF16 en NVIDIA H200 (backend CUDA de MLX 0.32.5, mlx-lm 0.32.3.dev27) sobre WikiText-2, chat y texto retenido:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Retenido KL | Top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |
| MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| MLX 3-bit | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |

Resultados del modelo base Ling-3.2-air reportados en la model card:

| Benchmark | Puntuacion |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61% (predecesor: 15,7%) |
| GDP.pdf all-pass | 16% (predecesor: 8,4%) |
| AA-Briefcase v1.1 | Elo 1340 (predecesor: 987) |
| Terminal-Bench 4.0 | 27% (predecesor: 0%) |
| Harvey LAB-AA v1.1 (criterion pass rate) | 87,7% |
| Harvey LAB-AA v1.1 all-pass (antes de check) | 8,3% |
| Harvey LAB-AA v1.1 all-pass (tras check de alucinacion) | 0,8% |

No se han publicado resultados de benchmarks clasicos del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: aproximadamente 134,3 GB solo de pesos en 8 bits; con overhead de KV cache y buffers se recomienda un minimo de 160 GB de memoria unificada o VRAM.
- GPUs NVIDIA compatibles: la medicion de fidelidad se realizo en NVIDIA H200; se espera soporte en GPUs con 192 GB o mas de VRAM (H200, B200). No es viable en A100 80GB ni H100 80GB a 8 bits.
- Hardware Apple Silicon: `mlx-lm` esta disenado para chips Apple; el despliegue requiere Mac con memoria unificada suficiente (Mac Studio M Ultra de 192 GB o superior).
- GPU consumer: no cabe en ninguna GPU consumer (RTX 4090 24 GB, RTX 5090 32 GB) a 8 bits. Para hardware consumer, usar la variante de 3 bits (59,4 GB), que tampoco cabe en una RTX 4090 y solo es viable en configuraciones multi-GPU o Mac con 64 GB o mas.
- Opciones de despliegue: `mlx-lm` (0.32.2 o superior), `oMLX` (con sidecar MTP), y en el modelo base SGLang (imagen `lmsysorg/sglang:dev-Ling`, con decodificacion especulativa NEXTN y optimizaciones Hopper). No se ha confirmado soporte en esta cuantizacion de vLLM, llama.cpp, Ollama o TGI: el formato es MLX y no GGUF.
- Latencia y throughput: no disponibles en la model card. La decodificacion especulativa via MTP permite acelerar la generacion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Tasa de cuantizacion | Tamano en disco |
|---|---|---|---|---|---|---|
| Ling-3.2-air-MLX-8bit (este) | 124B / 5,5B | no disponible | MLX safetensors 8-bit | MIT | 8 bits | 134,3 GB |
| Ling-3.2-air-MLX-6bit | 124B / 5,5B | no disponible | MLX safetensors 6-bit | MIT | 6 bits | 104,7 GB |
| Ling-3.2-air-MLX-4bit | 124B / 5,5B | no disponible | MLX safetensors 4-bit | MIT | 4 bits | 74,5 GB |
| Ling-3.2-air-MLX-3bit | 124B / 5,5B | no disponible | MLX safetensors 3-bit | MIT | 3 bits | 59,4 GB |
| inclusionAI/Ling-3.2-air (BF16) | 124B / 5,5B | no disponible | safetensors BF16 | no disponible en la info | BF16 | no disponible |
| Ling-3.0-flash-VL (multimodal base) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, Qwen3.5 o DeepSeek-V4 en version MoE hibrida MLX) en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion relevante en tareas legales: en Harvey LAB-AA v1.1 el all-pass cae de 8,3% a 0,8% tras aplicar el check de alucinacion de material. No debe usarse sin supervision humana en contextos legales o de alta critica.
- Tasa de acierto limitada en tareas agenticas: 27% en Terminal-Bench 4.0 implica que la mayoria de tareas de terminal fallan; no es adecuado para automatizacion sin intervencion en ese dominio.
- Idiomas soportados no documentados en la model card; no se garantiza calidad en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no documentada; apps con ventanas muy largas exigen validacion previa.
- Cuantizacion 8 bits pierde trazabilidad total: KL media de 0,0136 y top-1 de ~96% frente a BF16; el 4% restante de tokens divergen de la salida del modelo original.
- Tamano de 134,3 GB impide su despliegue en GPUs consumer o servidores con menos de 192 GB de memoria; requiere hardware especializado.
- La model card advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Al ser una cuantizacion derivada, no esta claro si el autor aplico evaluaciones de seguridad o filtrado adicionales; la licencia MIT hereda las condiciones del original (MIT), pero se recomienda revisar NOTICE.
- La model card menciona un `d2c0f18ceafe` como commit de referencia del modelo base; verificacion manual de esa correspondencia recomendada.
- El modelo base es multimodal pero esta cuantizacion es text-only; funciones de vision ausentes.
- No se ha confirmado soporte en vLLM, TGI, Ollama o llama.cpp; despliegues fuera de MLX requeriran conversion manual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- Modelo base inclusionAI/Ling-3.2-air: https://huggingface.co/inclusionAI/Ling-3.2-air
- Organizacion inclusionAI: https://huggingface.co/inclusionAI
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia MIT: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit/blob/main/NOTICE
- Grafica KL media: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit/resolve/main/accuracy-top1-dark.png
