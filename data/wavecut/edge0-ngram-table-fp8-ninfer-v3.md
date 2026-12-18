# WaveCut/Edge0-ngram-table-FP8-NInfer-v3

## Resumen

Edge0-ngram-table-FP8-NInfer-v3 es un artefacto de tabla n-gram en formato FP8 E4M3 publicado por WaveCut para el motor de inferencia NInfer (concretamente su fork NInfer-all). No es un modelo de lenguaje completo, sino la tabla de embeddings por capa (PLE, per-layer embedding) que los modelos Edge0 de 120B y 145B consultan en cada paso de decodificacion para resolver n-gramas de 2 y 3 tokens del contexto.

La tabla contiene 320.001.536 filas de 160 valores cada una, lo que equivale a 51.200 millones de parametros almacenados, con 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens. El motor lee 16 filas por token, de modo que el fichero ocupa espacio en disco (48,38 GiB) pero no en memoria de GPU. Los codigos FP8 E4M3 se copian byte a byte desde el `ple-fp8.gguf` de las releases originales de Edge0, con una escala global de 209 x 2^-20, exacta en FP16.

Es relevante porque cualquier conversion a NInfer de una release Edge0 publicada sin su tabla lee sus filas de este fichero, y porque la alternativa cuantizada a IQ4_NL (26,92 GiB) incrementa la perplejidad entre un 0,60 % y un 1,15 % en Edge0 (primeros 40 KB de WikiText, KV en INT8). El artefacto esta ligado a un commit concreto de NInfer-all y no funciona en builds stock de NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) con 16 cabezas de hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 51,2B (320.001.536 filas x 160 valores) |
| Parametros activos | No aplica (no es MoE; 16 filas leidas por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 (`fp8_e4m3fn_row_fp16`, 160 codigos + escala global 209 x 2^-20) |
| Idiomas soportados | No disponible |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 51.945.146.104 bytes, 48,38 GiB) |

## Arquitectura y entrenamiento

El artefacto no es un transformer entrenado de forma autonoma, sino un componente de la arquitectura Edge0: una tabla de embeddings por capa con decodificacion por n-gramas. Cada token consulta 16 filas direccionadas por el hash de sus n-gramas de 2 y 3 tokens presentes en el contexto. Las filas se copian byte a byte del `ple-fp8.gguf` original de las releases Edge0, lo que garantiza identidad numerica con el fichero fuente.

El fichero incluye metadatos de integridad y compatibilidad: el componente `ngram` registra las constantes de hash, el formato de fila y el SHA-256 de las filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`). Ademas incorpora un perfil de filas calientes (`ngram.resources.hot_profile`) con 26.223.284 filas ordenadas por uso, calculado sobre 3.711.509 tokens de texto con el mismo hash; este perfil se anadio el 2026-11-13 sin modificar las filas ni su SHA-256. Los modelos identifican la tabla que necesitan mediante esas constantes de hash.

## Capacidades

- Almacenamiento de representaciones n-gram de 2 y 3 tokens para los modelos Edge0-120B y Edge0-145B (variantes NVFP4 y q3k).
- Lectura por token de 16 filas direccionadas por hash, sin consumo de VRAM (solo disco).
- Compatible con cualquier tabla del mismo hash y geometria, en cualquier formato de fila, desde el commit `57395b20b` de NInfer-all.
- Perfil de filas calientes para optimizacion de cache o precarga.
- No es un modelo generativo: no tiene capacidades propias de generacion de texto, codigo, razonamiento, vision ni tool calling.
- Sustituye funcionalmente a la tabla IQ4_NL para los modelos Flash-Next cuando se desea menor perplejidad.

## Casos de uso

- Despliegue de modelos Edge0-120B-q3k o Edge0-145B-q3k en NInfer-all: el fichero se coloca junto a los pesos y el motor lee las filas n-gram en cada token sin cargarlas en GPU, permitiendo servir el modelo en GPUs con VRAM limitada.
- Inferencia de modelos Flash-Next con menor perplejidad: usar esta tabla en lugar de la IQ4_NL reduce la perplejidad entre un 0,60 % y un 1,15 % en Edge0 (primeros 40 KB de WikiText, KV INT8) a cambio de 21,46 GiB adicionales de disco.
- Evaluacion comparativa de cuantizaciones: permite medir el impacto real de FP8 frente a IQ4_NL en tareas de modelado de lenguaje con el mismo modelo base.
- Pipeline de conversion a NInfer: cualquier release Edge0 sin tabla publicada necesita este fichero para completar la conversion y verificar el SHA-256 de las filas.
- Investigacion sobre embeddings n-gram: el perfil de filas calientes (26,2M filas sobre 3,7M tokens) sirve para estudiar la distribucion de uso de n-gramas en corpus reales.
- Servidores con almacenamiento rapido y VRAM escasa: al residir en disco, la tabla se puede montar en NVMe y liberar VRAM para pesos y KV cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de perplejidad relativa frente a la tabla IQ4_NL:

| Metrica | Valor |
|---|---|
| Perplejidad vs IQ4_NL en Edge0 (primeros 40 KB WikiText, KV INT8) | +0,60 % a +1,15 % |
| Perplejidad vs IQ4_NL en Flash-Next GSQ-RCO Q2_0 (257.985 tokens, KV BF16) | +0,27 % ± 0,39 % (diferencia no resuelta) |
| Tamano del fichero | 48,38 GiB (51.945.146.104 bytes) |
| Tamano de la alternativa IQ4_NL | 26,92 GiB |

## Requisitos de hardware

- VRAM para inferencia: 0 GiB adicionales por la tabla (el motor lee 16 filas por token desde disco); la VRAM la determinan los pesos del modelo Edge0 asociado.
- Almacenamiento: 48,38 GiB en disco para el fichero `.ninfer`, mas los ficheros auxiliares (`SHA256SUMS`, `LICENSE`, `NOTICE`, `release-scope.json`, `third-party/Qwen-LICENSE.txt`).
- GPU recomendadas: no disponible para la tabla en si; depende del modelo Edge0 que la consuma.
- Cabe en GPU consumer: la tabla no requiere GPU; el modelo Edge0-120B/145B asociado no cabe en GPU consumer en cuantizacion FP8.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), build compatible `2026-12-17.4` o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer stock no puede leer el fichero.
- Latencia y throughput: no disponibles. El acceso a 16 filas por token desde disco introduce I/O dependiente del almacenamiento (se recomienda NVMe).

## Comparativa con modelos similares

| Artefacto | Formato | Tamano | Perplejidad relativa | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| WaveCut/Edge0-ngram-table-FP8-NInfer-v3 | FP8 E4M3, `.ninfer` v3 | 48,38 GiB | Referencia (menor perplejidad) | edge0-community-model-license-1.0 | NInfer-all desde commit `72d1d8e04` |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | IQ4_NL, `.ninfer` | 26,92 GiB | +0,60 % a +1,15 % en Edge0; +0,27 % ± 0,39 % en Flash-Next | No disponible | NInfer-all |
| `ple-fp8.gguf` (fuente original) | GGUF FP8 | No disponible | Identica (copia byte a byte) | Edge0 | Motor GGUF original de Edge0 |

## Limitaciones y advertencias

- No funciona en NInfer upstream: solo en NInfer-all, fork mantenido por iamwavecut, y desde commits concretos (`72d1d8e04` para lectura, `57395b20b` para lectura generica de tablas).
- Dependencia estricta de hash y geometria: los modelos solo aceptan tablas con las mismas constantes de hash y formato de fila; NInfer-all avisa cuando la tabla no es la que el modelo nombra.
- Tamano en disco elevado: 48,38 GiB frente a 26,92 GiB de la alternativa IQ4_NL; en discos lentos el acceso por token puede convertirse en cuello de botella.
- Licencia restrictiva: edge0-community-model-license-1.0, con terminos comunitarios que deben revisarse antes de uso comercial; el repo incluye `LICENSE`, `NOTICE` y `third-party/Qwen-LICENSE.txt`.
- Sin datos de idiomas, contexto ni benchmarks publicados en la informacion disponible.
- El perfil de filas calientes se calculo sobre 3.711.509 tokens de texto, por lo que puede no representar dominios muy especializados.
- El artefacto depende de financiacion externa del autor (peticion de patrocinadores en la model card), lo que introduce riesgo de continuidad en el mantenimiento del fork.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla alternativa IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de lectura de tablas: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de lectura generica: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Edge0-120B-q3k NInfer-all: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all
- Edge0-120B-NVFP4 NInfer-all: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-all
- Edge0-145B-q3k NInfer-all: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-all
- Edge0-145B-NVFP4 NInfer-all: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-all
- Contacto del autor: https://selit.ski/#contact
