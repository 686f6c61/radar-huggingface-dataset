# WaveCut/Edge0-ngram-table-FP8-NInfer-all

## Resumen

Edge0-ngram-table-FP8-NInfer-all es un artefacto de inferencia publicado por WaveCut que contiene la tabla n-gram del mecanismo de embeddings por capa (PLE) utilizado por la familia de modelos Edge0. No es un modelo de lenguaje en si: es el archivo que el motor NInfer-all lee para resolver las filas de la tabla PLE durante la generacion, con 320.001.536 filas de 160 valores (51,2B parametros) almacenadas en formato FP8 E4M3.

El artefacto esta vinculado al modelo base Edge0/Edge0-120B-q3k (relacion cuantizada) y se distribuye bajo la licencia edge0-community-model-license-1.0. Su relevancia radica en que cualquier conversion a NInfer de una release de Edge0 publicada sin su tabla lee las filas desde este fichero, y en que su tamano de 51,9 GB ocupa disco, no VRAM: el motor lee 16 filas por token.

El repo tiene 7.778 descargas y un fichero principal de 51.945.146.104 bytes (48,38 GiB), acompanado de un informe de conversion, checksums SHA-256 y los ficheros de licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) con 16 cabezas de hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 51,2B (320.001.536 filas x 160 valores); no es un modelo, es un artefacto de tabla |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (filas `fp8_e4m3fn_row_fp16`, con escala global 209 x 2^-20 exacta en FP16) |
| Idiomas soportados | no disponibles |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | `.ninfer` v3 (fichero `Edge0-ngram-table-FP8-ninfer-v3.ninfer`, 48,38 GiB) |

## Arquitectura y entrenamiento

El fichero contiene 320.001.536 filas de 160 valores cada una (51,2B parametros), organizadas como 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto. Cada token lee las 16 filas que direccionan sus n-gramas. Las filas son los codigos FP8 E4M3 del `ple-fp8.gguf` de las releases de Edge0 (el mismo fichero en las cuatro releases), copiados byte a byte, con 160 codigos mas la escala global de la release (209 x 2^-20, exacta en FP16).

El componente `ngram` del fichero registra las constantes de hash para las que se escribieron las filas, su formato y el SHA-256 de las filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`). El fichero incluye tambien el perfil de filas calientes (`ngram.resources.hot_profile`) de la tabla IQ4_NL: 26.223.284 filas ordenadas por uso, contadas a partir de 3.711.509 tokens de texto con el mismo hash. Este perfil se anadio el 2026-11-13 sin cambiar las filas ni su SHA-256.

No hay datos de entrenamiento disponibles: este artefacto no se entrena, se deriva de los pesos PLE del modelo base.

## Capacidades

- Proporciona las filas de la tabla PLE que el motor NInfer-all necesita para ejecutar los modelos Edge0 (145B-NVFP4, 145B-q3k, 120B-NVFP4, 120B-q3k).
- Lectura optimizada: el motor lee 16 filas por token, por lo que el tamano del fichero ocupa disco y no VRAM.
- Compatible con cualquier tabla de las constantes de hash y geometria de un modelo, en cualquier formato de fila, desde el commit `57395b20b` de NInfer-all, con aviso cuando no es la tabla que el modelo nombra.
- Los modelos de Flash-Next pueden leer esta tabla en lugar de su tabla IQ4_NL.
- Requiere NInfer-all (fork de NInfer de iamwavecut); NInfer upstream no lo soporta.
- No ofrece generacion de texto, razonamiento, codigo ni vision por si mismo: es un componente de inferencia.

## Casos de uso

- Ejecucion de modelos Edge0 en NInfer-all: cualquier despliegue de Edge0-120B-q3k, Edge0-120B-NVFP4, Edge0-145B-q3k o Edge0-145B-NVFP4 en NInfer-all lee sus filas PLE desde este fichero. Es el caso de uso principal.
- Ahorro de VRAM en GPUs con poca memoria: al residir en disco y leerse 16 filas por token, permite ejecutar modelos Edge0 de 120B y 145B en configuraciones donde la tabla no cabria en memoria de GPU.
- Sustitucion de la tabla IQ4_NL en modelos Flash-Next: los modelos de Flash-Next pueden leer esta tabla en lugar de su tabla IQ4_NL (26,92 GiB) cuando se prioriza menor perplejidad sobre espacio en disco.
- Reproducibilidad de conversiones: el SHA-256 de las filas y las constantes de hash registradas en el componente `ngram` permiten verificar que una conversion a NInfer lee exactamente las filas esperadas.
- Perfilado de filas calientes: el `hot_profile` con 26,2M filas ordenadas por uso (contado sobre 3,7M tokens) sirve para analizar que filas de la tabla se acceden con mas frecuencia.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite montar el fichero y ejecutar los modelos sin compilar NInfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye un dato de calidad relativo a la tabla alternativa: la tabla IQ4_NL (26,92 GiB) presenta una perplejidad entre un 0,60 % y un 1,15 % mayor en Edge0 (primeros 40 KB de WikiText, KV INT8) y un 0,27 % ± 0,39 % mayor en Flash-Next GSQ-RCO Q2_0 (257.985 tokens, KV BF16), una diferencia que no se considera resuelta.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 48,38 GiB en disco y no se carga en VRAM (el motor lee 16 filas por token); la VRAM necesaria depende del modelo Edge0 que se ejecute, no disponible.
- GPU recomendadas: no disponible; la imagen Docker soporta CUDA 13.4 y CUDA 12.9 (Pascal y Volta para esta ultima).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: NInfer-all (fork de NInfer, rama `master`, desde el commit `72d1d8e04` para leer este fichero) y la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tamano | Formato | Perplejidad relativa | Requisito de motor |
|---|---|---|---|---|
| Edge0-ngram-table-FP8-NInfer-all | 48,38 GiB | FP8 E4M3, `.ninfer` v3 | Referencia (menor) | NInfer-all desde `72d1d8e04` |
| Qwen3.8-Flash-Next-ngram-table-NInfer-all (tabla IQ4_NL) | 26,92 GiB | IQ4_NL | 0,60 %-1,15 % mayor en Edge0; 0,27 % ± 0,39 % mayor en Flash-Next Q2_0 | NInfer-all |

No se dispone de datos de otros artefactos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: sin un modelo Edge0 y el motor NInfer-all no genera nada.
- NInfer upstream no lo soporta; solo NInfer-all (rama `master`) desde el commit `72d1d8e04`.
- Ocupa 48,38 GiB de disco; la alternativa IQ4_NL ocupa 26,92 GiB si el espacio es escaso.
- Los modelos identifican la tabla que necesitan por las constantes de hash y el SHA-256 de las filas; usar una tabla con otras constantes puede producir resultados incorrectos (NInfer-all avisa desde `57395b20b`).
- La licencia edge0-community-model-license-1.0 es de tipo "other" y no es una licencia estandar; hay que revisar el fichero LICENSE antes de uso comercial.
- No hay datos publicados de idiomas soportados ni de contexto, porque el artefacto no define esas caracteristicas.
- El autor solicita patrocinio para costear el alquiler de GPU de NInfer-all; el proyecto depende de un fork mantenido por una sola persona, lo que supone un riesgo de continuidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Tabla alternativa IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit 72d1d8e04: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit 57395b20b: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Artefactos relacionados:
  - https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-all
  - https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-all
  - https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-all
  - https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all
- Contacto del autor: https://selit.ski/#contact
