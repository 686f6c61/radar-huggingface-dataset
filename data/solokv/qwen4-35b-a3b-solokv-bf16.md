# solokv/Qwen4-35B-A3B-SoloKV-BF16

## Resumen

Qwen4-35B-A3B-SoloKV-BF16 es una variante optimizada para inferencia de Qwen4-35B-A3B, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen y redistribuido por el usuario solokv. El modelo integra la técnica SoloKV, que sustituye las diez cachés de atención KV independientes por una única caché KV compartida entre capas, mantenida en precisión BF16 nativa y sin eliminar tokens históricos. El resultado es una reducción drástica del espacio de memoria dedicado a la caché KV, que permite ventanas de contexto de hasta 256K tokens en GPU de 80 GB o más, y de hasta 167K–398K tokens en GPU de consumo de 24 GiB.

El modelo está pensado para cargas de trabajo de contexto largo con vLLM 0.36 o superior, con soporte de decodificación especulativa nativa (MTP) y *prefix caching* automático. Se distribuye con los pesos BF16 sin modificar del modelo base y cuatro niveles calibrados de caché compartida (5x, 10x, 20x y 40x). Su licencia Apache 2.0 permite uso comercial.

La relevancia de esta ficha radica en que combina un modelo MoE de 35B parámetros con una innovación específica de gestión de memoria en caché KV, lo que cambia los requisitos de hardware para contextos de cientos de miles de tokens y habilita despliegues que con la caché KV estándar de diez capas requerirían mucha más memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 10 capas de atención full/sparse y 30 bloques GatedDeltaNet (recurrentes); caché KV compartida entre capas (SoloKV) |
| Parámetros totales | 56.823.261.843 (según metadatos del Hub) |
| Parámetros activos | no disponible (la denominación A3B sugiere ~3B activos, sin dato confirmado en la ficha) |
| Longitud de contexto | 256K tokens (264K aproximados; pools de 167K–398K en 24 GiB y 3,81M–5,71M en 32 GiB) |
| Tipos de cuantización | BF16 nativo (modelo en ficha); existen variantes FP8 e INT4 del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (113,9 GB de tamaño de repositorio; ~106,1 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina diez capas de atención completa o dispersa con treinta bloques GatedDeltaNet de estado recurrente. El índice disperso de Qwen4 (`QSAIndexer`) y los buffers de estado recurrente de GatedDeltaNet se mantienen sin cambios en esta variante SoloKV.

La innovación principal es SoloKV / DELOS: colapsa las diez cachés KV de atención en una única caché global compartida desde el primer token, conservando el 100 % de los tokens históricos y sin aplicar expulsión de tokens. Se ofrecen cuatro niveles nominales de compresión (5x, 10x, 20x y 40x), que corresponden a representaciones de caché KV compartida de 16, 8, 4 y 4 bits de medio ancho, con tamaños de 20.480 B a 1.180 B o 576 B por token, incluyendo escalas de grupo de 64 y canales rotatorios de mayor precisión. Los pesos BF16 base no se modifican; el ajuste de SoloKV consiste en calibrar conjuntamente las cuatro cabeceras de caché.

No se dispone de información sobre la composición del conjunto de entrenamiento, el número de tokens vistos ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino (según etiquetas de idioma del modelo).
- Razonamiento y matemáticas: capacidades derivadas del modelo base MoE Qwen4-35B-A3B.
- Generación y edición de código, con soporte de clientes de agentes de código vía API compatible con OpenAI.
- Capacidad multimodal: la etiqueta `image-text-to-text` aparece en los metadatos del Hub; el pipeline declarado es `text-generation`.
- Razonamiento agéntico de varios pasos y sesiones concurrentes de agente con contextos de hasta 48K tokens cacheados.
- *Prefix caching* automático nativo con tasas de acierto del 99,3 % en reutilización de sesiones.
- Decodificación especulativa nativa (MTP) con hasta 213–224 tok/s en generación interactiva de un solo flujo.
- No consta soporte explícito de *tool calling* en la ficha; se infiere parcialmente por la compatibilidad con clientes de agentes.

## Casos de uso

- Análisis y revisión de repositorios completos: con ventana de 256K tokens y caché KV compartida de 1.180 B por token, el modelo puede mantener en contexto múltiples archivos fuente y documentación sin superar la VRAM disponible en una A100 80G o H200.
- Agentes de codificación locales en estación de trabajo: la API compatible con OpenAI expuesta por `vLLM serve` permite conectar Cursor, OpenCode, Cline, Roo Code, Cherry Studio y Open WebUI con sesiones de agente de 48K tokens almacenadas en caché automática.
- Servicio multi-tenant con un solo GPU de 24 GiB: los pools de 167K–398K tokens permiten atender varias conversaciones cortas concurrentes o una de contexto muy largo sobre RTX 3090 o RTX 4090.
- Razonamiento sobre documentos legales o financieros de larga extensión: la ventana de 256K y la retención total de tokens históricos son adecuadas para tareas de sumarización y respuesta a preguntas sobre contratos y expedientes extensos sin necesidad de RAG obligatorio.
- Evaluación de modelos y experimentos de investigación en contexto largo: los resultados NIAH (25/25 aciertos entre 8K y 256K con 25 celdas distractoras) permiten usar este modelo como referencia reproducible en pruebas de recuperación en contexto.
- Clientes de lenguajes chino e inglés con contexto extenso: para sistemas de atención o soporte que operen en zh/en, la ventana de 256K evita truncar historiales conversacionales o documentos largos.
- Despliegue con GPU de consumo y offload a RAM del sistema: la variante SoloKV-INT4 del mismo autor permite ejecutar el modelo en 24–32 GB de VRAM, o en 12–16 GB con al menos 48 GB de RAM de sistema.

## Benchmarks y rendimiento

Los datos publicados en la ficha comparan caché KV de diez capas estándar frente a SoloKV-FP8 (10x) e INT4 (20x), sobre el modelo base Qwen4-35B-A3B-FP8:

| Métrica | KV estándar (10 capas) | SoloKV-FP8 (10x) | SoloKV-INT4 (20x) |
|---|---:|---:|---:|
| NIAH multidistractor 8K–256K (25 celdas) | 100 % (25/25) | 100 % (25/25) | 100 % (25/25) |
| Perplejidad autorregresiva | 3,08 | 3,02 | 3,05 |
| Solapamiento Top-5 / deriva KL por paso | — | 99,2 % / 0,027 | 99,5 % / 0,029 |
| Prefill de contexto largo (64K) | 27,4K tok/s | 27,8K tok/s | 28,2K tok/s |
| Decodificación por lotes paginada (B=32) | 1.427 tok/s | 1.475 tok/s | 1.474 tok/s |

Métricas de gestión de memoria y throughput adicionales:

| Escenario | Resultado |
|---|---:|
| Huella KV a 1M tokens (estándar 10 capas) | 20,00 GB (~8,0 GB NVFP4) |
| Huella KV a 1M tokens (SoloKV 20x / 40x) | 1,15 GB / 0,56 GB |
| Pool de tokens en GPU de 24 GiB | 167K–398K (frente a 40K estándar) |
| Pool de tokens en GPU de 32 GiB | 3,81M–5,71M (frente a 0,42M estándar) |
| Generación interactiva con MTP | 213–224 tok/s |
| Tasa de acierto de prefix caching en reutilización | 99,3 % (8 sesiones de 48K concurrentes en 32 GB) |

No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en BF16 ocupa ~106,1 GiB, por lo que se recomienda GPU de 80 GB o superior con `--gpu-memory-utilization 0.95`. Para 24–32 GB existe la variante SoloKV-INT4 (~35,3 GiB en repositorio, ejecutable con offload a RAM) y para 36–48 GB+ la variante SoloKV-FP8 (~56,3 GiB).
- Con SoloKV activado, un pool de KV de 1M tokens ocupa 1,15 GB (nivel 20x) o 0,56 GB (nivel 40x).
- GPU recomendadas: A100 80G, H100, H200, RTX PRO 6000, B200 para BF16 completo. Para variantes cuantizadas: RTX 3090 o RTX 4090 (24 GiB) y RTX 5090 (32 GiB) con SoloKV-INT4; GPU de 36–48 GB con SoloKV-FP8.
- En GPU de consumo de 24 GiB, SoloKV permite ventanas efectivas de 167K–398K tokens, frente a un máximo de 40K con caché KV estándar.
- Opciones de despliegue: vLLM 0.36+ con activación automática vía `vllm.general_plugins` o mediante el CLI `solokv serve ... --mtp`; el plugin también gestiona *prefix caching* y MTP nativo. No consta soporte documentado de llama.cpp, Ollama ni TGI en la ficha.
- Throughput estimado: prefill a 64K de 27,8K tok/s, decodificación paginada con B=32 de 1.475 tok/s, generación interactiva con MTP de 213–224 tok/s.

## Comparativa con modelos similares

| Modelo | Param. totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-SoloKV-BF16 | 56,8B | 256K | Apache 2.0 | Hub (solokv) | Pesos BF16 nativos con SoloKV; GPU 80 GB+ |
| Qwen4-35B-A3B-SoloKV-FP8 | no disponible | 256K | Apache 2.0 | Hub (solokv) | ~56,3 GiB; GPU 36–48 GB+ |
| Qwen4-35B-A3B-SoloKV-INT4 | no disponible | 256K | Apache 2.0 | Hub (solokv) | ~35,3 GiB; GPU 24–32 GB |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | no disponible en esta ficha | Apache 2.0 | Hub (Qwen) | Sin caché KV compartida; huella KV estándar 10 capas |

En la información disponible no se detallan otros modelos comparables externos a la familia.

## Limitaciones y advertencias

- Riesgo de alucinación estándar en modelos de lenguaje de gran tamaño; la ficha no aporta tasas específicas.
- Idiomas soportados declarados únicamente inglés y chino; el rendimiento en castellano no está documentado.
- SoloKV requiere vLLM 0.36 o superior; versiones anteriores u otros servidores de inferencia no están soportados según la documentación.
- Los cuatro niveles de compresión de caché KV (5x, 10x, 20x, 40x) introducen deriva KL medible (0,027–0,029 por paso en niveles FP8 e INT4); en aplicaciones de alta sensibilidad a fidelidad conviene usar el nivel más conservador.
- El modelo está etiquetado como `image-text-to-text` en los metadatos del Hub, pero el pipeline declarado es `text-generation`; la variante BF16 se puede lanzar con `--language-model-only` y no documenta capacidades de visión.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B.
- El repositorio muestra 0 descargas y 0 likes en el momento de la ficha; no hay evidencia pública de uso en producción.
- El modelo de pesos en BF16 requiere 80 GB+ de VRAM sin offload; el offload a RAM del sistema solo se documenta para la variante INT4.
- El tamaño de repositorio es de 113,9 GB, lo que condiciona el almacenamiento local de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-BF16
- Repositorio GitHub SoloKV: https://github.com/Alexios-M/SoloKV
- Documentación en chino: https://github.com/Alexios-M/SoloKV/blob/main/README_ZH.md
- Paper DELOS (Zenodo): https://doi.org/10.5281/zenodo.25782297
- Variante Caches: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-Caches
- Variante INT4: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-INT4
- Variante FP8: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ModelScope mirror: https://modelscope.cn/models/MyagentGPT/Qwen4-35B-A3B-SoloKV-BF16
