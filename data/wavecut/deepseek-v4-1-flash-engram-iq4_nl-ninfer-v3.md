# WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 es un artefacto de la tabla Engram correspondiente al modelo DeepSeek-V4.1-Flash-1017, empaquetado en el formato propietario NInfer v3 y publicado por el usuario WaveCut. No se trata del modelo completo, sino de la tabla de n-gramas que dos bloques Engram (bloques 1 y 14) del modelo consultan en tiempo de inferencia. La tabla contiene 768.022.850 filas de 256 valores cada una (196,6 mil millones de parametros) cuantizadas en IQ4_NL de ISTA-DASLab.

El artefacto solo es utilizable con NInfer-all, la bifurcacion de NInfer mantenida por iamwavecut, ya que la rama principal de NInfer no reconoce este formato. Cualquier conversion NInfer de DeepSeek-V4.1-Flash-1017 publicada sin su tabla lee sus filas de este fichero, identificado por el digest SHA-256 `36ee7d378c25f61acf794b78a404eb4946b5233531f37f1024033bbd5f6b41a5`. El modelo completo fue desarrollado por DeepSeek; este artefacto es trabajo de la comunidad.

La relevancia de esta publicacion radica en que permite ejecutar DeepSeek-V4.1-Flash (con sus mecanismos de memoria n-gram Engram) en GPUs de consumo mucho mas modestas, porque las filas de la tabla se leen de disco y no ocupan VRAM. El fichero ocupa 103,32 GiB en disco y es reutilizable entre las distintas cuantizaciones GSQ-RCO del modelo (IQ1_M, IQ2_XXS, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques Engram (memoria n-gram hasheada por cabeza) en bloques 1 y 14; arquitectura del modelo base no detallada |
| Parametros totales | 196,6 B solo en la tabla Engram (768.022.850 filas x 256 valores); parametros totales del modelo base no disponibles |
| Parametros activos | No disponible (no se indica que el modelo sea MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (formato GGUF de ISTA-DASLab, 144 bytes por fila); el runtime NInfer-all tambien lee filas BF16 y FP8, pero el digest publicado solo existe en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`), fichero unico de 110.940.717.396 bytes (103,32 GiB); el modelo base se distribuye como GGUF |

## Arquitectura y entrenamiento

El artefacto corresponde a la tabla Engram de DeepSeek-V4.1-Flash-1017. Los bloques Engram 1 y 14 añaden filas a una tabla propia: los n-gramas de longitud 2, 3 y 4 que terminan en una posicion dada se hashean por cabeza de atencion y direccionan 24 filas por token en cada bloque. La tabla combinada contiene 384.006.168 filas del primer bloque seguidas de 384.016.682 del segundo, con 256 valores por fila.

Las filas son bloques IQ4_NL de ISTA-DASLab (fichero `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf`, 144 bytes por fila) copiados byte a byte. El fichero, junto con un perfil de filas calientes de 345 MB pensado para `--ngram-residency ram-hot`, se construye con el conversor de NInfer-all (commit `c0321db02` en adelante), que valida el hash contra el GGUF partido del modelo con `--source gguf`. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Este artefacto no ejecuta generacion: aporta la memoria n-gram Engram (2-, 3- y 4-gramas hasheados por cabeza) que los bloques 1 y 14 del modelo base consultan en cada token.
- Capacidades de generacion, razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada; dependen del modelo DeepSeek-V4.1-Flash-1017 al que acompaña.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Especificidad del artefacto: solo la version 1017 de DeepSeek-V4.1-Flash acepta esta tabla; la version 1214 necesita la tabla 1214 y rechaza esta.
- Como las filas se leen de disco, la tabla puede usarse como memoria externa sin consumir VRAM.

## Casos de uso

- Ejecucion local de DeepSeek-V4.1-Flash en GPUs de consumo: descargar este fichero junto con una cuantizacion GSQ-RCO (IQ1_M o IQ2_XXS) de NInfer-all permite correr el modelo completo en hardware modesto, porque la tabla Engram reside en disco y no en VRAM.
- Despliegue con memoria n-gram en disco/SSD: usar `--ngram-residency ram-hot` con el perfil de 345 MB incluido mantiene en RAM las filas mas usadas y reduce la latencia de acceso al resto desde el fichero `.ninfer`.
- Servidores multi-modelo con almacenamiento compartido: como la tabla es la misma para todas las cuantizaciones GSQ-RCO de la version 1017, un unico fichero de 103 GiB sirve a varios despliegues (IQ1_M, IQ2_XXS Coder, etc.) en lugar de duplicarlo.
- Investigacion sobre modelos con memoria n-gram: permite reproducir experimentos con los bloques Engram de DeepSeek-V4.1-Flash sin necesidad de la tabla original en BF16.
- Integracion en contenedores: el runtime esta disponible como imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta), lo que facilita desplegar el artefacto en clusters con CUDA moderno.
- Benchmarking de cuantizacion: al emparejar este fichero con distintas cuantizaciones GSQ-RCO del modelo base se pueden comparar calidades de salida manteniendo la tabla Engram constante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: la tabla no ocupa VRAM (se lee de disco); la VRAM necesaria depende de la cuantizacion GSQ-RCO con la que se empareje (IQ1_M o IQ2_XXS Coder), no especificada aqui.
- Almacenamiento: 103,32 GiB para el fichero `.ninfer`, mas 345 MB de perfil de filas calientes si se usa `--ngram-residency ram-hot`.
- GPUs recomendadas: no disponibles; el runtime NInfer-all soporta CUDA 13.4 (y CUDA 12.9 para Pascal y Volta).
- Despliegue: exclusivamente NInfer-all (bifurcacion de iamwavecut), compilada desde `master` a partir del commit `42376e907`; imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. El NInfer upstream no es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este artefacto (tabla Engram IQ4_NL NInfer v3) | Cuantizaciones GSQ-RCO del mismo modelo (p. ej. IQ1_M, IQ2_XXS) | Tabla Engram version 1214 |
|---|---|---|---|
| Contenido | Tabla n-gram de bloques 1 y 14 (196,6 B de parametros) | Pesos cuantizados del modelo completo | Tabla n-gram de la version 1214 |
| Formato | NInfer v3 (`.ninfer`) | NInfer-all (companero) | NInfer-all (`.ninfer`) |
| Tamano | 103,32 GiB | No disponible | No disponible |
| Licencia | MIT | No disponible | No disponible |
| Compatibilidad | Solo NInfer-all; solo version 1017 | Requieren esta tabla si se publicaron sin ella | Requiere modelo 1214; rechaza la tabla 1017 |

No se dispone de datos de rendimiento para comparar con alternativas.

## Limitaciones y advertencias

- No es un modelo ejecutable por si solo: es una tabla de memoria n-gram; sin una cuantizacion GSQ-RCO compatible y el runtime NInfer-all no produce ninguna salida.
- Incompatible con NInfer upstream: solo funciona con NInfer-all compilado desde el commit `42376e907` en adelante.
- Validacion estricta por digest: el modelo solo acepta la tabla cuyo SHA-256 coincida con `36ee7d378c25f61acf794b78a404eb4946b5233531f37f1024033bbd5f6b41a5`.
- Versionado rigido: la version 1214 del modelo rechaza esta tabla; usar un artefacto 1017 con modelo 1214 fallara.
- Aunque el runtime lee filas BF16 y FP8 (release 2026-12-24.1 o posterior), el digest publicado solo existe en IQ4_NL, por lo que no hay tablas de mayor precision verificables.
- Requiere 103,32 GiB de disco y acceso de lectura rapida (idealmente SSD) para el acceso no residuo a filas.
- Las capacidades, sesgos, riesgos de alucinacion e idiomas del modelo base no estan documentados en la informacion proporcionada.
- El mantenedor solicita patrocinio para costear las GPUs de pruebas; proyecto comunitario con soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia 1: https://github.com/iamwavecut/ninfer-all/commit/42376e907b16192999c085d4224a2219ac0438bf
- Commit del conversor: https://github.com/iamwavecut/ninfer-all/commit/c0321db023ee1d4ded4afbeaf7404327aadfe640
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Cuantizacion IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Cuantizacion IQ2_XXS Coder: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram version 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Contacto del autor: https://selit.ski/#contact
