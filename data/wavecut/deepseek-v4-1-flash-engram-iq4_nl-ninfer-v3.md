# WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3

## Resumen

`WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3` es un artefacto de inferencia, no un modelo completo: contiene exclusivamente la tabla Engram (n-gramas hasheados) extraída de DeepSeek-V4.1-Flash-1017, empaquetada en formato `.ninfer` v3 para el motor NInfer-all. Lo publica el usuario WaveCut (iamwavecut) como pieza auxiliar que cualquier conversión NInfer de DeepSeek-V4.1-Flash-1017 publicada sin su tabla debe leer para resolver las filas de sus bloques Engram.

La tabla ocupa 103,32 GiB en disco (110.940.717.396 bytes) y contiene 768.022.850 filas de 256 valores cada una, es decir, unos 196.600 millones de parámetros en formato IQ4_NL (144 bytes por fila). Las filas provienen byte a byte de `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf` de ISTA-DASLab, y se leen desde disco, no desde memoria de GPU.

Su relevancia es puramente operativa: sin este fichero, las conversiones NInfer de la familia DeepSeek-V4.1-Flash no arrancan, porque el modelo identifica la tabla que necesita mediante un digest SHA-256 concreto y NInfer rechaza cualquier tabla que no coincida. Está bajo licencia MIT y acumula 69.960 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram de n-gramas (2-, 3- y 4-gramas hasheados por cabeza) para los bloques 1 y 14 del modelo base; no es un modelo transformer completo |
| Parametros totales | 196,6B en la tabla Engram (768.022.850 filas x 256 valores); el modelo base no se detalla |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (unico formato de fila que NInfer-all lee para este modelo) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` v3 (fichero `DeepSeek-V4.1-Flash-Engram-IQ4_NL-ninfer-v3.ninfer`), derivado de GGUF |

Datos adicionales del artefacto: 384.006.168 filas en el bloque 1 y 384.016.682 en el bloque 14; 103,00 GiB de filas mas 345 MB de perfil de filas calientes para `--ngram-residency ram-hot`; SHA-256 de las filas `36ee7d378c25f61acf794b78a404eb4946b5233531f37f1024033bbd5f6b41a5`; tamano del repo en Hugging Face 221,5 GB.

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversión de formato. Los dos bloques Engram del modelo (bloques 1 y 14) añaden filas de su propia tabla; los 2-, 3- y 4-gramas que terminan en una posición se hashean por cabeza y direccionan 24 filas por token en cada bloque. Este fichero fusiona ambas tablas en una sola, primero las 384.006.168 filas del primer bloque y luego las 384.016.682 del segundo.

Las filas son bloques IQ4_NL de ISTA-DASLab, copiados byte a byte desde `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf`. El fichero es idéntico para cualquier build GSQ-RCO del modelo. La conversión se realiza con `tools.convert` del repositorio `iamwavecut/ninfer-all` (rama `master`, commit `42376e907` o posterior; el perfil de filas calientes requiere `c0321db02` o posterior), con la receta `deepseek_v41_gguf` y el componente `engram`, verificando el hash Engram contra el GGUF dividido del modelo mediante `--source gguf`. El componente `engram` del fichero registra bloques, número de filas, formato y SHA-256 de las filas.

## Capacidades

- Almacenamiento y resolución de la tabla Engram de DeepSeek-V4.1-Flash-1017 en formato NInfer v3.
- Lectura desde disco de las filas, de modo que la tabla consume espacio en disco y no en VRAM.
- Perfil de filas calientes (345 MB) para el modo de residencia `--ngram-residency ram-hot`.
- Verificación de integridad mediante digest SHA-256: el modelo nombra la tabla que necesita y NInfer rechaza una tabla distinta.
- No es un modelo generativo: no produce texto, código, razonamiento ni tool calling por sí mismo; esas capacidades pertenecen al modelo base DeepSeek-V4.1-Flash-1017.

## Casos de uso

- Ejecución de conversiones NInfer de DeepSeek-V4.1-Flash-1017: cualquier build GSQ-RCO publicado sin su tabla Engram (por ejemplo IQ1_M o Coder IQ2_XXS) lee las filas de este fichero, por lo que es requisito para arrancar el modelo en NInfer-all.
- Despliegue con ahorro de VRAM: al leerse las filas desde disco, la tabla de 103 GiB no ocupa memoria de GPU, lo que permite servir el modelo en GPUs con menos VRAM que la requerida por una tabla residente.
- Perfilado de acceso a n-gramas: el perfil de filas calientes permite configurar `--ngram-residency ram-hot` y decidir cuántas filas conviene mantener en RAM según la carga real.
- Reproducibilidad de artefactos: el SHA-256 de las filas y los ficheros `SHA256SUMS`, `NOTICE` y `LICENSE` permiten auditar que la tabla corresponde exactamente a la esperada por el modelo.
- Reconstrucción de conversiones propias: quien convierta DeepSeek-V4.1-Flash-1017 con `tools.convert` puede comparar su salida con este artefacto y su informe de conversión para validar el pipeline.
- Verificación de hash Engram en CI: el comando de conversión documentado usa `--source gguf` para comprobar el hash Engram contra el GGUF dividido, un paso replicable en un pipeline de integración continua antes de publicar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: la tabla no ocupa VRAM (se lee desde disco); la VRAM necesaria es la del modelo base DeepSeek-V4.1-Flash-1017 con cuantización GSQ-RCO, dato no disponible en esta ficha.
- Almacenamiento: 103,32 GiB para el fichero `.ninfer` (103,00 GiB de filas mas 345 MB de perfil); el repo completo en Hugging Face ocupa 221,5 GB.
- GPU recomendadas: no disponible; la elección depende del modelo base y del motor NInfer-all.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`, commit `42376e907` o posterior), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no soporta este artefacto; llama.cpp, vLLM, TGI y Ollama no son compatibles con el formato `.ninfer` v3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay alternativas equivalentes publicadas de las que se tenga información: este artefacto es una pieza auxiliar específica de NInfer-all para DeepSeek-V4.1-Flash-1017. Como referencia dentro de la misma familia:

| Artefacto | Contenido | Formato | Licencia |
|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 (este) | Tabla Engram fusionada de los bloques 1 y 14 | `.ninfer` v3 | MIT |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all | Conversión del modelo, sin tabla; lee las filas de este fichero | NInfer | no disponible |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all | Conversión del modelo, sin tabla; lee las filas de este fichero | NInfer | no disponible |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | Modelo base en GGUF, incluye `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf` | GGUF | no disponible |

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all; las builds estándar de NInfer no pueden leerlo porque la familia de modelos y los formatos `gguf_*` existen únicamente en esa rama.
- Requiere `master` desde el commit `42376e907`; el perfil de filas calientes exige `c0321db02` o posterior.
- IQ4_NL es el único formato de fila aceptado para este modelo, por lo que no existe una tabla de mayor precisión que preferir.
- El digest SHA-256 de las filas debe coincidir exactamente; cualquier tabla distinta es rechazada por NInfer.
- No es un modelo utilizable por sí solo: sin el modelo base y el motor no genera nada.
- El autor solicita patrocinio para costear el alquiler de GPUs de NInfer-all; el proyecto depende de financiación externa, lo que supone un riesgo de mantenimiento.
- Licencia MIT en el artefacto, pero la licencia y las condiciones de uso del modelo base DeepSeek-V4.1-Flash-1017 no se detallan en la información disponible y deben verificarse antes de un uso comercial.
- No hay información sobre sesgos, idiomas ni riesgo de alucinación, al no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Modelo base en GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Conversión IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Conversión Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit 42376e907: https://github.com/iamwavecut/ninfer-all/commit/42376e907b16192999c085d4224a2219ac0438bf
- Commit c0321db02: https://github.com/iamwavecut/ninfer-all/commit/c0321db023ee1d4ded4afbeaf7404327aadfe640
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
