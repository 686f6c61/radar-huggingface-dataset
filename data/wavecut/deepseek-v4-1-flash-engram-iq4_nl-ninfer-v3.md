# WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 es un artefacto de inferencia publicado por el usuario WaveCut que contiene exclusivamente la tabla Engram del modelo DeepSeek-V4.1-Flash-1017, empaquetada en formato NInfer v3. No se trata de un modelo de lenguaje completo, sino de un componente auxiliar de 196.600 millones de parametros (768.022.850 filas de 256 valores cada una) que almacena los n-gramas (2, 3 y 4-gramas) usados por los dos bloques Engram del modelo base, los bloques 1 y 14.

El artefacto resuelve un problema muy concreto: cualquier conversion NInfer de DeepSeek-V4.1-Flash-1017 publicada sin su tabla Engram necesita leer esas filas desde este fichero para poder ejecutarse. El fichero ocupa 103,32 GiB en disco y se carga mediante el flag `--ngram-table` del servidor `ninfer-serve`, sin consumir memoria de GPU en su totalidad, ya que las filas se leen desde disco.

Su relevancia es operativa, no de modelado: permite reproducir exactamente las filas publicadas por ISTA-DASLab (formato IQ4_NL, 144 bytes por fila) verificadas por SHA-256, garantizando que distintas builds GSQ-RCO del modelo compartan la misma tabla Engram. Esta pensado para desarrolladores que ya trabajan con el ecosistema NInfer-all y necesitan el componente Engram para levantar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tabla Engram de n-gramas (componente auxiliar de DeepSeek-V4.1-Flash-1017), formato NInfer v3 |
| Parametros totales | 196.600 millones (768.022.850 filas x 256 valores) |
| Parametros activos | no disponible (no es un modelo MoE en si; es una tabla de busqueda) |
| Longitud de contexto | no disponible (depende del modelo base DeepSeek-V4.1-Flash-1017) |
| Tipos de cuantizacion | IQ4_NL (unico formato de fila que NInfer-all lee para este modelo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3); filas IQ4_NL de 144 bytes por fila |
| Tamano del fichero | 110.940.717.396 bytes (103,32 GiB) |
| Bloques Engram | 2 (bloques 1 y 14) |
| Filas por bloque | 384.006.168 (bloque 1) y 384.016.682 (bloque 14) |
| Filas por token y bloque | 24 |
| SHA-256 de las filas | 36ee7d378c25f61acf794b78a404eb4946b5233531f37f1024033bbd5f6b41a5 |
| Perfil hot-row | 345 MB (para `--ngram-residency ram-hot`) |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversion byte a byte de la tabla Engram publicada por ISTA-DASLab en `DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf`. Los dos bloques Engram del modelo base (bloques 1 y 14) anaden filas propias a su tabla: los 2-, 3- y 4-gramas que terminan en una posicion, hasheados por cabeza, direccionan 24 filas por token en cada bloque. Este fichero contiene ambas tablas unificadas, primero las 384.006.168 filas del primer bloque y despues las 384.016.682 del segundo, totalizando 768.022.850 filas de 256 valores.

La conversion se realizo con la herramienta `tools.convert` de NInfer-all (rama `master`, commit `c0321db02` o posterior para el perfil) en 3 minutos y 29 segundos sobre 24 nucleos de un Threadripper 3960X. El formato de fila es IQ4_NL de ISTA-DASLab (144 bytes por fila), el unico que NInfer-all lee para este modelo. La build `master` requerida es la del commit `42376e907` en adelante, ya que las builds estandar de NInfer no pueden leer este formato ni la familia de modelo.

## Capacidades

- Almacenamiento y suministro de la tabla Engram requerida por DeepSeek-V4.1-Flash-1017 en sus conversiones GSQ-RCO (IQ1_M y Coder IQ2_XXS).
- Verificacion de integridad mediante SHA-256 de las filas, que NInfer comprueba y rechaza si no coincide.
- Perfil de filas calientes (`--ngram-residency ram-hot`) para mantener en RAM las filas mas consultadas (345 MB) y reducir lecturas a disco.
- Lectura desde disco de las filas, de modo que la tabla no ocupa VRAM completa.
- Compatibilidad con el servidor `ninfer-serve` mediante `--ngram-table`.
- No es un modelo generativo por si mismo: no produce texto, codigo ni razonamiento de forma autonoma.

## Casos de uso

- Despliegue completo de DeepSeek-V4.1-Flash-1017 en NInfer-all: el fichero se pasa junto al modelo principal con `--ngram-table` para que los bloques Engram resuelvan sus n-gramas en inferencia.
- Reproducibilidad de conversiones: cualquier build GSQ-RCO (IQ1_M, Coder IQ2_XXS) que se publique sin tabla puede apuntar a este artefacto, ya que el fichero es identico para todas ellas.
- Verificacion de integridad en pipelines: el SHA-256 de las filas permite comprobar que una tabla descargada coincide con la esperada antes de arrancar el servidor.
- Ajuste de residencia en memoria: con `--ngram-residency ram-hot` se mantienen en RAM 345 MB de filas calientes, util en maquinas con RAM limitada pero disco rapido.
- Investigacion sobre modelos con n-gramas: sirve para estudiar como los bloques Engram direccionan 24 filas por token y bloque a partir de 2-, 3- y 4-gramas hasheados por cabeza.
- Replicacion del entorno de referencia: el comando de conversion documentado permite regenerar el fichero desde el GGUF original de ISTA-DASLab y comparar el resultado byte a byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: 103,32 GiB para el fichero `.ninfer` (mas el modelo principal, que se descarga aparte).
- RAM: 345 MB adicionales si se usa `--ngram-residency ram-hot` para el perfil de filas calientes.
- VRAM: las filas se leen desde disco, por lo que la tabla no requiere VRAM completa; la VRAM necesaria depende del modelo principal DeepSeek-V4.1-Flash-1017 y de su cuantizacion (IQ1_M en el ejemplo documentado).
- CPU: la conversion de referencia uso 24 nucleos de un Threadripper 3960X durante 3 min 29 s; la inferencia depende del modelo principal.
- GPU recomendadas: no disponible para este artefacto; depende del modelo base.
- Despliegue: `ninfer-serve` con `--ngram-table`, `--expert-residency host` y `--max-context 32768` en el ejemplo del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Formato | Licencia |
|---|---|---|---|---|
| WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3 (este) | Tabla Engram unificada de bloques 1 y 14 | 103,32 GiB | `.ninfer` v3, filas IQ4_NL | MIT |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (origen) | Modelo completo GSQ-RCO mas Engram GGUF | no disponible | GGUF | no disponible |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3 | Modelo principal cuantizado IQ1_M | no disponible | `.ninfer` v3 | MIT |
| WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3 | Modelo principal Coder cuantizado IQ2_XXS | no disponible | `.ninfer` v3 | MIT |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo principal DeepSeek-V4.1-Flash-1017 no genera nada.
- Requiere builds especificas de NInfer-all: las builds estandar no leen este formato ni la familia de modelo; se necesita `master` desde el commit `42376e907`.
- Solo admite filas IQ4_NL; no existe una tabla mayor que preferir segun el autor.
- El fichero es grande (103,32 GiB) y depende de disco rapido si no se usa residencia en RAM.
- El SHA-256 de las filas debe coincidir con el que espera el modelo; NInfer rechaza tablas distintas.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma para este artefacto; dependen del modelo base.
- La licencia MIT se aplica al artefacto; el modelo base y sus pesos pueden tener condiciones distintas no detalladas aqui.
- El autor solicita patrocinio para costear las GPU de NInfer-all, lo que indica que el soporte del runtime puede depender de financiacion externa.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Conversion IQ1_M NInfer v3: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Conversion Coder IQ2_XXS NInfer v3: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit `42376e907`: https://github.com/iamwavecut/ninfer-all/commit/42376e907b16192999c085d4224a2219ac0438bf
- Commit `c0321db02`: https://github.com/iamwavecut/ninfer-all/commit/c0321db023ee1d4ded4afbeaf7404327aadfe640
- Contacto del autor: https://selit.ski/#contact
