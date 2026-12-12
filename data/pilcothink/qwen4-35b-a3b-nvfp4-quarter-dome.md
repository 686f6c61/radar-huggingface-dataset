# Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome

## Resumen

Qwen4-35B-A3B-NVFP4-Quarter-dome es un checkpoint cuantizado en precision mixta NVFP4 del modelo Qwen4-35B-A3B, desarrollado por el usuario Pilcothink. Se trata de una variante orientada al despliegue local en hardware NVIDIA DGX Spark, que combina un cabezal de verificacion W4A16 con un drafter separado DFlash2 para decodificacion especulativa. El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales image-text-to-text.

La relevancia de este checkpoint radica en su estrategia de cuantizacion agresiva: los expertos enrutados se almacenan en W4A4 NVFP4, mientras que el LM head usa NVFP4 W4A16 con seleccion de escala ponderada por entrada y las embeddings N-gram se mantienen en BF16. Esto permite reducir el peso de los pesos (excluyendo la tabla N-gram) a 22,49 GB, aunque el payload completo de Safetensors alcanza 63,45 GB debido a la tabla N-gram en BF16 de 40,96 GB.

El modelo esta publicado bajo licencia Apache 2.0 y esta pensado para servirse con vLLM mediante una imagen Docker especifica (pilcothink/vllm_spark:0.35-qwen4-b12x-dflash2) en una unica DGX Spark, con soporte para ventanas de contexto de hasta 1.048.576 tokens y parsers de razonamiento y tool calling para la familia Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal, tag qwen4_moe |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | 1.048.576 tokens (segun --max-model-len del ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados), NVFP4 W4A16 (LM head), BF16 (embeddings N-gram); formato ModelOpt mixed-precision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mixed-precision compatible con ModelOpt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidades multimodales (pipeline image-text-to-text). La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal de este checkpoint es la cuantizacion post-entrenamiento (PTQ) en precision mixta realizada con un exportador propio de Pilcothink construido sobre PyTorch. Los expertos enrutados se cuantizan a W4A4 NVFP4, el LM head objetivo a NVFP4 W4A16 con seleccion de escala ponderada por entrada, y las embeddings N-gram se conservan en BF16. El despliegue incorpora decodificacion especulativa mediante un drafter DFlash2 separado (checkpoint Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome), con atencion FlashInfer y cache KV BF16 independiente, mientras que el modelo objetivo usa B12X QSA con cache KV NVFP4 y cache de indexador FP8. La imagen de servicio admite entre uno y siete tokens de borrador por paso.

## Capacidades

- Generacion de texto y razonamiento, con parser de razonamiento especifico (--reasoning-parser qwen4) que sugiere soporte de modo thinking mediante etiquetas think.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Tool calling y function calling nativo (--tool-call-parser qwen4, --enable-auto-tool-choice).
- Soporte de agentes y razonamiento multi-paso a traves de la integracion con vLLM y eleccion automatica de herramientas.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa con DFlash2 para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a su ventana de hasta 1.048.576 tokens, util para analisis de contratos, informes o bases de conocimiento completas en una sola sesion.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Agentes autonomos con tool calling: la integracion con vLLM y el parser qwen4 permiten construir agentes que invocan APIs y funciones externas en pipelines multi-paso.
- Despliegue local en DGX Spark: pensado para entornos con una unica DGX Spark, donde la cuantizacion NVFP4 y la decodificacion especulativa permiten servir un MoE de 56,8 mil millones de parametros en hardware de escritorio de gama alta.
- Generacion de codigo asistida: el soporte de tool calling y contexto largo facilita tareas de refactorizacion, revision de repositorios completos y generacion de parches dentro de pipelines de CI/CD.
- Razonamiento con modo thinking: el parser de razonamiento qwen4 permite separar cadenas de pensamiento de la respuesta final, util en aplicaciones que requieren trazabilidad del razonamiento.
- Prototipado e investigacion: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers y vLLM, sirve para experimentar con tecnicas de cuantizacion NVFP4 y decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de Quarter-dome estan pendientes y remite a la evaluacion del checkpoint anterior NVFP4 Spark, cuyos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: los pesos (excluyendo la tabla N-gram) ocupan 22,49 GB (20,94 GiB); el payload completo de Safetensors es de 63,45 GB (59,09 GiB) por la tabla N-gram BF16 de 40,96 GB. El ejemplo de servicio reserva 16.000.000.000 bytes para cache KV y usa --gpu-memory-utilization 0.85.
- GPU recomendadas: NVIDIA DGX Spark (entorno objetivo del checkpoint). La model card menciona alternativas para PC con GPU NVIDIA (checkpoints NVFP4-spark e int4-AutoRound).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano del payload completo (63,45 GB) supera la VRAM de GPUs de consumo habituales, aunque el peso efectivo de calculo es menor.
- Opciones de despliegue: vLLM mediante la imagen Docker pilcothink/vllm_spark:0.35-qwen4-b12x-dflash2, con --quantization modelopt_mixed, backends b12x para linear y MoE, y decodificacion especulativa DFlash2. Tambien compatible con transformers (library_name: transformers).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Quarter-dome | 56,8 B (MoE) | 1.048.576 | NVFP4 mixta (W4A4/W4A16) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4-spark | no disponible | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-int4-AutoRound | no disponible | no disponible | INT4 AutoRound | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B (MoE) | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks de este checkpoint estan pendientes; no hay evidencia publicada de su calidad frente al modelo base o a otras cuantizaciones.
- La cuantizacion NVFP4 W4A4 en expertos y W4A16 en el LM head puede introducir degradacion de calidad respecto al modelo original en BF16; no se han publicado mediciones de esta perdida.
- El payload completo de 63,45 GB incluye una tabla N-gram BF16 de 40,96 GB que debe gestionarse con cuidado en el despliegue (la configuracion de ejemplo la mantiene residente).
- El checkpoint esta optimizado para DGX Spark y la imagen Docker de Pilcothink; el despliegue en otras GPUs requiere usar los checkpoints alternativos mencionados en la model card.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se aplican los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no especificados; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- El repo tiene muy pocas descargas (66) y cero likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-Quarter-dome
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida NVFP4-spark: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-NVFP4-spark
- Checkpoint DFlash2: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-DFlash2-NVFP4-Quarter-dome
- Checkpoint int4-AutoRound: https://huggingface.co/Pilcothink/Qwen4-35B-A3B-int4-AutoRound
- Guia de servicio en GitHub: https://github.com/gpdev-Pilcothink/DGX_Spark_vllm_Dockerfile/tree/main/0.35/Qwen4-35B-A3B-NVFP4-Quarter-dome
- DFlash2 de incoai: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Kernels B12X: https://github.com/local-inference-lab/b12x
- PyTorch: https://github.com/pytorch/pytorch
