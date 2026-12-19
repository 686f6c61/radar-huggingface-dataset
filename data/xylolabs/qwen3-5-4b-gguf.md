# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-GGUF es la conversión a formato GGUF del modelo Qwen3.5-4B de Alibaba, preparada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer causal de 4.205.751.296 parámetros (aproximadamente 4B) con arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuerta, y que además incorpora un codificador de visión para entrada multimodal.

El paquete GGUF contiene únicamente el decodificador de texto; la torre de visión se distribuye por separado en ficheros `mmproj` y el bloque MTP (multi-token prediction) se omite en esta conversión. El repo incluye 18 cuantizaciones distintas, desde Q8_0 (4.477 GB) hasta IQ1_S (1.363 GB), con métricas de divergencia KL frente a BF16 medidas en WikiText-2, chat y texto coreano/código, lo que permite elegir el nivel de compresión según las restricciones de memoria.

Su relevancia radica en que ofrece una vía práctica para ejecutar un modelo multimodal de última generación en hardware de consumo: las cuantizaciones Q4_K_M (2.910 GB) y Q5_K_M (3.072 GB) mantienen una divergencia KL inferior a 0.01 y aciertan 29/33 preguntas directas y 6/7 de razonamiento, igual que el modelo BF16 de referencia. La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida: Gated DeltaNet (atención lineal) + Gated Attention; 32 capas; layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 4.205.751.296 (~4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (etiquetas del repo); el modelo base declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix incluida (`Qwen3.5-4B-Q4_K_M.imatrix.gguf`); mmproj separado en BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Gated Attention clásica, en un patrón de 3:1 por cada grupo de 8 capas. La dimensión oculta es 2560, el embedding de tokens es de 248320 (con padding) y el total de capas es 32. Según la model card del modelo base, esta combinación busca alto throughput de inferencia con baja latencia y coste reducido.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales (visión y texto), escalado de reinforcement learning sobre entornos con millones de agentes y una infraestructura de RL asíncrona. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó DPO o RLHF concreto. La conversión GGUF de Xylolabs se limita al decodificador de texto; la torre de visión se ofrece como ficheros `mmproj` independientes y el bloque MTP se excluye.

## Capacidades

- Generación de texto en inglés y coreano (idiomas etiquetados en el repo); el modelo base declara cobertura de 201 idiomas y dialectos.
- Razonamiento y modo de pensamiento (thinking mode): la evaluación del repo distingue 33 preguntas directas y 7 preguntas de razonamiento.
- Comprensión visual mediante los ficheros `mmproj` separados (entrada de imagen en llama.cpp con `--mmproj`).
- Generación de código: el repo evalúa divergencia KL sobre texto de código retenido.
- Conversación multi-turno con plantilla de chat Qwen (el ejemplo usa `--jinja`).
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, aunque el modelo base se describe como orientado a agentes.
- Capacidades de agente y razonamiento multi-paso: el modelo base menciona entrenamiento con RL sobre entornos de agentes a gran escala.
- Capacidades matemáticas: no se detallan en la información disponible.

## Casos de uso

- Asistente de chat local en GPU de consumo: con Q4_K_M (2.910 GB) o Q5_K_M (3.072 GB) el modelo cabe en tarjetas de 8 GB de VRAM y mantiene divergencia KL inferior a 0.01 frente a BF16, adecuado para asistentes personales en inglés o coreano.
- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con plantilla Qwen y contexto configurable (el ejemplo usa 32768 tokens), lo que permite gestionar hilos largos de soporte con historial extenso.
- Procesamiento de documentos con imágenes: usando los ficheros `mmproj` (BF16 o Q8_0) junto al decodificador en llama.cpp, se pueden extraer y resumir información de capturas, formularios o diagramas en flujos locales sin enviar datos a la nube.
- Generación y revisión de código en entornos con memoria limitada: las cuantizaciones IQ4_NL (2.580 GB) o Q4_K_S (2.567 GB) permiten ejecutar el modelo en portátiles con 8 GB de RAM/VRAM para autocompletado y revisión de código en inglés.
- Despliegue en servidores sin GPU: las variantes Q3_K_M (2.293 GB) o IQ3_M (2.169 GB) permiten inferencia en CPU con llama.cpp para tareas de clasificación, resumen o extracción de información donde la latencia no es crítica.
- Prototipado de agentes con tool calling: el modelo base está entrenado con RL sobre entornos de agentes; en llama.cpp se puede integrar con `--jinja` para plantillas que incluyan llamadas a herramientas en pipelines de automatización.
- Evaluación comparativa de cuantizaciones: el repo publica métricas KL y de aciertos por cuantización, útil para equipos que necesitan elegir el punto de equilibrio entre tamaño y calidad en producción.

## Benchmarks y rendimiento

El repo publica métricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con llama.cpp `e4b620af` (`-ngl 99`) sobre WikiText-2, chat con plantilla Qwen retenido y texto coreano y de código retenido. La columna "Answers" cuenta respuestas correctas a 33 preguntas directas y 7 de razonamiento (BF16 obtiene 29 + 7).

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Answers |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4.477 GB | 0.0017 | 0.0011 | 0.0010 | 29/33 + 6/7 |
| Q6_K | 3.461 GB | 0.0047 | 0.0032 | 0.0034 | 29/33 + 6/7 |
| Q5_K_M | 3.072 GB | 0.0077 | 0.0084 | 0.0071 | 29/33 + 6/7 |
| Q4_K_M | 2.910 GB | 0.0094 | 0.0090 | 0.0108 | 29/33 + 6/7 |
| IQ4_NL | 2.580 GB | 0.0219 | 0.0215 | 0.0235 | 30/33 + 6/7 |
| Q4_K_S | 2.567 GB | 0.0204 | 0.0207 | 0.0218 | 31/33 + 6/7 |
| IQ4_XS | 2.477 GB | 0.0230 | 0.0227 | 0.0237 | 30/33 + 5/7 |
| Q3_K_M | 2.293 GB | 0.0511 | 0.0673 | 0.0568 | 30/33 + 6/7 |
| IQ3_M | 2.169 GB | 0.0872 | 0.0948 | 0.0960 | 28/33 + 6/7 |
| IQ3_S | 2.146 GB | 0.0910 | 0.0962 | 0.0991 | 27/33 + 6/7 |
| IQ3_XXS | 1.949 GB | 0.1132 | 0.1449 | 0.1210 | 29/33 + 3/7 |
| Q2_K | 1.909 GB | 0.1472 | 0.1585 | 0.1628 | 28/33 + 5/7 |
| IQ2_M | 1.760 GB | 0.1786 | 0.1966 | 0.1968 | 29/33 + 7/7 |
| IQ2_S | 1.659 GB | 0.2798 | 0.3209 | 0.3159 | 28/33 + 2/7 |
| IQ2_XS | 1.637 GB | 0.2857 | 0.3970 | 0.3279 | 26/33 + 5/7 |
| IQ2_XXS | 1.520 GB | 0.3807 | 0.4882 | 0.4649 | 19/33 + 1/7 |
| IQ1_M | 1.430 GB | 1.1515 | 1.3484 | 1.6195 | 6/33 + 0/7 |
| IQ1_S | 1.363 GB | 1.7493 | 1.9556 | 2.4277 | 1/33 + 0/7 |

Las cuantizaciones marcadas en la model card como "below 4.5 bpw" están destinadas a entornos con memoria muy limitada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.5 GB (IQ2_XXS, 1.520 GB) y 4.5 GB (Q8_0, 4.477 GB) para los pesos, más overhead de contexto KV. Con 32K de contexto el consumo adicional depende de la implementación de llama.cpp.
- GPU recomendadas: NVIDIA H200 es la usada para medir las métricas; cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: sí. Q4_K_M (2.910 GB) y Q5_K_M (3.072 GB) caben en tarjetas de 8 GB como RTX 3060, RTX 4060 o RTX 4070; Q8_0 (4.477 GB) cabe en 8 GB con contexto moderado.
- Opciones de despliegue: llama.cpp (requiere `cd959ba` o posterior), con soporte CUDA, Metal y CPU; llama-server con `--jinja -ngl 99 -c 32768`; el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta conversión GGUF está pensada para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; las métricas publicadas son de calidad (KL y aciertos), no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-GGUF | ~4B | no disponible (ejemplo con 32K) | Apache 2.0 | GGUF (18 cuantizaciones) | Decodificador de texto; visión vía mmproj separado |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Apache 2.0 | safetensors (Transformers) | Modelo base completo con torre de visión integrada |
| Qwen3-VL (generación anterior) | no disponible | no disponible | no disponible | no disponible | La model card del base indica que Qwen3.5 supera a Qwen3-VL en razonamiento, código, agentes y visión |

No se dispone en la información proporcionada de datos de otros modelos GGUF comparables de 4B con cuantizaciones publicadas.

## Limitaciones y advertencias

- La conversión GGUF excluye el bloque MTP y separa la torre de visión en ficheros `mmproj`; sin ellos, el modelo solo procesa texto.
- La cuantización por debajo de 4.5 bpw (Q3_K_M e inferiores) degrada notablemente la calidad: IQ1_S reduce los aciertos a 1/33 + 0/7 y multiplica la divergencia KL por más de 1000 frente a Q8_0.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad en la información disponible; como todo modelo de 4B, puede generar contenido plausible pero incorrecto.
- Idiomas: el repo etiqueta solo en y ko; aunque el modelo base declara 201 idiomas, la calidad en castellano no está verificada en esta conversión.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-4B por si hubiera condiciones adicionales no reflejadas en la información disponible.
- Requiere llama.cpp `cd959ba` o posterior; versiones anteriores pueden no cargar correctamente la arquitectura híbrida.
- El ejemplo de ejecución usa `-c 32768`; no se especifica la longitud máxima de contexto soportada por el modelo base.
- El repo ocupa 42.4 GB por incluir las 18 cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
- Gráfico de KL media: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/resolve/main/accuracy-top1-dark.png
