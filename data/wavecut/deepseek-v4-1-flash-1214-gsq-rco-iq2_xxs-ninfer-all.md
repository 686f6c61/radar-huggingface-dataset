# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all

## Resumen

WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all es un artefacto cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (actualización del 14 de diciembre de 2026 de la familia DeepSeek-V4.1-Flash de DeepSeek), preparado por el usuario WaveCut para su fork NInfer-all del motor de inferencia NInfer. Se trata de una cuantización mixta de precisión (GSQ-RCO) con matriz de importancia, orientada a ejecutar un modelo MoE con torre de visión e decodificación especulativa (DSpark) en GPU de consumo como RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.

El artefacto se distribuye como un paquete de 137,34 GiB (147,5 GB en el repositorio de Hugging Face) con los shards de texto copiados tal cual desde el GGUF de Atomic Chat, junto con el drafter DSpark en Q8_0 con expertos enrutados MXFP4 y la torre de visión del release. Su relevancia radica en que permite ejecutar localmente un modelo de la familia DeepSeek-V4.1 con capacidades de visión y decodificación especulativa, algo que normalmente exige infraestructura de centro de datos.

La licencia declarada es MIT, aunque esta se hereda del modelo base y conviene verificar las condiciones del release original de DeepSeek. El pipeline es image-text-to-text y la librería de referencia es ninfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con torre de visión y drafter DSpark para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; el número de bancos de expertos enrutados se describe como 120 banks) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (60 de los 120 bancos de expertos enrutados), IQ2_XXS (42 bancos), IQ2_XS (18 bancos); drafter DSpark en Q8_0 con expertos MXFP4; matriz de importancia (imatrix); GSQ-selected output head; tabla Engram en IQ4_NL |
| Idiomas soportados | no disponibles |
| Licencia | MIT (declarada en la model card; verificar condiciones del modelo base) |
| Formato de pesos | GGUF (formato específico de NInfer v3, con `gguf_*` extendido; no compatible con builds estándar de NInfer) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una arquitectura MoE de DeepSeek con actualización del 14 de diciembre de 2026. La cuantización GSQ-RCO de Atomic Chat adapta las asignaciones RCO (Rate-Constrained Optimization) de ISTA-DASLab del release 1017 al modelo 1214, con una matriz de importancia medida sobre 1214 y una cabeza de salida seleccionada por GSQ (Guided Quantization Selection). Los 120 bancos de expertos enrutados se reparten en tres precisiones: 60 en IQ1_M, 42 en IQ2_XXS y 18 en IQ2_XS, sumando 123,0 GiB de memoria de host para los expertos enrutados.

El artefacto incorpora además el drafter DSpark en Q8_0 con expertos enrutados MXFP4 (procedente del release) y la torre de visión del release, que habilita el pipeline image-text-to-text. Incluye una tabla Engram en IQ4_NL específica de la release 1214 (con filas y digest propios), que el modelo lee exclusivamente en su versión 1214. El encoder de 1214 cambió respecto a 1017: conserva los tokens de control solo donde la plantilla los escribe, de modo que el deletreo de un token especial dentro de un mensaje se trata como texto plano; el frontend DeepSeek de NInfer renderiza los prompts del encoder 1017.

Según las mediciones de Atomic Chat con llama.cpp, el GGUF alcanza una perplejidad de 2,854 frente a 2,515 del release (expertos MXFP4 nativos, pesos densos BF16) y un 85,2% de acuerdo top-1 en texto neutro, así como 2,093 frente a 1,896 y 90,3% de acuerdo en código (12 ventanas de 4.096 tokens). Frente al artefacto GSQ-RCO IQ1_M de 1214 de ISTA-DASLab, este tiene menor perplejidad en los primeros 16 KB del corpus wikitext de NInfer: 1,848 frente a 2,036.

## Capacidades

- Generación de texto y razonamiento en un modelo de la familia DeepSeek-V4.1.
- Capacidades de visión (pipeline image-text-to-text) gracias a la torre de visión del release.
- Decodificación especulativa mediante el drafter DSpark en Q8_0 con expertos enrutados MXFP4.
- Arquitectura MoE con 120 bancos de expertos enrutados para eficiencia de cómputo por token activo.
- Tabla Engram propia de la release 1214 para recuperación de memoria/contexto extendido.
- Soporte de cuantización mixta de precisión por bloques (IQ1_M, IQ2_XXS, IQ2_XS) con matriz de importancia.
- Pipeline de imagen-a-texto (image-text-to-text).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con RTX 3090/4090/5090 o RTX Pro 6000: el artefacto está explícitamente etiquetado para estas GPU y permite ejecutar un modelo MoE de la familia DeepSeek-V4.1 con torre de visión sin depender de infraestructura en la nube, usando el fork NInfer-all.
- Asistentes multimodales en local: al incorporar la torre de visión del release 1214, el modelo puede procesar entradas de imagen y texto en un único pipeline image-text-to-text, adecuado para prototipos de análisis de documentos, capturas de pantalla o descripción de imágenes sin enviar datos a terceros.
- Evaluación de cuantizaciones de precisión mixta: investigadores que comparan configuraciones IQ1_M / IQ2_XXS / IQ2_XS con matriz de importancia pueden reproducir las mediciones de perplejidad y acuerdo top-1 frente al release en BF16/MXFP4, útil para calibrar técnicas de cuantización de MoE.
- Decodificación especulativa de bajo coste: el drafter DSpark incluido permite acelerar la generación mediante razonamiento especulativo, interesante para entornos donde la latencia de decoding es crítica y se dispone de memoria suficiente para mantener el drafter en Q8_0/MXFP4 junto con el modelo principal.
- Experimentación con arquitecturas MoE y Engram: la tabla Engram específica de 1214 y el frontend DeepSeek de NInfer permiten estudiar cómo el modelo lee su propia tabla de memoria en el pipeline de prompts.
- Integración en pipelines de investigación con NInfer-all: dado que el artefacto solo está soportado por el fork NInfer-all (rama `master` desde el commit `8b736a7a8`), encaja en flujos que despliegan el contenedor Docker `ghcr.io/iamwavecut/ninfer-all` o la build nativa del release, sin uso de builds estándar de NInfer.
- Prototipado de aplicaciones de agentes con tool calling y razonamiento multi-paso: no disponible en la información proporcionada (no consta explícitamente en la model card).

## Benchmarks y rendimiento

| Métrica | Este artefacto (IQ2_XXS) | Release (MXFP4/BF16) | GSQ-RCO IQ1_M 1214 | GSQ-RCO IQ1_M 1017 |
|---|---|---|---|---|
| Perplejidad (texto neutro, 12 ventanas de 4.096 tokens, llama.cpp) | 2,854 | 2,515 | no disponible | no disponible |
| Acuerdo top-1 (texto neutro) | 85,2% | referencia | no disponible | no disponible |
| Perplejidad (código) | 2,093 | 1,896 | no disponible | no disponible |
| Acuerdo top-1 (código) | 90,3% | referencia | no disponible | no disponible |
| Perplejidad wikitext NInfer (primeros 16 KB) | 1,848 | no disponible | 2,036 | no disponible |
| Tamaño de fichero | 137,34 GiB | no disponible | ~117,18 GiB (20 GiB menor) | no disponible |
| Expertos enrutados (memoria de host) | 123,0 GiB | no disponible | 107,0 GiB | no disponible |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. Las mediciones anteriores proceden de la model card (Atomic Chat, llama.cpp) y son comparativas entre cuantizaciones, no frente a modelos de referencia externos.

## Requisitos de hardware

- Fichero de pesos de 137,34 GiB (repositorio de 147,5 GB), lo que exige al menos ~137 GiB de almacenamiento para los pesos y capacidad de cargarlos en RAM/VRAM.
- Expertos enrutados en memoria de host: 123,0 GiB (60 bancos IQ1_M, 42 IQ2_XXS, 18 IQ2_XS).
- El artefacto está etiquetado para RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, orientado a configuraciones con offload de expertos a memoria de host (offloading de MoE) más GPU para las capas densas y el drafter.
- No cabe íntegramente en una única GPU de consumo: la distribución típica es GPU + offload a RAM de host con un NVMe de alta velocidad como respaldo, dado el tamaño de los expertos enrutados (123 GiB).
- VRAM estimada de inferencia: no disponible en detalle; dependerá del reparto de expertos activos y del runtime NInfer-all.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` desde el commit `8b736a7a8`, release nativa 2026-12-17.4) o el contenedor Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el fichero. Llama.cpp y vLLM no están soportados por este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / artefacto | Base | Cuantización | Tamaño | Perplejidad wikitext | Perplejidad texto neutro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este artefacto (WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all) | DeepSeek-V4.1-Flash-1214 | IQ1_M/IQ2_XXS/IQ2_XS, DSpark Q8_0+MXFP4 | 137,34 GiB | 1,848 | 2,854 | MIT | HF + NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | DeepSeek-V4.1-Flash-1214 | IQ1_M/GSQ-RCO | ~20 GiB menor (≈117 GiB) | 2,036 | no disponible | MIT | HF + NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | DeepSeek-V4.1-Flash-1017 | IQ1_S–IQ2_S | 117,18 GiB | no disponible | no disponible | MIT | HF + NInfer-all |
| DeepSeek-V4.1-Flash-1214 (release original) | — | MXFP4/BF16 | no disponible | 1,896 (código) | 2,515 | no disponible | HF |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | DeepSeek-V4.1-Flash-1214 | IQ2_XXS-Engram-Q3_K | no disponible | no disponible | no disponible | no disponible | HF |

Alternativas cuantizadas de la misma categoría (GGUF/MoE DeepSeek-V4.1) solo se encuentran dentro de la línea WaveCut/AtomicChat; no hay en la información disponible comparación con modelos de otros proveedores de la misma categoría.

## Limitaciones y advertencias

- Exclusivo de NInfer-all: las builds estándar de NInfer rechazan este fichero; la familia de modelo y los formatos `gguf_*` solo existen en el fork. Se requiere el commit `8b736a7a8` o posterior de la rama `master`, o la release nativa 2026-12-17.4, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Compatibilidad de tabla Engram: el modelo solo lee la tabla Engram de 1214; las revisiones actuales de Atomic Chat mantienen los shards de este build en su carpeta `IQ2_XXS-Engram-Q3_K` junto a una tabla Q3_K que NInfer no lee. La tabla IQ4_NL de la revisión `ba936ab8` es la que coincide.
- Cambio de encoder entre 1017 y 1214: el encoder 1214 conserva tokens de control solo donde la plantilla los escribe, de modo que un token especial escrito en un mensaje se trata como texto plano; el frontend DeepSeek de NInfer renderiza los prompts del encoder 1017, por lo que los prompts con tokens especiales pueden no coincidir con los del release.
- Perplejidad notablemente superior al release: 2,854 frente a 2,515 en texto neutro y 2,093 frente a 1,896 en código, con acuerdos top-1 del 85,2% y 90,3% respectivamente.
- Requisitos de memoria muy elevados: 123 GiB solo para expertos enrutados en memoria de host, más el drafter y la torre de visión; no cabe en una GPU de consumo aislada.
- Licencia MIT declarada, pero heredada del modelo base DeepSeek-V4.1-Flash-1214; no disponible la verificación de condiciones del release original.
- Sesgos conocidos del modelo base, riesgo de alucinación cuantificada indirectamente por la caída de acuerdo top-1 frente al release, y limitaciones de idioma: no disponibles en la información proporcionada.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe sin datos.
- Proyecto con financiación personal: la model card declara que el mantenimiento de NInfer-all y los alquileres de GPU corren a cargo del autor, que busca patrocinadores; riesgo de continuidad del proyecto.
- La disponible solo versión del frontend NInfer-all no está cascada con la actualización del encoder de 1214, lo que puede afectar a plantillas con tokens especiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de origen (Atomic Chat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Métricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Variante GSQ-RCO IQ1_M de 1214 (WaveCut): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Variante GSQ-RCO IQ1_M de 1017 (WaveCut): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram de 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Tabla Engram de 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
