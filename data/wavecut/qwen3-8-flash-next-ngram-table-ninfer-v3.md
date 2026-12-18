# WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-ngram-table-NInfer-v3 es un artefacto auxiliar publicado por WaveCut que contiene la tabla n-gram de los embeddings por capa (PLE, *per-layer embedding*) del modelo Qwen3.8-Flash-Next. No es un modelo ejecutable por si mismo: es un fichero de 26,92 GiB (28.905.035.512 bytes) con 320.001.536 filas de 160 valores (51,2B parametros) que cualquier conversion de Qwen3.8-Flash-Next a NInfer necesita leer para funcionar.

La tabla almacena 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto; cada token lee las 16 filas que direccionan sus n-gramas. Las filas son bloques IQ4_NL de ISTA-DASLab (campo `per_layer_token_embd` de sus releases GGUF, 90 bytes por fila), copiados byte a byte, de modo que el segundo shard de cada release GSQ-RCO, incluida la build Coder, es el mismo fichero.

Su relevancia es operativa: el formato v3 y la familia `qwen3.8` solo existen en la rama `master` del fork NInfer-all de iamwavecut, no en NInfer upstream. El autor advierte ademas de que esta tabla IQ4_NL no es la recomendada (existe una tabla FP8 de 48,38 GiB mas fiel a las filas BF16 originales) y solo deberia usarse cuando falte espacio en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) para el motor de inferencia NInfer; 16 cabezas de hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 51,2B parametros (320.001.536 filas x 160 valores) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 90 bytes por fila); el motor NInfer-all acepta cualquier formato de fila con la misma geometria |
| Idiomas soportados | no disponibles |
| Licencia | qwen-community-license-1.0 (etiquetada como `license: other`) |
| Formato de pesos | `.ninfer` (artefacto v3 de NInfer); el modelo base asociado se distribuye en GGUF |

## Arquitectura y entrenamiento

El artefacto no es un transformer en si, sino un componente de tabla de lookup que da soporte a los embeddings por capa de Qwen3.8-Flash-Next. La tabla tiene 320.001.536 filas de 160 valores, organizadas en 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto, cada cabeza con sus filas en su propio offset. En cada paso de generacion el motor lee 16 filas del fichero, direccionadas por los n-gramas del contexto actual; por eso el tamano de la tabla afecta al disco y no a la memoria de GPU.

Las filas provienen de los bloques IQ4_NL de ISTA-DASLab (`per_layer_token_embd` en sus releases GGUF), copiados byte a byte sin recuantizar. El componente `ngram` del fichero registra las constantes de hash con las que se escribieron las filas, su formato y el SHA-256 de las filas (`dd55c28902f38cd88134b2a569c51282c5ffce30080487e1a645740115c56cc3`); los modelos declaran la tabla que necesitan mediante esos metadatos. NInfer-all desde el commit `57395b20b` lee cualquier tabla con las mismas constantes y geometria, en cualquier formato de fila, y avisa cuando no coincide con la que el modelo declara. No se dispone de datos sobre el entrenamiento del modelo base Qwen3.8-Flash-Next en la informacion proporcionada.

## Capacidades

- Almacenamiento y recuperacion de las filas de embeddings por capa (PLE) que necesita Qwen3.8-Flash-Next para la generacion de texto.
- Lookup por n-gramas de 2 y 3 tokens con 16 cabezas de hash independientes.
- Lectura por parte de NInfer-all en cualquier formato de fila compatible con la geometria y las constantes de hash declaradas.
- Reutilizacion como tabla de respaldo para los modelos Edge0 cuando falta la tabla FP8 (con un aumento de perplejidad del 0,6% al 1,2%).
- No implementa generacion, razonamiento, codigo, vision, tool calling ni capacidades multilingues por si mismo: esas capacidades residen en el modelo Qwen3.8-Flash-Next al que acompana.

## Casos de uso

- Despliegue de Qwen3.8-Flash-Next en NInfer-all con disco limitado: sustituye a la tabla FP8 de 48,38 GiB y reduce el espacio en disco a 26,92 GiB manteniendo el mismo consumo de VRAM, ya que el motor solo lee 16 filas por token.
- Inferencia en equipos con GPU de gama alta y almacenamiento NVMe ajustado: la tabla se lee desde disco en cada token, por lo que conviene un SSD rapido; es adecuada cuando el cuello de botella es la capacidad de disco y no la memoria.
- Replicacion de las evaluaciones de ISTA-DASLab: sus builds de Flash-Next se evaluaron con esta tabla IQ4_NL, de modo que usar este fichero permite reproducir sus cifras de perplejidad.
- Respaldo de modelos Edge0: NInfer-all puede leer esta tabla en lugar de la tabla FP8 de Edge0, con una penalizacion de perplejidad del 0,6% al 1,2%, util en entornos donde no se puede alojar el fichero de 48,38 GiB.
- Integracion en pipelines de conversion GGUF a NInfer: cualquier conversion de Qwen3.8-Flash-Next publicada sin su tabla lee las filas de este fichero, por lo que sirve como dependencia compartida entre las builds Q2_0, IQ3_S e IQ1_M del Coder.
- Verificacion de integridad de artefactos: el fichero incluye `SHA256SUMS`, `NOTICE`, `LICENSE` y un informe de conversion, y el componente `ngram` expone el SHA-256 de las filas para validar que la tabla coincide con la que declara el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta medidas de perplejidad relativas al comparar esta tabla IQ4_NL con la tabla FP8:

| Medicion | Diferencia con la tabla IQ4_NL |
|---|---|
| Perplejidad en Edge0 (primeros 40 KB de WikiText, KV INT8) | 0,60% a 1,15% superior |
| Perplejidad en Flash-Next GSQ-RCO Q2_0 (257.985 tokens, KV BF16) | 0,27% ± 0,39% superior (diferencia no resuelta) |

## Requisitos de hardware

- VRAM: la tabla no ocupa VRAM; el motor lee 16 filas por token desde disco. La VRAM necesaria depende del modelo Qwen3.8-Flash-Next y de su cuantizacion (Q2_0, IQ3_S, IQ1_M), no de este fichero.
- Disco: 26,92 GiB (28.905.035.512 bytes) para la tabla; la alternativa FP8 ocupa 48,38 GiB.
- Almacenamiento recomendado: SSD NVMe, dado que se realizan lecturas aleatorias de 16 filas de 90 bytes por token.
- GPU: no disponible en la informacion proporcionada; depende del modelo base.
- Despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`, build compatible 2026-12-17.4 o posterior, commit `82f120de` en adelante). NInfer upstream no soporta este artefacto. Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Formato de fila | Motor compatible |
|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 (este) | Tabla n-gram PLE de Qwen3.8-Flash-Next | 26,92 GiB | IQ4_NL (90 bytes/fila) | NInfer-all |
| WaveCut/Edge0-ngram-table-FP8-NInfer-all | Tabla n-gram FP8, mas cercana a las filas BF16 originales | 48,38 GiB | FP8 | NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | Modelo base cuantizado en GGUF (incluye `per_layer_token_embd`) | no disponible | GGUF | NInfer-all, llama.cpp y otros motores GGUF |

La tabla FP8 es la recomendada por el autor; esta IQ4_NL solo se justifica por espacio en disco. Los releases GGUF de ISTA-DASLab contienen las mismas filas en su segundo shard, por lo que este fichero es esencialmente una extraccion de ese componente en formato `.ninfer` v3.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo Qwen3.8-Flash-Next asociado no genera texto ni ejecuta ninguna tarea.
- Solo funciona en NInfer-all; NInfer upstream no reconoce la familia `qwen3.8` ni los formatos `gguf_*` de esta linea.
- Mayor perplejidad que la tabla FP8: entre 0,60% y 1,15% en Edge0 y 0,27% ± 0,39% en Flash-Next GSQ-RCO Q2_0 (diferencia no resuelta estadisticamente).
- Requiere verificar que las constantes de hash y la geometria coinciden con las que declara el modelo; NInfer-all emite un aviso si no es la tabla nombrada.
- Licencia qwen-community-license-1.0: existen restricciones para uso comercial que deben consultarse en el fichero LICENSE antes de desplegar en produccion.
- El autor solicita patrocinio para sufragar el alquiler de GPU de NInfer-all; el proyecto depende de un fork mantenido por una sola persona, lo que supone un riesgo de continuidad.
- Idiomas soportados y contexto no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no evaluables a partir de este artefacto, ya que dependen del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla FP8 recomendada: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Build Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Build IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Build Coder IQ1_M: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit 82f120de: https://github.com/iamwavecut/ninfer-all/commit/82f120dece4de7e411fc8815fb0d3cc34706fa3e
- Commit 57395b20b: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
