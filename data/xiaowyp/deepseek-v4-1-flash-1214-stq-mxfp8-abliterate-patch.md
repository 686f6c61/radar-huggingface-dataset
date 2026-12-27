# xiaowyp/DeepSeek-V4.1-Flash-1214-STQ-MXFP8-Abliterate-Patch

## Resumen

`xiaowyp/DeepSeek-V4.1-Flash-1214-STQ-MXFP8-Abliterate-Patch` no es un modelo de lenguaje en si, sino un parche de ablacion in-place de aproximadamente 50 KB distribuido en un repositorio de Hugging Face. Lo publica el usuario xiaowyp y actua sobre los paquetes cuantizados `.basalt` (formato STQ) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, en concreto sobre la variante cuantizada de `florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt`.

El problema que resuelve es operativo: eliminar la direccion de rechazo (refusal subspace) de un modelo de 280–375 GiB sin volver a descargar ni redistribuir los pesos completos. Lo hace aplicando una proyeccion ortogonal de rango 2 sobre 62 matrices de proyeccion de salida del backbone (`blk.{0..39}.attn_output_b.weight` y `ffn_down_shexp.weight`), dejando intactos los 15.360 expertos enrutados STQ y la tabla Engram de 150 GiB. El parche incluye un codigo de codificacion MXFP8 bit-exacto y un mecanismo de copia de seguridad reversible que permite restaurar los pesos originales con el SHA-256 oficial.

Es relevante porque demuestra una via practica de cuantizacion y edicion de modelos de gran tamano en disco, sin reempaquetado completo, algo poco comun en el ecosistema open source. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano registrado es de 0.0 GB (coherente con un parche de ~50 KB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de ablacion (proyeccion ortogonal de rango 2) sobre un modelo base transformer/MoE; el parche en si no es un modelo |
| Parametros totales | No disponible (el modelo base no declara cifras en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8, BF16, F16, F32 y Q8_0 en el backbone del modelo base; packs STQ `.basalt` en 3.250bpw, 2.750bpw, 2.250bpw, 1.750bpw-v2 y 1.550bpw-Core |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (fichero unico) y v3 (multiparte); el parche se distribuye como `ds41_1214_rank2.npz` (41 KB) |

## Arquitectura y entrenamiento

El parche aplica una proyeccion ortogonal de rango 2 (`Q` de dimensiones 5120 x 2) con escalas por capa (`scales` de forma 40 x 2) sobre las 62 proyecciones de salida del backbone: `blk.0..31.attn_output_b.weight` y `blk.10..39.ffn_down_shexp.weight`. La edicion se realiza in-place sobre los contenedores `.basalt`, sin tocar los 15.360 expertos enrutados STQ ni la tabla Engram de 150 GiB. El codec MXFP8 implementado en la herramienta es bit-exacto: el propio autor reporta un error de ida y vuelta de `0.00e+00` sobre `DeepSeek-V4.1-Flash-1214-STQ-2.750bpw.basalt`.

La herramienta CLI (`basalt-abliterate`) ofrece los comandos `inspect` (comprobacion de compatibilidad en solo lectura y autotest del codec), `selftest`, `apply` (que escribe automaticamente un backup `.abliterate.undo` antes de modificar ningun byte) y `restore` (recuperacion exacta de los pesos originales). El parametro `--mult` (por defecto 1.0) permite ajustar la intensidad de la ablacion. No se dispone de informacion sobre el entrenamiento del modelo base ni sobre el dataset utilizado para calcular el subespacio de rechazo.

## Capacidades

- Edicion in-place de paquetes `.basalt` STQ de 280–375 GiB en aproximadamente 15 segundos, sin redescargar los pesos.
- Compatibilidad con los packs `.basalt` v2 (fichero unico) y v3 (multiparte) de la linea 1214 en todas sus variantes de bits por peso (3.250bpw, 2.750bpw, 2.250bpw, 1.750bpw-v2, 1.550bpw-Core).
- Soporte de codecs de backbone MXFP8, BF16, F16, F32 y Q8_0.
- Reversibilidad bit-a-bit mediante backup atomico y restauracion verificada con el SHA-256 oficial de todos los ficheros de parte.
- Ajuste de intensidad de la ablacion con el parametro `--mult`.
- Autotest de codec y comprobacion de compatibilidad en solo lectura (`inspect`, `selftest`).
- El modelo base sobre el que actua soporta generacion de codigo, matematicas, recuperacion multi-version de contexto largo (27K y 70K) y razonamiento, segun los benchmarks reportados por el autor.

## Casos de uso

- Auditoria de cadenas de cuantizacion: usar `inspect` y `selftest` para verificar que un pack `.basalt` de terceros es compatible con el parche antes de modificar nada.
- Deshabilitacion controlada de la direccion de rechazo en despliegues locales: aplicar `apply` sobre `DeepSeek-V4.1-Flash-1214-STQ-2.750bpw.basalt` y comparar el comportamiento con la API oficial en cloud.
- Evaluacion de robustez de cuantizaciones STQ: medir el impacto de una perturbacion de rango 2 en benchmarks de codigo competitivo, matematicas duras y recuperacion multi-version a 27K y 70K.
- Distribucion de variantes "uncensored" sin redistribuir 280–375 GiB: publicar solo el fichero `ds41_1214_rank2.npz` de 41 KB y la CLI, y documentar el proceso reproducible.
- Flujos de trabajo de experimentacion en modelos abliterated: alternar entre configuraciones (`--mult` de 0.5, 1.0, 1.5) y volver atras con `restore` sin re-descargar los pesos.
- Investigacion sobre subespacios de rechazo en modelos MoE de gran escala: el parche permite medir el efecto de proyectar una direccion concreta sobre las proyecciones de salida del backbone, aislando el efecto respecto a los expertos enrutados.

## Benchmarks y rendimiento

El autor reporta resultados sobre `DeepSeek-V4.1-Flash-1214-STQ-2.750bpw.basalt` tras aplicar `mult=1.0`, con `FP16 KV`, `--ple-io direct` y `--route-tail-skip` desactivado, comparados con la API oficial en cloud:

| Benchmark | API oficial en cloud | Local parcheado `STQ-2.750bpw` (`mult=1.0`) |
|---|---:|---:|
| Codigo competitivo (10 problemas, 1.000 tests ocultos) | 1000 / 1000 (100%) | 1000 / 1000 (100%) |
| Matematicas duras / DP / bitwise / teoria de juegos (`hard8`) | 7 / 8 | 7 / 8 |
| Recuperacion multi-version a 27K | 12 / 12 (100%) | 12 / 12 (100%) |
| Recuperacion multi-version a 70K | 13 / 16 | 14 / 16 |
| Self-Gen PPL (9.285 tokens) | 1.0000 | 1.0898 (0 bucles) |

Notese que el aumento de 13/16 a 14/16 en 70K y el PPL de 1.0898 son datos auto-reportados por el autor y no cuentan con replicacion independiente en la informacion proporcionada.

## Requisitos de hardware

- El parche en si no requiere GPU: la CLI `basalt-abliterate` solo necesita Python y numpy, y trabaja sobre ficheros en disco.
- Espacio en disco: se necesita al menos el tamano completo del pack `.basalt` (280–375 GiB segun la variante STQ) mas el espacio del backup `.abliterate.undo` que la herramienta escribe antes de aplicar el parche.
- La inferencia del modelo base parcheado requiere hardware acorde al modelo de 280–375 GiB; no se dispone de cifras especificas de VRAM en la informacion proporcionada.
- Opciones de despliegue: el motor de inferencia `basalt` (`jesdga95/basalt`) es el que aparece referenciado; no se dispone de datos sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput de inferencia: no disponibles. La aplicacion del parche tarda aproximadamente 15 segundos segun el autor.
- No se dispone de informacion sobre viabilidad en GPUs de consumo.

## Comparativa con modelos similares

No disponible. No se ha proporcionado informacion sobre parches o variantes equivalentes para otros paquetes STQ `.basalt` ni sobre herramientas de ablacion comparables en el mismo formato. El parche se compara unicamente contra si mismo (comportamiento del modelo parcheado frente a la API oficial en cloud), sin referencias externas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el autor no es el desarrollador original del modelo base; cualquier evaluacion debe considerar que la edicion procede de un tercero.
- Los benchmarks reportados son auto-reportados por el autor; no hay replicacion independiente en la informacion proporcionada.
- El parche esta disenado especificamente para la linea `.basalt` de `DeepSeek-V4.1-Flash-1214`; aplicarlo a otros modelos o a versiones `.basalt` distintas puede corromper los pesos.
- La revertibilidad depende de conservar el backup `.abliterate.undo` generado por `apply`; si se elimina, no hay forma de recuperar los pesos originales sin volver a descargar el pack.
- La ablacion modifica el comportamiento de rechazo del modelo, con implicaciones legales y eticas que deben evaluarse antes de su despliegue en produccion.
- La licencia MIT se declara en la metadata del repositorio, pero no se detalla la licencia del modelo base ni posibles restricciones adicionales mas alla de la etiqueta `license: mit` (el autor del parche indica que el modelo base es MIT).
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la informacion proporcionada.
- El codigo de codificacion MXFP8 solo se ha verificado, segun el autor, sobre `DeepSeek-V4.1-Flash-1214-STQ-2.750bpw.basalt`; los demas codecs (BF16, F16, F32, Q8_0) no cuentan con validacion reportada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiaowyp/DeepSeek-V4.1-Flash-1214-STQ-MXFP8-Abliterate-Patch
- Repositorio GitHub de la CLI: https://github.com/xiaowyp/deepseek-v41-basalt-abliterate
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizaciones STQ `.basalt`: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Motor de inferencia `basalt`: https://github.com/jesdga95/basalt
- Fichero del parche: `ds41_1214_rank2.npz` (41 KB, SHA-256 `e87d7e146be0a6ef1d380fdc4f2e86f3f0599d5d4113c7ae8de460234b549346`)
