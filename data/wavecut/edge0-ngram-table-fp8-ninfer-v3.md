# WaveCut/Edge0-ngram-table-FP8-NInfer-v3

## Resumen

`WaveCut/Edge0-ngram-table-FP8-NInfer-v3` no es un modelo de lenguaje en sentido estricto, sino un artefacto de tabla de n-gramas en formato FP8 E4M3 destinado al motor de inferencia NInfer (concretamente a su fork NInfer-all). Contiene la tabla de embeddings por capa (PLE, *per-layer embedding*) que necesitan los modelos de la familia Edge0 (Edge0-120B y Edge0-145B, en cuantizaciones q3k y NVFP4) y también los modelos Qwen3.8-Flash-Next al convertirse con NInfer.

La tabla almacena 320.001.536 filas de 160 valores cada una, lo que equivale a 51,2 mil millones de parámetros, organizados como 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto. Cada token lee las 16 filas direccionadas por sus n-gramas. El fichero resultante ocupa 48,38 GiB (51.945.146.104 bytes) y se lee desde disco, no desde VRAM, por lo que su tamaño afecta al almacenamiento y no a la memoria de GPU.

Su relevancia es operativa: cualquier conversión NInfer de una release de Edge0 publicada sin su tabla lee las filas de este fichero. Es el artefacto recomendado frente a la alternativa IQ4_NL (26,92 GiB), con una perplejidad entre un 0,60 % y un 1,15 % menor en Edge0 y prácticamente equivalente en Flash-Next.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tabla de n-gramas (16 cabezas hash sobre n-gramas de 2 y 3 tokens) para embeddings por capa (PLE) |
| Parámetros totales | 51,2 mil millones (320.001.536 filas × 160 valores) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo que consume la tabla) |
| Tipos de cuantización | FP8 E4M3 (filas `fp8_e4m3fn_row_fp16`, 160 códigos + escala global 209 × 2^-20) |
| Idiomas soportados | No disponibles |
| Licencia | edge0-community-model-license-1.0 (`license: other`) |
| Formato de pesos | NInfer v3 (`Edge0-ngram-table-FP8-ninfer-v3.ninfer`), 51.945.146.104 bytes (48,38 GiB) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de extremo a extremo, sino una tabla extraída de las releases de Edge0. Las filas son los códigos FP8 E4M3 del fichero `ple-fp8.gguf` (el mismo en las cuatro releases de Edge0: 120B-q3k, 120B-NVFP4, 145B-q3k y 145B-NVFP4), copiados byte a byte y empaquetados como filas `fp8_e4m3fn_row_fp16` con la escala global de la release (209 × 2^-20, exacta en FP16).

La tabla se organiza con 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto; cada token lee las 16 filas que sus n-gramas direccionan. El componente `ngram` del fichero registra las constantes hash, el formato de fila y el SHA-256 de las filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`), de modo que cada modelo declara la tabla que necesita mediante esos metadatos. El fichero incluye además `ngram.resources.hot_profile`, un perfil de filas calientes con 26.223.284 filas ordenadas por uso, calculado a partir de 3.711.509 tokens de texto con el mismo hash; se añadió el 2026-11-13 sin modificar las filas ni su SHA-256.

## Capacidades

- Proporciona el componente de embeddings por capa (PLE) basado en n-gramas que requieren los modelos Edge0 y Qwen3.8-Flash-Next al ejecutarse en NInfer-all.
- Lectura de 16 filas por token desde disco, sin ocupar VRAM.
- Compatible con cualquier tabla que use las mismas constantes hash y geometría; NInfer-all desde el commit `57395b20b` lee tablas en cualquier formato de fila y avisa si no es la que el modelo declara.
- Incluye perfil de filas calientes (`hot_profile`) para optimizar el acceso a las filas más usadas.
- Verificación de integridad mediante SHA-256 de las filas y fichero `SHA256SUMS`.
- No realiza generación de texto, razonamiento, código ni tool calling por sí mismo: esas capacidades pertenecen al modelo que consume la tabla.

## Casos de uso

- Ejecución de modelos Edge0 en NInfer-all: cualquier conversión NInfer de Edge0-120B-q3k, Edge0-120B-NVFP4, Edge0-145B-q3k o Edge0-145B-NVFP4 publicada sin su tabla lee las filas de este fichero, por lo que es un requisito de despliegue para esos modelos.
- Sustitución de la tabla IQ4_NL en modelos Qwen3.8-Flash-Next: los modelos Flash-Next pueden leer esta tabla en lugar de su IQ4_NL cuando se prioriza la perplejidad (2,531971 frente a 2,542153 en la release GSQ-RCO Q2_0).
- Despliegue con almacenamiento suficiente pero VRAM limitada: al leerse desde disco, la tabla permite servir modelos Edge0 de 120B o 145B sin cargar los 48,38 GiB en memoria de GPU.
- Optimización de acceso en inferencia de producción: el `hot_profile` con 26,2 millones de filas ordenadas por uso permite priorizar el almacenamiento en caché de las filas más frecuentes en escenarios de alto throughput.
- Verificación de integridad en pipelines de despliegue: el SHA-256 de las filas y el fichero `SHA256SUMS` permiten comprobar que la tabla no se ha corrompido durante la distribución.
- Conversión y auditoría de releases: el componente `ngram` con las constantes hash y el formato de fila permite a las herramientas de conversión NInfer emparejar cada modelo con la tabla correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son de perplejidad comparativa entre tablas:

| Comparación | Tabla FP8 (este artefacto) | Tabla IQ4_NL |
|---|---|---|
| Edge0, primeros 40 KB de WikiText, KV INT8 | Referencia | +0,60 % a +1,15 % de perplejidad |
| Flash-Next GSQ-RCO Q2_0, 257.985 tokens, KV BF16 | 2,531971 | 2,542153 (+0,27 % ± 0,39 %, diferencia no resuelta) |

## Requisitos de hardware

- VRAM: la tabla se lee desde disco (16 filas por token), por lo que no consume VRAM; el requisito de memoria depende del modelo Edge0 o Flash-Next que la consume.
- Almacenamiento: 48,38 GiB (51.945.146.104 bytes) para este fichero; la alternativa IQ4_NL ocupa 26,92 GiB.
- GPU recomendadas: no disponible en la información proporcionada; depende del modelo que consume la tabla.
- Cabe en GPU de consumo: no disponible; depende del modelo que consume la tabla.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master` de `iamwavecut/ninfer-all`), desde el commit `72d1d8e04` para leer el formato v3, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer no pueden leer este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tamaño | Formato | Perplejidad relativa | Motor compatible |
|---|---|---|---|---|
| Edge0-ngram-table-FP8-NInfer-v3 (este) | 48,38 GiB | NInfer v3, FP8 E4M3 | Referencia | NInfer-all (commit `72d1d8e04`+) |
| Qwen3.8-Flash-Next-ngram-table-NInfer-all (IQ4_NL) | 26,92 GiB | NInfer, IQ4_NL | +0,60 % a +1,15 % en Edge0; +0,27 % ± 0,39 % en Flash-Next | NInfer-all |

No se dispone de otros artefactos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un modelo Edge0 o Flash-Next que lo consuma, el fichero no genera texto ni ejecuta tareas.
- Dependencia de motor: solo funciona en NInfer-all; las builds estándar de NInfer no lo soportan.
- Requiere 48,38 GiB de disco, el doble que la alternativa IQ4_NL (26,92 GiB).
- Licencia `edge0-community-model-license-1.0` (etiquetada como `other`): es necesario revisar el fichero `LICENSE` y `release-scope.json` para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- El perfil `hot_profile` se añadió el 2026-11-13 sin cambiar las filas ni su SHA-256, por lo que modelos que declaraban la tabla anterior leen automáticamente el fichero actualizado.
- La diferencia de perplejidad frente a la tabla IQ4_NL en Flash-Next (+0,27 % ± 0,39 %) no está resuelta estadísticamente.
- Idiomas soportados no disponibles; dependen del modelo consumidor.
- Riesgo de sesgo y alucinación: no aplica directamente al artefacto, sino al modelo que lo utiliza.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla alternativa IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Conversión Edge0-145B-NVFP4: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-all
- Conversión Edge0-145B-q3k: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-all
- Conversión Edge0-120B-NVFP4: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-all
- Conversión Edge0-120B-q3k: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte v3: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de lectura de tablas en cualquier formato: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
