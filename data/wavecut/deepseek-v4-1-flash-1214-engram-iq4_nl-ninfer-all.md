# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all es un artefacto de tabla *engram* (memoria de n-gramas hasheados) del modelo DeepSeek-V4.1-Flash-1214, convertido al formato NInfer v3 por el usuario WaveCut. No se trata de un modelo completo ni de una cuantizacion integral: el archivo contiene unicamente las tablas de dos bloques *engram* (bloques 1 y 14), 768.022.850 filas de 256 valores en cuantizacion IQ4_NL, que suman 196,6 mil millones de parametros dentro del componente engram.

El artefacto existe porque las conversiones de DeepSeek-V4.1-Flash-1214 publicadas sin su tabla leen las filas de este archivo. Es un cargable obligatorio para los GGUF de terceros (ISTA-DASLab, Atomic Chat, OpenUncensored) convertidos a NInfer-all, una bifurcacion del motor NInfer mantenida por el propio autor. El modelo base, DeepSeek-V4.1-Flash-1214, lo desarrolla DeepSeek y no dispone de ficha tecnica detallada en la informacion disponible.

Su relevancia el 27 de diciembre de 2026 radica en el ecosistema de distribucion: 145.059 descargas en diez dias, un unico archivo de 103,32 GiB y la dependencia estricta de un fork del motor, lo que condiciona cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tablas engram (n-gramas hasheados por cabeza) de bloques 1 y 14 del modelo base; formato NInfer v3 |
| Parametros totales | no disponible para el modelo base; 196,6B parametros solo en el componente engram |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila) para las tablas engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF |

## Arquitectura y entrenamiento

El artefacto corresponde a las dos tablas *engram* del modelo: cada bloque (1 y 14) anade filas propias y los 2-, 3- y 4-gramos que terminan en una posicion, hasheados por cabeza, direccionan 24 filas por token en cada bloque. El bloque 1 contiene 384.006.168 filas y el bloque 14, 384.016.682, totalizando 768.022.850 filas de 256 valores cuantizadas con IQ4_NL.

La conversion se hizo con llama.cpp en el commit `b74d39007` (`convert_hf_to_gguf.py --ple-only --outtype bf16`, seguido de `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl` sin matriz de importancia) y despues el convertidor de NInfer copio las filas. Las tablas engram se reentrenaron para la version 1214, con la misma forma y constantes de hash que la version 1017, pero cada modelo nombra su tabla por el SHA-256 de las filas, de modo que NInfer rechaza la tabla equivocada. El perfil de filas calientes (hot-row profile, 345 MB para `--ngram-residency ram-hot`) se conserva de la tabla de 1017 y ordena las filas por los n-gramas de token que las direccionan, contados solo a partir de texto.

## Capacidades

- No ejecuta inferencia por si solo: es una tabla de peso, no un modelo generativo.
- Sustituye las filas engram ausentes en las conversiones de DeepSeek-V4.1-Flash-1214 (los GGUF de ISTA-DASLab IQ1_M, Atomic Chat IQ2_XXS y la variante sin censura IQ2_XXS).
- Habilita la lectura de 2-, 3- y 4-gramos hasheados por cabeza en los bloques 1 y 14 mediante el motor NInfer-all.
- Soporta el modo de residencia `--ngram-residency ram-hot` mediante el perfil de filas calientes incluido.
- Requiere el fork NInfer-all; las versiones stock de NInfer no leen este formato.
- Capacidades de generacion, tool calling, agentes, multilingue, vision o audio: no disponible (dependen del modelo base).

## Casos de uso

- Despliegue de conversiones DeepSeek-V4.1-Flash-1214 sin tabla engram: al cargar estos artefactos junto al archivo engram de WaveCut, el motor obtiene las filas hasheadas necesarias para completar el modelo.
- Comparativa de variantes cuantizadas: permite evaluar en el mismo entorno los GGUF IQ1_M, IQ2_XXS y la version sin censura con la misma tabla engram IQ4_NL.
- Investigacion sobre n-gramas en modelos de lenguaje: los datos direccionan 24 filas por token por bloque con 2-, 3- y 4-gramos, lo que facilita estudiar la memoria asociativa de DeepSeek-V4.1.
- Experimentos de residencia en memoria: el perfil `ram-hot` de 345 MB sirve para probar politicas de cache por n-gramas en equipos con RAM limitada.
- Replica local en equipos con GPU: el formato IQ4_NL reduce el almacenamiento a 144 bytes por fila frente a bf16, lo que viabiliza servir el modelo en memoria de consumo.
- Canal de distribucion para mantenedores de cuantizaciones comunitarias: los GGUF de terceros dependen de este archivo; integrarlo en scripts de descarga y verificacion con el SHA-256 publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento del artefacto: 110.940.717.600 bytes (103,32 GiB), en un unico archivo `.ninfer`, mas 345 MB de perfil de filas calientes.
- VRAM estimada: no disponible para el modelo base completo; las tablas engram suman 196,6B parametros cuantizados a IQ4_NL.
- GPU recomendadas: no disponible en la informacion; el motor se distribuye como imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta).
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: NInfer-all (rama `master` de `iamwavecut/ninfer-all`), disponible en GitHub Releases y en Docker. NInfer stock no es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Base | Cuantizacion | Contenido | Motor | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all (este) | DeepSeek-V4.1-Flash-1214 | IQ4_NL | tabla engram 1214 (768.022.850 filas) | NInfer-all | MIT |
| DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all | DeepSeek-V4.1-Flash (1017) | IQ4_NL | tabla engram 1017 (incompatible por SHA-256) | NInfer-all | no disponible |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M (ISTA-DASLab) | DeepSeek-V4.1-Flash-1214 | IQ1_M | modelo sin tabla engram | NInfer-all | no disponible |
| DeepSeek-V4.1-Flash-1214 Uncensored GSQ-RCO IQ2_XXS (OpenUncensored) | DeepSeek-V4.1-Flash-1214 | IQ2_XXS | modelo sin tabla engram, editado | NInfer-all | no disponible |

## Limitaciones y advertencias

- No es un modelo completo: sin los pesos del modelo base no puede ejecutarse.
- Solo funciona con NInfer-all; las compilaciones stock de NInfer no reconocen la familia de modelo ni los formatos `gguf_*`.
- Incompatibilidad con la tabla de la version 1017: NInfer rechaza las filas cuyo SHA-256 no coincide con las esperadas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`).
- La cuantizacion IQ4_NL se aplico sin matriz de importancia, lo que penaliza la precision frente a cuantizaciones calibradas.
- El perfil de filas calientes procede de la tabla 1017, no de la 1214; puede no reflejar los n-gramas mas frecuentes tras el reentrenamiento.
- Requisito de 103,32 GiB de almacenamiento continuo en un unico archivo, lo que exige planificacion de disco y descarga extensa.
- El autor solicita financiacion para los alquileres de GPU del proyecto; el soporte del fork depende de un mantenimiento individual.
- Uso comercial: la licencia es MIT para el artefacto, pero la licencia del modelo base no esta disponible en la informacion proporcionada; conviene verificarla en la ficha de `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tabla engram de la version 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Conversion IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Conversion IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Variante sin censura IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer original: https://github.com/Neroued/ninfer
- Commit de llama.cpp usado en la conversion: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
