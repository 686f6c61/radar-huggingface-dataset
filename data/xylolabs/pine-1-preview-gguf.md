# Xylolabs/Pine-1-Preview-GGUF

## Resumen

Pine-1-Preview es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Xylolabs, afinado a partir de Qwen/Qwen4-35B-A3B para tareas de razonamiento, programación y uso de herramientas en coreano e inglés. La arquitectura combina capas de Gated DeltaNet con atención dispersa (sparse attention), un codificador de visión y una cabeza MTP (multi-token prediction) nativa para decodificación especulativa. Cuenta con 35.000 millones de parámetros totales, de los cuales 3.000 millones se activan por token, más una tabla de embeddings n-gram de 20.000 millones adicionales.

Esta ficha describe la variante cuantizada Pine-1-Preview-GGUF, publicada por Xylolabs para su uso con llama.cpp. Incluye cuantizaciones Q8_0 y Q4_K_M, proyectores de visión separados (mmproj), sidecars MTP independientes y tablas PLE (per-layer embedding) intercambiables para descargar a RAM de CPU. La relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 35B en GPUs de consumo (32 GB) o estaciones con 36-48 GB de memoria unificada, con licencia Apache 2.0.

El repositorio GGUF ocupa 138 GB en total y el modelo base tiene 56.376.690.560 parámetros de pesos completos según los metadatos del Hub. Requiere llama.cpp build b12969 o superior para soportar `--ple` y `draft-mtp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE (Gated DeltaNet + Sparse Attention) + Vision Encoder + Native MTP |
| Parametros totales | 35B (+ 20B de embeddings n-gram) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (principales); PLE en Q8_0 e IQ4_NL; mmproj en BF16 y Q8_0; MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | Coreano e inglés (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Pine-1-Preview emplea una arquitectura híbrida MoE con 40 capas organizadas como 10 bloques de (3 × Gated DeltaNet + 1 × Sparse Attention), dimensión oculta de 2.048 y cabezas Gated DeltaNet de 32 V / 16 QK con dimensión de cabeza 128. Combina mecanismos de atención lineal (Gated DeltaNet) con atención dispersa, lo que reduce el coste computacional frente a atención completa. Se añade un codificador de visión para entrada image-text-to-text y una cabeza MTP nativa que actúa como drafter especulativo integrado en el propio modelo (`blk.40.*`).

El modelo está afinado a partir de Qwen/Qwen4-35B-A3B para razonamiento, código y uso de herramientas en coreano e inglés. La model card de esta variante GGUF no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles. La innovación técnica destacable en esta variante es la tabla PLE (per-layer embedding) intercambiable, que permite mantener 20B de parámetros de embeddings n-gram en disco o en RAM de CPU (`--lazy-mode auto`), reduciendo la memoria residente en GPU unos 11-13 GB por debajo del tamaño total del archivo.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Generación de código y resolución de problemas de programación.
- Uso de herramientas (tool calling / function calling) y flujos de agentes multi-paso.
- Capacidad multimodal image-text-to-text mediante proyectores de visión separados (mmproj en BF16 o Q8_0).
- Decodificación especulativa nativa con cabeza MTP integrada o con sidecars MTP independientes de mayor precisión.
- Modo conversacional (`--jinja` para plantillas de chat).
- Soporte de cuantización con importance matrix (imatrix) para preservar calidad en Q4_K_M.
- Capacidades multilingües limitadas a coreano e inglés según la model card del modelo base.

## Casos de uso

- Atención al cliente automatizada en coreano e inglés: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos, aprovechando la activación de solo 3B parámetros por token para mantener latencia baja en producción.
- Generación de código en pipelines de CI/CD: con soporte de function calling y modo conversacional, puede integrarse en revisión de código, generación de tests o resolución de incidencias, ejecutándose en una GPU de 32 GB con Q4_K_M.
- Análisis de imágenes con texto asociado: el proyector de visión (mmproj) permite clasificar, describir o extraer información de capturas, documentos escaneados o diagramas, combinando entrada visual con razonamiento textual.
- Asistentes de agentes multi-paso: la cabeza MTP y el soporte de tool calling habilitan bucles de razonamiento con llamadas a herramientas, adecuados para automatización de tareas administrativas o de soporte técnico.
- Despliegue en estaciones de trabajo con memoria unificada: en Macs de 36-48 GB o GPUs de 32 GB, Q4_K_M con `--lazy-mode auto` permite inferencia local sin servidor dedicado, útil para prototipado y entornos de desarrollo.
- Servicio de inferencia de alto rendimiento: en GPUs de 80+ GB (H200, A100 80GB) con Q8_0 y decodificación especulativa MTP, el modelo ofrece mayor fidelidad (KL medio 0.0147) para cargas de producción con requisitos de calidad estrictos.
- Procesamiento de documentación técnica bilingüe coreano-inglés: extracción de información, resúmenes y traducción asistida con contexto conversacional.

## Benchmarks y rendimiento

La model card de la variante GGUF publica métricas de fidelidad de cuantización medidas en NVIDIA H200 con llama.cpp (`-ngl 99`, contexto 512) frente a BF16:

| Cuantizacion | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Answer check |
|---|---:|---:|---|---|---|---|
| Q8_0 | 59,99 GB | 0,014724 | 0,018401 / 93,91% | 0,006530 / 96,96% | 0,019241 / 94,51% | 7/7 |
| Q4_K_M | 35,73 GB | 0,025100 | 0,029135 / 92,55% | 0,011420 / 96,09% | 0,034744 / 92,91% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 35,73 GB en disco, pero con `--lazy-mode auto` la memoria residente se reduce aproximadamente 11-13 GB por debajo del tamaño total del archivo (unos 23-25 GB residentes). Q8_0 ocupa 59,99 GB y requiere 80+ GB de memoria.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precisión), GPUs de 80+ GB para Q8_0; GPUs de 32 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 32 GB (p. ej. RTX 5090 o similar) y en Macs de 36-48 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (build b12969 o superior), llama-server y llama-cli con soporte de `--ple`, `--mmproj`, `--spec-type draft-mtp` y `--jinja`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; la decodificación especulativa MTP con `--spec-draft-n-max 3` está soportada y la model card remite a BENCHMARKS.md para la tasa de aceptación MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Preview-GGUF | 35B MoE (3B activos) + 20B n-gram | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B MoE (3B activos) | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de 30-40B MoE multimodal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés según la model card del modelo base; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de factualidad en la información disponible.
- La cuantización Q4_K_M introduce una divergencia media KL de 0,0251 frente a BF16, con acuerdo top-1 del 92,55% en WikiText-2; para aplicaciones sensibles a la precisión conviene Q8_0.
- La tabla PLE de 20B parámetros requiere gestión explícita (`--ple`, `--lazy-mode auto` o `-ot per_layer_token_embd=CPU`); un uso incorrecto puede provocar consumo excesivo de memoria o errores de carga.
- Requiere llama.cpp build b12969 o superior; versiones anteriores no soportan `--ple` ni `draft-mtp`.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los archivos LICENSE y NOTICE del repositorio.
- La model card no detalla sesgos conocidos, composición del dataset de entrenamiento ni número de tokens; estos datos no están disponibles.
- El modelo es una preview; su estabilidad y soporte a largo plazo no están garantizados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página de Xylolabs: https://xylolabs.com/en/
- Perfil de Hugging Face de Xylolabs: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): ./accuracy-by-size.csv
