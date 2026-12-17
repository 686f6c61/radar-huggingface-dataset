# WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un artefacto auxiliar de tablas n-gram para la familia Qwen3.8-Flash-Next, empaquetado en el formato propietario NInfer v3 y destinado exclusivamente al motor de inferencia NInfer-all (fork de NInfer mantenido por el autor, WaveCut). El fichero almacena la tabla de embeddings por capa (PLE) del modelo base ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF, con 320.001.536 filas de 160 valores (51,2 mil millones de parámetros) en cuantización IQ4_NL, y es leído por las conversiones NInfer de Qwen3.8-Flash-Next que no incluyen su propia tabla.

El artefacto es relevante para desarrolladores que trabajen con despliegues cuantizados de Qwen3.8-Flash-Next bajo NInfer-all: sin él, esas conversiones no pueden resolver las filas de sus n-gramas. Su tamaño (26,92 GiB en un único fichero `.ninfer`, con un repositorio total de 57,8 GB) lo convierte en un componente de disco, no de VRAM, ya que el motor lee 16 filas por token. El autor advierte de que la tabla FP8 (48,38 GiB) es la recomendada y que esta IQ4_NL solo debe usarse cuando falte espacio en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) para Qwen3.8-Flash-Next; 16 cabezas de hash sobre n-gramas de 2 y 3 tokens, con offset propio por cabeza |
| Parametros totales | 51,2 mil millones (320.001.536 filas x 160 valores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 90 bytes por fila, copiados byte a byte de los GGUF de ISTA-DASLab) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el repositorio) |
| Formato de pesos | `.ninfer` v3 (un fichero de 28.905.035.512 bytes / 26,92 GiB); el repo incluye además informe de conversión, `SHA256SUMS`, `NOTICE` y `LICENSE` |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino una tabla de consulta. Contiene 320.001.536 filas de 160 valores cada una, organizadas en 16 cabezas de hash que indexan los n-gramas de 2 y 3 tokens del contexto; cada cabeza tiene sus filas en un offset propio y cada token lee las 16 filas que direccionan sus n-gramas. Las filas son los bloques IQ4_NL de ISTA-DASLab (`per_layer_token_embd` de sus releases GGUF), de 90 bytes por fila, copiados sin modificación; el segundo shard de cada release GSQ-RCO, incluido el build Coder, es el mismo fichero.

El componente `ngram` del artefacto registra las constantes de hash con las que se escribieron las filas, su formato y el SHA-256 de las filas (`dd55c28902f38cd88134b2a569c51282c5ffce30080487e1a645740115c56cc3`). Un modelo declara la tabla que necesita mediante esas constantes. NInfer-all, desde el commit `57395b20b`, lee cualquier tabla con las constantes de hash y geometría del modelo, en cualquier formato de fila, y avisa cuando no coincide con la declarada. No se dispone de información sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificación del modelo base en la información proporcionada.

## Capacidades

- Suministro de la tabla PLE para conversiones NInfer de Qwen3.8-Flash-Next que no la incluyen (GSQ-RCO Q2_0, GSQ-RCO IQ3_S, Coder GSQ-RCO IQ1_M).
- Lectura por parte del motor NInfer-all: 16 filas por token, con carga desde disco en lugar de VRAM.
- Compatibilidad con tablas de modelos Edge0 en sustitución de su tabla FP8, con un aumento de perplejidad del 0,6 % al 1,2 %.
- Verificación de integridad mediante SHA-256 de las filas y fichero `SHA256SUMS`.
- No es un modelo generativo: no ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües por sí mismo.

## Casos de uso

- Despliegue de Qwen3.8-Flash-Next GSQ-RCO Q2_0 en NInfer-all: el artefacto aporta la tabla PLE que la conversión no incluye, de modo que el motor puede resolver los n-gramas de cada token sin un segundo fichero de tabla.
- Despliegue de Qwen3.8-Flash-Next GSQ-RCO IQ3_S: misma función, con la ventaja de que el motor lee las filas desde disco y no consume VRAM adicional por la tabla.
- Ejecución del build Coder GSQ-RCO IQ1_M: el segundo shard de ese release es idéntico a esta tabla, por lo que el artefacto sirve directamente para ese modelo.
- Sustitución de la tabla FP8 en modelos Edge0: cuando el espacio en disco es limitado, NInfer-all puede leer esta tabla IQ4_NL en lugar de la FP8 (48,38 GiB), asumiendo un aumento de perplejidad del 0,6 % al 1,2 %.
- Validación de integridad en pipelines de despliegue: comprobar el SHA-256 de las filas (`dd55c289...`) y el fichero `SHA256SUMS` antes de montar el artefacto en producción.
- Reproducción de evaluaciones de ISTA-DASLab: sus builds de Flash-Next se evaluaron con esta tabla IQ4_NL, por lo que es necesaria para replicar sus cifras de perplejidad.
- Integración en imágenes Docker: el motor está disponible como `ghcr.io/iamwavecut/ninfer-all`, lo que permite empaquetar el artefacto junto al motor en un contenedor reproducible.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad en Edge0 (primeros 40 KB de WikiText, KV INT8) | 0,60 % a 1,15 % superior con esta tabla IQ4_NL frente a la FP8 |
| Perplejidad en Flash-Next GSQ-RCO Q2_0 (257.985 tokens, KV BF16) | 0,27 % ± 0,39 % superior; diferencia no resuelta |
| Perplejidad en modelos Edge0 al sustituir la tabla FP8 | 0,6 % a 1,2 % superior |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; la tabla en sí ocupa 26,92 GiB en disco y el motor lee 16 filas por token, por lo que no consume VRAM adicional por la tabla.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), desde el commit `82f120de` en adelante para el formato `gguf_*` y la familia de modelos, y desde `57395b20b` para la lectura de tablas en cualquier formato de fila. El NInfer upstream no lo soporta. Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`. Build compatible: `2026-12-17.4`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tamano | Formato | Compatibilidad | Uso recomendado |
|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all (este) | 26,92 GiB (51,2B parametros en IQ4_NL) | `.ninfer` v3 | NInfer-all | Cuando falta espacio en disco |
| WaveCut/Edge0-ngram-table-FP8-NInfer-all | 48,38 GiB | `.ninfer` v3 (FP8) | NInfer-all | Recomendada; filas mas cercanas al BF16 original |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (modelo base) | no disponible | GGUF | NInfer-all y otros motores GGUF | Modelo completo; su segundo shard es esta misma tabla |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: es una tabla auxiliar y no puede usarse sin un modelo Qwen3.8-Flash-Next convertido a NInfer y sin el motor NInfer-all.
- Incompatible con NInfer upstream: el formato `gguf_*` y la familia de modelos solo existen en el fork `iamwavecut/ninfer-all` desde el commit `82f120de`.
- La tabla FP8 es la recomendada por el propio autor; esta IQ4_NL produce entre un 0,27 % y un 1,15 % más de perplejidad según el modelo y la configuración de KV.
- La diferencia de perplejidad en Flash-Next GSQ-RCO Q2_0 (0,27 % ± 0,39 %) no está resuelta estadísticamente.
- Licencia `qwen-community-license-1.0`: es necesario revisar sus términos antes de cualquier uso comercial; el repositorio la etiqueta como `other`.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base en la documentación proporcionada.
- El autor solicita patrocinio para mantener los alquileres de GPU de NInfer-all; el proyecto depende de financiación externa para su continuidad.
- El repositorio ocupa 57,8 GB en total, muy por encima del fichero principal de 26,92 GiB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla FP8 recomendada: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Conversión GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Conversión GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Conversión Coder GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit 82f120de: https://github.com/iamwavecut/ninfer-all/commit/82f120dece4de7e411fc8815fb0d3cc34706fa3e
- Commit 57395b20b: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto para patrocinio: https://selit.ski/#contact
