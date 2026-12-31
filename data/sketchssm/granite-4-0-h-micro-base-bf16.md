# SketchSSM/granite-4.0-h-micro-base-BF16

## Resumen

`SketchSSM/granite-4.0-h-micro-base-BF16` no es un modelo de lenguaje, sino un fichero de calibracion portable (`calibration.pt`, 2,34 MB) para el modelo base `ibm-granite/granite-4.0-h-micro-base` de IBM, publicado por el autor SketchSSM. El fichero contiene la base de sketches compartida por grupo y las puntuaciones de asignacion Full-Gram necesarias para derivar, en tiempo de carga, las tablas de rango por cabeza y los frames ordenados para cualquier rango medio objetivo. No contiene pesos del modelo.

El proposito es habilitar la inferencia con SketchSSM, una tecnica de compresion de las matrices de estado (recurrentes) de las capas Mamba-2 del modelo Granite 4.0 H Micro. Con el fichero de calibracion y el soporte `--sketchssm` de vLLM, las 36 capas recurrentes del modelo pueden operar con cabezas de estado comprimidas a rangos bajos (por ejemplo, rango medio 8), reduciendo el coste de memoria y computo asociado al estado recurrente sin reentrenar el modelo.

Es relevante ahora porque Granite 4.0 H Micro es una arquitectura hibrida Mamba-2/transformer de IBM, y la compresion del estado recurrente es una de las lineas activas para desplegar modelos de estado en GPU de consumo. El fichero esta calibrado especificamente con los pesos BF16 del checkpoint `372ede0bc484284e08ce574e773c96cd2b89b367`, por lo que su uso esta ligado a esa revision concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibracion para modelo hibrido con capas recurrentes Mamba-2 (36 capas recurrentes) |
| Parametros totales | no disponible (el fichero no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (calibrado con pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta tambien a la licencia del modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, carga con `torch.load(..., weights_only=True)`), 2.344.389 bytes |

## Arquitectura y entrenamiento

El fichero no define una arquitectura propia: es un artefacto de calibracion derivado de los pesos BF16 de `ibm-granite/granite-4.0-h-micro-base`. El modelo base utiliza capas recurrentes Mamba-2; el fichero identifica 36 capas recurrentes (indices de capa 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 27, 28, 29, 30, 31, 32, 33, 34, 36, 37, 38 y 39), con 64 cabezas de estado por capa, dimension de clave K = 128 y dimension de valor V = 64.

La calibracion se genero con el pipeline publico del repositorio SketchSSM (release 0.1.15) y el fichero `collect.yaml` del repositorio. Los parametros de calibracion son: 1 grupo de base por capa, ventana W = 16, sin factor de borrado (erase factor: no), tope de rango de asignacion 42, y base `omega` en float32 con forma (36, 1, 63, 128). El empaquetado (`package`) reasigna cada rango medio configurado y falla si la tabla resultante no coincide con la tabla del bundle, lo que actua como verificacion de integridad.

## Capacidades

- Generacion de tablas de rango por cabeza y frames ordenados para cualquier rango medio solicitado, derivadas de las puntuaciones Full-Gram almacenadas.
- Soporte de rangos medios verificados: 2, 4, 8 y 16, con el reparto de cabezas densas y sketch indicado en la model card (por ejemplo, rango medio 8: 106 cabezas densas y 2198 cabezas sketch; rango medio 16: 395 densas y 1909 sketch).
- Integracion con vLLM mediante el flag `--sketchssm` y `--sketchssm-mean-rank`, con `--mamba-ssm-cache-dtype float32`.
- Exportacion de frames mediante el paquete SketchSSM (`python -m sketchssm.calibration export`).
- Verificacion de integridad mediante `manifest.json`, que lista el SHA-256 de `calibration.pt` y los resultados de los rangos medios verificados.
- No ofrece capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling por si mismo: esas capacidades pertenecen al modelo base.

## Casos de uso

- Despliegue comprimido de Granite 4.0 H Micro en vLLM: cargar el modelo base con `--sketchssm` y `--sketchssm-mean-rank 8` para reducir el coste del estado recurrente en las 36 capas Mamba-2, manteniendo los pesos BF16 del checkpoint original.
- Ajuste de la relacion calidad/memoria en produccion: seleccionar un rango medio bajo (2 o 4) cuando la VRAM es limitada y un rango medio mayor (8 o 16) cuando se prioriza fidelidad, reasignando las cabezas densas y sketch segun la tabla derivada.
- Evaluacion de tecnicas de compresion de SSM: usar el fichero como referencia reproducible para comparar el efecto del rango medio en tareas del modelo base, dado que el pipeline de calibracion y el manifiesto de verificacion son publicos.
- Integracion en pipelines de investigacion: exportar frames con `sketchssm.calibration export` para analizar la asignacion de rangos por capa y cabeza sin necesidad de recalibrar.
- Reproducibilidad de experimentos: el manifiesto con SHA-256 permite fijar el artefacto exacto en entornos de evaluacion y comparar resultados entre revisiones.
- Auditoria de despliegue: comprobar que el fichero de calibracion corresponde a la revision exacta del modelo base (`372ede0bc484284e08ce574e773c96cd2b89b367`) antes de servirlo con vLLM, evitando desajustes entre pesos y base de sketches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificacion de integridad (igualdad entre tablas derivadas y tablas del bundle) para los rangos medios 2, 4, 8 y 16, no metricas de calidad del modelo.

## Requisitos de hardware

- VRAM del fichero de calibracion: despreciable (2,34 MB en disco; la base `omega` ocupa 36 x 1 x 63 x 128 floats en float32, aproximadamente 1,16 MB).
- VRAM de inferencia: depende del modelo base `granite-4.0-h-micro-base` en BF16, no del fichero de calibracion; no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del modelo base y del rango medio elegido.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete SketchSSM para exportar frames.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El artefacto es un fichero de calibracion especifico de SketchSSM para Granite 4.0 H Micro Base; no se dispone de datos de artefactos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El fichero no contiene pesos: no es un modelo desplegable por si solo y requiere `ibm-granite/granite-4.0-h-micro-base` en la revision `372ede0bc484284e08ce574e773c96cd2b89b367`.
- La base de sketches y las puntuaciones de asignacion dependen de los pesos; usar otra precision o checkpoint exige recalibrar con ese checkpoint.
- La licencia Apache 2.0 del fichero se combina con la licencia del modelo base: es obligatorio cumplir tambien la licencia de `ibm-granite/granite-4.0-h-micro-base` para uso comercial.
- Solo se han verificado los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no figuran como verificados en la model card.
- El repositorio tiene 0 descargas y 0 likes y un tamano de repo de 0.0 GB en la metadata de Hugging Face, lo que sugiere un artefacto recien publicado o poco validado por la comunidad.
- No se proporcionan datos de calidad, sesgos, alucinacion ni idiomas para el modelo base en esta informacion; deben consultarse en la model card de IBM.
- La fecha de creacion indicada (2026-12-31) es posterior a la fecha actual habitual de consulta; conviene verificar la procedencia y la vigencia del artefacto antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-micro-base-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro-base
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion portable: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
