# SketchSSM/Ling-3.0-tiny-BF16

## Resumen

SketchSSM/Ling-3.0-tiny-BF16 no es un modelo de lenguaje en si, sino un fichero de calibracion portable (`calibration.pt`, 8.991.429 bytes) para el modelo `inclusionAI/Ling-3.0-tiny` de inclusionAI. Lo publica el autor SketchSSM y contiene la base de sketches compartida por grupo y las puntuaciones de asignacion Full-Gram necesarias para derivar, en tiempo de carga, la tabla de rangos por cabeza y los frames ordenados para cualquier rango medio solicitado. No incluye pesos del modelo.

El fichero esta pensado para su uso con el soporte SketchSSM de vLLM (`--sketchssm`) y con el paquete `sketchssm` (release 0.1.15), que aplican compresion de baja graduacion sobre las capas recurrentes del modelo base, identificado en la model card como Ling 3.0 Tiny con Kimi Delta Attention (KDA). La calibracion se recolecto con pesos BF16 del checkpoint `inclusionAI/Ling-3.0-tiny` en la revision `9a98e35fe1c9ee255f78dd64771c7ae15a799481`, y la base y las puntuaciones dependen de esos pesos concretos.

Su relevancia es practica: permite reproducir la asignacion de rangos y la exportacion de frames sin recalibrar el modelo, algo util para desplegar Ling 3.0 Tiny con atencion recurrente comprimida en infraestructura de inferencia. La licencia es Apache 2.0, heredada del repositorio SketchSSM, aunque al derivarse de los pesos del modelo base debe respetarse tambien la licencia de este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibracion para modelo state-space / recurrente con Kimi Delta Attention (KDA); no es un modelo en si |
| Parametros totales | no disponible (el fichero no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (calibrado con pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (y la del modelo base `inclusionAI/Ling-3.0-tiny`) |
| Formato de pesos | `calibration.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); no contiene pesos |

Datos internos del fichero de calibracion:

| Campo | Valor |
|---|---|
| Modelo base | Ling 3.0 Tiny (Kimi Delta Attention) |
| Capas recurrentes | 18 (capas 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22) |
| Cabezas de estado por capa | 16 |
| Dimension de clave K / valor V | 128 / 128 |
| Grupos de base por capa | 16 |
| Ventana W | 16 |
| Factor de borrado | si |
| Tope de rango de asignacion | 60 |
| Base `omega` | float32, forma (18, 16, 60, 128) |
| Tamano de fichero | 8.991.429 bytes |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: es el resultado de ejecutar el pipeline publico de calibracion del repositorio SketchSSM (release 0.1.15) con el fichero `collect.yaml` del propio repositorio, mediante los comandos `sketchssm.calibration calibrate`, `package` y `manifest`. El proceso recoge una base de sketches compartida por grupo y puntuaciones de asignacion Full-Gram sobre las 18 capas recurrentes del modelo base, con 16 cabezas de estado por capa y dimensiones K/V de 128.

El fichero empaquetado contiene la base `omega` en float32 con forma (18, 16, 60, 128), el indice de capa de cada capa recurrente calibrada y las puntuaciones de asignacion. A partir de ellos se derivan la tabla de rangos por cabeza y los frames ordenados para cualquier rango medio. El comando `package` reasigna cada rango medio configurado desde el contenido empaquetado y falla si alguna tabla no coincide con la del bundle, lo que actua como verificacion de integridad. El manifiesto `manifest.json` incluye el SHA-256 de `calibration.pt` y los resultados verificados.

La calibracion se realizo con pesos BF16 del checkpoint `inclusionAI/Ling-3.0-tiny` en la revision `9a98e35fe1c9ee255f78dd64771c7ae15a799481`. Como la base y las puntuaciones dependen de los pesos, el fichero solo es valido para esa combinacion de checkpoint y precision; para otra precision o checkpoint hay que recalibrar.

## Capacidades

- Generacion de frames ordenados y tablas de rangos por cabeza para rangos medios concretos (2, 4, 8 y 16 verificados; otros se asignan con la misma regla).
- Carga directa en vLLM con el flag `--sketchssm` y el parametro `--sketchssm-mean-rank`.
- Exportacion de frames mediante el paquete `sketchssm` (`python -m sketchssm.calibration export`).
- Verificacion de integridad mediante `manifest.json` con SHA-256.
- Compatibilidad con `torch.load(..., weights_only=True)`.
- No ofrece capacidades de generacion de texto, codigo, vision ni tool calling por si mismo: esas capacidades residen en el modelo base `inclusionAI/Ling-3.0-tiny`.

Rangos medios verificados:

| Rango medio | Cabezas densas | Cabezas con sketch |
|---|---|---|
| 2 | 0 | 288 |
| 4 | 0 | 288 |
| 8 | 0 | 288 |
| 16 | 3 | 285 |

## Casos de uso

- Despliegue de Ling 3.0 Tiny con atencion recurrente comprimida en vLLM: se sirve el modelo base con `--sketchssm SketchSSM/Ling-3.0-tiny-BF16 --sketchssm-mean-rank 8` y `--mamba-ssm-cache-dtype float32`, de modo que los rangos se asignan al cargar el modelo sin recalibrar.
- Exportacion offline de frames para un rango medio concreto: se descarga `calibration.pt` con `hf download` y se ejecuta `sketchssm.calibration export --mean-rank N --out frames.pt` para integrar los frames en un pipeline propio.
- Evaluacion de compromiso precision-rendimiento: comparar los rangos medios 2, 4, 8 y 16 (con 0, 0, 0 y 3 cabezas densas respectivamente) para elegir el punto de operacion adecuado en produccion.
- Auditoria de integridad de artefactos: usar `manifest.json` y el SHA-256 de `calibration.pt` en pipelines de CI para verificar que el fichero desplegado es el esperado.
- Reproducibilidad de calibracion: ejecutar el pipeline publico (`calibrate`, `package`, `manifest`) con `collect.yaml` para regenerar el fichero y comprobar que las tablas coinciden con las del bundle.
- Investigacion sobre compresion de capas recurrentes: disponer de una calibracion de referencia para Ling 3.0 Tiny que permita experimentar con asignacion de rangos por cabeza en 18 capas recurrentes con 16 cabezas de estado cada una.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta los rangos medios verificados (tabla anterior) y que, para esos rangos, las tablas derivadas y los frames exportados coinciden con los del bundle.

## Requisitos de hardware

- El fichero de calibracion ocupa 8.991.429 bytes (aproximadamente 8,6 MiB) y se carga en CPU o GPU sin requisitos relevantes por si mismo.
- Los requisitos de VRAM reales dependen del modelo base `inclusionAI/Ling-3.0-tiny` en BF16, cuyos parametros totales no estan disponibles en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; el fichero de calibracion no impone ninguna.
- Opciones de despliegue documentadas: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` para exportar frames.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de inferencia por si mismo; solo aporta la calibracion para el modelo base.
- Dependencia estricta del checkpoint: la base y las puntuaciones dependen de los pesos BF16 de `inclusionAI/Ling-3.0-tiny` en la revision `9a98e35fe1c9ee255f78dd64771c7ae15a799481`; con otra precision o checkpoint hay que recalibrar.
- Licencia: el fichero se publica bajo Apache 2.0, pero al derivarse de los pesos del modelo base debe usarse tambien bajo la licencia de `inclusionAI/Ling-3.0-tiny`, que no se detalla en la informacion disponible.
- Solo se han verificado los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no constan como verificados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que el fichero podria no estar subido o que los metadatos no estan actualizados.
- No se dispone de informacion sobre sesgos, alucinacion, idiomas ni contexto del modelo base en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/Ling-3.0-tiny-BF16
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
