# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all es un artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicado por WaveCut y preparado específicamente para NInfer-all, un fork del motor de inferencia NInfer. El modelo base es un mixto de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, pensado para ejecutarse en GPUs de consumo como la RTX 3090. La versión aquí descrita es la cuantización dinámica UD-IQ4_XS de Unsloth, reempaquetada con el formato v3 de NInfer.

El problema que resuelve es permitir ejecutar un modelo MoE de 35B con capacidades de visión y decodificación especulativa (MTP) en hardware de gama alta de consumo, reduciendo los requisitos de VRAM mediante cuantización mixta por tensor. Es relevante ahora porque el artefacto incorpora el bloque MTP corregido que Qwen publicó el 7 de diciembre de 2026, mantiene los bloques ggml originales byte a byte para la mayoría de tensores y añade la torre de visión completa, lo que habilita inferencia multimodal en local.

No obstante, es un artefacto altamente específico: solo funciona con NInfer-all (las builds estándar de NInfer lo rechazan), requiere commit `e626020593` o posterior, y el autor proporciona imágenes Docker (`cuda13.4` y `cuda12.9`) para su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 40 capas: 30 Gated DeltaNet y 10 capas de atención dispersa (QSA); incluye torre de visión y bloque MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B (8 de 256 expertos enrutados + 1 experto compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS mixto: gate/up IQ4_XS, down Q4_K, expertos compartidos Q8_0, proyecciones QSA Q8_0, Gated DeltaNet Q5_K/Q8_0, head Q6_K/Q5_K, routers BF16, torre de visión BF16 |
| Idiomas soportados | no disponibles (el corpus de ranking del proposal head incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato v3 de NInfer-all), con `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido MoE de 40 capas: 30 capas utilizan Gated DeltaNet (una arquitectura de estado recurrente lineal) y 10 capas emplean atención dispersa QSA. Cada capa contiene 256 expertos enrutados de los que se activan 8 por token, más un experto compartido, lo que da unos 3B parámetros activos sobre 35B totales. Incluye además un embedding de n-gramas con hash, una torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa.

Esta versión concreta no reentrena el modelo: es un reempaquetado del GGUF UD-IQ4_XS de Unsloth. Los expertos enrutados conservan los bloques ggml originales byte a byte (IQ4_XS para gate y up, Q4_K para down en las 40 capas), con los expertos almacenados en orden expert-major para que cada experto ocupe un rango contiguo de bytes. Las únicas re-cuantizaciones son las 80 matrices hyper-connection up, convertidas de Q6_K a Q8_0 mediante el redondeo de referencia de ggml. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen en el commit `e45bb952`, tomados del GGUF actualizado de Unsloth (revisión `400b9113`). El proposal head usa las 131.072 filas más frecuentes del output head en sus bloques Q6_K.

## Capacidades

- Generación de texto con razonamiento multi-paso (modelo MoE de 35B con ~3B activos).
- Procesamiento de imagen y vídeo mediante la torre de visión integrada (pipeline `image-text-to-text`, configuración del preprocesador de imagen y vídeo de la release).
- Decodificación especulativa nativa mediante el bloque MTP y su proposal head, que verifica cada borrador contra el head completo.
- Soporte multilingüe: no se detalla la lista oficial; el corpus de ranking del proposal head incluye 1.024 tokens frecuentes en ruso, lo que sugiere cobertura al menos de ruso además de inglés.
- No se documenta explícitamente soporte de tool calling, function calling ni modo thinking en la información disponible.
- Capacidad de decodificación a través de 10 capas de atención dispersa (QSA) y 30 capas recurrentes Gated DeltaNet.

## Casos de uso

- Inferencia multimodal local en estación de trabajo: analizar imágenes o clips de vídeo y generar descripciones o respuestas textuales usando la torre de visión BF16 integrada, sin depender de APIs externas, aprovechando la cuantización IQ4_XS para caber en una RTX 3090.
- Asistente conversacional con memoria larga: las 30 capas Gated DeltaNet y 10 capas QSA permiten manejar contextos extensos con menor coste computacional que un transformer de atención completa, adecuado para agentes de conversación multi-turno en local.
- Generación especulativa acelerada: integrar el bloque MTP y su proposal head en flujos de inferencia que requieran reducir la latencia de generación token a token mediante drafting y verificación contra el output head completo.
- Reproducción de investigaciones sobre arquitecturas híbridas MoE/SSM: investigadores que necesiten evaluar Gated DeltaNet frente a atención dispersa QSA pueden correr el modelo cuantizado en hardware asequible sin montar un clúster.
- Prototipado de pipelines RAG multimodal: combinar extracción de texto de imágenes/documentos mediante la torre de visión y generación en el mismo modelo, evitando orquestar dos modelos distintos.
- Despliegue en investigación y benchmarking local: el formato permite hacer profiling de expertos (el autor menciona "expert profile") y comparar rendimiento en GPUs Pascal/Volta con la imagen Docker `cuda12.9`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto pesa 21,6 GB en total (pesos GGUF más la torre de visión de 0,9 GB en BF16).
- VRAM estimada para inferencia: aproximadamente 22-24 GB considerando pesos y overhead de contexto; la cuantización IQ4_XS está optimizada para la RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090 (perfil objetivo según tags del repo); GPUs con 24 GB o más. Para arquitecturas Pascal y Volta se requiere la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda12.9`; para el resto, `cuda13.4`.
- No cabe en GPUs de consumo con 8, 12 o 16 GB de VRAM.
- Opciones de despliegue: únicamente NInfer-all (fork de NInfer, rama `master`), desde el commit `e626020593` o posterior. Las builds estándar de NInfer rechazan este archivo. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El bloque MTP permite decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B (3B activos) | no disponible | Apache 2.0 | Solo motor NInfer-all (fork) |
| Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | Apache 2.0 | Pesos en BF16, transformers/vLLM |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B (3B activos) | no disponible | Apache 2.0 | llama.cpp, Ollama u otros motores GGUF |

La ventaja diferencial de esta versión es la integración del bloque MTP actualizado y la torre de visión en el formato v3 de NInfer-all, a cambio de perder portabilidad frente al GGUF estándar de Unsloth.

## Limitaciones y advertencias

- Solo ejecutable en NInfer-all: las builds upstream de NInfer rechazan este archivo y no hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI.
- Requiere el commit `e626020593` o posterior y, si se usa Docker, las imágenes de iamwavecut; no funcionará con herramientas estándar.
- Si descargaste una versión anterior al 7 de diciembre de 2026, tienes el bloque MTP antiguo: hay que volver a descargar el archivo. La caché de contexto en disco y el perfil de expertos anteriores no son compatibles.
- Lista de idiomas soportados no disponible oficialmente; la cobertura multilingüe no puede verificarse.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados para validar calidad frente a la versión BF16.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse igualmente por su propia licencia.
- Requiere ~22-24 GB de VRAM: no cabe en GPUs de consumo de 16 GB o menos.
- El autor pide sponsors para financiar las GPUs usadas en el desarrollo y testing; no hay garantía de mantenimiento continuado del fork.
- Casos de uso de alto riesgo (producción crítica) deberían validarse frente a la versión BF16 completa, no solo frente a esta cuantización.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer (upstream): https://github.com/Neroued/ninfer
- Repositorio NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit específico requerido: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Commit de pesos MTP actualizados (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
