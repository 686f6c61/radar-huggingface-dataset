# WaveCut/Edge0-145B-NVFP4-NInfer-v3

## Resumen

Edge0-145B-NVFP4-NInfer-v3 es un artefacto de inferencia en formato NInfer v3 del modelo multimodal Edge0-145B-NVFP4, publicado por el usuario WaveCut. No es un modelo nuevo, sino una conversión del release original de Edge0 a un formato propietario (`.ninfer`) que solo funciona con NInfer-all, un fork del motor NInfer mantenido por el mismo autor. El modelo base es un Mixture of Experts de 145.000 millones de parámetros con torre de visión, orientado a tareas image-text-to-text.

La arquitectura hereda el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, router, expertos compartidos y bloque MTP) pero sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos, cada uno con un ancho latente de 1792 proyectado desde y hacia los 2560 del modelo. El artefacto pesa 115,9 GB en el repositorio y se distribuye bajo la licencia Edge0 Community Model License 1.0.

Su relevancia es limitada y muy específica: sirve únicamente a quienes ya usan NInfer-all y quieren ejecutar Edge0-145B en cuantización NVFP4 con soporte de visión. Las builds estándar de NInfer rechazan el archivo, y la tabla n-gram que el modelo referencia por hash SHA-256 no está incluida en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts con expertos latentes (latent-MoE) sobre esqueleto Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hyper-connections, router, expertos compartidos y bloque MTP |
| Parametros totales | 145.000 millones (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (bloques ggml `gguf_nvfp4`: 64 valores en 36 bytes con cuatro escalas UE4M3) para expertos enrutados; Q8_0 para codificadores y decodificadores de grupo; Q2_0 para expertos del bloque MTP; BF16 para la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); no compatible con safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo conserva el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hyper-connections, router, expertos compartidos, bloque MTP y cabeza de predicción. La innovación principal es la sustitución de los 512 expertos enrutados por capa de texto por expertos latentes: cada experto pertenece a uno de 8 grupos y opera en un ancho latente de 1792, con codificadores y decodificadores de grupo que proyectan desde y hacia la dimensión de 2560 del modelo. En este artefacto, los 48 capas × 512 expertos se almacenan como bloques NVFP4 (47,6 GB) con multiplicadores FP32 tomados de los registros del release original; los codificadores y decodificadores de grupo ocupan 3,74 GB en Q8_0.

La torre de visión procede de Qwen3.8-Flash-Next (mmproj de ISTA-DASLab en BF16, 0,9 GB): 27 bloques de ancho 1152 que fusionan parches 2×2 hacia la dimensión 2560 del modelo de texto, con los preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next. El bloque MTP se incluye con expertos Q2_0 y matrices Q8_0. La tabla n-gram no está en el archivo: el modelo la referencia por el hash SHA-256 de sus filas y debe descargarse por separado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): acepta imágenes y vídeo como entrada junto con texto.
- Procesamiento de imágenes y vídeo mediante la torre de visión de Qwen3.8-Flash-Next con preprocesadores oficiales.
- Inferencia con bloque MTP (multi-token prediction) incluido en el artefacto.
- Soporte de tabla n-gram externa para decodificación asistida por n-gramas (requiere descarga aparte).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal local con NInfer-all: el caso de uso principal es ejecutar Edge0-145B en cuantización NVFP4 sobre el fork NInfer-all, aprovechando que el artefacto conserva los bloques del release byte a byte y el motor los multiplica in situ.
- Análisis de imágenes y vídeo en pipelines de investigación: la torre de visión en BF16 con preprocesadores de Qwen3.8-Flash-Next permite alimentar el modelo con imágenes y vídeo para tareas de descripción, extracción de información o preguntas visuales, siempre que el entorno use NInfer-all.
- Evaluación de arquitecturas latent-MoE: investigadores interesados en comparar el rendimiento de expertos latentes agrupados (8 grupos, ancho 1792) frente a expertos densos pueden usar este artefacto para medir perplejidad y calidad con la tabla n-gram FP8 o IQ4_NL.
- Despliegue en servidores con GPU de gran memoria: con 115,9 GB de pesos, el modelo encaja en nodos con múltiples GPU (por ejemplo, configuraciones de 2×80 GB o superiores) para servir cargas image-text-to-text de forma privada.
- Reproducción de mediciones del autor: el repositorio documenta mediciones de perplejidad (3,094717 con tabla IQ4_NL frente a 3,067910 con tabla FP8 en los primeros 40 KB de WikiText con KV INT8), útil para validar despliegues y comparar formatos de tabla n-gram.
- Experimentación con decodificación especulativa vía MTP: el bloque MTP incluido permite probar técnicas de predicción multi-token en el motor NInfer-all.
- Integración en flujos de trabajo de código abierto con forks de motores: equipos que ya mantienen forks de motores de inferencia pueden usar este artefacto como referencia de conversión de pesos NVFP4 y torres de visión BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única medición documentada es de perplejidad sobre los primeros 40 KB de WikiText con KV en INT8:

| Configuración de tabla n-gram | Perplejidad | Diferencia |
|---|---|---|
| Tabla FP8 (WaveCut/Edge0-ngram-table-FP8-NInfer-all) | 3,067910 | referencia |
| Tabla IQ4_NL de Flash-Next (26,92 GiB) | 3,094717 | +0,87 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 115,9 GB; los pesos del modelo (expertos NVFP4 47,6 GB, codificadores/decodificadores Q8_0 3,74 GB, torre de visión BF16 0,9 GB, esqueleto y bloque MTP) requieren en torno a 55-60 GB solo para pesos, más la caché KV y overhead del motor. La tabla n-gram externa añade 26,92 GiB en formato IQ4_NL o su equivalente FP8.
- GPU recomendadas: no disponible en la información proporcionada; por el volumen de pesos, se necesitan GPU de centro de datos (A100 80 GB, H100 80 GB) o configuraciones multi-GPU.
- Cabe en consumer GPU: no, con 115,9 GB de repositorio y ~55-60 GB de pesos no cabe en GPU de consumo (RTX 4090 de 24 GB, etc.).
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all, desde el commit 72d1d8e04 para expertos latentes y formatos `gguf_*`), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el archivo. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| Edge0-145B-NVFP4-NInfer-v3 (este) | 145B (activos no disponibles) | no disponible | `.ninfer` (NInfer v3) | edge0-community-model-license-1.0 | Solo NInfer-all |
| Edge0/Edge0-145B-NVFP4 (base) | 145B | no disponible | no disponible | edge0-community-model-license-1.0 | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | GGUF (conversiones comunitarias) | no disponible | NInfer y otros motores compatibles con GGUF |

La comparativa se limita a estos tres porque no se dispone de datos de otros modelos de la misma categoría en la información proporcionada. La diferencia clave frente al release base es el formato: este artefacto añade la torre de visión y el bloque MTP (que el release no incluye) y requiere NInfer-all.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: las builds estándar de NInfer rechazan el archivo; sin el fork de iamwavecut no se puede ejecutar. El autor pide patrocinio para mantener los alquileres de GPU, lo que introduce riesgo de continuidad del proyecto.
- Tabla n-gram ausente: el modelo referencia su tabla por hash SHA-256 y debe descargarse por separado (WaveCut/Edge0-ngram-table-FP8-NInfer-all o la tabla IQ4_NL de Flash-Next); sin ella, el comportamiento de decodificación puede degradarse.
- Licencia no estándar: edge0-community-model-license-1.0 no es una licencia open source aprobada por la OSI; deben revisarse las condiciones de uso comercial antes de producción.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas o documentos extensos sin verificar el límite real.
- Riesgo de alucinación y sesgos: no hay evaluación publicada de sesgos ni de tasas de alucinación; al ser un modelo multimodal, la fiabilidad en tareas visuales depende de la torre de visión de Qwen3.8-Flash-Next y de los preprocesadores.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad no está verificada de forma independiente.
- Compatibilidad de tokenizer: el conversor rechaza cualquier release cuya vocabulario o merges difieran de los de Qwen3.8-Flash-Next, lo que limita la interoperabilidad con otros checkpoints.
- Uso en producción: el ecosistema de herramientas (vLLM, TGI, Ollama) no soporta el formato `.ninfer`; el despliegue queda restringido a NInfer-all y a la imagen Docker del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible (2026-12-17.4): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de soporte latent-MoE: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
