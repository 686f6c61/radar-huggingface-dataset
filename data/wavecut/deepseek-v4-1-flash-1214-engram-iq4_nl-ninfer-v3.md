# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3 es un artefacto de cuantizacion publicado por WaveCut que contiene la tabla Engram del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, empaquetada en formato NInfer v3. No es un modelo completo: es el componente de tabla n-gram (Engram) que los conversores de NInfer necesitan para ejecutar las conversiones de DeepSeek-V4.1-Flash-1214 publicadas sin su tabla. El archivo ocupa 110.940.717.600 bytes (103,32 GiB) y contiene 768.022.850 filas de 256 valores en bloques IQ4_NL, lo que equivale a 196.600 millones de parametros de tabla.

El artefacto solo funciona con NInfer-all, la bifurcacion de NInfer mantenida por el autor (rama `master` de iamwavecut/ninfer-all); las builds estandar de NInfer no reconocen esta familia de modelos ni los formatos `gguf_*` asociados. La tabla agrupa los dos bloques Engram del modelo (bloques 1 y 14): 384.006.168 filas del primero y 384.016.682 del segundo, con 24 filas direccionadas por token en cada bloque mediante hashing de 2-, 3- y 4-gramos por cabeza.

Su relevancia es operativa: DeepSeek reentreno las tablas Engram en la release 1214, de modo que la tabla de la release 1017 (publicada en otro repositorio de WaveCut) no es compatible. Cada modelo identifica su tabla por el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`) y NInfer rechaza la tabla equivocada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram (n-gram) para modelo base DeepSeek-V4.1-Flash-1214; artefacto NInfer v3 |
| Parametros totales | 196.600 millones en filas de tabla (768.022.850 filas x 256 valores); el modelo base completo no se detalla |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila); tablas convertidas con llama.cpp sin matriz de importancia |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-ninfer-v3.ninfer`); el proceso de cuantizacion parte de GGUF |

## Arquitectura y entrenamiento

El artefacto no es un modelo de lenguaje sino la tabla Engram del DeepSeek-V4.1-Flash-1214. Los dos bloques Engram del modelo (bloques 1 y 14) anaden filas propias: los 2-, 3- y 4-gramos que terminan en una posicion, hasheados por cabeza, direccionan 24 filas por token en cada bloque. Este archivo contiene ambas tablas unificadas: 384.006.168 filas del primer bloque seguidas de 384.016.682 del segundo, 768.022.850 filas de 256 valores (196.600 millones de parametros) en bloques IQ4_NL de 144 bytes por fila.

Las tablas de la release se procesaron con llama.cpp en el commit `b74d39007` (`convert_hf_to_gguf.py --ple-only --outtype bf16` y despues `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl ... IQ4_NL`, sin matriz de importancia), y el conversor de NInfer copio las filas. DeepSeek reentreno las tablas para la release 1214: la forma y las constantes de hash son las mismas que en 1017, pero cada modelo nombra su tabla por el SHA-256 de las filas y NInfer rechaza la tabla de otra release. El perfil de filas calientes (`--ngram-residency ram-hot`, 345 MB) es el de la tabla 1017: ordena filas segun los n-gramos de tokens que las direccionan, contados solo a partir de texto, con el mismo hashing que la configuracion 1214. No hay datos disponibles sobre el entrenamiento del modelo base ni sobre RLHF/DPO.

## Capacidades

- Este repositorio no implementa capacidades de generacion por si mismo: solo aporta las filas de la tabla Engram que el runtime NInfer-all consulta durante la inferencia de DeepSeek-V4.1-Flash-1214.
- Soporte de residencia selectiva de filas mediante `--ngram-residency ram-hot`, con un perfil de filas calientes de 345 MB.
- Compatibilidad con conversiones sin tabla de DeepSeek-V4.1-Flash-1214 publicadas por ISTA-DASLab, Atomic Chat y OpenUncensored (variantes GSQ-RCO IQ1_M, GSQ-RCO IQ2_XXS y Uncensored GSQ-RCO IQ2_XXS).
- Verificacion criptografica de la tabla: el componente `engram` registra los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas.
- Capacidades de texto, razonamiento, codigo, vision, tool calling o multilingues del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion de conversiones NInfer de DeepSeek-V4.1-Flash-1214 sin tabla: coloca este archivo junto a los pesos cuantizados del modelo para que el conversor de NInfer lea de aqui las filas Engram que faltan en esas conversiones.
- Investigacion del mecanismo Engram en DeepSeek-V4.1: permite inspeccionar las filas cuantizadas de los bloques 1 y 14 y analizar que n-gramos (2-, 3- y 4-gramos) direccionan cada fila, util para estudiar representaciones n-gram en modelos grandes.
- Perfiles de residencia en VRAM: el perfil `ram-hot` de 345 MB permite planificar politicas de residencia de filas que mantengan en GPU o RAM las filas mas direccionadas por los n-gramos del corpus de trabajo.
- Integracion en despliegues con NInfer-all: instalando la build compatible (2026-12-17.4) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`, el artefacto habilita la inferencia local de la familia DeepSeek-V4.1-Flash-1214 cuantizada en precisiones bajas (IQ1_M, IQ2_XXS) mas tabla IQ4_NL.
- Verificacion de integridad en pipelines de despliegue: el SHA-256 de las filas y el archivo `SHA256SUMS` permiten automatizar comprobaciones de que la tabla corresponde exactamente a la release 1214 y no a la 1017.
- Reproducibilidad de la cuantizacion: el README documenta los comandos de llama.cpp y del conversor de NInfer, lo que permite reconstruir la tabla IQ4_NL desde el modelo HF original y auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el archivo ocupa 110.940.717.600 bytes (103,32 GiB), mas el perfil de filas calientes de 345 MB si se usa `--ngram-residency ram-hot`.
- VRAM estimada para inferencia: no disponible (depende del modelo base completo y de su cuantizacion, no solo de la tabla).
- GPU recomendadas: no disponible; el README menciona que el autor paga alquileres de GPU de varios cientos de dolares al mes para probar NInfer-all, lo que sugiere GPUs de gama alta, pero sin modelos concretos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer no soportan esta familia ni los formatos `gguf_*`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Release | Contenido | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Este repositorio (Engram IQ4_NL NInfer-v3) | 1214 | Tablas Engram de los bloques 1 y 14, 768.022.850 filas IQ4_NL | NInfer v3 | MIT | Solo NInfer-all (build 2026-12-17.4 o superior) |
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all | 1017 | Filas IQ4_NL de la release 1017 (ISTA-DASLab) | NInfer | no disponible | NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all | 1214 | Pesos GSQ-RCO IQ1_M (GGUF de ISTA-DASLab) que leen la tabla de este archivo | NInfer (conversion de GGUF) | no disponible | NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all | 1214 | Pesos GSQ-RCO IQ2_XXS (GGUF de Atomic Chat) que leen la tabla de este archivo | NInfer (conversion de GGUF) | no disponible | NInfer-all |

La diferencia clave frente a la tabla 1017 es la release: DeepSeek reentreno las tablas para 1214 y NInfer rechaza la tabla de otra release. Los dos primeros artefactos de pesos de la tabla anterior no incluyen la tabla Engram y dependen de este repositorio.

## Limitaciones y advertencias

- No es un modelo ejecutable por si solo: es un componente de tabla para conversiones NInfer de DeepSeek-V4.1-Flash-1214; necesitas ademas los pesos del modelo y el runtime NInfer-all.
- Incompatible con NInfer estandar: la familia de modelo y los formatos `gguf_*` solo existen en NInfer-all; las builds oficiales de NInfer rechazan el archivo.
- Incompatible con la tabla 1017: el SHA-256 de las filas debe coincidir; NInfer rechaza la tabla de la otra release. No mezcles artefactos de 1017 y 1214.
- Cuantizacion sin matriz de importancia: la tabla se cuantizo a IQ4_NL sin importancia por calibracion, por lo que la precision relativa frente al modelo original no esta medida en la informacion disponible.
- El perfil de filas calientes se tomo de la tabla 1017 (el hashing coincide), no de la 1214; puede no reflejar el uso real de la tabla reentrenada.
- Licencia MIT declarada para el artefacto; las condiciones del modelo base DeepSeek-V4.1-Flash-1214 no estan detalladas en la informacion proporcionada y deben consultarse por separado.
- El proyecto depende del mantenimiento y la financiacion del autor (busca patrocinadores a largo plazo); la continuidad de builds y soporte no esta garantizada.
- Idiomas soportados, sesgos y riesgo de alucinacion no disponibles para este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- NInfer (proyecto original): https://github.com/Neroued/ninfer
- NInfer-all (fork con soporte): https://github.com/iamwavecut/ninfer-all
- Build compatible (2026-12-17.4): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Tabla 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Carta del autor (contacto/patrocinio): https://selit.ski/#contact
- IMGs de pesos que usan esta tabla: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all, https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
