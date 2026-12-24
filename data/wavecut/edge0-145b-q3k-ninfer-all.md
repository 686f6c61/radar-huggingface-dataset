# WaveCut/Edge0-145B-q3k-NInfer-all

## Resumen

Edge0-145B-q3k-NInfer-all es un artefacto cuantizado del modelo Edge0-145B-q3k publicado por WaveCut para el motor de inferencia NInfer-all (fork de NInfer mantenido por el propio autor). El modelo base conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embeddings n-gram, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por "expertos latentes": cada experto pertenece a uno de 8 grupos y opera en una anchura latente de 1792, proyectada desde y hacia la dimensión 2560 mediante un encoder y un decoder de grupo.

El artefacto empaqueta los pesos de los expertos en representaciones de bajo rango (Q3_K para gate y up, IQ4_NL para down), los codificadores y decodificadores de grupo en Q8_0, el bloque MTP en Q2_0/Q8_0 y la torre de visión de Qwen3.8-Flash-Next en BF16, todo en un repositorio de 50,9 GB. Es un modelo multimodal de tipo image-text-to-text orientado a ejecución local en GPUs con el motor NInfer-all.

Su relevancia radica en que demuestra una técnica de cuantización estructurada específica para MoE con expertos latentes que permite mantener el modelo de 145B en un único archivo GGUF de ~51 GB, aunque a costa de una dependencia total del fork NInfer-all (las builds estándar de NInfer rechazan el archivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.8-Flash-Next: Gated DeltaNet + atención dispersa + hyper-connections + MoE con expertos latentes (8 grupos, anchura latente 1792, dimensión 2560) + bloque MTP |
| Parametros totales | 145B (según el nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (gate/up de expertos), IQ4_NL (down de expertos), Q8_0 (encoders/decoders de grupo, matrices MTP), Q2_0 (expertos MTP), BF16 (torre de visión), FP8 (tabla n-gram opcional) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | GGUF en un único archivo de ~50,9 GB (con bloques `gguf_*` propios de NInfer-all) |

## Arquitectura y entrenamiento

El modelo base Edge0-145B-q3k adopta el esqueleto de Qwen3.8-Flash-Next: capas Gated DeltaNet (atención lineal con estado recurrente) combinadas con atención dispersa, hyper-connections entre capas, una tabla de embeddings n-gram indexada por hash SHA-256 de sus filas, un router MoE, un experto compartido y un bloque MTP (multi-token prediction). La innovación principal está en las 48 capas de texto: en lugar de 512 expertos enrutados con dimensión completa 2560, cada experto se asigna a uno de 8 grupos y computa en anchura latente 1792; un group encoder y un group decoder proyectan desde y hacia 2560. El artefacto mantiene los bloques del release "byte a byte" y el motor multiplica en el sitio.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. La cuantización usa escalas de columna por capa (`scales/l{layer}.f32`, almacenadas como recíprocos FP32) según el esquema de `edge0-strata`. La torre de visión proviene de ISTA-DASLab (`mmproj-Qwen3.8-Flash-Next-BF16.gguf`): 27 bloques de anchura 1152 que fusionan parches 2×2 a la dimensión 2560 del modelo de texto, con preprocesadores de imagen y vídeo de Qwen3.8-Flash-Next. La tabla n-gram no está en el archivo: el modelo referencia su tabla por el SHA-256 de las filas y NInfer-all la carga desde un repositorio separado (WaveCut/Edge0-ngram-table-FP8-NInfer-all); con la tabla IQ4_NL de Flash-Next (26,92 GiB) la perplejidad es 3,145938 frente a 3,127031 con la FP8 (+0,60% en los primeros 40 KB de WikiText, KV en INT8).

## Capacidades

- Generación de texto multimodal (image-text-to-text) con soporte de imagen y vídeo a través de la torre de visión de Qwen3.8-Flash-Next.
- Razonamiento y generación de código, presumiblemente heredados de Qwen3.8-Flash-Next (no detallado en la model card).
- Predicción multi-token (MTP) integrada en el propio GGUF.
- Tabla de embeddings n-gram cargable externamente para reducir perplejidad.
- Capacidades de agente, tool calling y multilingüismo: no detalladas en la información disponible (los idiomas figuran como no disponibles).
- No se documenta modo de razonamiento (thinking) ni entrada de audio.

## Casos de uso

- Ejecución local de un modelo de 145B en una sola GPU o nodo con ~51 GB de pesos: el formato cuantizado Q3_K/IQ4_NL permite servir el modelo con menos memoria que la versión original.
- Análisis de imágenes y vídeo con instrucciones en texto: la torre de visión BF16 (0,9 GB) permite tareas de descripción, VQA y extracción de información en entradas visuales.
- Inferencia con decodificación multi-token: el bloque MTP incluido puede acelerar la generación especulativa en NInfer-all.
- Investigación sobre MoE con expertos latentes: el artefacto documenta el formato (grupos, encoder/decoder Q8_0, escalas por capa) para reproducir la técnica.
- Evaluación comparativa de tablas n-gram: la carga externa de tablas de distinto formato permite medir el efecto sobre perplejidad.
- Entornos de laboratorio con GPU de 80 GB donde se quiera probar un modelo multilingüe/multimodal de gran escala sin infraestructura de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento citado es la perplejidad en los primeros 40 KB de WikiText con KV en INT8: 3,127031 con la tabla n-gram FP8 propia frente a 3,145938 usando la tabla IQ4_NL de Qwen3.8-Flash-Next (+0,60%).

## Requisitos de hardware

- VRAM estimada: los pesos ocupan ~50,9 GB (40,1 GB de expertos, 3,74 GB de encoders/decoders de grupo, 0,9 GB de torre de visión, más esqueleto y bloque MTP), a lo que hay que sumar KV cache y overhead del motor.
- GPU recomendadas: GPU de 80 GB (A100, H100) o configuraciones multi-GPU; no se documentan requisitos mínimos exactos.
- GPU consumer: cabe potencialmente en una RTX 4090/5090 (24/32 GB) solo con offloading o partición, no documentado; el Docker de NInfer-all incluye `cuda13.4` y `cuda12.9` para Pascal y Volta.
- Despliegue: exclusivamente NInfer-all (fork de NInfer); las builds estándar de NInfer rechazan el archivo. Imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o releases de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| Edge0-145B-q3k-NInfer-all | 145B | no disponible | edge0-community-model-license-1.0 | NInfer-all (obligatorio) | GGUF ~50,9 GB, expertos latentes |
| Edge0-145B-q3k (base) | 145B | no disponible | edge0-community-model-license-1.0 | según release | versión sin cuantizar/referencia del artefacto |
| Qwen3.8-Flash-Next | no disponible | no disponible | según Qwen | varios | esqueleto y torre de visión de origen |
| WaveCut/Edge0-ngram-table-FP8-NInfer-all | n/a (tabla auxiliar) | n/a | no disponible | NInfer-all | tabla n-gram FP8 referenciada por SHA-256 |

No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Dependencia dura del motor: stock NInfer rechaza el archivo; hace falta NInfer-all desde el commit `72d1d8e04`.
- La tabla n-gram no está incluida; sin ella o con una tabla distinta, la perplejidad empeora (hasta +0,60% en la prueba citada).
- La model card no documenta idiomas soportados, sesgos, contexto ni riesgos de alucinación; deben asumirse los del modelo base Qwen3.8-Flash-Next.
- Licencia community 1.0: se desconocen restricciones de uso comercial; hay que consultar el archivo LICENSE antes de producción.
- Repositorio con solo 459 descargas y 0 likes; es un artefacto experimental de un fork, sin garantías de mantenimiento (el autor busca patrocinadores para las GPU).
- Pesos fuertemente cuantizados (Q3_K/IQ4_NL/Q2_0 en MTP): posible pérdida de calidad frente al release original.
- Torre de visión en BF16 y preprocesadores tomados de Qwen3.8-Flash-Next, no entrenados específicamente para este artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-all
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-q3k
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Guía Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- NInfer original: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta)
