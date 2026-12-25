# WaveCut/Edge0-145B-NVFP4-NInfer-v3

## Resumen

Edge0-145B-NVFP4-NInfer-v3 es un artefacto de cuantizacion en formato NInfer v3 del modelo multimodal Edge0-145B-NVFP4, publicado por el usuario WaveCut. Se trata de un modelo de tipo Mixture-of-Experts (MoE) latente con capacidad de vision, derivado de la familia Edge0, que a su vez reutiliza el esqueleto arquitectonico de Qwen3.8-Flash-Next (Gated DeltaNet, atencion dispersa, hyper-connections, router, experto compartido y bloque MTP). El artefacto pesa 58,4 GB en el repositorio y esta pensado para ejecutarse exclusivamente con NInfer-all, un fork del motor NInfer mantenido por el propio autor.

El modelo resuelve el problema de ejecutar un MoE de gran escala (145B parametros, 512 expertos enrutados por capa en 48 capas) en hardware con memoria limitada, comprimiendo los expertos a bloques NVFP4 de 64 valores en 36 bytes y manteniendo el resto de componentes en Q8_0, BF16 o Q2_0 segun su funcion. Es relevante ahora porque demuestra una via de despliegue de MoE latente con vision y bloque MTP en un unico fichero, aunque con una dependencia fuerte del motor propietario del autor.

La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card; no se han encontrado datos de benchmarks, idiomas soportados ni resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atencion dispersa, hyper-connections, router, experto compartido, bloque MTP) |
| Parametros totales | 145B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, 64 valores en 36 bytes con cuatro escalas UE4M3), Q8_0 (codificadores y decodificadores de grupo, matrices del MTP), Q2_0 (expertos del bloque MTP), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiqueta `other`) |
| Formato de pesos | NInfer/ggml personalizado (`gguf_nvfp4`, `gguf_q2_0`, Q8_0, BF16) |
| Tamano del repositorio | 58,4 GB |
| Libreria | ninfer (requiere NInfer-all) |
| Pipeline | image-text-to-text |
| Modelo base | Edge0/Edge0-145B-NVFP4 |
| Fecha de creacion | 2026-11-13 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo conserva el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet, atencion dispersa, hyper-connections, un router, un experto compartido y un bloque MTP (multi-token prediction). La innovacion principal de Edge0 es sustituir los 512 expertos enrutados de cada capa de texto por expertos latentes: cada experto pertenece a uno de 8 grupos y computa en la anchura latente de su grupo (1792), que un codificador y un decodificador de grupo proyectan desde y hacia la dimension del modelo (2560). Este diseno reduce el coste de almacenamiento y computo de los expertos sin cambiar la topologia del router.

En cuanto al artefacto de cuantizacion, los expertos enrutados de 48 capas (512 por capa, en 8 grupos) se almacenan como bloques `gguf_nvfp4` para gate, up y down, con los multiplicadores FP32 de cada experto provenientes de las colas de registro del release original (47,6 GB). Los codificadores y decodificadores de grupo usan `latent_dense_q8.bin` en filas Q8_0 (3,74 GB) y las etiquetas de grupo provienen de `labels.bin`. El bloque MTP usa expertos Q2_0 y matrices Q8_0. La torre de vision es la de Qwen3.8-Flash-Next en BF16 (0,9 GB, 27 bloques de anchura 1152, fusion 2x2 de parches hacia 2560), con los preprocesadores de imagen y video de Qwen/Qwen3.8-Flash-Next. La tabla de n-gramas no esta en el fichero: el modelo la identifica por el SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`) y se publica por separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat de Qwen3.8-Flash-Next.
- Procesamiento de imagen y video (pipeline image-text-to-text) gracias a la torre de vision Qwen3.8-Flash-Next en BF16.
- Razonamiento y generacion de codigo: no hay evaluaciones publicadas que lo confirmen, pero la arquitectura base esta orientada a tareas de lenguaje general.
- Prediccion multi-token (MTP) mediante el bloque MTP incluido en el fichero, orientada a decodificacion especulativa.
- Capacidad de mezcla de expertos latente: 512 expertos enrutados por capa agrupados en 8 grupos de anchura latente 1792.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta publicado).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE de 145B en una sola GPU con memoria limitada: gracias a la cuantizacion NVFP4 de los expertos (47,6 GB) y Q8_0 de los codificadores, el modelo cabe en un nodo de GPU de tier alto, algo inviable con pesos en BF16.
- Analisis de imagenes y video en pipelines de documentacion tecnica: la torre de vision en BF16 y los preprocesadores de imagen y video permiten describir, extraer texto o clasificar contenido visual junto con el texto generado.
- Generacion asistida por especulacion con el bloque MTP: integrable en el motor NInfer-all para reducir la latencia de decodificacion en aplicaciones interactivas.
- Investigacion sobre MoE latentes: el artefacto permite reproducir el comportamiento del diseno de grupos latentes (8 grupos, anchura 1792) y comparar el impacto de la tabla de n-gramas (con la tabla FP8 publicada, perplexity 3,067910 en los primeros 40 KB de WikiText con KV en INT8; con la tabla IQ4_NL de Flash-Next, 3,094717, un +0,87%).
- Despliegue en contenedores con imagen Docker preconstruida (`ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9` para Pascal y Volta), lo que facilita entornos reproducibles en clusters con CUDA 12.9 o 13.4.
- Pruebas de cuantizacion y precision: el fichero conserva los bloques del release byte a byte, por lo que sirve para validar que la multiplicacion en sitio del motor no degrada los resultados respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento publicado es la perplexity sobre los primeros 40 KB de WikiText con KV en INT8: 3,067910 usando la tabla de n-gramas FP8 y 3,094717 usando la tabla IQ4_NL de Flash-Next (+0,87%).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 58,4 GB; los expertos NVFP4 suman 47,6 GB, los codificadores y decodificadores de grupo 3,74 GB y la torre de vision 0,9 GB. Habria que anadir la tabla de n-gramas, que se publica aparte (no consta su tamano en la informacion disponible; la tabla IQ4_NL de Flash-Next citada ocupa 26,92 GiB).
- GPU recomendadas: no se especifican modelos concretos; la imagen Docker tiene variantes para CUDA 13.4 y CUDA 12.9 (esta ultima para Pascal y Volta).
- Cabe en consumer GPU: no disponible. El volumen de pesos (58,4 GB sin tabla de n-gramas) supera la VRAM de GPUs de consumo habituales; no hay datos publicados de ejecucion en consumer GPU.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer de iamwavecut), desde el commit `72d1d8e04` en adelante; instalacion por releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estandar de NInfer rechazan el fichero.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-NVFP4-NInfer-v3 (este) | 145B (activos no disponibles) | no disponible | Perplexity 3,067910 en WikiText (40 KB, INT8 KV) con tabla FP8 | edge0-community-model-license-1.0 | Hugging Face, solo NInfer-all |
| Edge0/Edge0-145B-NVFP4 | 145B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face (origen del esqueleto y de la torre de vision) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia total del motor: el fichero solo funciona con NInfer-all, un fork mantenido por el autor; las builds estandar de NInfer lo rechazan. Esto limita la portabilidad y la sostenibilidad a largo plazo.
- Requiere una tabla de n-gramas externa identificada por hash SHA-256; sin ella el modelo no puede cargar su tabla. Se ofrecen variantes (FP8 y IQ4_NL) con distinta perplexity.
- Licencia `edge0-community-model-license-1.0`: las condiciones exactas de uso comercial no aparecen en la informacion proporcionada y deben consultarse en el fichero LICENSE del repositorio.
- Idioma y contexto: no hay datos publicados sobre idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en castellano o en contextos largos.
- Riesgo de alucinacion: no hay evaluaciones publicadas que lo cuantifiquen; al tratarse de un modelo de 145B cuantizado a NVFP4 en los expertos, la degradacion de precision respecto al release original no esta medida mas alla de la perplexity citada.
- Sesgos conocidos: no disponible.
- El autor solicita patrocinio para sufragar los costes de GPU de NInfer-all, lo que indica que el soporte del motor puede depender de financiacion externa.
- Tamano elevado (58,4 GB sin la tabla de n-gramas): requiere hardware de datacenter o multiples GPU; no hay evidencia publicada de ejecucion en GPUs de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- NInfer original: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit minimo del motor: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Guia de Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto para patrocinio: https://selit.ski/#contact
