# WaveCut/Edge0-145B-q3k-NInfer-v3

## Resumen

Edge0-145B-q3k-NInfer-v3 es un artefacto de cuantización en formato NInfer v3 del modelo multimodal Edge0-145B-q3k, publicado por WaveCut. Se trata de un modelo de arquitectura MoE latente (latent-MoE) con capacidades de visión, derivado de la familia Qwen3.8-Flash-Next, que procesa entradas de imagen y texto y genera texto. El artefacto está preparado exclusivamente para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor, e incorpora el bloque MTP (multi-token prediction) y la torre de visión del modelo base.

El modelo sustituye los 512 expertos enrutados de cada capa de texto (48 capas) por expertos latentes agrupados en 8 grupos, cada uno con un ancho latente de 1792 proyectado desde y hacia la dimensión del modelo (2560) mediante un codificador y decodificador de grupo. El repositorio ocupa 50,9 GB e incluye los pesos cuantizados con formatos ggml Q3_K, IQ4_NL y Q2_0, además de matrices Q8_0. La licencia es la Edge0 Community Model License 1.0, de tipo "other".

Su relevancia radica en ser una implementación práctica de cuantización agresiva (q3k) sobre una arquitectura MoE latente orientada a visión y lenguaje, con soporte de decodificación especulativa vía bloque MTP y una tabla n-gram separada que reduce el tamaño del artefacto principal. No obstante, su uso está restringido al motor NInfer-all, lo que limita su portabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Latent-MoE sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, router, experto compartido, bloque MTP); torre de visión de 27 bloques de ancho 1152 |
| Parámetros totales | No disponible (el nombre indica 145B, pero no se detalla el desglose) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q3_K (gate y up), IQ4_NL (down), Q8_0 (codificadores/decodificadores de grupo y matrices MTP), Q2_0 (expertos MTP), BF16 (torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | edge0-community-model-license-1.0 (other) |
| Formato de pesos | GGUF con bloques gguf_* propietarios de NInfer-all; incluye mmproj en BF16 y tabla n-gram separada |

## Arquitectura y entrenamiento

El modelo conserva el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hyper-connections, router, experto compartido y bloque MTP. La innovación principal es la sustitución de los 512 expertos enrutados por capa (48 capas) por expertos latentes organizados en 8 grupos. Cada experto calcula en el ancho latente de su grupo (1792), y un codificador y un decodificador de grupo proyectan desde y hacia la dimensión del modelo (2560). Los expertos enrutados se almacenan en 40,1 GB con cuantización Q3_K para gate y up e IQ4_NL para down, con escalas de columna por capa almacenadas como recíprocos FP32. Los codificadores y decodificadores de grupo ocupan 3,74 GB en Q8_0.

El bloque MTP se incluye con expertos Q2_0 y matrices Q8_0. La torre de visión proviene de ISTA-DASLab (mmproj-Qwen3.8-Flash-Next-BF16.gguf), con 27 bloques de ancho 1152 que fusionan parches 2×2 hacia la dimensión 2560 del modelo de texto, y preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next. La tabla n-gram no está en este archivo: el modelo referencia su tabla por el SHA-256 de sus filas (57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9), publicada en WaveCut/Edge0-ngram-table-FP8-NInfer-all. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión de 27 bloques y fusión de parches 2×2.
- Soporte de vídeo mediante los preprocesadores de Qwen3.8-Flash-Next.
- Decodificación especulativa mediante bloque MTP (multi-token prediction).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con texto y generar descripciones o extracciones estructuradas, gracias a la torre de visión integrada.
- Asistentes multimodales en entornos con GPU de gama alta: al ser un MoE latente de 145B cuantizado a q3k, permite desplegar un modelo grande en un único nodo con VRAM suficiente, usando NInfer-all como motor.
- Generación de descripciones de vídeo: los preprocesadores de vídeo de Qwen3.8-Flash-Next permiten procesar secuencias de fotogramas para resumir o etiquetar contenido audiovisual.
- Investigación en arquitecturas MoE latentes: el artefacto permite reproducir mediciones de perplejidad y comparar el efecto de la cuantización Q3_K/IQ4_NL frente al modelo base Edge0-145B-q3k.
- Evaluación de decodificación especulativa: el bloque MTP incluido permite medir ganancias de throughput en NInfer-all frente a decodificación autoregresiva estándar.
- Integración en pipelines de visión por computador con requisitos de licencia comunitaria: adecuado para proyectos internos o de investigación que acepten la Edge0 Community Model License 1.0.
- Pruebas de sustitución de tabla n-gram: el modelo referencia la tabla por hash, lo que permite intercambiar tablas de distinto formato (FP8, IQ4_NL) y medir el impacto en perplejidad (3,145938 frente a 3,127031, +0,60% con tabla IQ4_NL en los primeros 40 KB de WikiText con KV INT8).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la perplejidad medida con tabla n-gram: 3,145938 con tabla IQ4_NL frente a 3,127031 con tabla FP8 (+0,60%), sobre los primeros 40 KB de WikiText con KV INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 50,9 GB; con overhead de KV cache y activaciones, se estima que requiere al menos 60-70 GB de VRAM para cargar el artefacto completo, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada. El motor NInfer-all ofrece imágenes Docker con CUDA 13.4 y CUDA 12.9 (esta última para Pascal y Volta), lo que sugiere soporte para GPUs NVIDIA de distintas generaciones.
- Cabe en consumer GPU: no disponible; por el tamaño del artefacto (50,9 GB) no cabe en GPUs consumer de 24 GB sin offloading.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), desde sus releases de GitHub o mediante la imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta). El NInfer estándar rechaza este archivo porque los expertos latentes y los formatos gguf_* solo existen en NInfer-all desde el commit 72d1d8e04. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-q3k-NInfer-v3 | No disponible (nombre indica 145B) | No disponible | Perplejidad 3,145938 (tabla IQ4_NL) | edge0-community-model-license-1.0 | Solo NInfer-all |
| Edge0-145B-q3k (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas. Los modelos comparables serían el modelo base Edge0-145B-q3k y Qwen3.8-Flash-Next, del que hereda el esqueleto y la torre de visión, pero no se han proporcionado especificaciones de contexto, parámetros activos ni benchmarks de ninguno de ellos.

## Limitaciones y advertencias

- Restricción de motor: el artefacto solo funciona en NInfer-all; el NInfer estándar lo rechaza. Esto limita la portabilidad y obliga a usar un fork mantenido por un particular.
- Licencia: Edge0 Community Model License 1.0 (tipo "other"); no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de usarlo en producción.
- Tabla n-gram externa: el modelo no incluye la tabla n-gram en el archivo principal y depende de un repositorio separado (WaveCut/Edge0-ngram-table-FP8-NInfer-all) referenciado por hash SHA-256; sin ella, el funcionamiento puede verse degradado.
- Riesgo de alucinación: no cuantificado en la información disponible; inherente a modelos generativos de este tamaño.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo.
- Cuantización agresiva: el uso de Q3_K, IQ4_NL y Q2_0 en expertos y bloque MTP puede degradar la calidad respecto al modelo base; solo se reporta el impacto de la tabla n-gram en perplejidad (+0,60%).
- Mantenimiento: el autor solicita patrocinadores para costear alquileres de GPU; el proyecto depende de financiación externa y podría no tener soporte continuo.
- Compatibilidad de versión: requiere NInfer-all desde el commit 72d1d8e04 para expertos latentes y formatos gguf_*.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-q3k
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit 72d1d8e04: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit 57395b20b: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- NInfer (upstream): https://github.com/Neroued/ninfer
