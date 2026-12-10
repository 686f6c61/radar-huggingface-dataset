# WaveCut/Edge0-ngram-table-FP8-NInfer-v3

## Resumen

Edge0-ngram-table-FP8-NInfer-v3 no es un modelo de lenguaje en sentido estricto, sino un artefacto auxiliar de inferencia: la tabla de embeddings n-gram (PLE, *per-layer embedding*) de la familia Edge0, empaquetada como fichero NInfer v3. Lo publica el usuario WaveCut (iamwavecut) para su motor NInfer-all, una bifurcación del motor NInfer de Neroued. El problema que resuelve es concreto: las conversiones NInfer de los modelos Edge0 publicadas sin su tabla necesitan leer las filas de embedding desde un fichero externo, y este artefacto proporciona esas filas en formato FP8 E4M3.

El fichero contiene 320.001.536 filas de 160 valores cada una (51.200 millones de parámetros en total), organizadas como 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto. En cada token, el motor lee las 16 filas que direccionan sus n-gramas. El tamaño del fichero es de 51.945.146.104 bytes (48,38 GiB), y su relevancia práctica radica en que ese volumen ocupa disco, no VRAM: el motor lo consulta bajo demanda o lo cachea parcialmente en RAM.

Está pensado como tabla recomendada para los modelos Edge0 (120B y 145B, en variantes q3k y NVFP4) y para Qwen3.8-Flash-Next. Existe una alternativa más pequeña, la tabla IQ4_NL de 26,92 GiB, que solo debería usarse cuando el espacio en disco sea limitado, a costa de un aumento de perplejidad del 0,60 % al 1,15 % en Edge0 y del 0,27 % ± 0,39 % en Flash-Next GSQ-RCO Q2_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings n-gram (PLE) para motor NInfer; 16 cabezas de hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 51,2B (320.001.536 filas x 160 valores) |
| Parametros activos | no disponible (no es un modelo MoE; se leen 16 filas por token) |
| Longitud de contexto | no disponible en el artefacto; el ejemplo de ejecucion usa `--max-context 32768` |
| Tipos de cuantizacion | FP8 E4M3 (formato de fila `fp8_e4m3fn_row_fp16`), escala global 209 x 2^-20 |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` v3 (fichero unico `Edge0-ngram-table-FP8-ninfer-v3.ninfer`) |

## Arquitectura y entrenamiento

El artefacto no entrena nada por si mismo: es una tabla de consulta derivada del fichero `ple-fp8.gguf` de las releases Edge0 (el mismo fichero en las cuatro variantes), copiado byte a byte. Cada fila almacena 160 codigos FP8 E4M3 mas la escala global de la release (209 x 2^-20, exacta en FP16). La tabla se indexa mediante 16 cabezas de hash sobre los n-gramas de 2 y 3 tokens del contexto, de modo que cada token recupera 16 filas; ese mecanismo de embedding por n-gramas es la innovacion central de la familia Edge0 frente a un transformer convencional con embedding posicional clasico.

La conversion se realizo con el comando `python3 -m tools.convert --model Qwen3.8-Flash-Next --recipe edge0_pack --source pack=Edge0-120B-q3k --components ngram --device cpu --name edge0-ngram-table-fp8`, a partir de la revision `51a60a20` de `Edge0/Edge0-120B-q3k`. El fichero incorpora metadatos `ngram` con las constantes de hash, el formato de fila y el SHA-256 de las filas (`57496326706760c5...ef8fd9`), de forma que cada modelo declara la tabla que necesita mediante esos valores. Ademas incluye un `ngram.resources.hot_profile` con 26.223.284 filas ordenadas por frecuencia de uso, calculado sobre 3.711.509 tokens de texto, que permite cachear en RAM solo las filas mas solicitadas.

## Capacidades

- Proporciona el componente de embedding n-gram (PLE) necesario para ejecutar los modelos Edge0-120B y Edge0-145B en NInfer-all.
- Sirve tambien como tabla sustituta para los modelos Qwen3.8-Flash-Next en NInfer-all, con una perplejidad de 2,531971 frente a 2,542153 de su propia tabla IQ4_NL (GSQ-RCO Q2_0, primeros 40 KB de WikiText).
- Lectura selectiva: 16 filas por token, con modos de residencia `disk` (por defecto), `ram` (tabla completa en RAM) y `ram-hot` (solo las filas mejor rankeadas por el perfil, hasta `--ngram-ram-mib`, 4096 MiB por defecto).
- Perfil de filas calientes embebido, reutilizable para optimizar latencia sin cargar los 48,38 GiB completos.
- Verificacion de integridad mediante SHA-256 de las filas y comprobacion de coincidencia de constantes de hash y geometria por parte del motor.
- No aporta por si mismo generacion de texto, razonamiento, codigo ni vision: esas capacidades residen en los modelos Edge0 a los que acompana.

## Casos de uso

- Despliegue de Edge0-120B-q3k en NInfer-all: descargar este fichero junto al artefacto del modelo y pasarlo con `--ngram-table` para arrancar el servidor con `ninfer-serve`, evitando que la conversion falle por falta de tabla.
- Despliegue de Edge0-145B en variantes NVFP4 o q3k: la tabla es comun a las cuatro releases Edge0, por lo que un unico fichero sirve para todo el catalogo sin duplicar descargas.
- Servidores con VRAM ajustada: al residir en disco, la tabla no consume memoria de GPU; con `--ngram-residency disk` se puede ejecutar el modelo en GPUs donde no cabria cargar los embeddings completos.
- Optimizacion de latencia en produccion: con `--ngram-residency ram-hot` y un presupuesto de RAM configurable se cachean las filas mas usadas, reduciendo lecturas a disco en cargas conversacionales tipicas.
- Sustitucion de la tabla IQ4_NL en instalaciones con disco suficiente: mejora la perplejidad entre un 0,60 % y un 1,15 % en Edge0 y permite validar si la diferencia en Flash-Next es significativa.
- Verificacion de integridad en pipelines de CI: comprobar el SHA-256 de las filas y las constantes de hash frente al manifiesto del modelo antes de desplegar, para detectar tablas incompatibles o corruptas.
- Evaluacion comparativa de motores: reproducir la medicion de perplejidad sobre WikiText con KV en INT8 o BF16 para contrastar configuraciones de residencia y formato de tabla.

## Benchmarks y rendimiento

| Medicion | Valor | Contexto |
|---|---|---|
| Perplejidad, Qwen3.8-Flash-Next GSQ-RCO Q2_0 con esta tabla | 2,531971 | Primeros 40 KB de WikiText (9.234 tokens), A40, `ram-hot` y `disk` |
| Perplejidad, misma configuracion con tabla IQ4_NL propia | 2,542153 | Misma prueba |
| Delta de perplejidad en Edge0 (tabla IQ4_NL frente a esta) | +0,60 % a +1,15 % | Primeros 40 KB de WikiText, KV INT8 |
| Delta de perplejidad en Flash-Next GSQ-RCO Q2_0 (IQ4_NL frente a esta) | +0,27 % ± 0,39 % | 257.985 tokens, KV BF16; diferencia no resuelta |
| Filas totales / filas perfiladas como calientes | 320.001.536 / 26.223.284 | Perfil calculado sobre 3.711.509 tokens |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es una tabla de embeddings y no un modelo evaluable de forma autonoma.

## Requisitos de hardware

- VRAM: 0 GiB adicionales para la tabla en modo `disk`; el consumo depende exclusivamente del modelo Edge0 o Flash-Next asociado.
- RAM: hasta 48,38 GiB con `--ngram-residency ram`; 4096 MiB por defecto con `ram-hot` (ajustable con `--ngram-ram-mib`).
- Disco: 48,38 GiB para el fichero `.ninfer`, mas el espacio del artefacto del modelo.
- GPU validadas en la documentacion: A40 para la prueba de perplejidad con Flash-Next. No se detallan otras GPU compatibles.
- Cabe en GPU de consumo en la medida en que lo haga el modelo asociado; la tabla en si no ocupa VRAM.
- Despliegue: exclusivamente mediante NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde el commit `72d1d8e04` para leer este fichero y desde `57395b20b` para leer tablas de cualquier formato y geometria. Las builds estandar de NInfer no pueden leerlo.
- Latencia y throughput: no disponibles; solo se documenta la perplejidad en la prueba citada.

## Comparativa con modelos similares

| Artefacto | Formato | Tamano | Perplejidad (Flash-Next Q2_0) | Licencia | Uso |
|---|---|---|---|---|---|
| Edge0-ngram-table-FP8-NInfer-v3 (este) | FP8 E4M3, `.ninfer` v3 | 48,38 GiB | 2,531971 | edge0-community-model-license-1.0 | Tabla recomendada para Edge0 y Flash-Next |
| Qwen3.8-Flash-Next-ngram-table-NInfer-v3 | IQ4_NL, `.ninfer` v3 | 26,92 GiB | 2,542153 | no disponible | Alternativa cuando falta disco |
| `ple-fp8.gguf` de las releases Edge0 | GGUF FP8 | no disponible | no disponible | edge0-community-model-license-1.0 | Origen de las filas |

No se dispone de informacion sobre otras tablas n-gram comparables de terceros.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo Edge0 o Qwen3.8-Flash-Next y el motor NInfer-all no produce ninguna salida.
- Incompatible con las builds estandar de NInfer; requiere NInfer-all desde el commit `72d1d8e04` como minimo.
- La sustitucion de tablas entre familias (Edge0 usando la IQ4_NL y Flash-Next usando esta) esta soportada pero genera advertencias del motor y penalizaciones de perplejidad medibles.
- La diferencia de perplejidad en Flash-Next (+0,27 % ± 0,39 %) no esta resuelta estadisticamente, por lo que la eleccion entre ambas tablas en ese modelo no puede justificarse solo con esos datos.
- La licencia edge0-community-model-license-1.0 esta marcada como `other`; deben revisarse sus terminos en el fichero LICENSE antes de cualquier uso comercial.
- El artefacto incluye ficheros de terceros (`third-party/Qwen-LICENSE.txt`), cuyas condiciones aplican en la parte correspondiente.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion propios, al no generar texto por si mismo.
- El perfil de filas calientes se calculo sobre un corpus de 3,7 millones de tokens; su eficacia en dominios muy distintos (codigo, idiomas no ingleses) no esta validada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla alternativa IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Artefacto Edge0-120B-q3k NInfer v3: https://huggingface.co/WaveCut/Edge0-120B-q3k-NInfer-v3
- Artefacto Edge0-120B-NVFP4 NInfer v3: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-v3
- Artefacto Edge0-145B-q3k NInfer v3: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-v3
- Artefacto Edge0-145B-NVFP4 NInfer v3: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-q3k
- Motor NInfer: https://github.com/Neroued/ninfer
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de soporte de tabla: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte multiformato: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Contacto del autor: https://selit.ski/#contact
