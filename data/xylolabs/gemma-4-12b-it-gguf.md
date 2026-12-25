# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

Gemma 4 12B IT GGUF es una cuantización en formato GGUF del modelo google/gemma-4-12B-it, publicada por Xylolabs para su ejecución con llama.cpp y la librería gguf. El modelo base, desarrollado por Google DeepMind, pertenece a la familia Gemma 4 (E2B, E4B, 12B, 26B A4B y 31B) y se presenta como un modelo multimodal unificado de tipo "encoder-free", que acepta texto, imagen y audio sin codificadores externos, aunque en esta distribución GGUF el codificador visual se entrega en ficheros `mmproj` separados.

El interés de esta publicación radica en que ofrece 18 variantes de cuantización (desde Q8_0 de 12,655 GB hasta IQ1_S de 2,984 GB) con métricas de divergencia KL frente a BF16, lo que permite a profesionales de la inferencia local elegir el compromiso tamaño/precisión con datos concretos. El modelo base lleva pesos completos de 11.907.350.576 parámetros y anuncia una ventana de contexto de hasta 256K tokens y soporte para más de 140 idiomas, con más de 62.000 descargas acumuladas en el Hub.

La ficha resulta relevante ahora porque permite desplegar un modelo de 12B multimodal en GPUs de consumo, con licencia Apache 2.0 y con documentación de cuantizaciones agresivas que sirven para planificar presupuesto de VRAM en entornos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (encoder-free) del modelo base Gemma 4 12B, con soporte de razonamiento; la ficha del modelo base menciona arquitecturas Dense y Mixture-of-Experts en la familia, sin especificar cuál aplica a la variante 12B |
| Parametros totales | 11.907.350.576 (según metadatos del Hub para los pesos completos del modelo base) |
| Parametros activos | no disponible (no se indica que la variante 12B sea MoE) |
| Longitud de contexto | Hasta 256.000 tokens, según la model card del modelo base; el ejemplo de arranque de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M-imat, IQ3_M, IQ3_S, IQ2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (metadatos del repo GGUF); la model card del modelo base indica más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); codificador visual en ficheros `mmproj` separados en Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer multimodal de Google DeepMind del que la model card del repositorio GGUF solo cita, de forma literal, la parte descriptiva del modelo base: la familia Gemma 4 combina arquitecturas Dense y Mixture-of-Experts, maneja entradas de texto, imagen y audio (audio en E2B, E4B y 12B) y genera texto como salida. La aproximación se describe como "unified" y "encoder-free", es decir, sin codificadores externos separados para audio y visión en el flujo estándar, lo que reduce el tamaño de despliegue. En este repositorio GGUF, sin embargo, la visión se carga mediante ficheros `mmproj` independientes al usar llama.cpp.

No se proporcionan en la información disponible datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras. La model card del repositorio de cuantización sí aporta una innovación relevante de proceso: las cuantizaciones son de Xylolabs y se evalúan con tres métricas de divergencia KL frente a BF16 (chat, WikiText-2 y texto retenido de coreano y código) sobre 40 preguntas (33 directas y 7 con modo de razonamiento). La publicación también etiqueta Linux y Windows no aplica; lo que sí se indica es que la revisión del modelo base es `43c9d014` y que el repositorio ocupa 106,7 GB en total.

## Capacidades

- Generación de texto conversacional en formato instruct (IT), con soporte de plantilla de chat J‑inja en llama.cpp (flag `--jinja`).
- Modo de razonamiento: la evaluación del autor distingue 33 preguntas directas y 7 preguntas "thinking", lo que confirma capacidad de razonamiento interno mediante etiquetas think.
- Entrada de imagen y audio en el modelo base (multimodal de texto, imagen, audio y vídeo en E2B/E4B/12B), habilitada en llama.cpp mediante ficheros `mmproj` Q8_0 o BF16.
- Capacidades multilingües: la model card del modelo base declara soporte de más de 140 idiomas; los metadatos del repositorio GGUF solo listan en y ko.
- Generación de código: el propio esquema de evaluación incluye texto retenido de código y de coreano frente a BF16.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` aparece en los metadatos del Hub.
- No se documenta en la información disponible soporte de tool calling ni de function calling.

## Casos de uso

- Despliegue local en portátil o estación de trabajo con GPU de consumo: usar `gemma-4-12B-it-Q4_K_M.gguf` (7,119 GB) con `llama-server -m ... --jinja -ngl 99 -c 16384` permite un asistente conversacional en una GPU de 8-12 GB; la tabla de KL da 0,0510 de divergencia en chat y 33/33 + 7/7 respuestas correctas, por lo que es la cuantización por defecto razonable.
- Entornos con VRAM muy limitada (6-8 GB): servirse de Q4_K_S (6,765 GB), IQ4_NL (6,716 GB) o IQ4_XS (6,376 GB), que mantienen 33/33 + 7/7 respuestas correctas con KL entre 0,066 y 0,085, suficiente para generación de texto y análisis de documentos sin razonamiento crítico.
- Inferencia en CPU pura o mixed CPU/GPU con llama.cpp sin CUDA ni Metal: el autor indica que el modelo corre en CUDA, Metal o CPU, lo que habilita despliegues sin GPU; para esos casos las cuantizaciones de 4 bits son el punto de equilibrio.
- Compresión de coste en servidores con muchas instancias concurrentes: con Q6_K (9,786 GB) o Q8_0 (12,655 GB) se mantiene divergencia KL muy baja (0,0082 y 0,0026 en chat), útil cuando se requiere fidelidad de salida alta para tareas de código o localización.
- Atención al cliente multilingüe en inglés y coreano: los metadatos del repo confirman en y ko, y el modelo base declara más de 140 idiomas; un `llama-server` con plantilla J‑inja puede servir conversaciones multi-turno con contexto amplio.
- Procesamiento de imagen y audio local: añadiendo `--mmproj mmproj-gemma-4-12B-it-Q8_0.gguf` se habilita entrada visual (por ejemplo OCR o descripción de capturas) sin depender de servicios externos, siempre que la VRAM sume el tamaño del proyector.
- Integración en agentes de desarrollo mediante descarga directa: la model card ofrece un flujo rápido con `hf download Xylolabs/gemma-4-12B-it-GGUF --include gemma-4-12B-it-Q4_K_M.gguf` pensado para automatizarse desde un agente de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de divergencia KL frente al modelo BF16 y la tasa de respuestas correctas sobre 40 preguntas (33 directas y 7 con modo de razonamiento).

| Cuantización | Tamaño | Chat KL | WikiText-2 KL | Held-out KL | Respuestas |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 12,655 GB | 0,0026 | 0,0038 | 0,0033 | 33/33 + 7/7 |
| Q6_K | 9,786 GB | 0,0082 | 0,0105 | 0,0093 | 33/33 + 7/7 |
| Q5_K_M | 8,414 GB | 0,0134 | 0,0116 | 0,0111 | 33/33 + 7/7 |
| Q4_K_M | 7,119 GB | 0,0510 | 0,0409 | 0,0392 | 33/33 + 7/7 |
| Q4_K_S | 6,765 GB | 0,0693 | 0,0657 | 0,0606 | 33/33 + 7/7 |
| IQ4_NL | 6,716 GB | 0,0738 | 0,0671 | 0,0664 | 33/33 + 7/7 |
| IQ4_XS | 6,376 GB | 0,0851 | 0,0713 | 0,0656 | 33/33 + 7/7 |
| Q3_K_M-imat | 6,023 GB | 0,1797 | 0,1382 | 0,1160 | 33/33 + 7/7 |
| IQ3_M | 5,734 GB | 0,1853 | 0,1847 | 0,1719 | 33/33 + 7/7 |
| IQ3_S | 5,528 GB | 0,2284 | 0,2473 | 0,2155 | 33/33 + 7/7 |
| Q2_K | 4,643 GB | 0,3981 | 0,3656 | 0,3139 | 32/33 + 7/7 |
| IQ3_XXS | 4,640 GB | 0,3836 | 0,3435 | 0,2971 | 31/33 + 7/7 |
| IQ2_M | 4,213 GB | 0,5865 | 0,4932 | 0,4469 | 31/33 + 7/7 |
| IQ2_S | 4,080 GB | 0,7889 | 0,6977 | 0,6400 | 28/33 + 5/7 |
| IQ2_XS | 3,888 GB | 1,1804 | 1,2400 | 0,9801 | 13/33 + 6/7 |
| IQ2_XXS | 3,568 GB | 1,4052 | 1,6921 | 1,4356 | 13/33 + 2/7 |
| IQ1_M | 3,203 GB | 5,6552 | 5,7576 | 5,9622 | 0/33 + 0/7 |
| IQ1_S | 2,984 GB | 12,3476 | 12,3926 | 15,2094 | 0/33 + 0/7 |

Referencia de fidelidad: BF16 responde correctamente las 40 preguntas evaluadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del fichero GGUF más overhead de contexto KV. Con Q4_K_M (7,119 GB) caben escenarios de 16K tokens en GPUs de 8-12 GB; con Q8_0 (12,655 GB) se necesita una GPU de 16 GB o más para el mismo contexto.
- CUDA, Metal o CPU: el autor indica que el modelo se ejecuta en los tres backends mediante llama.cpp.
- GPUs de consumo: Q4_K_M y Q4_K_S son aptas para RTX 4060 Ti/4070 de 8-12 GB; Q6_K y Q8_0 requieren RTX 4080/4090 de 16-24 GB. Las cuantizaciones IQ3 y Q3 (alrededor de 5,5-6 GB) caben en GPUs de 8 GB si se reduce el contexto.
- GPUs de centro de datos: A100 (40/80 GB) y H100 (80 GB) permiten Q8_0 con ventanas de contexto largas (la model card del modelo base anuncia hasta 256K tokens, aunque la memoria KV a esa longitud sería prohibitiva en una única GPU).
- Despliegue: llama.cpp (`llama-server`, `llama-cli`) con los flags `--jinja -ngl 99 -c 16384`; el repositorio también menciona compatibilidad con endpoints del Hub. No se mencionan vLLM, TGI, Ollama ni LM Studio en la información disponible, aunque el formato GGUF suele ser utilizable por los clientes habituales de llama.cpp.
- Multimodal: añadir `--mmproj mmproj-gemma-4-12B-it-Q8_0.gguf` o la variante BF16 incrementa la VRAM necesaria en el tamaño del proyector.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Xylolabs/gemma-4-12B-it-GGUF | google/gemma-4-12B-it | Gemma 4 26B A4B / 31B (familia) |
|---|---|---|---|
| Parámetros | 11.907.350.576 (pesos completos del base) | 11.907.350.576 | No disponible en la información proporcionada |
| Contexto | Hasta 256K (modelo base) | Hasta 256K | Hasta 256K (familia Gemma 4) |
| Formatos de pesos | GGUF cuantizado (18 variantes) + mmproj | Pesos originales del modelo base | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Idoneidad de despliegue | Inferencia local vía llama.cpp (CUDA/Metal/CPU) | Requiere framework propio y VRAM de BF16 (aproximadamente 24 GB) | Requiere más VRAM o técnicas de cuantización adicionales |
| Métricas publicadas | KL frente a BF16 y 40/40 respuestas del BF16 | Referencia de comparación | No disponible |
| Disponibilidad | 62.752 descargas en el Hub | Publicado por Google DeepMind | Publicado por Google DeepMind |

No se han encontrado en la información disponible modelos de terceros comparables con datos de benchmarks que permitan una comparativa cuantitativa homogénea.

## Limitaciones y advertencias

- Advertencia de precisión: el propio autor indica que IQ1_M e IQ1_S no producen respuestas utilizables y que IQ2_XS e IQ2_XXS fallan muchas preguntas (13/33 + 6/7 y 13/33 + 2/7 respectivamente). No se recomienda usar cuantizaciones por debajo de 4,5 bpw para razonamiento.
- Fidelidad degradada: por debajo de Q4_K_M la divergencia KL en chat pasa de 0,05 a valores cercanos a 0,18-0,39 (Q3_K_M-imat y Q2_K), lo cual indica deriva apreciable en la distribución de salida.
- Idiomas: los metadatos del repo GGUF solo declaran en y ko; no hay evidencia publicada en el repositorio de rendimiento en castellano, aunque el modelo base declara más de 140 idiomas.
- Visión y audio: en esta distribución GGUF el codificador visual se sirve como `mmproj` independiente, de modo que un despliegue solo con el fichero GGUF pierde la multimodalidad.
- Razonamiento y plantilla: usar `--jinja` es necesario para que la plantilla de chat del Instruct se aplique correctamente; omitirlo puede degradar la calidad de las respuestas.
- Sesgos y alucinaciones: no se documentan en la información disponible sesgos concretos ni una evaluación de alucinación; al ser un modelo Instruct de 12B y con cuantizaciones agresivas, el riesgo de alucinación aumenta en las variantes de menor precisión.
- Licencia: el repositorio y el modelo base se publican bajo Apache 2.0, lo que permite uso comercial; conviene revisar `LICENSE` y `NOTICE` en el repositorio, tal como indica el autor.
- Contexto: la ventana anunciada de 256K tokens no viene acompañada de estimaciones de memoria KV; ejecutarla completa en GPU de consumo no es viable sin técnicas adicionales no descritas en la información.
- Repositorio voluminoso: el repo ocupa 106,7 GB por las 18 variantes y los `mmproj`, por lo que conviene usar descargas selectivas con `--include`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorios en GitHub: https://github.com/google-gemma
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Licencia del modelo: https://ai.google.dev/gemma/docs/gemma_4_license
