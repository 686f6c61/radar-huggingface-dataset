# WaveCut/Edge0-120B-q3k-NInfer-v3

## Resumen

Edge0-120B-q3k-NInfer-v3 es un artefacto de inferencia en formato propietario `.ninfer` (versión v3) publicado por el usuario WaveCut sobre el modelo base Edge0/Edge0-120B-q3k, un modelo MoE multimodal de aproximadamente 120.000 millones de parámetros con torre de visión. No es un modelo entrenado desde cero, sino una conversión empaquetada para el motor NInfer, concretamente para el fork NInfer-all de iamwavecut, que añade soporte para expertos latentes y formatos `gguf_*` ausentes en NInfer estándar.

El modelo conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embeddings n-gram, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes organizados en 8 grupos, cada uno con ancho latente de 1280 proyectado desde y hacia la dimensión del modelo (2560). El artefacto incluye además la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB) y el bloque MTP, lo que habilita tareas image-text-to-text.

Su relevancia es acotada pero clara: permite ejecutar un MoE de 120B cuantizado (Q3_K en gate/up, IQ4_NL en down, Q4_0 en codificadores/decodificadores latentes) en un único fichero de 37 GB, siempre que se disponga del runtime NInfer-all. La licencia es edge0-community-model-license-1.0, de tipo "other", con restricciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con expertos latentes sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, MTP, torre de visión) |
| Parametros totales | ~120B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (gate/up de expertos), IQ4_NL (down de expertos), Q4_0 (codificadores/decodificadores latentes), Q2_0 (expertos MTP), Q8_0 (matrices MTP), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (other) |
| Formato de pesos | `.ninfer` v3 (fichero único de 37 GB); requiere NInfer-all, no compatible con NInfer estándar |

## Arquitectura y entrenamiento

El modelo parte de Edge0-120B-q3k, que a su vez reutiliza el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet para modelado secuencial, atención dispersa, hyper-connections, tabla de embeddings n-gram, router de expertos, un experto compartido y un bloque MTP (multi-token prediction). La innovación principal de Edge0 es la sustitución de los 512 expertos enrutados por capa (48 capas) por expertos latentes: cada experto pertenece a uno de 8 grupos y opera en un ancho latente de 1280, con un codificador y un decodificador de grupo que proyectan desde y hacia la dimensión de 2560 del modelo.

Esta conversión no modifica los bloques del release original ("byte for byte"): el motor NInfer-all multiplica los pesos en su sitio. El artefacto incluye el bloque MTP (no presente en el release base) y la torre de visión de Qwen3.8-Flash-Next en BF16, con 27 bloques de ancho 1152 que fusionan parches 2×2 a la dimensión 2560 del modelo de texto, junto con los preprocesadores de imagen y vídeo de Qwen/Qwen3.8-Flash-Next.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La tabla n-gram no está incluida en el fichero: el modelo referencia su tabla por el SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`), publicada aparte como WaveCut/Edge0-ngram-table-FP8-NInfer-all. NInfer-all puede sustituirla por cualquier tabla con las mismas constantes de hash y geometría; con la tabla IQ4_NL de Flash-Next (26,92 GiB) la perplejidad medida es 5,017691 frente a 4,964565 con la tabla FP8 (+1,07 %, primeros 40 KB de WikiText, KV en INT8).

## Capacidades

- Generación de texto y razonamiento sobre el esqueleto Qwen3.8-Flash-Next.
- Procesamiento image-text-to-text: la torre de visión en BF16 permite entrada de imágenes y, según la configuración del preprocesador de Qwen3.8-Flash-Next, también vídeo.
- Predicción multi-token (MTP) mediante el bloque incluido, orientada a decodificación especulativa.
- Enrutamiento MoE con 512 expertos latentes por capa en 8 grupos, más experto compartido.
- Capacidades multilingües: no disponibles en la información proporcionada (el tokenizador y la plantilla de chat son los de Qwen/Qwen3.8-Flash-Next, pero no se detallan los idiomas cubiertos).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 120B en un único fichero de 37 GB: con NInfer-all y una GPU con al menos ~40 GB de VRAM (o descarga parcial a CPU/RAM), se puede servir el modelo sin fragmentar pesos entre múltiples ficheros, lo que simplifica el despliegue en estaciones de trabajo con A100 40GB, A6000 o H100.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite extraer información de capturas, diagramas o páginas escaneadas en pipelines de extracción de datos, combinando entrada visual y generación de texto en un mismo modelo.
- Decodificación especulativa con MTP: el bloque MTP incluido en el artefacto permite acelerar la generación en NInfer-all mediante predicción multi-token, útil en entornos de baja latencia donde el coste por token es crítico.
- Evaluación de arquitecturas MoE con expertos latentes: investigadores que quieran medir el impacto de comprimir 512 expertos a 8 grupos latentes de ancho 1280 pueden reproducir las mediciones de perplejidad (5,017691 con tabla IQ4_NL, 4,964565 con FP8) usando los mismos datos y configuración KV INT8.
- Sustitución de tabla n-gram para ajuste de memoria: NInfer-all permite intercambiar la tabla n-gram por variantes de distinto formato (FP8, IQ4_NL), lo que facilita equilibrar huella de memoria y perplejidad en despliegues con RAM limitada.
- Prototipado de asistentes multimodales en investigación: al ser un artefacto de un fork comunitario con licencia comunitaria, es adecuado para experimentación académica y pruebas de concepto, no para productos comerciales sin revisar la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la perplejidad en los primeros 40 KB de WikiText con KV en INT8: 5,017691 con la tabla n-gram IQ4_NL frente a 4,964565 con la tabla FP8 (+1,07 %).

## Requisitos de hardware

- VRAM estimada: el fichero `.ninfer` ocupa 37 GB, por lo que la inferencia completa requiere al menos ~40 GB de VRAM; con descarga parcial a RAM del sistema se puede reducir la VRAM a costa de latencia.
- GPU recomendadas: A100 40GB/80GB, H100, A6000 (48 GB), RTX 6000 Ada (48 GB). En GPUs consumer de 24 GB (RTX 4090, 3090) no cabe el modelo completo; sería necesario offload a RAM/CPU.
- Despliegue: exclusivamente mediante NInfer-all (fork de iamwavecut/ninfer), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este fichero porque los expertos latentes y los formatos `gguf_*` solo existen en NInfer-all desde el commit `72d1d8e04`. No hay soporte conocido en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Edge0-120B-q3k-NInfer-v3 | ~120B (MoE latente) | no disponible | `.ninfer` v3 (37 GB) | edge0-community-model-license-1.0 | NInfer-all |
| Edge0/Edge0-120B-q3k (base) | ~120B (MoE latente) | no disponible | release original de Edge0 | no disponible | no disponible |
| Qwen3.8-Flash-Next (esqueleto) | no disponible | no disponible | GGUF / BF16 | no disponible | llama.cpp, NInfer, etc. |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona en NInfer-all (fork comunitario), no en NInfer estándar ni en otros runtimes populares. Requiere el commit `72d1d8e04` o posterior para expertos latentes y `gguf_*`, y `57395b20b` o posterior para la sustitución de la tabla n-gram.
- Dependencia externa: la tabla n-gram no está incluida en el fichero; sin descargar WaveCut/Edge0-ngram-table-FP8-NInfer-all (o una tabla compatible) el modelo no puede operar correctamente.
- Licencia: edge0-community-model-license-1.0 es una licencia "other" de tipo comunitario; deben revisarse sus términos antes de cualquier uso comercial.
- Sesgos y alucinaciones: no se dispone de información sobre sesgos conocidos ni tasas de alucinación.
- Idiomas: no se detallan los idiomas soportados; el tokenizador es el de Qwen3.8-Flash-Next, pero no hay confirmación de cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo.
- Madurez del ecosistema: el proyecto NInfer-all depende de financiación individual del autor (menciona cientos de dólares mensuales en alquiler de GPU) y no ofrece garantías de mantenimiento a largo plazo.
- Cuantización agresiva: Q3_K en gate/up y Q2_0 en expertos MTP implican pérdida de precisión frente al release original; la perplejidad medida con tabla IQ4_NL es un 1,07 % peor que con FP8.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de soporte de expertos latentes: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de sustitución de tabla n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Contacto del autor (patrocinio): https://selit.ski/#contact
