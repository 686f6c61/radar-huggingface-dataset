# Xylolabs/clef-2-Strata

## Resumen

clef-2-Strata es una cuantización en formato `.strata` (v1.2) del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs. Se trata de un modelo de tipo "decision model" con arquitectura MoE (etiquetado como `qwen4_moe`), pipeline `image-text-to-text`, y 20.480.395.008 parámetros totales según los metadatos del Hub. La cuantización preserva la cabeza de decisión (`joint_head.safetensors`) y el sidecar de visión (`clef-2-Vision.strata`) en BF16 del modelo original, ofreciendo tres niveles de compresión (Ultra, Balanced y Compact) con distintos compromisos de fidelidad frente al BF16 de referencia.

El modelo resuelve tareas de decisión multimodal (elección entre opciones, respuestas noul y puntuaciones) combinando representaciones de texto e imagen, e incluye sidecars específicos para el módulo PLE (en GGUF Q8_0 y Q4), visión, MTP y la cabeza de decisión. Es relevante porque demuestra una metodología de cuantización propia (Strata) que mantiene una concordancia del 100% en decisiones con los tiers Ultra y Balanced respecto al modelo BF16 original, con reducciones de tamaño de hasta el 59% (Compact: 11,49 GB frente a 28,08 GB de Ultra).

La licencia es Apache-2.0, heredada del modelo base Cloudflare/clef-2, lo que facilita su uso comercial y su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 20.480.395.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata v1.2 en tres tiers (Ultra, Balanced, Compact); sidecar PLE en GGUF Q8_0 y Q4; visión, MTP y cabeza de decisión en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (v1.2), GGUF (sidecar PLE), safetensors (joint_head) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea una arquitectura MoE (según la etiqueta `qwen4_moe`) con capacidad multimodal image-text-to-text y una cabeza de decisión específica (`JointSchemaHead`) que produce salidas estructuradas de elección, noul y puntuación. Esta cuantización no reentrena el modelo: aplica el esquema de compresión Strata v1.2 sobre los pesos del checkpoint `0fe0dd34811c`, manteniendo en BF16 upstream la cabeza de decisión y el sidecar de visión para no degradar la parte crítica de decisión.

La cuantización se midió en NVIDIA H200 con el esquema `strata-q4-lite` y caché KV en FP16, sin valores NaN en ningún split, comparando frente al BF16 upstream sobre WikiText-2, chat y texto held-out. La concordancia de decisión se evaluó decodificando cada archivo `.strata` directamente en el `JointSchemaHead` BF16 upstream sobre 20 registros (49 preguntas de elección, noul y puntuación). No se dispone de información sobre el dataset de entrenamiento original, número de tokens, composición ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Toma de decisiones estructuradas: elección entre opciones, respuestas noul y puntuaciones mediante `JointSchemaHead`.
- Procesamiento de imagen mediante sidecar de visión (`clef-2-Vision.strata`, 333 tensores BF16/F32).
- Soporte de decodificación multi-token (sidecar `clef-2-MTP.strata`, 362,7 MB).
- Módulo PLE (probablemente positional/language embedding o similar, no especificado) en GGUF Q8_0 y Q4.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.

## Casos de uso

- Clasificación y decisión multimodal en producción: el modelo puede recibir imagen y texto y emitir una decisión estructurada (elección, noul, score) mediante `JointSchemaHead`, adecuado para sistemas de enrutamiento o moderación donde se requiere salida tipada y concordancia alta con el BF16 de referencia (100% en tiers Ultra y Balanced).
- Evaluación de calidad con presupuesto de memoria ajustado: el tier Compact (11,49 GB) permite desplegar el modelo en GPUs de gama alta consumer o profesionales con VRAM limitada, manteniendo un 97,96% de concordancia de decisión (48/49) frente al BF16.
- Pipelines de visión y texto en servidores con H200/H100: los tiers Ultra (28,08 GB) y Balanced (22,63 GB) ofrecen KL medio de 0,0476 y 0,0663 respectivamente, aptos para tareas sensibles a la fidelidad numérica.
- Integración con llama.cpp/Ollama para el sidecar PLE en GGUF: los archivos `clef-2-PLE-Q8_0.gguf` (21,76 GB) y `clef-2-PLE-Q4.gguf` (11,52 GB) permiten ejecutar el componente PLE en runtimes GGUF estándar, facilitando despliegues híbridos.
- Decodificación especulativa con MTP: el sidecar `clef-2-MTP.strata` (362,7 MB) habilita decodificación multi-token para reducir latencia en generación autoregresiva.
- Investigación en cuantización: el repositorio incluye `BENCHMARKS.md`, `joint_schema_model.py` y `joint_head_config.json`, útiles para reproducir las métricas KL y de concordancia y estudiar el impacto de la cuantización en cabezas de decisión.

## Benchmarks y rendimiento

| Tier | Archivo | Tamano | Mean KL (PLE Q8_0) | Top-1 (PLE Q8_0) | Decision agree (49 Q) | Decision KL |
|---|---|---:|---:|---:|---:|---:|
| Ultra | `clef-2-Ultra.strata` | 28,08 GB | 0,047604 | 91,05% | 49/49 (100,00%) | 0,000315 |
| Balanced | `clef-2-Balanced.strata` | 22,63 GB | 0,066263 | 89,68% | 49/49 (100,00%) | 0,000669 |
| Compact | `clef-2-Compact.strata` | 11,49 GB | 0,519630 | 72,32% | 48/49 (97,96%) | 0,009338 |

Medido en NVIDIA H200 con `strata-q4-lite`, caché KV FP16 y 0 NaN en todos los splits, frente al BF16 upstream sobre WikiText-2, chat y texto held-out. Los resultados por split y los de PLE Q4 están en `BENCHMARKS.md`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Compact ~11,5 GB de pesos; Balanced ~22,6 GB; Ultra ~28,1 GB (más overhead de caché KV y activaciones).
- GPU recomendadas: NVIDIA H200 (entorno de medición oficial), H100, A100 80 GB para los tiers Balanced y Ultra; Compact puede ejecutarse en GPUs de 24 GB (RTX 4090, L4, A10G) si el overhead de contexto lo permite.
- Cabe en consumer GPU: sí, el tier Compact en RTX 4090 (24 GB) o RTX 3090 (24 GB); Balanced y Ultra requieren GPUs profesionales o multi-GPU.
- Opciones de despliegue: el formato `.strata` requiere el runtime de Xylolabs (`tensix-bfp-gptq`); los sidecars PLE en GGUF son compatibles con llama.cpp/Ollama; no se documenta soporte en vLLM ni TGI.
- Latencia y throughput: no disponibles (no se publican cifras de tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Strata (Ultra) | 20,48 B | no disponible | `.strata` | Apache-2.0 | Hugging Face |
| Cloudflare/clef-2 (BF16) | 20,48 B | no disponible | safetensors | Apache-2.0 | Hugging Face |
| clef-2-Strata (Compact) | 20,48 B | no disponible | `.strata` | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada; la comparativa natural es frente al propio BF16 upstream, donde Ultra mantiene KL medio de 0,0476 y 100% de concordancia de decisión con un 41% menos de tamaño (28,08 GB frente a ~48 GB estimados del BF16 de 20,48 B parámetros).

## Limitaciones y advertencias

- El formato `.strata` v1.2 es propietario de Xylolabs; no es compatible directamente con vLLM, TGI ni llama.cpp salvo los sidecars PLE en GGUF.
- El tier Compact degrada notablemente la fidelidad: Top-1 cae al 72,32% y el KL medio sube a 0,5196, frente al 91,05% y 0,0476 de Ultra.
- La concordancia de decisión se midió sobre solo 49 preguntas y 20 registros; la muestra es pequeña y puede no representar dominios de producción.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni longitud de contexto; deben validarse antes de uso en producción.
- La cuantización no reentrena el modelo; los sesgos y errores del base Cloudflare/clef-2 se heredan íntegramente.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el `NOTICE` por las modificaciones introducidas por Xylolabs.
- El repositorio ocupa 97 GB en total, aunque los tiers individuales son más pequeños; tener en cuenta el espacio en disco al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-Strata
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face
