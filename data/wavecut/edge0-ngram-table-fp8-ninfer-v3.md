# WaveCut/Edge0-ngram-table-FP8-NInfer-v3

## Resumen

Edge0-ngram-table-FP8-NInfer-v3 es un artefacto de tabla de n-gramas para la capa de embeddings por capa (PLE, *per-layer embedding*) de la familia de modelos Edge0, empaquetado en formato NInfer v3. Lo publica el usuario WaveCut sobre Hugging Face, no como un modelo generativo independiente, sino como el fichero complementario que necesitan las conversiones a NInfer de los modelos Edge0-120B y Edge0-145B para poder ejecutarse. Su modelo base declarado es Edge0/Edge0-120B-q3k, con relación de cuantización.

El fichero contiene 320.001.536 filas de 160 valores, lo que equivale a unos 51.200 millones de parámetros en bruto (51,2 B). Estas filas codifican, en FP8 E4M3, los embeddings de 2 y 3 tokens (n-gramas) que cada token consulta en la capa PLE. El motor NInfer lee 16 filas por token, de modo que el tamaño del fichero ocupa espacio en disco (48,38 GiB) pero no se carga íntegro en memoria de GPU.

La relevancia de este artefacto es práctica: sin él, las conversiones de los modelos Edge0 a NInfer (o a la bifurcación NInfer-all) no pueden ejecutarse, porque cada modelo identifica la tabla que necesita mediante las constantes de hash y el SHA-256 de las filas. La tabla FP8 es la recomendada por el autor frente a la alternativa IQ4_NL (26,92 GiB), que introduce entre un 0,60 % y un 1,15 % de perplejidad adicional en Edge0, según mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de n-gramas para capa de embedding por capa (PLE); no es un modelo transformer completo |
| Parametros totales | 51,2 B (320.001.536 filas × 160 valores) |
| Parametros activos | 16 filas leídas por token (16 hash heads) |
| Longitud de contexto | no disponible (depende del modelo Edge0 que la consume) |
| Tipos de cuantizacion | FP8 E4M3 (filas `fp8_e4m3fn_row_fp16`); alternativa IQ4_NL disponible en otro artefacto |
| Idiomas soportados | no disponibles |
| Licencia | edge0-community-model-license-1.0 (categoría `other`) |
| Formato de pesos | NInfer v3 (`.ninfer`), 51.945.146.104 bytes (48,38 GiB) |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una extracción byte a byte de las filas de `ple-fp8.gguf` (el mismo fichero en las cuatro releases de Edge0: 120B-q3k, 120B-NVFP4, 145B-q3k y 145B-NVFP4). Cada fila contiene 160 códigos FP8 E4M3 y el scale global de la release, 209 × 2^-20, que es exacto en FP16. La estructura corresponde a 16 hash heads sobre los n-gramas de 2 y 3 tokens del contexto, que chaquean las filas correspondientes; el modelo consume 16 filas por cada token generado.

El fichero incluye además un perfil `ngram.resources.hot_profile` con 26.223.284 filas ordenadas por frecuencia de uso, calculado a partir de 3.711.509 tokens de texto con el mismo hash, añadido el 13 de noviembre de 2026 sin modificar las filas ni su SHA-256. El componente `ngram` del artefacto registra las constantes de hash, el formato y el SHA-256 de las filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`).

## Capacidades

- Proporciona las filas de n-gramas que requiere la capa PLE de los modelos Edge0 para ejecutarse correctamente en NInfer.
- No genera texto, no hace razonamiento ni tiene capacidades de tool calling, visión o audio por sí mismo.
- Sirve como tabla compartida entre cuatro releases distintas de Edge0 (120B-q3k, 120B-NVFP4, 145B-q3k y 145B-NVFP4) y también para modelos Qwen3.8-Flash-Next que la sustituyen por su tabla IQ4_NL.
- La lectura es por hash, con 16 filas por token, lo que permite el acceso a filas frecuentes (hot_profile) sin cargar el fichero completo en VRAM.
- Soporte únicamente en NInfer-all (fork de iamwavecut); NInfer upstream no lo soporta.

## Casos de uso

- Ejecución de modelos Edge0 de 120B en formato NInfer: la tabla es requisito para que las conversiones `WaveCut/Edge0-120B-q3k-NInfer-all` y `WaveCut/Edge0-120B-NVFP4-NInfer-all` arranquen; sin ella, el motor no encuentra las constantes de hash que el modelo exige.
- Despliegue de Edge0-145B en entornos de investigación: las dos conversiones de 145B (`q3k` y `NVFP4`) leen esta misma tabla; un único fichero sirve a las cuatro releases y evita duplicar copias en disco.
- Benchmarking de perplejidad frente a la variante IQ4_NL: el autor reporta entre 0,60 % y 1,15 % de perplejidad adicional con la tabla IQ4_NL sobre Edge0 (primeros 40 KB de WikiText, KV en INT8); la tabla FP8 sirve para validar esa diferencia en experimentos reproducibles.
- Sustitución de tablas en modelos Qwen3.8-Flash-Next: NInfer-all permite leer esta tabla FP8 en lugar de la IQ4_NL original, con una diferencia de perplejidad de 0,27 % ± 0,39 % (257.985 tokens, KV BF16), por lo que se recomienda para experimentos de control sobre cuantización.
- Evaluación de infraestructura de disco y caché: con 48,38 GiB y una lectura de 16 filas por token, el artefacto permite medir el impacto del almacenamiento frente a la memoria GPU en despliegues de inferencia de la familia Edge0.
- Producción con recursos limitados de VRAM: al residir en disco y no cargarse entero, permite servir modelos Edge0 de más de 120B en GPUs de 80 GB o inferiores (siempre que la parte del modelo quepa), delegando el acceso a n-gramas al disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí reporta métricas de perplejidad comparando esta tabla FP8 con la alternativa IQ4_NL:

| Comparación | Conjunto de datos | KV | Diferencia de perplejidad (tabla IQ4_NL vs FP8) |
|---|---|---|---|
| Edge0 (desconocido cuál) | primeros 40 KB de WikiText | INT8 | +0,60 % a +1,15 % |
| Flash-Next GSQ-RCO Q2_0 | 257.985 tokens, BF16 | BF16 | +0,27 % ± 0,39 % (no resuelta) |

## Requisitos de hardware

- El fichero no se carga en memoria; ocupa 48,38 GiB en disco y se lee por filas, así que no exige VRAM adicional para almacenarlo, pero sí ancho de banda y latencia de disco.
- La VRAM necesaria la determina el modelo Edge0 que consume la tabla (120B o 145B en cuantizaciones q3k o NVFP4); este artefacto no aporta requisitos propios.
- GPU recomendadas: dependen del modelo Edge0; no disponible la lista concreta para este artefacto.
- Requiere el runtime NInfer-all (branch `master` o Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`, o `cuda12.9` para Pascal y Volta).
- NInfer upstream no soporta este artefacto; desde el commit `57395b20b`, NInfer-all lee cualquier tabla que coincida con las constantes de hash y geometría del modelo, y avisa si no coincide.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamaño | Perplejidad (frente a FP8) | Licencia |
|---|---|---|---|---|
| Edge0-ngram-table-FP8-NInfer-v3 | Filas FP8 E4M3 + hot_profile | 48,38 GiB | referencia | edge0-community-model-license-1.0 |
| Qwen3.8-Flash-Next-ngram-table-NInfer-all (IQ4_NL) | Filas IQ4_NL | 26,92 GiB | +0,60 % a +1,15 % en Edge0; +0,27 % ± 0,39 % en Flash-Next | no disponible |

No se conocen otros artefactos de tabla de n-gramas comparables para la familia Edge0 en la información disponible.

## Limitaciones y advertencias

- Solo funciona con NInfer-all (fork de iamwavecut); NInfer upstream no lo reconoce.
- No es un modelo: no se puede usar de forma independiente para generar texto; requiere un modelo Edge0 o Flash-Next compatible que lo nombre.
- La licencia `edge0-community-model-license-1.0` es de categoría `other`; no se detallan los términos de uso comercial, por lo que hay que consultar `LICENSE`, `NOTICE` y `release-scope.json` incluidos en el repositorio antes de usarlo.
- El artefacto debe coincidir exactamente con las constantes de hash y el SHA-256 esperados por el modelo; una tabla con otro hash provoca advertencia y lecturas incorrectas.
- Ocupa 48,38 GiB en disco, lo que puede ser problemático en entornos con almacenamiento limitado; la alternativa IQ4_NL requiere 26,92 GiB pero introduce la penalización de perplejidad indicada.
- La diferencia de perplejidad con IQ4_NL en Flash-Next (0,27 % ± 0,39 %) no está resuelta, según el propio autor.
- No se informan idiomas soportados ni sesgos del modelo, ya que el artefacto no los define.

## Enlaces

- [WaveCut/Edge0-ngram-table-FP8-NInfer-v3 en Hugging Face](https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3)
- [Modelo base: Edge0/Edge0-120B-q3k](https://huggingface.co/Edge0/Edge0-120B-q3k)
- [Conversión WaveCut/Edge0-120B-q3k-NInfer-all](https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all)
- [Conversión WaveCut/Edge0-120B-NVFP4-NInfer-all](https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-all)
- [Conversión WaveCut/Edge0-145B-NVFP4-NInfer-all](https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-all)
- [Conversión WaveCut/Edge0-145B-q3k-NInfer-all](https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-all)
- [Tabla alternativa IQ4_NL: WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all)
- [Repositorio NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Commit 72d1d8e04 (soporte inicial del formato)](https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155)
- [Commit 57395b20b (lectura de tablas por hash y avisos)](https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b)
- [Repositorio upstream NInfer](https://github.com/Neroued/ninfer)
- [Contacto para patrocinio del autor](https://selit.ski/#contact)
