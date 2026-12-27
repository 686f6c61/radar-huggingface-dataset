# Xylolabs/Ling-3.2-air-MLX-4bit

## Resumen

Ling-3.2-air-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con `mlx-lm` en hardware Apple Silicon. El modelo base es un modelo nativo multimodal de pesos abiertos que comparte arquitectura con Ling-3.0-flash-VL, con un diseño híbrido MoE de arquitectura híbrida lineal de 124.000 millones de parámetros totales y 5.500 millones activos, articulado en 35 capas KDA y 7 capas Gated MLA en proporción 5:1, con 512 expertos direccionados y 1 experto compartido (8 activados por token).

La relevancia de esta versión cuantizada reside en que permite ejecutar un MoE de 124B en un equipo con memoria unificada mediante cuantización a 4 bits, con un tamaño de repositorio de 74,5 GB y una divergencia KL media de 0,041219 frente a BF16, con un 91,42-94,41 % de coincidencia top-1 según el conjunto de evaluación. El modelo base está orientado a automatización de flujos de trabajo, razonamiento sobre documentos profesionales, análisis de datos cuantitativo y tareas legales, con mejoras significativas frente a su predecesor en AutomationBench-AA (de 15,7 % a 61 %) y Terminal-Bench 4.0 (de 0 % a 27 %).

Esta ficha describe la versión MLX 4-bit publicada por Xylolabs, que es de solo texto; las capacidades multimodales del modelo base no están garantizadas en este artefacto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, proporción 5:1; 2 capas densas) |
| Parámetros totales | 124B (modelo base) |
| Parámetros activos | 5,5B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX); la familia Xylolabs ofrece también 3-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX); sidecar MTP `model-mtp.safetensors` de 1,78 GB para oMLX |

Otros datos de arquitectura del modelo base: 512 expertos direccionados, 1 experto compartido, 8 expertos activados, 32 cabezas de atención, tamaño oculto 2560, tamaño intermedio de experto 768, tamaño intermedio denso 6144, vocabulario 157184. Tamaño del repositorio: 74,5 GB.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida lineal de mezcla de expertos (hybrid-linear MoE). El apilamiento combina 35 capas KDA (atención lineal) con 7 capas Gated MLA (atención multi-cabeza latente con compuerta) en una proporción de 5:1, más 2 capas densas. El componente MoE cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activos por token, con un tamaño intermedio de experto de 768 y un tamaño oculto de 2560. El vocabulario es de 157.184 tokens. El modelo base comparte arquitectura nativa multimodal con Ling-3.0-flash-VL.

La versión publicada por Xylolabs es una cuantización MLX de 4 bits derivada del commit `d2c0f18ceafe` de inclusionAI/Ling-3.2-air. El código de modelo incluido aplica los clamps de SwiGLU definidos en `config.json`. Se requiere `mlx-lm` 0.32.2 o superior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Automatización de flujos de trabajo: el modelo base obtiene 61 % en AutomationBench-AA frente a 15,7 % del predecesor.
- Razonamiento sobre documentos profesionales: tasa all-pass de 16 % en GDP.pdf frente a 8,4 % del predecesor; Elo de 1340 en AA-Briefcase v1.1 (subida de 353 puntos).
- Tareas de terminal y agentes: 27 % de tasa de aprobación en Terminal-Bench 4.0 frente a 0 % del predecesor.
- Análisis de datos cuantitativo.
- Trabajo legal: 87,7 % de tasa de aprobación de criterios en Harvey LAB-AA v1.1; tasa all-pass de 8,3 % antes de la comprobación de alucinación de material y 0,8 % después.
- Decodificación especulativa MTP (NEXTN) disponible en el modelo base mediante sidecar para oMLX y en la imagen SGLang.
- Capacidades multimodales: atribuidas al modelo base (arquitectura compartida con Ling-3.0-flash-VL); esta versión MLX se anuncia como de solo texto, por lo que no están garantizadas en el artefacto cuantizado.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Automatización de flujos de trabajo empresariales: el modelo base logra 61 % en AutomationBench-AA, lo que lo hace apto para orquestar secuencias de tareas administrativas con llamadas a herramientas y pasos intermedios verificables.
- Razonamiento sobre documentos profesionales extensos: con una tasa all-pass del 16 % en GDP.pdf y Elo de 1340 en AA-Briefcase v1.1, resulta indicado para extracción y síntesis de información en contratos, informes financieros y documentos técnicos de varias decenas de páginas.
- Análisis jurídico asistido: con un 87,7 % de aprobación de criterios en Harvey LAB-AA v1.1, puede emplearse para primera revisión de cláusulas y detección de riesgos contractuales, siempre con supervisión humana por la tasa de alucinación de material.
- Agentes sobre terminal y entornos de línea de comandos: con un 27 % de tasa de aprobación en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en tareas de administración de sistemas y automatización de desarrollo.
- Ejecución local en Apple Silicon: el formato MLX 4-bit de 74,5 GB permite desplegar el modelo con `mlx-lm` en equipos con memoria unificada amplia, sin GPU dedicada, para prototipado y evaluación de agentes en local.
- Investigación sobre cuantización de MoE: la comparativa de divergencia KL entre cuantizaciones de 3, 4, 6 y 8 bits (0,102960, 0,041219, 0,016242 y 0,013633 de KL media) permite estudiar la degradación por cuantización en arquitecturas híbridas lineales MoE.
- Asistentes conversacionales de dominio técnico: la etiqueta `conversational` y el vocabulario de 157.184 tokens lo hacen utilizable para diálogo multirrondo, aunque la longitud de contexto no está publicada.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación de la cuantización de Xylolabs frente a BF16 del modelo base, medida en NVIDIA H200 con el backend CUDA de MLX (`mlx 0.32.5`, `mlx-lm 0.32.3.dev27+g7b35ab571`):

| Cuantización | Tamaño | KL WikiText-2 | top-1 | KL chat | top-1 | KL held-out | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 4-bit | 74,518 GB | 0,060078 | 91,42 % | 0,028995 | 94,41 % | 0,034585 | 93,30 % | 0,041219 | 40/40 |
| Xylolabs MLX 3-bit | 59,418 GB | 0,158470 | 85,41 % | 0,069223 | 91,07 % | 0,081186 | 88,94 % | 0,102960 | 40/40 |
| Xylolabs MLX 6-bit | 104,717 GB | 0,018666 | 95,15 % | 0,012296 | 96,45 % | 0,017765 | 95,75 % | 0,016242 | 40/40 |
| Xylolabs MLX 8-bit | 134,287 GB | 0,014297 | 96,11 % | 0,010946 | 96,73 % | 0,015656 | 95,75 % | 0,013633 | 40/40 |

Resultados publicados del modelo base (inclusionAI/Ling-3.2-air):

| Benchmark | Ling-3.2-air | Predecesor |
|---|---:|---:|
| AutomationBench-AA | 61 % | 15,7 % |
| GDP.pdf (all-pass) | 16 % | 8,4 % |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 | 27 % | 0 % |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios) | 87,7 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass, antes de comprobación de alucinación) | 8,3 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass, tras comprobación de alucinación) | 0,8 % | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 74,5 GB de pesos en 4-bit MLX; la memoria total necesaria será algo superior por los KV caches y la sobrecarga de ejecución. Para las otras cuantizaciones: 59,4 GB (3-bit), 104,7 GB (6-bit), 134,3 GB (8-bit).
- GPU recomendadas: la medición de precisión se realizó en NVIDIA H200 con el backend CUDA de MLX. El destino principal del formato MLX es Apple Silicon con memoria unificada amplia; no se publican requisitos concretos de GPU.
- Cabe en GPU de consumo: los 74,5 GB de pesos en 4-bit no caben en RTX 4090 (24 GB), RTX 3090 (24 GB) ni en la mayoría de torres con VRAM convencional; sí en equipos Apple Silicon con 96-128 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (0.32.2 o superior) con `--trust-remote-code`; oMLX con sidecar MTP (`model-mtp.safetensors`, 1,78 GB); SGLang (imagen `lmsysorg/sglang:dev-Ling`, con decodificación especulativa MTP/NEXTN y optimizaciones de decodificación para Hopper).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Ling-3.2-air MLX 4-bit | 124B totales / 5,5B activos | 4-bit MLX | 74,5 GB | MIT | KL medio 0,041219; ficha actual |
| Xylolabs Ling-3.2-air MLX 3-bit | 124B / 5,5B | 3-bit MLX | 59,4 GB | MIT | KL medio 0,102960; destructivo en calidad, pensado para memoria limitada |
| Xylolabs Ling-3.2-air MLX 6-bit | 124B / 5,5B | 6-bit MLX | 104,7 GB | MIT | KL medio 0,016242 |
| Xylolabs Ling-3.2-air MLX 8-bit | 124B / 5,5B | 8-bit MLX | 134,3 GB | MIT | KL medio 0,013633; cercano a BF16 |
| inclusionAI/Ling-3.2-air (BF16) | 124B / 5,5B | sin cuantizar | no disponible | MIT | Referencia de precisión del modelo base |
| inclusionAI/Ling-3.0-flash-VL | no disponible | no disponible | no disponible | no disponible | Predecesor arquitectónico del modelo base; resultados inferiores en AutomationBench-AA, GDP.pdf, AA-Briefcase y Terminal-Bench |

## Limitaciones y advertencias

- El modelo base presenta tasas bajas de all-pass en tareas estrictas de documentos: 16 % en GDP.pdf y 8,3 % en Harvey LAB-AA v1.1 antes de la comprobación de alucinación de material, que reduce la tasa a 0,8 %. Es un dato relevante para uso legal y financiero en producción.
- La cuantización 4-bit introduce una degradación medible frente a BF16 (KL medio 0,041219 y coincidencia top-1 de 91,42 % en WikiText-2), lo que puede agravar tareas de razonamiento numérico y extracción de datos.
- Esta publicación es una cuantización de terceros (Xylolabs), no la versión oficial de inclusionAI; el código de modelo incluido aplica clamping de SwiGLU y requiere `--trust-remote-code`.
- La versión es de solo texto: las capacidades multimodales del modelo base pueden no estar disponibles.
- Idiomas y longitud de contexto no están declarados, por lo que no se puede evaluar el comportamiento multilingüe ni el caso de uso con ventanas largas.
- La licencia MIT no impone restricciones de uso comercial; deben revisarse no obstante el archivo LICENSE y el NOTICE del repositorio y la licencia del modelo base.
- El tamaño de 74,5 GB en 4-bit limita el despliegue a entornos con memoria unificada o VRAM amplia; las cuantizaciones 3-bit reducen a 59,4 GB a costa de mayor degradación.
- El recuento de descargas (297) y de likes (0) indica una adopción muy baja todavía, con poca validación comunitaria de la cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas legales y de documentos la verificación humana es imprescindible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantización 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Benchmark completo: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit/blob/main/BENCHMARKS.md
- Guía de ejecución de Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Ling-3.2-air en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
