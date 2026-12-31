# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-GGUF es una colección de cuantizaciones en formato GGUF del modelo multimodal Qwen3.5-4B, desarrollado por Qwen (Alibaba) y convertido a llama.cpp por Xylolabs. El modelo base es un transformer híbrido de 4.000 millones de parámetros que combina Gated Delta Networks (atención lineal) con atención gated tradicional, e incorpora un codificador de visión para tareas image-text-to-text. La versión GGUF permite ejecutar el decodificador de texto en llama.cpp sobre CUDA, Metal o CPU, con la torre de visión distribuida como archivos `mmproj` separados.

La relevancia de esta ficha radica en que ofrece 18 niveles de cuantización (desde Q8_0 de 4,48 GB hasta IQ1_S de 1,36 GB) con métricas de divergencia KL medidas frente a BF16 en WikiText-2, chat y texto coreano/código, lo que permite elegir el compromiso precisión/tamaño con datos objetivos. Con 52.617 descargas, es una de las distribuciones GGUF más populares del modelo base. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con codificador de visión |
| Parámetros totales | 4.205.751.296 (4B) |
| Parámetros activos | no disponible (no se indica que sea MoE en la información del modelo base) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de despliegue con `-c 32768`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (etiquetas del repo); el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador de texto) + archivos `mmproj` separados para visión |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un modelo de lenguaje causal con codificador de visión, con dimensión oculta de 2560, embedding de tokens de 248.320 (con padding) y 32 capas. El layout oculto es `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`: por cada bloque de tres capas con Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) hay una capa con Gated Attention (16 cabezas). Esta combinación busca alto rendimiento con baja latencia y coste.

Según la model card del modelo base, el entrenamiento incluye pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales (paridad con Qwen3 y superior a Qwen3-VL en razonamiento, código, agentes y comprensión visual), RL escalado en entornos de millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO de forma explícita.

La conversión a GGUF realizada por Xylolabs emplea una importance matrix (`Qwen3.5-4B-Q4_K_M.imatrix.gguf`) y, según el changelog del 2026-12-17, se reconstruyeron 12 cuantizaciones (de IQ1_S a Q4_K_S) con tipos de tensor revisados y calibración GPTQ.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `conversational`, compatible con endpoints).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), mediante archivos `mmproj` separados usados con `llama-mtmd-cli`.
- Razonamiento, código y agentes: el modelo base declara paridad con Qwen3 y superioridad sobre Qwen3-VL en benchmarks de razonamiento, programación, agentes y comprensión visual.
- Capacidades multilingües: etiquetas en/ko en el repo GGUF; el modelo base declara 201 idiomas y dialectos.
- Compatibilidad con plantilla de chat Jinja (`--jinja` en llama-server).
- Ejecución en llama.cpp sobre CUDA, Metal o CPU.

## Casos de uso

- Asistente conversacional local en equipos con 8 GB de VRAM: con `Q8_0` (4,48 GB) y contexto de 32K cabe en una GPU de 8 GB, permitiendo un chatbot privado sin conexión con calidad cercana a BF16 (KL de 0,0017 en WikiText-2).
- Atención al cliente automatizada multi-turno: la ventana de 32.768 tokens permite mantener historiales largos de conversación; el formato GGUF se integra en llama-server con plantilla Jinja para gestionar roles.
- Análisis de documentos con imágenes: usando `llama-mtmd-cli` con los archivos `mmproj`, se pueden procesar capturas, diagramas o documentos escaneados junto con preguntas en texto.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2/IQ3 (1,5-2,3 GB) permiten ejecutar el modelo en portátiles sin GPU dedicada o en Raspberry Pi, aceptando mayor divergencia KL (0,05-0,38) a cambio de reducir el footprint.
- Generación de código asistida en IDE: el modelo base reporta buen rendimiento en código; la cuantización Q4_K_M (2,91 GB, KL 0,0094) es un compromiso razonable para autocompletado y explicación de código en local.
- Prototipado de agentes con tool calling: al ser compatible con endpoints y con la plantilla Jinja de Qwen, se puede servir con llama-server y conectar a frameworks de agentes para tareas de varios pasos.
- Evaluación comparativa de cuantizaciones: los datos de KL y acuerdo top-1 publicados permiten a investigadores seleccionar la cuantización óptima para su presupuesto de memoria sin reentrenar.

## Benchmarks y rendimiento

La model card del repo GGUF publica métricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con llama.cpp `e4b620af` (`-ngl 99`) sobre WikiText-2, chat con plantilla Qwen y texto coreano/código held-out:

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 4,48 GB | 0,0017 | 0,0011 | 0,0010 |
| Q6_K | 3,46 GB | 0,0047 | 0,0032 | 0,0034 |
| Q5_K_M | 3,07 GB | 0,0077 | 0,0084 | 0,0071 |
| Q4_K_M | 2,91 GB | 0,0094 | 0,0090 | 0,0108 |
| IQ4_NL | 2,58 GB | 0,0219 | 0,0215 | 0,0235 |
| Q4_K_S | 2,57 GB | 0,0204 | 0,0207 | 0,0218 |
| IQ4_XS | 2,48 GB | 0,0230 | 0,0227 | 0,0237 |
| Q3_K_M | 2,29 GB | 0,0511 | 0,0673 | 0,0568 |
| IQ3_M | 2,17 GB | 0,0872 | 0,0948 | 0,0960 |
| IQ3_S | 2,15 GB | 0,0910 | 0,0962 | 0,0991 |
| IQ3_XXS | 1,95 GB | 0,1132 | 0,1449 | 0,1210 |
| Q2_K | 1,91 GB | 0,1472 | 0,1585 | 0,1628 |
| IQ2_M | 1,76 GB | 0,1786 | 0,1966 | 0,1968 |
| IQ2_S | 1,66 GB | 0,2798 | 0,3209 | 0,3159 |
| IQ2_XS | 1,64 GB | 0,2857 | 0,3970 | 0,3279 |
| IQ2_XXS | 1,52 GB | 0,3807 | 0,4882 | 0,4649 |
| IQ1_M | 1,43 GB | 1,1515 | 1,3484 | 1,6195 |
| IQ1_S | 1,36 GB | 1,7493 | 1,9556 | 2,4277 |

Las cuantizaciones marcadas en la model card como "below 4.5 bpw" están destinadas a entornos con memoria limitada. El repo incluye además gráficos de KL medio y acuerdo top-1, y un archivo `BENCHMARKS.md` con acuerdo top-1 para todos los archivos. No se publican en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta conversión GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: `Q8_0` (4,48 GB) cabe en una GPU de 8 GB con contexto de 32K según la model card; `Q4_K_M` (2,91 GB) y cuantizaciones menores caben en GPUs de 4-6 GB.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de KL); el modelo funciona en CUDA, Metal (Apple Silicon) y CPU.
- Cabe en GPU de consumo: sí; `Q8_0` en GPUs de 8 GB (p. ej. RTX 3060/4060) y cuantizaciones IQ3/IQ2 en GPUs de 4 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp (requiere commit `cd959ba` o posterior), `llama-server` con `--jinja -ngl 99 -c 32768`, `llama-mtmd-cli` para entrada de imagen; el modelo base también es compatible con Transformers, vLLM, SGLang y KTransformers en formato original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-GGUF | 4B | 32.768 | Apache 2.0 | GGUF + mmproj | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | Transformers | Hugging Face |
| Qwen3-VL (referencia citada en la card) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3 (referencia citada en la card) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo base y con referencias cualitativas a Qwen3 y Qwen3-VL en la model card (el modelo base declara paridad con Qwen3 y superioridad sobre Qwen3-VL). No hay datos numéricos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 4B; no se publican tasas de alucinación.
- Las cuantizaciones por debajo de 4,5 bpw (IQ3, IQ2, IQ1) muestran divergencias KL elevadas (de 0,05 a 2,4), lo que degrada notablemente la calidad; IQ1_S e IQ1_M son prácticamente inutilizables para tareas de precisión.
- Idiomas: el repo GGUF etiqueta solo en y ko; aunque el modelo base declara 201 idiomas, la calidad en castellano u otros idiomas no está verificada en esta conversión.
- La torre de visión se distribuye como archivos `mmproj` separados; sin ellos el modelo solo procesa texto.
- Requiere una versión concreta de llama.cpp (`cd959ba` o posterior); versiones anteriores pueden no cargar correctamente los tipos de tensor revisados.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar el archivo `LICENSE` y las atribuciones.
- Los metadatos del Hub indican 4.205.751.296 parámetros de pesos completos y un tamaño de repo de 42,4 GB (suma de todas las cuantizaciones).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit recomendado de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio Tensix BFP GPTQ (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
