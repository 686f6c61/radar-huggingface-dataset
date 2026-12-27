# WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3

## Resumen
Este repositorio contiene la tabla Engram del modelo DeepSeek-V4.1-Flash-1214, empaquetada como artefacto NInfer v3 por el usuario WaveCut para su fork NInfer-all. No es un modelo completo ejecutable por sí solo: es el componente de memoria n-gram (Engram) que los bloques 1 y 14 del modelo base consultan en cada token, congelado en formato IQ4_NL y verificado mediante SHA-256 para que NInfer rechace tablas de otras versiones. Sin este fichero, las conversiones NInfer del modelo publicado sin su tabla no pueden cargar sus filas.

La relevancia práctica es acotada pero crítica: DeepSeek retrenó las tablas Engram para la revisión 1214, de modo que la tabla de la versión 1017 es incompatible pese a compartir forma y constantes de hash. El artefacto pesa 110.940.717.600 bytes (103,32 GiB) y contiene 768.022.850 filas de 256 valores (unos 196.600 millones de parámetros) en bloques IQ4_NL de 144 bytes por fila, además de un perfil de filas calientes de 345 MB para la opción `--ngram-residency ram-hot`.

Su uso está restringido a NInfer-all, el fork mantenido por iamwavecut: las builds estándar de NInfer no reconocen la familia de modelo ni los formatos `gguf_*` empleados, y el autor advierte explícitamente de que el NInfer upstream no lo soporta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram (memoria n-gram) para los bloques 1 y 14 de DeepSeek-V4.1-Flash-1214; formato NInfer v3 |
| Parametros totales | 196,6B en la tabla Engram (768.022.850 filas × 256 valores) |
| Parametros activos | No disponible (no es un MoE en sentido estricto; cada token direcciona 24 filas por bloque y por cabeza) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (bloques de 144 bytes por fila), con perfil de filas calientes para residencia RAM |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Fichero `.ninfer` propietario (NInfer v3), derivado de GGUF; 110.940.717.600 bytes (103,32 GiB) |

## Arquitectura y entrenamiento
El componente Engram es un mecanismo de memoria n-gram asociativa: en cada posición, los 2-, 3- y 4-gramas que terminan ahí se hashean por cabeza y direccionan 24 filas en cada uno de los dos bloques Engram (bloques 1 y 14 del modelo). El fichero agrupa ambas tablas: primero las 384.006.168 filas del primer bloque y después las 384.016.682 del segundo, para un total de 768.022.850 filas de 256 valores. La tabla va acompañada de un perfil de filas calientes de 345 MB que ordena las filas por frecuencia de acceso a partir de los n-gramas de token contados solo sobre texto, para usarse con `--ngram-residency ram-hot`.

El proceso de conversión partió de las tablas de la release 1214 pasadas por llama.cpp en el commit `b74d39007`: `convert_hf_to_gguf.py --ple-only --outtype bf16` y después `llama-quantize --tensor-type per_layer_token_embd.weight=iq4_nl` con salida IQ4_NL y sin matriz de importancia. Posteriormente, el conversor de NInfer copió las filas y registró en el componente `engram` los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas (`7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO).

## Capacidades
- Aporte de memoria n-gram a la inferencia de DeepSeek-V4.1-Flash-1214: alimenta los bloques Engram 1 y 14 con 24 filas por token y bloque.
- Verificación de integridad mediante hash: NInfer valida el SHA-256 de las filas y rechaza tablas de otras versiones del modelo.
- Gestión de residencia en memoria con `--ngram-residency ram-hot`, que prioriza las filas calientes del perfil de 345 MB.
- No genera texto, código, visión ni audio por sí mismo: sus capacidades efectivas son las que hereda del modelo base cuando se usa como componente.
- Soporte de tool calling, agentes, razonamiento multi-paso y multilingüismo: no disponibles a nivel de este artefacto (dependen del modelo base y de NInfer-all).
- Uso exclusivo en NInfer-all: las builds estándar de NInfer no reconocen la familia de modelo ni los formatos `gguf_*`.

## Casos de uso
- Ejecución local de DeepSeek-V4.1-Flash-1214 con NInfer-all: sin esta tabla, las conversiones del modelo que se publicaron sin tabla no pueden leer sus filas, de modo que el artefacto es requisito para levantar el modelo con ese runtime.
- Despliegue en Docker con `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal y Volta): permite servir el modelo en contenedor con la tabla Engram ya validada por hash.
- Experimentación con memoria n-gram en investigación: el perfil de filas calientes y la dirección de 24 filas por token permiten estudiar el impacto de la residencia en RAM frente a disco.
- Recuperación de inferencias «uncensored» o de terceros: las conversiones de ISTA-DASLab (IQ1_M), Atomic Chat (IQ2_XXS) y OpenUncensored (IQ2_XXS) que no incluyen tabla leen sus filas de este fichero.
- Pruebas de integridad en pipelines: el SHA-256 de las filas permite validar en CI que la tabla corresponde a la release 1214 y no a la 1017.
- Distinción entre versiones del modelo en producción: al fallar ante tablas incorrectas, NInfer evita mezclar pesos 1214 con tablas Engram retrenadas de 1017.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Almacenamiento: 110.940.717.600 bytes (103,32 GiB) para el fichero `.ninfer`, más el perfil de filas calientes de 345 MB, `SHA256SUMS`, `NOTICE` y `LICENSE`.
- VRAM/RAM: no disponible de forma explícita; con `--ngram-residency ram-hot` parte de la tabla puede residir en memoria del sistema, pero el artefacto documenta un perfil de 345 MB, no el consumo final.
- GPU recomendadas: no disponibles; el runtime se distribuye como imagen CUDA 13.4 y CUDA 12.9 para Pascal y Volta.
- Cabe en GPU de consumo: no disponible (el tamaño de 103,32 GiB excede la VRAM de cualquier GPU de consumo individual, aunque no hay datos oficiales de reparto).
- Opciones de despliegue: NInfer-all (rama `master` de iamwavecut/ninfer-all) y la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9`; las builds estándar de NInfer no lo soportan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut DeepSeek-V4.1-Flash-1214 Engram IQ4_NL NInfer v3 (este) | 196,6B en tabla Engram | No disponible | No disponible | MIT | NInfer-all y Docker |
| WaveCut DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all (tabla 1017) | No disponible | No disponible | No disponible | MIT | NInfer-all; incompatible con modelos 1214 por hash |
| Conversiones GSQ-RCO IQ1_M / IQ2_XXS de ISTA-DASLab y Atomic Chat (sin tabla) | No disponible | No disponible | No disponible | MIT | Requieren esta tabla para NInfer |
| Edit «Uncensored» GSQ-RCO IQ2_XXS de OpenUncensored (sin tabla) | No disponible | No disponible | No disponible | MIT | Requiere esta tabla para NInfer |

## Limitaciones y advertencias
- No es un modelo autónomo: solo aporta la tabla Engram; no genera texto por sí mismo.
- Incompatibilidad de versión: las tablas 1017 y 1214 comparten forma y constantes de hash, pero el SHA-256 de las filas difiere y NInfer rechaza la tabla equivocada.
- Dependencia de un fork: las builds estándar de NInfer no soportan la familia de modelo ni los formatos `gguf_*` usados; el autor lo subraya en la model card.
- Contexto, idiomas, sesgos y riesgo de alucinación: no disponibles a nivel de este artefacto; deben evaluarse sobre el modelo base DeepSeek-V4.1-Flash-1214.
- Licencia MIT, pero el modelo base y las conversiones de terceros pueden tener condiciones propias que no se detallan aquí.
- Cuantización IQ4_NL sin matriz de importancia: introduce una degradación de precisión no cuantificada en la documentación.
- Sostenibilidad del soporte: el autor mantiene NInfer-all con GPU alquiladas de su bolsillo y busca patrocinadores, lo que supone un riesgo para la continuidad del mantenimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tabla Engram 1017 de referencia: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- CSI conversion GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Conversión GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Edición Uncensored GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de llama.cpp usado en la conversión: https://github.com/ggml-org/llama.cpp/commit/b74d39007538b9785dba36efee303149a0acb4f6
- Contacto del autor para patrocinio: https://selit.ski/#contact
