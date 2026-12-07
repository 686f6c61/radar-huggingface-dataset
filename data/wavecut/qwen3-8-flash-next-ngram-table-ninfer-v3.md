# WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-ngram-table-NInfer-v3 es un artefacto de tabla de n-gramas publicado por el usuario WaveCut para el runtime NInfer, no un modelo generativo completo. Contiene la tabla de embedding por capa (PLE, *per-layer embedding*) del modelo Qwen3.8-Flash-Next empaquetada en formato `.ninfer` v3, con 320.001.536 filas de 160 valores cada una, lo que suma 51.200 millones de parámetros almacenados en bloques IQ4_NL de 90 bytes por fila. El fichero único ocupa 28.905.035.512 bytes (26,92 GiB).

El artefacto resuelve un problema muy concreto de despliegue: cualquier conversión de Qwen3.8-Flash-Next a NInfer que se publique sin su tabla de n-gramas no puede arrancar, porque el modelo fue entrenado con esa PLE y sin ella la perplejidad en WikiText-2 casi se duplica (de 2,66 a 5,01 en la release Q2_0). La tabla se lee bajo demanda: cada token consulta 16 filas (1,4 KB) a través de la caché de páginas del sistema operativo, de modo que el fichero puede residir en cualquier disco, aunque también admite carga completa en RAM.

Es relevante ahora porque el ecosistema NInfer para esta familia es todavía muy reciente y frágil: las builds estándar de NInfer no pueden leer el artefacto, y solo funciona la rama `master` de iamwavecut/ninfer-all a partir del commit 82f120de. El modelo base último es ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF, una cuantización del Qwen3.8-Flash-Next original de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tabla de n-gramas para embedding por capa (PLE) de un transformer Qwen3.8-Flash-Next; artefacto NInfer v3, no modelo completo |
| Parámetros totales | 51.200 millones (320.001.536 filas × 160 valores) |
| Parámetros activos | no disponible (no es un MoE en sentido estricto; 16 cabezas de hash sobre n-gramas de 2 y 3 tokens) |
| Longitud de contexto | no disponible en el artefacto; el ejemplo de ejecución usa `--max-context 32768` |
| Tipos de cuantización | IQ4_NL (bloques de 90 bytes por fila, copiados byte a byte de ISTA-DASLab) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.ninfer` v3 (fichero único de 26,92 GiB) |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversión de los bloques `per_layer_token_embd` de las releases GGUF de ISTA-DASLab al formato `.ninfer` v3 mediante la herramienta `tools.convert` de NInfer, con la receta `qwen3_8_flash_next_gguf` y el componente `ngram`. La tabla alberga 16 cabezas de hash que indexan los n-gramas de 2 y 3 tokens del contexto; cada cabeza tiene sus filas en un desplazamiento propio y cada token lee las 16 filas que direccionan sus n-gramas. El componente `ngram` del fichero registra las constantes de hash, el formato de fila y el SHA-256 de las filas (`dd55c28902f38cd88134b2a569c51282c5ffce30080487e1a645740115c56cc3`), de modo que un modelo declara qué tabla necesita comparando esos metadatos.

La innovación técnica está en el modo de acceso: con la residencia en disco por defecto, ninguna fase de carga lee todas las filas; cada token recupera sus 16 filas (1,4 KB) vía caché de páginas, lo que permite tener la tabla en cualquier disco. La opción `--ngram-residency ram` la carga entera en memoria. NInfer-all desde el commit 57395b20b puede leer cualquier tabla con las mismas constantes de hash y geometría, en cualquier formato de fila, y avisa si no coincide con la declarada por el modelo; los modelos de Edge0 leen esta tabla en lugar de su tabla FP8, con un aumento de perplejidad de entre el 0,6 % y el 1,2 %.

## Capacidades

- Aportar la PLE (embedding por capa basada en n-gramas) que el modelo Qwen3.8-Flash-Next necesita para funcionar con normalidad en NInfer.
- Indexación de n-gramas de 2 y 3 tokens mediante 16 cabezas de hash independientes.
- Lectura bajo demanda por token (16 filas, 1,4 KB) con residencia en disco o carga completa en RAM.
- Compatibilidad con cualquier formato de fila siempre que coincidan las constantes de hash y la geometría (NInfer-all ≥ 57395b20b).
- Interoperabilidad con las releases GSQ-RCO de WaveCut (Q2_0, IQ3_S, Coder IQ1_M) y con los modelos de Edge0 como sustituto de su tabla FP8.
- No es un modelo generativo: no produce texto, no razona, no hace tool calling ni soporta agentes por sí mismo.

## Casos de uso

- Despliegue de Qwen3.8-Flash-Next en NInfer: descargar este fichero junto a la release cuantizada (por ejemplo Q2_0) y pasarlo con `--ngram-table` para que el modelo arranque con su PLE correcta.
- Recuperación de conversiones huérfanas: cualquier publicación de Qwen3.8-Flash-Next en NInfer sin tabla puede completarse con este artefacto, ya que todas las releases GSQ-RCO comparten el mismo segundo shard.
- Sustitución de tabla en modelos Edge0: usar esta tabla IQ4_NL en lugar de la FP8 cuando se prefiera menor huella, asumiendo el coste de 0,6 % a 1,2 % más de perplejidad.
- Servicio con Docker en GPU: montar ambos ficheros en `/models` y lanzar `ghcr.io/iamwavecut/ninfer-all serve` con `--expert-residency host` y `--max-context 32768` para servir el modelo vía API HTTP.
- Despliegue en máquinas con disco lento o limitado en RAM: mantener la residencia en disco por defecto y dejar que la caché de páginas gestione las lecturas de 1,4 KB por token.
- Verificación de integridad en pipelines: comprobar el SHA-256 de las filas y el componente `ngram` antes de arrancar, para detectar tablas incompatibles o corruptas en entornos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de rendimiento es la perplejidad en WikiText-2 de la release Q2_0: 2,66 con la tabla y 5,01 sin ella. También se indica que los modelos de Edge0 que usan esta tabla en lugar de su FP8 experimentan entre un 0,6 % y un 1,2 % más de perplejidad.

## Requisitos de hardware

- VRAM: el artefacto en sí no requiere VRAM si se usa residencia en disco; con `--ngram-residency ram` necesita 26,92 GiB de RAM (no VRAM) para la tabla completa.
- GPU: el ejemplo oficial usa `--gpus all` en Docker; no se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la información disponible.
- Consumer GPU: no disponible; depende del modelo Qwen3.8-Flash-Next que se sirva junto a la tabla, no de la tabla.
- Despliegue: `ninfer-serve` (binario) o imagen Docker `ghcr.io/iamwavecut/ninfer-all`, con flags `--ngram-table`, `--model-id`, `--expert-residency host` y `--max-context`.
- Requisito de build: solo la rama `master` de iamwavecut/ninfer-all desde el commit 82f120de puede leer el artefacto; las builds estándar de NInfer lo rechazan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Formato de fila | Tamaño | Licencia | Uso |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 | Tabla PLE de Qwen3.8-Flash-Next | IQ4_NL (90 B/fila) | 26,92 GiB | qwen-community-license-1.0 | NInfer-all master |
| WaveCut/Edge0-ngram-table-FP8-NInfer-v3 | Tabla PLE de modelos Edge0 | FP8 | no disponible | no disponible | NInfer-all; sustituible por la IQ4_NL con +0,6–1,2 % perplejidad |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | Modelo cuantizado completo (incluye la PLE como segundo shard) | GGUF | no disponible | no disponible | llama.cpp y derivados |

## Limitaciones y advertencias

- No es un modelo utilizable por sí solo: sin un modelo Qwen3.8-Flash-Next en NInfer al que acompañar, el fichero no hace nada.
- Solo lo leen builds de NInfer-all `master` desde el commit 82f120de; cualquier build estándar de NInfer lo rechaza.
- Arrancar el modelo con `--no-ngram-table` es un modo experimental no estándar, avisado en el arranque y sin uso práctico; en Q2_0 la perplejidad pasa de 2,66 a 5,01.
- El uso de esta tabla en modelos Edge0 en lugar de su FP8 implica entre un 0,6 % y un 1,2 % más de perplejidad.
- Licencia qwen-community-license-1.0: conviene revisar sus términos antes de uso comercial, ya que se etiqueta como `other` en Hugging Face.
- El autor solicita patrocinio para costear las GPU de NInfer-all; el proyecto depende de financiación externa y de una sola persona, lo que supone un riesgo de mantenimiento.
- Idiomas soportados y contexto máximo del modelo base no se detallan en la información disponible.
- La integridad depende del SHA-256 de las filas; una tabla con constantes de hash o geometría distintas se rechaza o se advierte, pero no se corrige automáticamente.

## Enlaces

- [WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3 en Hugging Face](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3)
- [Modelo base: ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- [Modelo original: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Release Q2_0 en NInfer v3](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3)
- [Release IQ3_S en NInfer v3](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3)
- [Release Coder IQ1_M en NInfer v3](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3)
- [Tabla FP8 de Edge0](https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3)
- [Repositorio NInfer](https://github.com/Neroued/ninfer)
- [Repositorio iamwavecut/ninfer-all](https://github.com/iamwavecut/ninfer-all)
- [Commit 82f120de de ninfer-all](https://github.com/iamwavecut/ninfer-all/commit/82f120dece4de7e411fc8815fb0d3cc34706fa3e)
- [Commit 57395b20b de ninfer-all](https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b)
- [Instrucciones Docker de ninfer-all](https://github.com/iamwavecut/ninfer-all#docker)
- [Contacto del autor (patrocinio)](https://selit.ski/#contact)
