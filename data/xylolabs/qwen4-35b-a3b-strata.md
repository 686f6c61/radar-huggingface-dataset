# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una colección de cuantizaciones en formato `.strata` v1.2 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Xylolabs. El modelo base es un transformer disperso (MoE) de la familia Qwen4, disenado por el equipo Qwen para inferencia eficiente y aplicaciones agénticas de horizonte largo, con una torre de visión que permite entrada image-text-to-text. Xylolabs ofrece tres niveles de compresión (Compact, Balanced y Ultra) más sidecars opcionales para decodificación especulativa (MTP), torre de visión sin pérdida y tablas PLE.

La relevancia de esta ficha radica en que el repositorio no contiene pesos en safetensors ni GGUF estándar, sino un formato propietario `.strata` que requiere el runtime `strata-q4-lite` (Niko1221/Strata, v0.1.74 o superior). Esto lo aleja de los pipelines habituales de vLLM, llama.cpp u Ollama y lo orienta a despliegues locales con control fino de VRAM y RAM de host. Las cuantizaciones van desde 11,49 GB (Compact, por debajo de 4,5 bits por peso) hasta 28,08 GB (Ultra), lo que permite ajustar el modelo a GPUs de consumo y estaciones de trabajo.

El paquete incluye además una tabla n-gram por capa (PLE) en dos precisiones (`IQ4_NL` y `Q8_0`) que actúa como sidecar, y un drafter MTP para decodificación especulativa. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la disponibilidad de herramientas de despliegue es limitada en comparación con los formatos estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (arquitectura Qwen4) con torre de visión; cuantización post-entrenamiento en formato `.strata` v1.2 |
| Parametros totales | 20.480.395.008 (según safetensors del repo; el nombre comercial indica 35B-A3B, no confirmado en la información disponible) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compact (<4,5 bits/peso), Balanced (tronco S8_K/S6_K + expertos S3..S6_K), Ultra (tronco S8_K + expertos S4..S8_K); PLE en `IQ4_NL` y `Q8_0`; MTP con expertos S4_K; visión BF16 sin pérdida |
| Idiomas soportados | no disponible (la model card menciona evaluación en coreano, pero no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (propietario) + sidecars `.gguf` (PLE) y `.strata` (MTP, Vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, descrita por el autor como "next-generation" y orientada a inferencia eficiente con mezcla de expertos (MoE) y soporte multimodal mediante una torre de visión. La model card del cuantizador no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esa información corresponde al repositorio original de Qwen y no está incluida en la información proporcionada.

La innovación principal de este repositorio es el pipeline de cuantización de Xylolabs: rotación FWHT-128, Block-OBS con Hessiano completo, SmoothQuant `S_xd` óptimo por experto, selección `argmin(S2_K, S2_E8P)` por experto y asignación global de slabs mediante MCKP lagrangiano. El tronco denso se cuantiza a S8_K o S6_K, los expertos enrutados a slabs alineados a 16 KiB con escalas FP16 por experto, y las normas, router y `conv1d` se mantienen en BF16/FP32. El drafter MTP permite decodificación especulativa, y la torre de visión se conserva en BF16 sin pérdida (333 tensores).

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4.
- Procesamiento image-text-to-text gracias a la torre de visión incluida (`Vision.strata`, BF16 sin pérdida).
- Decodificación especulativa mediante el drafter MTP (`MTP.strata`), que acelera la generación.
- Soporte de tool calling y function calling: la model card del base menciona herramientas integradas en la API oficial Qwen Cloud, pero no se detalla el soporte en la versión local.
- Capacidades agénticas de horizonte largo: la familia Qwen4-Max se describe como "ultra-sparse" para aplicaciones agénticas; no se confirma si esta variante comparte esas capacidades.
- Capacidades multilingües: la evaluación incluye chunks en coreano, lo que sugiere cobertura multilingüe, aunque no se lista el conjunto de idiomas.
- No se documentan modos de pensamiento explícitos (etiquetas think) en la información disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el tier Compact (11,49 GB) cabe en GPUs de 12-16 GB VRAM, lo que permite ejecutar un modelo multimodal MoE en una RTX 4070 Ti o similar para prototipado y uso personal.
- Estación de trabajo con 24 GB: el tier Balanced (22,63 GB) está pensado para GPUs de 24 GB como la RTX 4090, ofreciendo un KL medio de 0,043 frente a BF16, adecuado para asistentes de código y análisis de documentos.
- Servidores con 32 GB o más: el tier Ultra (28,08 GB) ofrece la mayor fidelidad (KL medio 0,033) para tareas de razonamiento y generación donde la calidad es crítica, como resumen de documentación técnica o análisis de imágenes.
- Procesamiento de imágenes y texto combinados: con la torre de visión BF16, el modelo puede describir capturas, extraer información de diagramas o responder preguntas sobre documentos escaneados en un pipeline local.
- Decodificación de baja latencia: el drafter MTP (0,36 GB) acelera la generación especulativa, útil en asistentes interactivos donde la latencia por token importa.
- Investigación en cuantización: el repositorio incluye métricas detalladas de KL y top-1 por tier, lo que lo convierte en un banco de pruebas para estudiar el impacto de distintas precisiones en un MoE multimodal.
- Despliegue con control de memoria: la elección entre PLE-Q4 (11,52 GB, para 16-32 GB de RAM de host) y PLE-Q8_0 (21,76 GB, para 32 GB+) permite ajustar el uso de RAM del sistema en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización medidas dentro de `strata-q4-lite` con `--kv fp16` y `PLE-Q8_0.gguf`, comparadas contra log-probabilidades exactas en BF16 de PyTorch sobre WikiText-2, chat reservado y chunks reservados de coreano y código. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Tier | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Reservado KL / top-1 |
|---|---:|---:|---|---|---|
| Compact | 11,49 GB | 0,337735 | 0,417236 / 75,97% | 0,238948 / 79,05% | 0,357021 / 72,57% |
| Balanced | 22,63 GB | 0,042947 | 0,052017 / 90,62% | 0,025514 / 92,81% | 0,051308 / 88,93% |
| Ultra | 28,08 GB | 0,032505 | 0,037684 / 91,87% | 0,018979 / 93,70% | 0,040851 / 90,22% |

## Requisitos de hardware

- VRAM estimada: 12-16 GB para Compact, 24 GB para Balanced, 32 GB o más para Ultra.
- RAM de host: 16-32 GB con PLE-Q4 (11,52 GB) o 32 GB o más con PLE-Q8_0 (21,76 GB).
- GPUs recomendadas: RTX 4070 Ti / 4080 para Compact; RTX 4090 o A6000 para Balanced; A100 40 GB, H100 o RTX 5090 para Ultra.
- Cabe en GPU de consumo: sí, Compact en 12-16 GB y Balanced en 24 GB.
- Opciones de despliegue: exclusivamente `strata-q4-lite` (Niko1221/Strata, v0.1.74+). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.strata`; el modelo base sí lo es en sus formatos originales.
- Latencia y throughput: no disponibles. El drafter MTP está pensado para reducir latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar rendimiento con alternativas. La comparación se limita a características estructurales del propio repositorio y del modelo base.

| Modelo | Parametros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata (Ultra) | 20,48B (safetensors) | no disponible | Apache 2.0 | `.strata` | strata-q4-lite |
| Qwen/Qwen4-35B-A3B (base) | 20,48B (safetensors) | no disponible | Apache 2.0 | safetensors | Transformers, vLLM, SGLang, TokenSpeed |
| Otras cuantizaciones GGUF del base | no disponible | no disponible | Apache 2.0 | GGUF | llama.cpp, Ollama |

## Limitaciones y advertencias

- El formato `.strata` es propietario y solo se ejecuta con `strata-q4-lite`; no hay soporte en los runtimes estándar de la comunidad, lo que limita la portabilidad y el soporte a largo plazo.
- El tier Compact presenta un KL medio de 0,338 y un top-1 del 75,97% en WikiText-2, lo que implica una degradación notable frente a BF16; no es adecuado para tareas que requieran alta fidelidad.
- No se han publicado evaluaciones de sesgo, alucinación ni seguridad para esta cuantización; los riesgos del modelo base se heredan sin cuantificar.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que dificulta planificar despliegues multilingües o de contexto largo.
- El número de parámetros del safetensors (20,48B) no coincide con el nombre comercial (35B-A3B); conviene verificar la arquitectura real antes de dimensionar hardware.
- La licencia Apache 2.0 permite uso comercial, pero el runtime `strata-q4-lite` tiene su propia licencia y condiciones, no detalladas aquí.
- El repositorio tiene 0 likes y 1444 descargas en el momento de la consulta, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Strata: https://github.com/Niko1221/Strata (referenciado como `Niko1221/Strata`)
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- API oficial Qwen Cloud: https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata/blob/main/BENCHMARKS.md
