# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3

## Resumen

Este repositorio no contiene un modelo completo, sino un artefacto auxiliar para el motor de inferencia NInfer: la tabla de n-gramas de la capa de embedding por capa (PLE, *per-layer embedding*) del modelo Qwen4-35B-A3B. La publica el usuario WaveCut bajo licencia Apache 2.0 y deriva de los pesos GGUF de Unsloth, a su vez derivados del modelo original de Qwen (Alibaba Cloud). Su funcion es proporcionar las filas de embedding que necesitan las conversiones de Qwen4-35B-A3B a NInfer publicadas sin su tabla asociada.

La tabla contiene 160.003.584 filas de 128 valores (unos 20.500 millones de parametros) organizadas en 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto. Se ofrece en dos formatos de fila: IQ4_NL (10,73 GiB) y Q8_0 (20,27 GiB). El artefacto solo es utilizable con la rama `master` del proyecto iamwavecut/ninfer-all a partir del commit `cd09a9043d`; las compilaciones estandar de NInfer no pueden leerlo.

Es relevante ahora porque completa el ecosistema de inferencia de Qwen4-35B-A3B en NInfer-all y permite ejecutar las conversiones UD-IQ1_S, UD-Q4_K_M y Q8_0 con su tabla de n-gramas correcta, ademas de servir como referencia de ingenieria para quien trabaje con embeddings por capa y decodificacion especulativa basada en n-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tabla de n-gramas para la capa PLE de Qwen4-35B-A3B (16 cabezas de hash sobre n-gramas de 2 y 3 tokens) |
| Parametros totales | 20.500 millones en la tabla (160.003.584 filas x 128 valores) |
| Parametros activos | no disponible (el modelo base es 35B-A3B, pero la tabla no expone activos) |
| Longitud de contexto | no disponible en la tabla; el ejemplo de ejecucion usa `--max-context 32768` |
| Tipos de cuantizacion | IQ4_NL (72 bytes por fila) y Q8_0 (136 bytes por fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto binario de NInfer v3); el modelo base se distribuye en GGUF |

## Arquitectura y entrenamiento

La tabla replica el mecanismo PLE de Qwen4-35B-A3B: cada token consulta 16 filas, una por cabeza de hash, direccionadas por sus n-gramas de 2 y 3 tokens dentro del contexto. Las filas se almacenan en un unico fichero con desplazamientos por cabeza y se copian byte a byte desde el tensor `per_layer_token_embd` de las releases GGUF de Unsloth. No hay entrenamiento adicional: el artefacto es una conversion de formato, no un ajuste fino, y conserva los pesos originales sin modificacion.

La innovacion tecnica esta en el formato de artefacto NInfer v3 y en la validacion por hash: cada modelo declara la tabla que necesita mediante sus constantes de hash, el formato de fila y el SHA-256 de las filas (por ejemplo `cd720cc0…` para IQ4_NL y `3d2a20b5…` para Q8_0). NInfer-all acepta cualquier tabla con la geometria y constantes correctas, en cualquier formato de fila, y avisa cuando no coincide con la declarada. Las tablas de Flash-Next y Edge0 tienen 160 valores por fila y no son compatibles con estos modelos.

## Capacidades

- Proporciona las filas de embedding PLE necesarias para ejecutar Qwen4-35B-A3B en NInfer-all.
- Compatible con las conversiones UD-IQ1_S, UD-Q4_K_M y Q8_0 publicadas por el mismo autor.
- Soporta dos formatos de fila intercambiables (IQ4_NL y Q8_0) con verificacion por SHA-256.
- Habilita la decodificacion especulativa MTP del motor (`--spec mtp --draft-tokens 3` en el ejemplo).
- No aporta capacidades generativas por si misma: hereda las del modelo base Qwen4-35B-A3B.
- No incluye vision, audio ni tool calling propios; dependen del modelo base.
- Multilingue: no disponible en la informacion de la tabla.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en NInfer-all: descargar la tabla junto a la conversion UD-Q4_K_M y pasarla con `--ngram-table` para arrancar `ninfer-serve` con contexto de 32.768 tokens.
- Recuperacion de conversiones huerfanas: las releases de Qwen4-35B-A3B publicadas sin tabla leen sus filas de estos ficheros, de modo que este repositorio repara instalaciones existentes.
- Comparativa de cuantizaciones: usar la tabla IQ4_NL frente a la Q8_0 para medir el impacto en perplejidad (6,586 frente a 6,583 en UD-Q4_K_M) con el mismo modelo.
- Validacion de integridad en CI: verificar el SHA-256 de las filas y los ficheros `SHA256SUMS` antes de desplegar en produccion.
- Investigacion sobre embeddings por capa y n-gramas: la estructura de 16 cabezas y 160 millones de filas sirve como referencia para estudiar decodificacion especulativa.
- Reproducibilidad de conversiones: los comandos documentados con `tools.convert` y la receta `qwen3_8_flash_next_gguf` permiten regenerar el artefacto desde los GGUF de Unsloth.

## Benchmarks y rendimiento

Perplejidad sobre los primeros 40 KB de la muestra WikiText del repositorio, con KV en BF16 y una RTX A6000:

| Modelo | Tabla IQ4_NL | Tabla Q8_0 |
|---|---:|---:|
| UD-Q4_K_M | 6,586407 | 6,582979 |
| Q8_0 | 6,560306 | 6,565311 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para la tabla: 10,73 GiB (IQ4_NL) o 20,27 GiB (Q8_0), adicionales a la VRAM del modelo base.
- GPU de referencia en las pruebas del autor: una RTX A6000 (48 GB), suficiente para modelo y tabla Q8_0.
- GPU recomendadas: A6000, A100 o H100 para combinaciones con tabla Q8_0; RTX 4090 (24 GB) solo viable con tabla IQ4_NL y cuantizaciones agresivas del modelo.
- No cabe en GPU de consumo de gama media junto al modelo completo.
- Despliegue: exclusivamente mediante NInfer-all (rama `master`, commit `cd09a9043d` o posterior); no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 | Tabla PLE en IQ4_NL y Q8_0 | 10,73 / 20,27 GiB | `.ninfer` | Apache 2.0 | NInfer-all |
| WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3 | Conversion del modelo que referencia esta tabla | no disponible | `.ninfer` | Apache 2.0 | NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | Modelo base en GGUF con `per_layer_token_embd` | no disponible | GGUF | Apache 2.0 | llama.cpp y derivados |
| Tablas de Flash-Next y Edge0 | Tablas PLE de otras variantes | no disponible | `.ninfer` | no disponible | NInfer-all (no compatibles con Qwen4-35B-A3B) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo Qwen4-35B-A3B convertido a NInfer v3 no produce ninguna salida.
- Incompatible con compilaciones estandar de NInfer; requiere NInfer-all desde el commit `cd09a9043d`.
- Las tablas de Flash-Next y Edge0 no encajan por geometria (160 valores por fila frente a 128).
- El repositorio pesa 33,3 GB y aloja ambas tablas; conviene descargar solo el fichero necesario.
- La tabla Q8_0 duplica el espacio de la IQ4_NL con diferencias de perplejidad minimas en UD-Q4_K_M (0,003).
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen4-35B-A3B, no evaluados en esta ficha.
- Sin datos publicados de idiomas soportados ni de rendimiento fuera de la prueba de perplejidad.
- Uso comercial permitido por Apache 2.0, con obligacion de conservar `NOTICE` y `LICENSE` y atribuir a Unsloth y Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- NInfer: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/cd09a9043d639a0eeadd315f60e6db1c4c4542f1
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Modelo base en GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Conversion UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Conversion Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
