# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all es un artefacto de cuantización publicado por WaveCut que contiene las tablas Engram del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, empaquetadas en formato NInfer v3. No es un modelo independiente: es un componente auxiliar que las conversiones NInfer del modelo base necesitan para leer sus filas. Las tablas Engram son un mecanismo de memoria n-grama: los bloques 1 y 14 del modelo incorporan filas propias direccionadas por n-gramas de 2, 3 y 4 tokens terminados en cada posición, con 24 filas por token y bloque.

El artefacto agrupa las dos tablas en un único fichero de 110.940.717.600 bytes (103,32 GiB) con 768.022.850 filas de 256 valores (196.600 millones de parámetros equivalentes) en bloques IQ4_NL de 144 bytes por fila. El repositorio tiene 110,9 GB y acumula 138.596 descargas y 2 likes en Hugging Face.

Su relevancia es operativa: las conversiones de DeepSeek-V4.1-Flash-1214 a GGUF cuantizado (por ejemplo, IQ1_M o IQ2_XXS de terceros) que se publican sin su tabla Engram leen las filas de este fichero. La pega principal es que solo funciona con NInfer-all, el fork de iamwavecut de NInfer; las compilaciones estándar de NInfer no pueden leerlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tablas Engram (memoria n-grama) del modelo transformer DeepSeek-V4.1-Flash-1214; artefacto NInfer v3 |
| Parámetros totales | 196,6 B (768.022.850 filas × 256 valores) en las tablas Engram |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL (bloques de 144 bytes por fila, 256 valores); los pesos del modelo base son separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF vía llama.cpp |

## Arquitectura y entrenamiento

El fichero contiene las tablas Engram de los bloques 1 y 14 del modelo base: 384.006.168 filas en el primer bloque y 384.016.682 en el segundo, con 256 valores por fila. Los n-gramas de 2, 3 y 4 tokens que terminan en cada posición se hashean por cabeza y direccionan 24 filas por token en cada bloque. Incluye un perfil de filas calientes (hot-row profile) de 345 MB para el modo `--ngram-residency ram-hot`, que ordena las filas según los n-gramas de tokens que las direccionan, contados solo a partir de texto.

Las tablas se generaron pasando el modelo base por llama.cpp en el commit `b74d39007` (`convert_hf_to_gguf.py --ple-only --outtype bf16`) y luego `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl ... IQ4_NL`, sin matriz de importancia. NInfer copió las filas con `python -m tools.convert --recipe deepseek_v41_gguf --components engram`. No es un modelo entrenado para esta publicación: DeepSeek retrenó las tablas Engram para la versión 1214 y este fichero aplica la cuantización IQ4_NL sobre esas filas. La versión 1214 tiene la misma forma y constantes de hash que la 1017, pero cada modelo identifica su tabla por el SHA-256 de las filas (aquí `7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`) y NInfer rechaza la del otro.

## Capacidades

- Este artefacto no genera texto ni razona por sí mismo: es una tabla de parámetros que el modelo base consulta.
- Proporciona memoria n-grama direccionable por hash a los bloques 1 y 14 de DeepSeek-V4.1-Flash-1214.
- Incluye el perfil de filas calientes para `--ngram-residency ram-hot`.
- Compatible con las conversiones NInfer de DeepSeek-V4.1-Flash-1214 que no incluyen tabla propia.
- No soporta tool calling, agentes, visión, audio ni otras capacidades por sí mismo; estas dependen del modelo base.
- Requiere NInfer-all (fork `iamwavecut/ninfer-all`, build compatible 2026-12-17.4 o posterior); NInfer estándar no lo lee.

## Casos de uso

- Ejecución local de DeepSeek-V4.1-Flash-1214 en cuantizaciones agresivas: las conversiones IQ1_M o IQ2_XXS publicadas sin tabla Engram leen sus filas desde este fichero, permitiendo cargar el modelo con NInfer-all.
- Despliegue de la versión Uncensored: la editación de OpenUncensored (GSQ-RCO IQ2_XXS) requiere este mismo conjunto de tablas para funcionar.
- Experimentación con memoria n-grama: investigadores que quieran estudiar el comportamiento de las tablas Engram (hasheado por cabeza, 24 filas por token) pueden cargar el fichero y perfilar el uso de filas con el modo ram-hot.
- Reproducción de conversiones: el fichero incluye `SHA256SUMS`, `NOTICE`, `LICENSE` y el informe de conversión, lo que permite verificar la integridad de las tablas tras copiarlas a un túnel local.
- Evaluación de residencia en memoria: con `--ngram-residency ram-hot` se puede medir el impacto del perfil de 345 MB sobre la caché en un entorno con RAM limitada.
- Banco de pruebas de cuantización: comparar el efecto de IQ4_NL sin matriz de importancia en las tablas frente a otras combinaciones de cuantización del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 103,32 GiB para el fichero `.ninfer` (repositorio de 110,9 GB), más 345 MB para el perfil ram-hot.
- VRAM/RAM para inferencia: el fichero contiene 196,6 B de parámetros en IQ4_NL, por lo que debe residir en memoria o mapearse desde disco; el requisito total depende de los pesos del modelo base (no disponibles en esta ficha).
- GPU recomendadas: no disponibles para este artefacto; se requiere una GPU con suficiente memoria para el modelo base y sus tablas.
- Opciones de despliegue: exclusivamente NInfer-all (imagen Docker `ghcr.io/iamwavecut/ninfer-all` o binarios de GitHub releases, build 2026-12-17.4 o posterior). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Cuantización | Formato | Compatibilidad | Licencia |
|---|---|---|---|---|---|
| Este fichero | DeepSeek-V4.1-Flash-1214 | IQ4_NL | NInfer v3 | Solo NInfer-all | MIT |
| DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (1017) | DeepSeek-V4.1-Flash (1017) | IQ4_NL | NInfer v3 | Solo NInfer-all; hash de filas distinto, rechazado por el modelo 1214 | MIT |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M (ISTA-DASLab) | DeepSeek-V4.1-Flash-1214 | IQ1_M | GGUF | Requiere estas tablas | no disponible |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (Atomic Chat) | DeepSeek-V4.1-Flash-1214 | IQ2_XXS | GGUF | Requiere estas tablas | no disponible |

## Limitaciones y advertencias

- Solo funciona con NInfer-all; las compilaciones estándar de NInfer no reconocen la familia de modelos ni los formatos `gguf_*` de esta línea.
- No es un modelo autónomo: no puede usarse para inferencia por sí solo, únicamente como tabla de apoyo del modelo base.
- La tabla de la versión 1017 no es intercambiable: los hashes de filas difieren y NInfer rechaza la tabla incorrecta.
- Requisito de espacio elevado: 103,32 GiB de disco y memoria para las tablas, además del modelo base.
- La cuantización IQ4_NL se aplicó sin matriz de importancia, por lo que la calidad de las filas puede ser inferior a la de una cuantización calibrada.
- Los pesos del modelo base derivan de DeepSeek-V4.1-Flash-1214 y heredan sus sesgos y su riesgo de alucinación; este artefacto no los mitiga.
- El proyecto pide financiación para GPU rentals; el mantenimiento del fork no está garantizado.
- No hay datos publicados de idiomas soportados, contexto ni benchmarks en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- NInfer original: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Tabla 1017 equivalente: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- GSQ-RCO IQ1_M (ISTA-DASLab): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- GSQ-RCO IQ2_XXS (Atomic Chat): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Uncensored GSQ-RCO IQ2_XXS (OpenUncensored): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Commit de llama.cpp utilizado: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Contacto para patrocinio: https://selit.ski/#contact
