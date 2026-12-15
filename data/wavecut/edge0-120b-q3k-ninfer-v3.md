# WaveCut/Edge0-120B-q3k-NInfer-v3

## Resumen

Edge0-120B-q3k-NInfer-v3 es un artefacto de cuantización en formato NInfer v3 del modelo multimodal Edge0-120B-q3k, publicado por el usuario WaveCut. El modelo base, desarrollado por Edge0, es un modelo de lenguaje y visión con arquitectura MoE latente (latent-MoE) que parte del esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding de n-gramas, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos que computan en una anchura latente de 1280, proyectada desde y hacia los 2560 del modelo.

Su relevancia radica en que demuestra una estrategia de compresión agresiva: mantiene los bloques del release byte a byte y delega la multiplicación en el motor (NInfer-all), logrando un único fichero de 34,60 GiB para un modelo de 120B parámetros nominales. Incluye además la torre de visión de Qwen3.8-Flash-Next en BF16 y el bloque MTP, lo que habilita tareas image-text-to-text. Es un artefacto muy específico: solo funciona con el fork NInfer-all, no con NInfer upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, router, experto compartido, bloque MTP) |
| Parametros totales | 120B (según nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (gate y up de expertos), IQ4_NL (down de expertos), Q4_0 (encoders/decoders latentes), Q2_0 (expertos MTP), Q8_0 (matrices MTP), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | NInfer v3 (`.ninfer`, 37.151.739.136 bytes / 34,60 GiB); bloques GGUF internos (`gguf_q2_0`, etc.) |

## Arquitectura y entrenamiento

El modelo sigue el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet para mezcla de secuencias, atención dispersa, hyper-connections, un embedding de n-gramas, router, experto compartido y bloque MTP (multi-token prediction). La innovación principal de Edge0 es la sustitución de los 512 expertos enrutados por capa (48 capas) por expertos latentes: cada experto pertenece a uno de 8 grupos y computa en una anchura latente de 1280, con un encoder y decoder de grupo que proyectan desde y hacia los 2560 del modelo. Esto reduce drásticamente el coste de almacenamiento y cómputo de los expertos.

El artefacto conserva los bloques del release byte a byte y el motor NInfer-all realiza las multiplicaciones in-place. La torre de visión proviene de `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab: 27 bloques de anchura 1152 que fusionan parches 2×2 hacia los 2560 del modelo de texto, con los preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next. El tokenizer y la plantilla de chat son los de Qwen3.8-Flash-Next. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imágenes y vídeo mediante la torre de visión Qwen3.8-Flash-Next (parches 2×2, anchura 1152).
- Decodificación multi-token (MTP) para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Embedding de n-gramas para mejorar la modelización de secuencias.

## Casos de uso

- Descripción y análisis de imágenes: el modelo integra la torre de visión de Qwen3.8-Flash-Next y puede generar descripciones detalladas o responder preguntas sobre imágenes en un pipeline image-text-to-text.
- Procesamiento de vídeo: los preprocesadores de vídeo de Qwen3.8-Flash-Next permiten alimentar clips y generar resúmenes o respuestas sobre el contenido.
- Investigación en arquitecturas MoE latentes: el artefacto sirve para reproducir y evaluar la estrategia de expertos latentes de Edge0 frente a MoE convencionales.
- Evaluación de motores de inferencia: al requerir NInfer-all, es útil para probar el rendimiento de este fork en GPUs de gama alta.
- Generación de texto asistida por n-gramas: el embedding de n-gramas puede aprovecharse en tareas de continuación de texto o autocompletado.
- Despliegue en entornos con VRAM limitada: la cuantización Q3_K/IQ4_NL reduce el peso a 34,60 GiB, permitiendo inferencia en GPUs de 48 GB o superiores.
- Aceleración con MTP: en aplicaciones de generación interactiva, el bloque MTP puede reducir la latencia por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es de perplejidad sobre los primeros 40 KB de WikiText con KV en INT8: 5,017691 con la tabla de n-gramas IQ4_NL de Flash-Next frente a 4,964565 con la tabla FP8 (+1,07%).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 34,60 GiB; se necesita al menos ~40 GB de VRAM para cargar los pesos, más overhead de KV cache y activaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX A6000 48 GB; GPUs de 48 GB o más son el mínimo práctico.
- ¿Cabe en consumer GPU? No en GPUs de 24 GB; sí en RTX 4090 con 48 GB (no existe) o en configuraciones multi-GPU. No cabe en RTX 4090 de 24 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), desde el commit `72d1d8e04` en adelante; imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream rechaza el fichero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Edge0-120B-q3k-NInfer-v3 | 120B (MoE latente) | no disponible | edge0-community-model-license-1.0 | Solo NInfer-all |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen/Qwen3.8-Flash-Next |
| Edge0/Edge0-120B-q3k (base) | 120B | no disponible | edge0-community-model-license-1.0 | Hugging Face |

El modelo comparte esqueleto con Qwen3.8-Flash-Next, pero sustituye sus expertos por expertos latentes. Frente al release base Edge0-120B-q3k, este artefacto añade la torre de visión y el bloque MTP, y cuantiza los pesos a Q3_K/IQ4_NL. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el fichero no funciona con NInfer upstream ni con llama.cpp, Ollama, vLLM o TGI estándar.
- La tabla de n-gramas no está incluida en el fichero; el modelo la referencia por SHA-256 y debe descargarse por separado (WaveCut/Edge0-ngram-table-FP8-NInfer-all o la tabla IQ4_NL de Flash-Next).
- Licencia edge0-community-model-license-1.0: restricciones de uso comercial no detalladas en la información disponible; revisar el fichero LICENSE.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- La cuantización Q3_K/IQ4_NL puede degradar la calidad frente al release en BF16; la perplejidad medida con tabla IQ4_NL es un 1,07% peor que con FP8.
- El autor solicita patrocinio para costear las GPU de NInfer-all; el proyecto depende de un único mantenedor.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit 72d1d8e04: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit 57395b20b: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
