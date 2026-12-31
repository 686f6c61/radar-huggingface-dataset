# tuhoiisa/Swift-Qwen4-35B-A3B-UD-GGUF

## Resumen

Swift-Qwen4-35B-A3B-UD-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta del modelo ukisai/Swift-Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) derivado a su vez de Qwen/Qwen4-35B-A3B. Lo publica el usuario tuhoiisa en Hugging Face y su propósito es ofrecer versiones cuantizadas con la metodología Unsloth Dynamic v3.5, pensadas para ejecutarse en llama.cpp, LM Studio, Ollama y Strata v0.2.35+.

El modelo cubre tareas multimodales (image-text-to-text), razonamiento, generación de código y uso agéntico, con soporte multilingüe. La relevancia de esta publicación reside en que permite desplegar un modelo MoE de gran tamaño en hardware más modesto: las cuantizaciones van desde los 22,27 GiB (UD-IQ2_XXS, 2 bits dinámicos) hasta los 47,45 GiB (UD-Q6_K, en tres shards), incluyendo un proyector de visión opcional en BF16 de 0,84 GiB.

La licencia es Apache 2.0 y el repositorio ocupa 172,1 GB en total. Los metadatos del Hub indican 56.376.690.560 parámetros de pesos completos, si bien la nomenclatura del modelo indica 35B de parámetros y 3B activos, dato que no aparece desglosado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags `qwen4_moe`), multimodal image-text-to-text |
| Parámetros totales | 35B (según nombre; metadatos del Hub: 56.376.690.560 parámetros de pesos) |
| Parámetros activos | 3B (según nombre `A3B`; no disponible detalle en la model card) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `--ctx-size 32768` |
| Tipos de cuantización | GGUF: UD-IQ2_XXS, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q6_K (dinámicos, Unsloth Dynamic v3.5) |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión `mmproj-*-BF16.gguf` |

## Arquitectura y entrenamiento

La model card identifica el modelo como Qwen4 MoE (`qwen4_moe`) con capacidades multimodales (`image-text-to-text`), razonamiento, código y comportamiento agéntico. El modelo base es ukisai/Swift-Qwen4-35B-A3B, que a su vez deriva de Qwen/Qwen4-35B-A3B. No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información disponible.

La cuantización emplea perfiles por tensor de Unsloth Dynamic v3.5 y una matriz de importancia (`imatrix`) propia del cuantizador, tuhoiisa/Qwen4-35B-A3B-imatrix, calibrada con `calibration_datav3.txt`. El proyector de visión se distribuye aparte como `mmproj-Swift-Qwen4-35B-A3B-BF16.gguf` (0,84 GiB) y se carga con `--mmproj` en llama.cpp. Las cuantizaciones disponibles son: UD-IQ2_XXS (22,27 GiB), UD-IQ3_XXS (26,84 GiB), UD-Q3_K_XL (28,76 GiB), UD-Q4_K_XL (34,10 GiB) y UD-Q6_K (47,45 GiB, dividido en tres shards por el límite de 50 GB de Hugging Face).

## Capacidades

- Generación de texto conversacional multilingüe.
- Razonamiento y modo de pensamiento (según los tags `reasoning` y `agentic`; la model card no detalla la sintaxis, aunque corresponde a etiquetas think en modelos de esta familia).
- Generación de código (`coding`).
- Capacidades multimodales de imagen a texto mediante el proyector de visión opcional.
- Soporte de agentes y razonamiento en varios pasos (`agentic`).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`) y con llama.cpp, LM Studio, Ollama y Strata v0.2.35+.
- Tool calling / function calling: no disponible su detalle específico en la información proporcionada.
- Idiomas: inglés y multilingüe, sin listado completo de idiomas.

## Casos de uso

- Atención al cliente automatizada: el modelo ofrece etiquetas de razonamiento y agentic, lo que permite gestionar conversaciones multi-turno; la ventana de contexto no está documentada, pero el ejemplo oficial de llama.cpp configura 32 768 tokens.
- Generación de código en producción: el tag `coding` y la compatibilidad con llama.cpp facilitan integrarlo en servidores locales (`llama-server`) para autocompletado o revisión de código.
- Asistentes con visión: con el proyector `mmproj-*-BF16.gguf` se pueden procesar imágenes y texto (por ejemplo, extracción de información de capturas o documentos escaneados).
- Despliegue en equipos con VRAM limitada: la versión UD-IQ2_XXS (22,27 GiB) y UD-IQ3_XXS (26,84 GiB) permiten ejecutar el modelo en GPUs de 24 GB o 32 GB combinando offload a RAM.
- Agentes de flujo de trabajo: el tag `agentic` y la compatibilidad con `--jinja` en llama.cpp habilitan plantillas de chat y llamadas a herramientas en pipelines automatizados.
- Evaluación e investigación de cuantizaciones: el conjunto compara cinco niveles de cuantización del mismo modelo base, lo que facilita estudiar el impacto de la cuantización dinámica en calidad.
- Razonamiento multilingüe: el soporte multilingüe permite usar el modelo en tareas de análisis y resumen en inglés y otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaños de archivo en disco, que suelen aproximar la VRAM necesaria sin offload):
  - UD-IQ2_XXS: 22,27 GiB (23,9 GB).
  - UD-IQ3_XXS: 26,84 GiB (28,8 GB).
  - UD-Q3_K_XL: 28,76 GiB (30,9 GB).
  - UD-Q4_K_XL: 34,10 GiB (36,6 GB).
  - UD-Q6_K: 47,45 GiB (51,0 GB), en tres shards.
  - Proyector de visión: 0,84 GiB adicionales si se usa multimodal.
- GPU recomendadas: no disponibles explícitamente; por tamaño, las cuantizaciones de 2 y 3 bits caben en GPUs de 24-32 GB (por ejemplo, RTX 4090 de 24 GB con offload parcial), mientras que Q4 y Q6 requieren GPUs de 48 GB o superiores (A6000, A100 80 GB, H100).
- Cabe en GPU de consumo: sí, las cuantizaciones UD-IQ2_XXS y UD-IQ3_XXS en tarjetas de 24 GB o superior, probablemente con offload a RAM dependiendo del contexto.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y Strata v0.2.35+ (importación directa de GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-UD-GGUF | 35B (3B activos, según nombre) | No disponible (ejemplo con 32 768) | Apache 2.0 | GGUF | Cuantizaciones Unsloth Dynamic v3.5, multimodal con mmproj |
| ukisai/Swift-Qwen4-35B-A3B | 35B (3B activos, según nombre) | No disponible | No disponible | Pesos originales | Modelo base del cual deriva esta cuantización |
| Qwen/Qwen4-35B-A3B | 35B (3B activos, según nombre) | No disponible | No disponible | No disponible | Arquitectura base original |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (3B activos, según nombre) | No disponible | No disponible | GGUF | Perfiles Dynamic v3.5 usados como referencia, sin el ajuste Swift |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinación; se recomienda validar las salidas en producción.
- El idioma de la model card solo menciona inglés y multilingüe, sin lista detallada; el rendimiento en castellano no está verificado.
- La cuantización UD-IQ2_XXS (2 bits) puede degradar calidad respecto a las versiones de 4 y 6 bits; la model card no aporta métricas de calidad por nivel.
- El proyector de visión es opcional y debe descargarse aparte; el modo texto funciona sin él.
- La longitud de contexto no está documentada oficialmente; el ejemplo de llama.cpp usa 32 768 tokens.
- La discrepancia entre los 35B del nombre y los 56.376.690.560 parámetros de los metadatos del Hub no se explica en la model card.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay señales de uso o validación comunitaria.
- La licencia Apache 2.0 es permisiva para uso comercial, pero conviene revisar los archivos `LICENSE` incluidos por si hay condiciones adicionales de los modelos base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Swift-Qwen4-35B-A3B-UD-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Arquitectura original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfiles dinámicos de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Matriz de importancia: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-imatrix
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/tuhoiisa
