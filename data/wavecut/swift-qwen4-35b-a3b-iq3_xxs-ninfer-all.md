# WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all

## Resumen

Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all es una conversión cuantizada del modelo Swift-Qwen4-35B-A3B de UkisAI, un fine-tune de Qwen4-35B-A3B orientado a reducir el número de tokens de razonamiento. El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, con 256 expertos enrutados por capa (se activan ocho) más un experto compartido. La conversión la firma WaveCut y usa el formato propietario `.ninfer` del motor de inferencia NInfer-all, no GGUF estándar.

La relevancia de esta ficha radica en que es un artefacto altamente especializado: solo funciona con NInfer-all (versión compatible 2026-12-17.4 o superior), un runtime propio que soporta Qwen4, decodificación especulativa MTP, tablas de n-gramas y entrada de imagen. El repositorio ocupa 18,3 GB y requiere descargar además una tabla de n-gramas externa (10,73 GiB en IQ4_NL), lo que eleva el espacio en disco total a unos 27,77 GiB.

Se trata de un modelo multimodal image-text-to-text con licencia Apache 2.0, pensado para despliegues con GPU de gama alta o con estrategias de residencia de expertos en host o disco cuando la VRAM es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer híbrido con atención dispersa y Gated DeltaNet), 256 expertos enrutados + 1 compartido por capa |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (A3B; se activan 8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 4096 tokens en los ejemplos de la model card; contexto máximo no disponible |
| Tipos de cuantización | IQ3_XXS (mezcla: IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q8_0, Q6_K, IQ4_NL, BF16 indexer) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all, no GGUF estándar) |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B totales con 3B activos, derivado de Qwen4-35B-A3B y afinado por UkisAI para reducir el coste de razonamiento ("efficient-thinking"). Cada capa activa ocho de los 256 expertos enrutados más un experto compartido. La arquitectura combina dos mecanismos de atención: atención dispersa en 10 capas (proyecciones Q8_0 con indexador en BF16) y Gated DeltaNet en 30 capas (Q6_K para query, key, value y gate; Q8_0 para salida y proyecciones de control). Incluye hiperconexiones de texto en Q8_0, embeddings de tokens en IQ4_NL y cabeza de salida en Q6_K.

La conversión mantiene los expertos enrutados en sus bloques GGUF originales: proyecciones gate y up en IQ3_XXS (24 capas), IQ3_S (8 capas) e IQ4_XS (8 capas); proyecciones down en IQ3_S (24 capas), IQ4_XS (8 capas) y Q4_K (8 capas). El modelo incluye tokenizer, plantilla de chat, encoder de visión (`mmproj-BF16.gguf` de UkisAI) y un bloque de predicción multi-token (MTP, bloque 40 de Swift con proyecciones y expertos en Q4_K). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo "efficient-thinking" (menos tokens de razonamiento que el modelo base).
- Razonamiento multimodal image-text-to-text mediante el encoder de visión incluido y el flag `--vision` de NInfer-all.
- Decodificación especulativa mediante MTP (multi-token prediction) con `--spec mtp --draft-tokens 2 --lm-head-draft`.
- Aceleración con tablas de n-gramas externas (`--ngram-table`) leídas bajo demanda desde disco.
- Modo sin razonamiento explícito mediante `--no-thinking`.
- Gestión flexible de residencia de expertos: GPU (por defecto), RAM fijada (`--expert-residency host`) o lectura desde disco (`--expert-residency disk`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el MTP apuntan a cargas de razonamiento.

## Casos de uso

- Razonamiento eficiente en producción: el fine-tune de UkisAI reduce los tokens de razonamiento, lo que abarata el coste por consulta en tareas de clasificación, extracción o QA donde no se necesita una cadena de pensamiento larga. Se usaría con `--no-thinking` o con el modo thinking estándar según la tarea.
- Análisis de imágenes con texto: al ser image-text-to-text con encoder de visión incluido, sirve para describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas mediante `ninfer-serve --vision`.
- Despliegue en entornos con VRAM limitada: con `--expert-residency host` o `--expert-residency disk`, el modelo puede ejecutarse en GPUs consumer manteniendo solo pesos no-expertos, contexto y buffers en VRAM, a costa de latencia.
- Generación de código asistida por razonamiento: el modelo base Qwen4-35B-A3B es de propósito general y el MoE con 3B activos ofrece buen rendimiento por token; se integraría en pipelines de autocompletado o revisión de código.
- Investigación sobre cuantización mixta: el artefacto documenta con detalle la mezcla de formatos por componente (IQ3_XXS/IQ3_S/IQ4_XS/Q4_K/Q8_0/Q6_K), lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantización selectiva en MoE.
- Benchmarking de motores de inferencia: al requerir NInfer-all y soportar MTP y tablas de n-gramas, es útil para comparar latencia y throughput entre estrategias de decodificación especulativa.
- Servicio local con API compatible: `ninfer-serve` expone el modelo con `--model-id swift-qwen4-35b-a3b`, apto para prototipos locales de asistentes multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El peso del modelo `.ninfer` es de 17,04 GiB y la tabla de n-gramas IQ4_NL de 10,73 GiB (total 27,77 GiB en disco). La model card indica que la GPU aloja todos los expertos enrutados por defecto, por lo que se necesita VRAM suficiente para ellos más pesos no-expertos, contexto, workspace y buffers de expertos.
- Estrategias de memoria: `--expert-residency host` (RAM fijada) o `--expert-residency disk` (lectura desde archivo) para reducir la VRAM necesaria.
- Tablas de n-gramas alternativas: BF16 (38,15 GiB) recomendada si hay espacio; Q8_0 (20,27 GiB) también funciona.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no confirmado; depende de la estrategia de residencia de expertos elegida.
- Opciones de despliegue: exclusivamente NInfer-all (binario `ninfer` / `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato `.ninfer`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all | 35B totales / 3B activos | 4096 en ejemplos (máx. no disponible) | `.ninfer` | Apache 2.0 | Solo NInfer-all |
| ukisai/Swift-Qwen4-35B-A3B-GGUF (base) | 35B / 3B activos | no disponible | GGUF | Apache 2.0 | GGUF estándar |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

La diferencia clave frente al GGUF base es el formato propietario `.ninfer` y la dependencia de NInfer-all, que aporta MTP, tablas de n-gramas y residencia de expertos configurable. Frente al Qwen4-35B-A3B original, el fine-tune de UkisAI reduce tokens de razonamiento. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Dependencia total de NInfer-all (build 2026-12-17.4 o superior); no funciona con runtimes estándar como llama.cpp, vLLM u Ollama.
- Requiere descargar dos archivos y una tabla de n-gramas externa; el espacio total en disco sube a 27,77 GiB con la tabla IQ4_NL.
- La model card advierte de que aparecerá un warning si se usa una tabla distinta a IQ4_NL porque el modelo registra esa tabla por defecto.
- El contexto mostrado en los ejemplos es de 4096 tokens; el máximo real no está documentado.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia del runtime pueden condicionar el despliegue en producción.
- El autor solicita patrocinio para mantener los alquileres de GPU de NInfer-all, lo que indica que el proyecto depende de financiación externa y su continuidad no está garantizada.
- No hay benchmarks publicados, por lo que el rendimiento real frente a alternativas no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ3_XXS-NInfer-all
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Fine-tune Swift de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Guía de Qwen4 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md
- Contacto del autor: https://selit.ski/#contact
