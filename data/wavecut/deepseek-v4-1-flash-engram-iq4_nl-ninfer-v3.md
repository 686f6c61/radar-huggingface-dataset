# WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 es un artefacto de cuantización publicado por WaveCut que contiene exclusivamente la tabla Engram del modelo DeepSeek-V4.1-Flash-1017, empaquetada en el formato propietario NInfer v3. No es un modelo ejecutable por sí mismo: es una tabla de n-gramas hasheados (2-, 3- y 4-gramas) que los bloques 1 y 14 del modelo base consultan durante la inferencia, y que cualquier conversión NInfer del modelo necesita para funcionar.

La tabla contiene 768.022.850 filas de 256 valores cada una, lo que suma aproximadamente 196.600 millones de parámetros almacenados en bloques IQ4_NL de 144 bytes por fila, para un total de 103,32 GiB en disco. Las filas se leen desde disco, no desde VRAM, por lo que el artefacto ocupa espacio de almacenamiento pero no memoria de GPU durante la ejecución.

Su relevancia práctica es acotada: solo funciona con NInfer-all, el fork de NInfer mantenido por el propio autor, y las builds estándar de NInfer no pueden leerlo. El repositorio acumula 69.832 descargas, lo que sugiere que existe una comunidad activa que ejecuta variantes cuantizadas de DeepSeek-V4.1-Flash con este runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tabla de n-gramas hasheados (Engram) para los bloques 1 y 14 del modelo base DeepSeek-V4.1-Flash-1017 |
| Parámetros totales | 196,6B (768.022.850 filas × 256 valores) |
| Parámetros activos | No aplica (artefacto de tabla, no modelo completo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_NL (bloques de 144 bytes por fila, copiados byte a byte de ISTA-DASLab) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3), 110.940.717.396 bytes (103,32 GiB) |
| Modelo base | ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF |
| Librería | ninfer |
| Tamaño del repo | 221,5 GB |
| SHA-256 de las filas | `36ee7d378c25f61acf794b78a404eb4946b5233531f37f1024033bbd5f6b41a5` |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino una tabla de recuperación de n-gramas que complementa la arquitectura del modelo base. Los bloques 1 y 14 de DeepSeek-V4.1-Flash-1017 incorporan mecanismos Engram que, en cada posición de token, hashean los 2-, 3- y 4-gramas que terminan en esa posición por cabeza de atención y direccionan 24 filas por token en cada bloque. La tabla almacena esas filas: 384.006.168 filas para el primer bloque y 384.016.682 para el segundo, cada una con 256 valores cuantizados en IQ4_NL.

El formato IQ4_NL es el único que NInfer-all admite para este modelo, de modo que no existe una tabla de mayor precisión alternativa. El archivo incluye además un perfil de filas calientes de 345 MB pensado para el modo `--ngram-residency ram-hot`, que precarga en RAM las filas más consultadas. Un componente `engram` dentro del artefacto registra los bloques, sus recuentos de filas, el formato y el SHA-256 de las filas; el runtime rechaza cualquier tabla cuyo digest no coincida con el que declara el modelo.

La conversión se realiza con `python -m tools.convert --recipe deepseek_v41_gguf --components engram --source engram=... --source gguf=...`, a partir del archivo `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf` de ISTA-DASLab y de los splits GGUF del modelo cuantizado. Se requiere NInfer-all `master` desde el commit `42376e907` (y `c0321db02` para el perfil de filas calientes).

## Capacidades

- Suministro de la tabla Engram requerida por las conversiones NInfer de DeepSeek-V4.1-Flash-1017 que se publican sin tabla propia.
- Recuperación de n-gramas hasheados (2-, 3- y 4-gramas) por posición y por cabeza en los bloques 1 y 14 del modelo base.
- Perfil de residencia en RAM (`--ngram-residency ram-hot`) para acelerar el acceso a las filas más consultadas.
- Verificación de integridad mediante digest SHA-256 declarado en el componente `engram`.
- No incluye capacidades de generación, razonamiento, código, visión, tool calling ni multilingüismo propias: esas capacidades residen en el modelo base y en los artefactos de pesos que lo acompañan.

## Casos de uso

- Ejecución de DeepSeek-V4.1-Flash-1017 en cuantizaciones GSQ-RCO IQ1_M o Coder IQ2_XXS con NInfer-all: este artefacto proporciona la tabla Engram que esas conversiones necesitan y que no incluyen en sus propios repositorios.
- Despliegue en entornos con VRAM limitada: al leerse las filas desde disco, la tabla no consume memoria de GPU y permite ejecutar el modelo base en GPUs donde los pesos completos no caben.
- Investigación sobre mecanismos Engram y recuperación de n-gramas: el artefacto expone de forma aislada la tabla de 768 millones de filas, lo que facilita analizar la distribución de filas, el hashing por cabeza y el efecto de la residencia en RAM.
- Reproducibilidad de inferencias: el digest SHA-256 fijado en el componente `engram` permite verificar que una ejecución concreta emplea exactamente la misma tabla que otra, algo útil en evaluación comparativa de cuantizaciones.
- Optimización de latencia con perfil de filas calientes: el perfil de 345 MB incluido permite precargar en RAM las filas más frecuentes y reducir accesos a disco en cargas de trabajo con vocabulario repetitivo.
- Integración en pipelines de servicio con NInfer-all: el artefacto se descarga una vez y sirve a todas las conversiones GSQ-RCO del modelo, evitando duplicar 103 GiB por cada variante cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: la tabla no ocupa VRAM (las filas se leen desde disco); el consumo de GPU corresponde íntegramente a los artefactos de pesos del modelo base, no incluidos en este repositorio.
- Almacenamiento: 103,32 GiB para el archivo `.ninfer` (el repositorio completo ocupa 221,5 GB), más espacio para los splits GGUF del modelo base.
- RAM: 345 MB adicionales si se activa `--ngram-residency ram-hot` con el perfil de filas calientes.
- GPU recomendadas: no disponibles para este artefacto; dependen de la cuantización del modelo base que se ejecute.
- Cabe en GPU consumer: no aplica al artefacto en sí; la viabilidad depende de los pesos del modelo base.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, commit `42376e907` o posterior), ya sea desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer no pueden leer este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Formato | Tamaño | Licencia | Runtime |
|---|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 | Tabla Engram (196,6B parámetros en filas) | `.ninfer` v3 | 103,32 GiB | MIT | NInfer-all |
| ISTA-DASLab/DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf | Tabla Engram en origen | GGUF | No disponible | No disponible | NInfer-all (vía conversión) |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | Pesos del modelo cuantizados IQ1_M (requieren esta tabla) | NInfer | No disponible | MIT | NInfer-all |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all | Pesos del modelo cuantizados IQ2_XXS (requieren esta tabla) | NInfer | No disponible | MIT | NInfer-all |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin los artefactos de pesos de DeepSeek-V4.1-Flash-1017 no genera texto ni ejecuta inferencia alguna.
- Dependencia estricta de NInfer-all: las builds estándar de NInfer no leen este formato; se requiere `master` desde el commit `42376e907` o la imagen Docker del fork.
- Un único formato de fila: IQ4_NL es el único que NInfer-all admite para este modelo, por lo que no existe una tabla de mayor precisión a la que recurrir.
- Verificación por digest: NInfer rechaza la tabla si su SHA-256 no coincide con el declarado por el modelo, lo que impide mezclar artefactos de distintas revisiones.
- Coste de almacenamiento elevado: 103,32 GiB en disco para la tabla, más los splits GGUF del modelo base; el repositorio completo alcanza 221,5 GB.
- Acceso a disco en inferencia: al leerse las filas desde disco, el rendimiento depende del almacenamiento; sin `--ngram-residency ram-hot` la latencia puede degradarse.
- Licencia MIT declarada por el publicador del artefacto; las condiciones del modelo base DeepSeek-V4.1-Flash-1017 y de los pesos de ISTA-DASLab deben verificarse por separado antes de uso comercial.
- Idiomas soportados no disponibles en la información del repositorio.
- Sin datos de benchmarks ni de sesgos conocidos para este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Conversión IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Conversión Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- NInfer-all (fork del runtime): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo del runtime: https://github.com/iamwavecut/ninfer-all/commit/42376e907b16192999c085d4224a2219ac0438bf
- Commit del perfil de filas calientes: https://github.com/iamwavecut/ninfer-all/commit/c0321db023ee1d4ded4afbeaf7404327aadfe640
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
