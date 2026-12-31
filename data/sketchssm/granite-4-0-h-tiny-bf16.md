# SketchSSM/granite-4.0-h-tiny-BF16

## Resumen

`SketchSSM/granite-4.0-h-tiny-BF16` no es un modelo de lenguaje en si, sino un fichero de calibracion portable (`calibration.pt`, 2.049.477 bytes) para el modelo `ibm-granite/granite-4.0-h-tiny` de IBM, que emplea una arquitectura hibrida con capas recurrentes Mamba-2. Lo publica el usuario SketchSSM, vinculado al repositorio SNU-ARC/SketchSSM, y su proposito es habilitar la compresion de estado de las capas recurrentes mediante bases de sketch compartidas por grupo y puntuaciones de asignacion Full-Gram.

El fichero contiene la base de sketch (`omega`, float32, forma 36x1x63x128), las puntuaciones de asignacion de rango por cabeza y el indice de capa de cada capa recurrente calibrada (36 capas de las 40 del modelo). No contiene pesos del modelo. Se usa junto con el soporte SketchSSM de vLLM (`--sketchssm`) o con el paquete `sketchssm` para exportar frames a un rango medio determinado, lo que permite reducir el coste de memoria del estado recurrente en inferencia.

Su relevancia es acotada pero tecnica: es un artefacto de calibracion especifico de una revision concreta del checkpoint base en BF16 (revision `791e0d3d28c86e106c9b6e0b4cecdee0375b6124`), y solo es valido con esos pesos. No es un modelo entrenado ni afinado, por lo que no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibracion para modelo hibrido con capas recurrentes Mamba-2 (state-space model) |
| Parametros totales | No disponible (el fichero no contiene pesos; 2.049.477 bytes de calibracion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (calibrado con pesos BF16 del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta tambien a la licencia del modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); no contiene pesos del modelo |

Datos internos del fichero de calibracion:

| Campo | Valor |
|---|---|
| Modelo base | Granite 4.0 H Tiny (Mamba-2), revision `791e0d3d28c86e106c9b6e0b4cecdee0375b6124` |
| Capas recurrentes | 36 (capas 0-4, 6-14, 16-24, 26-34, 36-39) |
| Cabezas de estado por capa | 48 |
| Dim clave K / dim valor V | 128 / 64 |
| Grupos de base por capa | 1 |
| Ventana W | 16 |
| Factor de borrado | no |
| Tope de rango de asignacion | 42 |
| Base `omega` | float32, forma (36, 1, 63, 128) |
| Tamano de fichero | 2.049.477 bytes |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo: se genera con el pipeline publico de calibracion de SketchSSM (release 0.1.15) y el `collect.yaml` del repositorio, mediante los comandos `sketchssm.calibration calibrate`, `package` y `manifest`. El proceso recorre las 36 capas recurrentes Mamba-2 del modelo base y recolecta, con pesos BF16, una base de sketch compartida por grupo (`omega`) y puntuaciones de asignacion Full-Gram por cabeza, de las que se derivan la tabla de rangos por cabeza y los frames ordenados para cualquier rango medio solicitado.

La innovacion tecnica es la portabilidad del fichero: `package` reasigna cada rango medio configurado a partir del contenido empaquetado y falla si la tabla resultante no coincide con la del bundle, lo que garantiza reproducibilidad. El `manifest.json` incluye el SHA-256 de `calibration.pt` y los resultados verificados. Los rangos medios verificados son 2, 4, 8 y 16, con el siguiente reparto entre cabezas densas y cabezas con sketch: rango 2 -> 0 densas / 1728 sketch; rango 4 -> 1 / 1727; rango 8 -> 29 / 1699; rango 16 -> 291 / 1437. Otros rangos medios se asignan con la misma regla.

## Capacidades

- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo.
- Habilita la compresion del estado recurrente de las capas Mamba-2 de Granite 4.0 H Tiny mediante bases de sketch y asignacion de rango por cabeza.
- Exportacion de frames para un rango medio arbitrario con `python -m sketchssm.calibration export --mean-rank N`.
- Integracion con vLLM mediante los flags `--sketchssm` y `--sketchssm-mean-rank`, con `--mamba-ssm-cache-dtype float32`.
- Verificacion de integridad mediante `manifest.json` (SHA-256) y comprobacion automatica de coherencia de tablas en `package`.
- Carga segura con `torch.load(..., weights_only=True)`.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Despliegue de Granite 4.0 H Tiny con vLLM en memoria reducida: servir el modelo con `vllm serve ibm-granite/granite-4.0-h-tiny --sketchssm SketchSSM/granite-4.0-h-tiny-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32` para comprimir el estado recurrente de las 36 capas Mamba-2 y rebajar el consumo de memoria en inferencia.
- Ajuste de la relacion compresion/calidad: exportar frames con distintos rangos medios (2, 4, 8, 16) y medir el impacto en perplejidad o en tareas concretas para elegir el punto de operacion adecuado.
- Reproducibilidad de experimentos: usar `manifest.json` y la verificacion de `package` para asegurar que las tablas de rango derivadas coinciden bit a bit con las del bundle original en entornos de investigacion.
- Integracion en pipelines de evaluacion de modelos SSM: cargar `calibration.pt` con `weights_only=True` en scripts de analisis para inspeccionar la asignacion de rangos por cabeza (48 cabezas por capa, K=128, V=64) sin necesidad de cargar los pesos completos.
- Recalibracion controlada: servir como referencia para comparar una calibracion nueva (otra precision o checkpoint) frente a la calibracion BF16 publicada de la revision `791e0d3d28c86e106c9b6e0b4cecdee0375b6124`.
- Documentacion y auditoria de despliegues: adjuntar el fichero y su manifiesto como evidencia de la configuracion de compresion empleada en un servicio de inferencia con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo verificable es el reparto de cabezas densas frente a cabezas con sketch por rango medio:

| Rango medio | Cabezas densas | Cabezas con sketch |
|---|---|---|
| 2 | 0 | 1728 |
| 4 | 1 | 1727 |
| 8 | 29 | 1699 |
| 16 | 291 | 1437 |

## Requisitos de hardware

- El fichero de calibracion ocupa 2.049.477 bytes (aproximadamente 2 MB) y se carga en CPU o GPU sin requisitos relevantes.
- Los requisitos reales los impone el modelo base Granite 4.0 H Tiny en BF16, cuyos datos de parametros y VRAM no estan disponibles en la informacion proporcionada.
- No se dispone de datos sobre GPU recomendadas, encaje en GPU de consumo, latencia ni throughput.
- Opciones de despliegue documentadas: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` para exportar frames.
- El estado recurrente comprimido con SketchSSM reduce el coste de memoria del cache SSM, pero no se cuantifica el ahorro en la informacion disponible.

## Comparativa con modelos similares

No disponible. No se describen en la informacion proporcionada otros ficheros de calibracion SketchSSM ni alternativas comparables para el mismo modelo base.

## Limitaciones y advertencias

- El fichero no contiene pesos: no puede usarse como modelo para generar texto ni evaluarse con benchmarks de lenguaje.
- Dependencia estricta de los pesos: la base y las puntuaciones de asignacion dependen del checkpoint, por lo que solo es valido con `ibm-granite/granite-4.0-h-tiny` en BF16 y revision `791e0d3d28c86e106c9b6e0b4cecdee0375b6124`. Para otra precision o checkpoint hay que recalibrar.
- Licencia: Apache 2.0 para el fichero, pero al derivarse de los pesos del modelo base debe cumplirse tambien la licencia de este.
- El repositorio figura con 0 descargas y 0 likes y un tamano de repo de 0.0 GB en la metadata, lo que sugiere un artefacto muy reciente y sin validacion comunitaria.
- La fecha de creacion indicada (2026-12-31) es posterior a la fecha actual, lo que conviene verificar antes de citar el artefacto.
- No hay informacion sobre sesgos, alucinacion, cobertura idiomatica ni rendimiento en produccion, ya que no es un modelo de lenguaje.
- El uso en produccion exige que la version de vLLM o del paquete `sketchssm` (release 0.1.15 en la generacion del fichero) sea compatible con el formato del fichero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-tiny-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
