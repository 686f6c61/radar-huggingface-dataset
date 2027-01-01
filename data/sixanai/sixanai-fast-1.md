# SixanAI/SixanAI-Fast-1

## Resumen

SixanAI Fast 1 es un modelo de lenguaje instructivo de latencia ultrabaja desarrollado por SixanAI, afinado a partir de `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` (la variante instructiva cuantizada en 4 bits de Gemma 4 E2B de Google). El objetivo declarado es ofrecer inferencia de alta velocidad para flujos conversacionales rápidos y un cumplimiento robusto de instrucciones. Se distribuye en `transformers` (safetensors, 10,2 GB) y en GGUF cuantizado en 4 bits (3,43 GB), además de un proyector multimodal F16 para visión y audio.

El modelo está marcado como **archivado y reemplazado** por SixanAI Fast 1.1, que según la model card mejora IFEval (+6,84 % en prompt strict, +5,88 % en inst strict) y WinoGrande (+0,71 %) mediante fusión lineal con `alpha = 0.85`, y corrige la compatibilidad del tokenizador con vLLM. Se mantiene público por compatibilidad hacia atrás. Licencia Apache 2.0 y soporte multilingüe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (no disponible el detalle interno) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (BNB en la variante base; GGUF Q4_K_M incluida; cuantizaciones comunitarias estáticas e imatrix) |
| Idiomas soportados | Multilingüe (lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (incluye `mmproj` F16 para multimodal) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B en su versión instructiva cuantizada en 4 bits de Unsloth y se ha afinado con instrucciones usando Unsloth (el autor afirma un entrenamiento 2x más rápido) y TRL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card no detalla innovaciones técnicas concretas de arquitectura.

Se ofrecen artefactos multimodales: un proyector F16 (`sixanai-fast1-F16-mmproj.gguf`, 986 MB) que habilita entrada de imagen y audio en inferencia local, además de cuantizaciones GGUF estáticas e imatrix publicadas por la comunidad (`mradermacher`).

## Capacidades

- Generación de texto conversacional e instrucciones en modo chat.
- Cumplimiento de instrucciones evaluado con IFEval en la model card (valores comparativos frente a la versión 1.1, sin cifras absolutas).
- Razonamiento de sentido común evaluado con WinoGrande.
- Capacidades multimodales (imagen-texto-a-texto) mediante el proyector `mmproj` (incluye visión y audio según los quants comunitarios).
- Soporte multilingüe declarado.
- Compatibilidad con endpoints y con Text Generation Inference (tags del repositorio).
- No se documenta tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- **Chatbots de baja latencia:** el objetivo declarado es la inferencia ultrarrápida, adecuado para interfaces conversacionales donde el tiempo de respuesta condiciona la experiencia.
- **Asistentes embebidos en local:** el GGUF Q4_K_M (3,43 GB) permite ejecutar el modelo en equipos con GPU de consumo mediante Ollama con el `Modelfile` incluido.
- **Aplicaciones con entrada de imagen:** el proyector F16 y las cuantizaciones con `mmproj` permiten flujos de image-text-to-text en local, como descripción o respuesta sobre imágenes.
- **Procesamiento de audio asistido:** el soporte de audio en los quants comunitarios habilita transcripción o respuesta a entradas de audio en pipelines locales.
- **Generación rápida de respuestas multilingües:** para tareas de texto conversational en varios idiomas donde prima el throughput.
- **Migración desde el modelo base:** utilizable como sustituto directo de `gemma-4-E2B-it` cuantizado con la misma API de `transformers` y un pipeline de chat.

## Benchmarks y rendimiento

La model card no publica resultados absolutos de benchmarks; únicamente referencias comparativas con la versión 1.1:

| Benchmark | SixanAI Fast 1.1 vs Fast 1 |
|---|---|
| IFEval (prompt strict) | +6,84 % |
| IFEval (inst strict) | +5,88 % |
| WinoGrande | +0,71 % |

No se han publicado resultados de benchmarks en la información disponible más allá de esta comparativa.

## Requisitos de hardware

- Pesos completos en safetensors: 10,2 GB, requieren GPU con al menos ~16-24 GB de VRAM en bfloat16 con `device_map="auto"`.
- GGUF Q4_K_M: 3,43 GB, ejecutable en CPU y en GPUs de consumo de 6-8 GB de VRAM.
- Proyector multimodal F16: 986 MB adicionales si se usa visión o audio.
- Opciones de despliegue: `transformers`, Ollama (con `Modelfile`), llama.cpp (vía GGUF), Text Generation Inference (etiqueta del repo) y vLLM (la 1.1 corrige compatibilidad de tokenizador).
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SixanAI Fast 1 | no disponible | no disponible | Apache 2.0 | Archivado (reemplazado por 1.1) |
| SixanAI Fast 1.1 | no disponible | no disponible | no disponible | Activo, mejor sensor en IFEval y WinoGrande |
| SixanAI Fast 1.2-CODE | no disponible | no disponible | no disponible | Especializado en código, SQL y depuración |
| Gemma 4 E2B (base) | no disponible | no disponible | Apache 2.0 | Modelo original de Google |

## Limitaciones y advertencias

- Estado archivado: el propio autor recomienda usar SixanAI/SixanAI-Fast-1.1, que corrige problemas de tokenizador con vLLM y mejora IFEval y WinoGrande.
- No se documentan tasas de alucinación ni sesgos conocidos; el modelo es un fine-tune de instrucciones sobre una base cuantizada en 4 bits de Google, por lo que hereda sus posibles sesgos.
- No se proporciona longitud de contexto, número de parámetros ni composición del entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo TERMS.md del autor y la atribución a Google LLC.
- No hay datos publicados de throughput, latencia ni resultados absolutos en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).
- El soporte multimodal depende del proyector y de cuantizaciones comunitarias, no incluido en los pesos `safetensors` principales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Versión sucesora: https://huggingface.co/SixanAI/SixanAI-Fast-1.1
- Modelo especializado en código: https://huggingface.co/SixanAI/SixanAI-Fast-1.2-CODE
- Cuantizaciones GGUF comunitarias: https://huggingface.co/mradermacher/SixanAI-Fast-1-GGUF
- Cuantizaciones imatrix comunitarias: https://huggingface.co/mradermacher/SixanAI-Fast-1-i1-GGUF
- Unsloth (usado para el afinado): https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
