# WaveCut/Edge0-145B-NVFP4-NInfer-v3

## Resumen

Edge0-145B-NVFP4-NInfer-v3 es un artefacto de inferencia cuantizado en formato NVFP4, publicado por WaveCut, que empaqueta el modelo multimodal Edge0-145B-NVFP4 de Edge0 en un único fichero para el motor NInfer-all (un fork de NInfer mantenido por el propio autor). El modelo base es un transformer híbrido de tipo Mixture-of-Experts con arquitectura derivada de Qwen3.8-Flash-Next: conserva el esqueleto Gated DeltaNet, atención dispersa, hyper-connections, router, expertos compartidos y bloque MTP, pero sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos que computan en un ancho latente de 1792, proyectado desde y hacia la dimensión del modelo (2560).

El artefacto está pensado para ejecutarse exclusivamente en NInfer-all: las versiones estándar de NInfer rechazan el fichero porque los expertos latentes y los formatos `gguf_*` solo existen en ese fork a partir del commit `72d1d8e04`. Incluye además la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB) para soportar el pipeline image-text-to-text, y un bloque MTP (multi-token prediction) cuantizado en Q2_0/Q8_0.

Su relevancia radica en que demuestra una vía de despliegue de un modelo MoE de 145B parámetros en un único fichero de 54,41 GiB (58.416.934.144 bytes) mediante cuantización NVFP4 a nivel de bloque (64 valores en 36 bytes con cuatro escalas UE4M3), lo que reduce drásticamente el requisito de VRAM frente a las versiones en BF16. La tabla de n-gramas no se incluye en el fichero: el modelo la referencia por el SHA-256 de sus filas y debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet, atención dispersa, hyper-connections y MoE de expertos latentes (8 grupos, ancho latente 1792, dimensión del modelo 2560) |
| Parametros totales | 145B (según el identificador del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 a nivel de bloque (`gguf_nvfp4`: 64 valores en 36 bytes, cuatro escalas UE4M3) para expertos enrutados; Q8_0 para codificadores/decodificadores de grupo; Q2_0 (`gguf_q2_0`) y Q8_0 para el bloque MTP; BF16 para la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (categoría `other`) |
| Formato de pesos | Fichero único `.ninfer` (58.416.934.144 bytes, 54,41 GiB); bloques ggml NVFP4/Q8_0/Q2_0 internos |
| Tamaño del repositorio | 115,9 GB |
| Modelo base | Edge0/Edge0-145B-NVFP4 |
| Pipeline | image-text-to-text |
| Librería | ninfer (requiere NInfer-all, fork de iamwavecut) |

## Arquitectura y entrenamiento

El modelo base Edge0-145B-NVFP4 parte del esqueleto de Qwen3.8-Flash-Next: capas Gated DeltaNet (atención lineal con decaimiento), atención dispersa, hyper-connections, router con expertos compartidos, bloque MTP y una tabla de embeddings de n-gramas. La innovación principal de Edge0 es la sustitución de los 512 expertos enrutados por capa (48 capas) por expertos latentes: cada experto pertenece a uno de 8 grupos y opera en el ancho latente del grupo (1792), con un codificador y un decodificador de grupo que proyectan desde y hacia la dimensión del modelo (2560). Esto reduce el coste computacional y de memoria del MoE manteniendo la capacidad de especialización.

En este artefacto de NInfer v3, los bloques del release se conservan byte a byte y el motor los multiplica in-place. Los expertos enrutados se almacenan como bloques ggml NVFP4 con los multiplicadores FP32 de las colas de registro del release (47,6 GB); los codificadores y decodificadores de grupo provienen de `latent_dense_q8.bin` en Q8_0 (3,74 GB); las etiquetas de grupo de `labels.bin`; el esqueleto (Gated DeltaNet, atención dispersa, hyper-connections, router, expertos compartidos, cabeza y tabla de tokens) de `model-skeleton.gguf`; el bloque MTP de `mtp/` con expertos Q2_0 y matrices Q8_0; y la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB, 27 bloques de ancho 1152, fusión de parches 2×2 a 2560). No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) gracias a la torre de visión incluida.
- Procesamiento de imágenes y vídeo: la torre de visión emplea las configuraciones de preprocesador de imagen y vídeo de Qwen/Qwen3.8-Flash-Next.
- Razonamiento multi-paso y predicción multi-token mediante el bloque MTP incluido en el fichero.
- Capacidades de código y matemáticas: no disponibles de forma explícita en la información proporcionada, aunque son esperables en un modelo de esta familia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Tabla de n-gramas: el modelo referencia su tabla por el SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`), publicada aparte como WaveCut/Edge0-ngram-table-FP8-NInfer-all; NInfer-all acepta cualquier tabla con las mismas constantes de hash y geometría.

## Casos de uso

- Inferencia multimodal de imagen y texto en un solo fichero: el artefacto integra la torre de visión de Qwen3.8-Flash-Next en BF16, de modo que un único despliegue de NInfer-all puede recibir imágenes y texto y responder en un pipeline image-text-to-text sin servidores separados.
- Despliegue de un MoE de 145B en hardware de gama alta con VRAM limitada: la cuantización NVFP4 a nivel de bloque reduce el fichero a 54,41 GiB, lo que permite cargar el modelo en un nodo con una o dos GPU de 80 GB en lugar de requerir varias GPU para pesos en BF16.
- Investigación sobre arquitecturas MoE con expertos latentes: el artefacto conserva los bloques del release byte a byte y expone las etiquetas de grupo (`labels.bin`), lo que facilita estudiar el enrutamiento y la especialización por grupos sin reentrenar.
- Evaluación de motores de inferencia alternativos: sirve como caso de prueba para comparar NInfer-all frente a otras implementaciones, ya que las versiones estándar de NInfer rechazan el fichero por los formatos `gguf_nvfp4` y los expertos latentes.
- Generación con predicción multi-token (MTP): el bloque MTP incluido permite decodificación especulativa o multi-token, útil en escenarios de baja latencia donde se prioriza el throughput por petición.
- Sustitución de tablas de n-gramas para ajustar perplexity: NInfer-all acepta tablas alternativas con las mismas constantes de hash; por ejemplo, la tabla IQ4_NL de Flash-Next (26,92 GiB) da una perplexity de 3,094717 frente a 3,067910 con la tabla FP8 (+0,87 % en los primeros 40 KB de WikiText con KV en INT8), lo que permite elegir el compromiso entre tamaño y calidad.
- Procesamiento de vídeo e imagen en flujos de análisis documental o visión por computador: la torre de visión con fusión 2×2 de parches a 2560 y los preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next habilitan tareas de descripción, extracción y razonamiento sobre contenido visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la comparación de perplexity entre tablas de n-gramas: 3,094717 con la tabla IQ4_NL de Flash-Next frente a 3,067910 con la tabla FP8 (+0,87 %), medida sobre los primeros 40 KB de WikiText con KV en INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 54,41 GiB (58.416.934.144 bytes); a ello hay que sumar la caché KV, los búferes de activación y la tabla de n-gramas externa (la tabla FP8 de WaveCut o la IQ4_NL de 26,92 GiB de Flash-Next). No se proporciona una cifra oficial de VRAM total.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del fichero, se requiere al menos una GPU con 80 GB de VRAM o varias GPU en paralelo.
- ¿Cabe en consumer GPU? No disponible de forma explícita; con 54,41 GiB de pesos únicamente, no cabe en GPU de consumo de 24 GB o 32 GB sin offloading a CPU o sharding.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las versiones estándar de NInfer rechazan el fichero; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor / formato | Notas |
|---|---|---|---|---|---|
| Edge0-145B-NVFP4-NInfer-v3 (este) | 145B (MoE latente) | no disponible | edge0-community-model-license-1.0 | NInfer-all, `.ninfer` (NVFP4/Q8_0/Q2_0/BF16) | Incluye torre de visión y bloque MTP; requiere fork de NInfer |
| Edge0/Edge0-145B-NVFP4 | 145B (MoE latente) | no disponible | no disponible | Release original de Edge0 | Modelo base sin empaquetar para NInfer; no incluye la torre de visión según la model card |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | GGUF (conversiones) | Origen del esqueleto (Gated DeltaNet, atención dispersa, hyper-connections, router, MTP); su tabla de n-gramas IQ4_NL pesa 26,92 GiB |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de un fork: el artefacto solo funciona en NInfer-all desde el commit `72d1d8e04`; las versiones estándar de NInfer lo rechazan. Esto limita la portabilidad y el soporte comunitario.
- Tabla de n-gramas ausente: el fichero no incluye la tabla; el modelo la referencia por SHA-256 y debe descargarse por separado (WaveCut/Edge0-ngram-table-FP8-NInfer-all o una tabla equivalente con las mismas constantes de hash y geometría).
- Licencia comunitaria: edge0-community-model-license-1.0 (categoría `other`); no se detallan en la información proporcionada las restricciones para uso comercial, por lo que debe revisarse el fichero LICENSE antes de desplegar en producción.
- Idiomas no informados: el campo de idiomas no está disponible, por lo que no se puede garantizar cobertura multilingüe.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de fidelidad.
- Contexto: la longitud de contexto no está informada, lo que impide planificar cargas de trabajo de contexto largo.
- Requisitos de hardware elevados: 54,41 GiB solo de pesos, más caché KV y tabla de n-gramas externa; no apto para GPU de consumo sin offloading.
- Mantenimiento y financiación: el autor declara que paga los alquileres de GPU de NInfer-all de su bolsillo y busca patrocinadores a largo plazo, lo que introduce riesgo de continuidad del proyecto.
- Torre de visión: proviene de ISTA-DASLab (`mmproj-Qwen3.8-Flash-Next-BF16.gguf`) y de las configuraciones de preprocesador de Qwen/Qwen3.8-Flash-Next; su comportamiento en dominios específicos no está documentado en la información disponible.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de expertos latentes: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas de n-gramas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
