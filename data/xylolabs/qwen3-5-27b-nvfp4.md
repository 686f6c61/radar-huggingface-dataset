# Xylolabs/Qwen3.5-27B-NVFP4

## Resumen

Xylolabs/Qwen3.5-27B-NVFP4 es una cuantización NVFP4 (FP4 E2M1 con grupos de 16) del modelo multimodal Qwen/Qwen3.5-27B, publicada por Xylolabs. El checkpoint conserva la arquitectura original (Qwen 3.5, con capas de atención lineal, componente visual y cabezal MTP nativo) pero almacena los pesos de los 64 bloques del decodificador de texto en FP4, mientras que embeddings, `lm_head`, normas de atención lineal, `A_log`, el codificador visual y los módulos MTP permanecen en BF16/FP32. El objetivo es reducir los pesos a 20,56 GB (cinco shards) para facilitar el despliegue en GPUs de 32 GB o en dispositivos de memoria unificada como NVIDIA DGX Spark.

La cuantización se ha realizado sobre la revisión upstream `81a287ca48` combinando métodos OBS/GPTQ, y el paquete está pensado para inferencia con vLLM usando el backend `modelopt_fp4`. La relevancia actual radica en que permite servir un modelo de 27B multimodal con contexto de 32K en hardware que no puede cargar el checkpoint BF16 completo, con una degradación medida y documentada (KL medio de 0,01706 en W4A16 y 0,04171 en W4A4 frente al original BF16).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen 3.5 con atención lineal, encoder visual y módulo MTP nativo; decodificador de texto cuantizado NVFP4 |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado en la información disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (configurado en el ejemplo de arranque de vLLM; 2,1 GB de caché para 32K) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16, ModelOpt); pesos W4A16 o W4A4; componentes no cuantizados en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,559 GB); librería transformers; pipeline image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-27B es un modelo multimodal de tipo image-text-to-text con un decodificador de texto de 64 capas. En la versión cuantizada de Xylolabs se han convertido a NVFP4 únicamente los pesos lineales de esas 64 capas del decodificador; el resto de componentes (embeddings, `lm_head`, normas asociadas a la atención lineal, `A_log`, pesos visuales `model.visual.*` y pesos del cabezal MTP `mtp.*`) mantienen su precisión original BF16/FP32. La cuantización emplea OBS/GPTQ con escalas de grupo de 16 elementos, y el checkpoint está alineado con la revisión upstream `81a287ca484a5e71148f5beb7f367bb5286d70f9`. No se proporciona información sobre el dataset de entrenamiento original del modelo base ni sobre etapas de RLHF o DPO.

La precisión de la cuantización se documenta con dos configuraciones: W4A16 (activaciones en 16 bits) y W4A4 (también actividades en 4 bits). Frente a BF16, W4A16 obtiene un KL medio de 0,01706 y un 94,87 % de coincidencia top-1 sobre ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out); W4A4 obtiene 0,04171 de KL medio y 91,72 % de top-1. En vLLM con DGX Spark, la perplejidad servida en WikiText-2 pasa de 9,8 (BF16) a 10,1 (NVFP4), y en held-out de 12,3 a 12,6.

## Capacidades

- Generación de texto conversacional y de razonamiento en modo multimodal image-text-to-text (entrada de texto e imagen).
- Comprensión de imágenes a través del codificador visual no cuantizado (`model.visual.*`).
- Capacidades heredadas del modelo base Qwen 3.5 en razonamiento, matemáticas y código (no se detallan resultados específicos en la información disponible).
- Soporte de decodificación especulativa mediante el cabezal MTP nativo (`mtp.*`), conservado en BF16/FP32.
- Compatible con `endpoints_compatible`, es decir, con endpoints de inferencia estándar en vLLM.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponible en la información proporcionada.
- Etiquetas think para modos de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de 32 GB: el peso cuantizado ocupa 20,6 GB y la caché de 32K supone 2,1 GB, por lo que el modelo cabe junto a los buffers de vLLM en tarjetas como la RTX 5090 o la RTX PRO 6000, permitiendo servir un 27B multimodal sin recurrir a parallelism.
- Inferencia en dispositivos de memoria unificada: la guía de Xylolabs muestra arranque en una única NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, habilitando despliegues locales de escritorio o edge con 32K de contexto.
- Asistentes visuales conversacionales: el pipeline image-text-to-text permite construir chatbots que reciben imágenes y mantienen diálogos multi-turno de hasta 32K tokens, aprovechando la ventana amplia para adjuntar varias imágenes y transcripciones.
- Servicio de chat con vLLM y API compatible con endpoints: la publicación está marcada como `endpoints_compatible` y se sirve con `modelopt_fp4`, lo que simplifica montar un endpoint propio compatible con OpenAI sin integraciones adicionales.
- Evaluación de cuantización NVFP4 en producción: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten validar el efecto de la cuantización en tareas de texto y chat antes de adoptarla en un pipeline real.
- Decodificación especulativa asistida por MTP: al conservarse el módulo `mtp.*` en BF16/FP32, es posible habilitar decodificación especulativa en vLLM para aumentar el throughput en tareas de generación larga.
- Prototipado de agentes con visión: el reducido tamaño en memoria facilita iterar localmente sobre agentes que razonan sobre capturas de pantalla o documentos escaneados sin depender de un clúster.

## Benchmarks y rendimiento

Métricas de fidelidad frente al modelo BF16, medidas con las escalas de pesos que aplica vLLM (512 tokens por ventana: 80 WikiText-2, 39 chat, 40 held-out):

| Quant | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,56 GB | 0,01785 | 0,01374 | 0,01959 | 0,01706 | 94,87 % |
| Xylolabs NVFP4 (W4A4) | 20,56 GB | 0,04375 | 0,03251 | 0,04888 | 0,04171 | 91,72 % |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuración servida en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, DGX Spark | pesos y activaciones | 10,1 | 12,6 |
| BF16, DGX Spark | - | 9,8 | 12,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Peso cuantizado: 20,56 GB (5 shards). No incluye buffers de vLLM ni caché KV.
- Caché KV para un contexto de 32K: 2,1 GB.
- VRAM recomendada: 32 GB es el objetivo indicado por el autor (pesos + caché + buffers de vLLM). Con 24 GB no se garantiza el arranque a 32K salvo reduciendo `--max-model-len`.
- GPUs recomendadas: NVIDIA DGX Spark (uso de referencia en la model card); cualquier GPU de 32 GB o más compatible con NVFP4 (por ejemplo, tarjetas Blackwell). No se detallan otras GPUs compatibles en la información disponible.
- Cabe en consumer GPU: no se confirma para tarjetas de 24 GB; en tarjetas de 32 GB o superiores, sí.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1031 o posterior con `--quantization modelopt_fp4`; el ejemplo del autor es `vllm serve Xylolabs/Qwen3.5-27B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-NVFP4 | 27B (no verificado) | 32K configurado | NVFP4 (20,56 GB) | Apache-2.0 | Cuantización de Qwen3.5-27B, fidelidad medida frente a BF16 |
| Qwen/Qwen3.5-27B | 27B (no verificado) | no disponible | BF16 (5 shards, 20,559 GB) | Apache-2.0 | Modelo base original, referencia de precisión |
| Otros modelos de ~27B multiformes | no disponible | no disponible | no disponible | no disponible | No se han proporcionado comparativas con alternativas |

## Limitaciones y advertencias

- Pérdida de precisión intrínseca a la cuantización: KL medio de 0,01706 en W4A16 y 0,04171 en W4A4 frente a BF16; en tareas sensibles a la calibración (código, matemáticas, visión) el impacto puede ser mayor que en texto general.
- Compatibilidad restringida: el checkpoint está pensado para vLLM con el backend `modelopt_fp4`; no se documenta soporte para llama.cpp, Ollama o TGI, ni para GPUs sin soporte de NVFP4.
- Debe revisarse la revisión descargada: el changelog indica que el 2026-12-23 se reemplazaron los shards 2 a 5 de 5; descargas anteriores pueden ser inconsistentes.
- Componentes no cuantizados (embeddings, `lm_head`, `model.visual.*`, `mtp.*`, normas de atención lineal) mantienen BF16/FP32, por lo que el peso en memoria no es estrictamente de 4 bits por parámetro.
- Riesgo de alucinación: no disponible en la información proporcionada; al ser un modelo de texto multimodal, aplican los riesgos generales del modelo base Qwen3.5-27B.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, siempre que se respeten los avisos de LICENSE y NOTICE del repositorio.
- El recuento de parámetros (27B) procede del nombre del checkpoint y no está verificado; no debe usarse para inferir requisitos de VRAM, que deben calcularse a partir de los 20,6 GB de pesos más caché y buffers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/accuracy-by-size.csv
