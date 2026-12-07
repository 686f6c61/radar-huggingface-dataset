# WaveCut/Edge0-ngram-table-FP8-NInfer-v3

## Resumen

Edge0 n-gram table FP8 NInfer v3 es un artefacto de datos, no un modelo completo: contiene la tabla de embeddings por capa (PLE, per-layer embedding) del modelo Edge0-120B en formato n-gram, empaquetada para el runtime NInfer. Lo publica WaveCut como pieza auxiliar que consumen las conversiones NInfer de los modelos Edge0 (120B y 145B, en variantes q3k y NVFP4). Sin este fichero, dichas conversiones no pueden resolver las filas de embedding que su arquitectura necesita.

La tabla almacena 320.001.536 filas de 160 valores cada una (51,2B parametros en total), organizadas como 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto. Cada token lee las 16 filas que direccionan sus n-gramas. Los valores son codigos FP8 E4M3 copiados byte a byte del fichero `ple-fp8.gguf` de la release original, con la escala global 209 × 2^-20 escrita como FP16 en cada fila.

El artefacto ocupa 48,38 GiB en un unico fichero `.ninfer` y solo lo lee NInfer-all (rama `master` del repositorio de iamwavecut) a partir del commit 72d1d8e04; las builds estandar de NInfer no pueden interpretarlo. Es relevante para quien despliegue modelos Edge0 con NInfer y necesite la tabla PLE correcta, o para quien estudie tecnicas de embedding n-gram disperso a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram de embeddings por capa (PLE) para modelos Edge0; 16 cabezas hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 51,2B (320.001.536 filas × 160 valores) |
| Parametros activos | No aplica (artefacto de datos, no modelo denso ni MoE) |
| Longitud de contexto | No disponible para el artefacto; el ejemplo de ejecucion usa `--max-context 32768` |
| Tipos de cuantizacion | FP8 E4M3 (codigos por fila) con escala global FP16 (209 × 2^-20); formato de fila `fp8_e4m3fn_row_fp16` |
| Idiomas soportados | No disponible |
| Licencia | edge0-community-model-license-1.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3); 51.945.146.104 bytes (48,38 GiB) |

## Arquitectura y entrenamiento

El fichero no contiene pesos de un transformer, sino la tabla de embedding n-gram que la arquitectura Edge0 consulta por capa. La tabla tiene 320.001.536 filas de 160 valores, indexadas mediante 16 cabezas hash sobre los n-gramas de 2 y 3 tokens del contexto; en cada paso, un token recupera las 16 filas correspondientes a sus n-gramas. Los 160 valores de cada fila son codigos FP8 E4M3 tomados literalmente del `ple-fp8.gguf` de la release Edge0, con la escala global de la release (209 × 2^-20, exacta en FP16) replicada en cada fila.

No hubo reentrenamiento ni recuantizacion: WaveCut solo reempaqueto los ficheros de la release en el contenedor de NInfer mediante el conversor `tools/convert/edge0.py`. El componente `ngram` del fichero registra las constantes hash, el formato de fila y el SHA-256 de las filas (`57496326706760c5...ef8fd9`), de modo que cada modelo declara que tabla necesita a partir de esos metadatos. Ademas incluye un perfil de filas calientes (`ngram.resources.hot_profile`) con 26.223.284 filas ordenadas por uso, calculado sobre 3.711.509 tokens de texto con el mismo hash, anadido el 2026-11-13 sin alterar las filas ni su SHA-256.

## Capacidades

- Almacenamiento y recuperacion de embeddings n-gram dispersos por capa para los modelos Edge0 (120B y 145B en q3k y NVFP4).
- Indexacion por hash de n-gramas de 2 y 3 tokens con 16 cabezas por token.
- Perfil de filas calientes para cacheo selectivo en RAM (`--ngram-residency ram-hot`).
- Compatibilidad cruzada: NInfer-all desde el commit 57395b20b lee tablas de cualquier formato de fila y geometria del mismo hash, y advierte si no coincide con la declarada por el modelo.
- Intercambio con la tabla IQ4_NL de Qwen3.8-Flash-Next: los modelos de Flash-Next pueden leer esta tabla en lugar de la suya.
- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo; su funcionalidad depende del modelo Edge0 al que se enlace.

## Casos de uso

- Despliegue de Edge0-120B-q3k con NInfer: descargar el fichero junto al modelo y pasarlo con `--ngram-table` para que el runtime resuelva las filas PLE que la conversion no incluye.
- Despliegue de Edge0-145B en NVFP4 o q3k: las cuatro conversiones NInfer de Edge0 comparten esta misma tabla, por lo que un unico fichero sirve para todas las variantes.
- Servicio de inferencia con contexto de 32K tokens: el ejemplo oficial arranca `ninfer-serve` con `--max-context 32768`, adecuado para aplicaciones que requieran ventanas largas sin cargar toda la tabla en VRAM.
- Optimizacion de memoria en GPU de gama profesional: con `--ngram-residency ram-hot` y `--ngram-ram-mib 4096` se mantienen en RAM las filas mas usadas y el resto se lee de disco, lo que permite servir el modelo en una A40.
- Evaluacion comparativa de tablas n-gram: intercambiar esta tabla FP8 por la IQ4_NL de Flash-Next permite medir el impacto en perplejidad (2,531971 frente a 2,542153 en el caso reportado) sobre WikiText.
- Investigacion sobre embeddings n-gram de gran escala: el artefacto documenta geometria, constantes hash y perfil de acceso, util para reproducir o auditar tecnicas de PLE disperso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la informacion disponible. El unico dato de rendimiento reportado es de perplejidad sobre los primeros 40 KB de WikiText (9.234 tokens) con el modelo GSQ-RCO Q2_0 de Qwen3.8-Flash-Next en una A40:

| Configuracion | Perplejidad |
|---|---|
| Tabla FP8 (esta), residencia `ram-hot` | 2,531971 |
| Tabla FP8 (esta), residencia `disk` (por defecto) | 2,531971 |
| Tabla IQ4_NL propia de Flash-Next | 2,542153 |

## Requisitos de hardware

- VRAM: no disponible para el artefacto en si; la tabla se lee desde disco o RAM, no se carga completa en VRAM.
- RAM: `--ngram-residency ram` carga los 48,38 GiB completos en memoria; `ram-hot` retiene hasta `--ngram-ram-mib` MiB (4096 por defecto) de las filas mejor rankeadas.
- Almacenamiento: 51.945.146.104 bytes (48,38 GiB) para el fichero `.ninfer`, mas el modelo Edge0 correspondiente.
- GPU validadas: A40 en la prueba de perplejidad reportada; no se documentan otras.
- Cabe en GPU consumer: no disponible; el modelo Edge0-120B-q3k al que sirve excede con holgura la VRAM de tarjetas consumer.
- Despliegue: exclusivamente NInfer-all (rama `master`), a partir del commit 72d1d8e04 para leer esta tabla y 57395b20b para validacion de formato y geometria. Las builds estandar de NInfer no la soportan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Formato de fila | Licencia | Runtime |
|---|---|---|---|---|---|
| Edge0 n-gram table FP8 (este) | PLE de Edge0, 320.001.536 filas × 160 | 48,38 GiB | FP8 E4M3 con escala FP16 | edge0-community-model-license-1.0 | NInfer-all |
| Qwen3.8-Flash-Next n-gram table IQ4_NL | PLE de Flash-Next con perfil de filas calientes | No disponible | IQ4_NL | No disponible | NInfer-all |
| Modelo Edge0-120B-q3k | Pesos completos del modelo base | No disponible | q3k | edge0-community-model-license-1.0 | NInfer |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo Edge0 enlazado no genera nada; usarlo suelto no tiene sentido.
- Solo lo interpreta NInfer-all desde el commit 72d1d8e04; las builds estandar de NInfer fallan al leerlo.
- El fichero debe coincidir con las constantes hash y la geometria declaradas por el modelo; NInfer-all avisa si no es la tabla nombrada, pero el emparejamiento incorrecto degrada la calidad.
- La licencia edge0-community-model-license-1.0 es distinta de las licencias open source habituales; hay que revisar sus terminos antes de uso comercial.
- El perfil de filas calientes procede de la tabla IQ4_NL de Flash-Next, no de un perfilado especifico de Edge0, por lo que la seleccion `ram-hot` puede no ser optima para cargas Edge0.
- Los codigos FP8 y la escala son copia literal de la release; cualquier error de cuantizacion del `ple-fp8.gguf` original se hereda sin correccion.
- No se documentan idiomas soportados ni sesgos del artefacto; dependen del modelo Edge0 al que se enlace.
- Riesgo de alucinacion: no aplica al artefacto en si, sino al modelo Edge0 que lo consume.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Conversion NInfer de Edge0-120B-q3k: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Conversion NInfer de Edge0-120B-NVFP4: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-v3
- Conversion NInfer de Edge0-145B-q3k: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-v3
- Conversion NInfer de Edge0-145B-NVFP4: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-v3
- Tabla IQ4_NL de Qwen3.8-Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de soporte de lectura: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de validacion de tablas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Conversor edge0: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/edge0.py
- Contacto del autor: https://selit.ski/#contact
