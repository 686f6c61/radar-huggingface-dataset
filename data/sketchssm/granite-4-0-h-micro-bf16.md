# SketchSSM/granite-4.0-h-micro-BF16

## Resumen

`SketchSSM/granite-4.0-h-micro-BF16` no es un modelo de lenguaje en si, sino un fichero de calibracion portable (`calibration.pt`, 2.344.389 bytes) para el modelo `ibm-granite/granite-4.0-h-micro` de IBM, que emplea una arquitectura hibrida basada en Mamba-2 (state-space model). El fichero lo publica el usuario SketchSSM y se deriva del proyecto SketchSSM del SNU-ARC, orientado a reducir el coste de inferencia de las capas recurrentes mediante una base de sketch compartida por grupos y una asignacion de rango por cabeza (Full-Gram allocation scores).

El artefacto contiene exclusivamente la base de sketch `omega` (float32, forma 36 x 1 x 63 x 128), las puntuaciones de asignacion de rango y el indice de capas recurrentes calibradas; no incluye pesos del modelo. Su relevancia practica es que permite desplegar `granite-4.0-h-micro` con vLLM usando `--sketchssm` y un rango medio configurable (2, 4, 8, 16), obteniendo tablas de rango y frames derivados que reducen el numero de cabezas densas frente a las cabezas con sketch.

La calibracion se recolecto con pesos BF16 de la revision `d5f01a3ea75f088947be3aae039f4ad52837dfde`, por lo que la base y las puntuaciones dependen de esos pesos concretos y no son transferibles a otras precisiones o checkpoints sin recalibrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model (Mamba-2) con calibracion SketchSSM; modelo base hibrido Granite 4.0 H Micro |
| Parametros totales | no disponible (el fichero no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos usados para calibrar); el fichero de calibracion es float32 para la base `omega` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta ademas a la licencia del modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); no contiene pesos del modelo |

## Arquitectura y entrenamiento

El modelo subyacente, `ibm-granite/granite-4.0-h-micro`, es un modelo hibrido de tipo Mamba-2 con 36 capas recurrentes identificadas en la calibracion (capas 0-4, 6-14, 16-24, 26-34 y 36-39 del indice del modelo). Cada capa calibrada tiene 64 cabezas de estado, con dimension de clave K = 128 y dimension de valor V = 64, y un unico grupo de base por capa. La ventana W es 16, el factor de borrado esta desactivado y el tope de rango de asignacion es 42.

La calibracion se genero con el pipeline publico del repositorio SketchSSM (release 0.1.15) y el fichero `collect.yaml` del repositorio, mediante los comandos `calibrate`, `package` y `manifest`. El paso `package` reasigna cada rango medio configurado a partir del contenido empaquetado y falla si alguna tabla no coincide con la tabla del bundle, lo que actua como verificacion de integridad. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- El artefacto no ejecuta inferencia por si mismo: habilita la inferencia del modelo base con soporte SketchSSM en vLLM.
- Derivacion de tablas de rango por cabeza y frames ordenados para un rango medio solicitado.
- Asignacion de cabezas densas frente a cabezas con sketch segun el rango medio: con rango medio 2, 0 cabezas densas y 2304 con sketch; con rango medio 4, 6 densas y 2298 con sketch; con rango medio 8, 112 densas y 2192 con sketch; con rango medio 16, 409 densas y 1895 con sketch.
- Exportacion de frames mediante el paquete SketchSSM (`python -m sketchssm.calibration export`).
- Integracion directa con vLLM mediante los parametros `--sketchssm`, `--sketchssm-mean-rank` y `--mamba-ssm-cache-dtype float32`.
- Verificacion de integridad mediante `manifest.json`, que lista el SHA-256 de `calibration.pt` y los resultados de los rangos medios verificados.
- Capacidades del modelo base (generacion de texto, codigo, tool calling, multilingue, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de `granite-4.0-h-micro` con vLLM en modo SketchSSM: servir el modelo base con `vllm serve ibm-granite/granite-4.0-h-micro --sketchssm SketchSSM/granite-4.0-h-micro-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32` para activar la asignacion de rangos al cargar el modelo.
- Ajuste del compromiso precision-coste en produccion: seleccionar un rango medio bajo (2 o 4) cuando se prioriza reducir el numero de cabezas densas (0 o 6 cabezas densas respectivamente) y un rango medio alto (16, con 409 cabezas densas) cuando se prioriza fidelidad respecto al modelo sin sketch.
- Exportacion offline de frames para pipelines propios: descargar `calibration.pt` con `hf download` y ejecutar `python -m sketchssm.calibration export --mean-rank 8 --out frames.pt` para obtener los frames ordenados y usarlos en un runtime personalizado.
- Auditoria de reproducibilidad: usar `manifest.json` y los SHA-256 para verificar que el fichero de calibracion desplegado coincide con el publicado y que las tablas derivadas igualan las del bundle.
- Recalibracion para otros checkpoints: emplear `collect.yaml` y el pipeline publico (`calibrate`, `package`, `manifest`) cuando se cambie de precision (por ejemplo, de BF16 a otra) o de revision del modelo base, ya que la base depende de los pesos.
- Evaluacion comparativa de configuraciones de rango: ejecutar el mismo modelo base con rangos medios 2, 4, 8 y 16 y comparar latencia y calidad para fijar la configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla de resultados proporcionada corresponde a la verificacion de tablas derivadas por rango medio:

| Rango medio | Cabezas densas | Cabezas con sketch |
|---|---|---|
| 2 | 0 | 2304 |
| 4 | 6 | 2298 |
| 8 | 112 | 2192 |
| 16 | 409 | 1895 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende del modelo base `granite-4.0-h-micro` y de su precision, no del fichero de calibracion, que ocupa 2,3 MB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete SketchSSM para exportar frames (`python -m sketchssm.calibration export`).
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el fichero `calibration.pt` ocupa 2.344.389 bytes; el tamano del repositorio figura como 0.0 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no puede usarse de forma autonoma para inferencia sin descargar `ibm-granite/granite-4.0-h-micro`.
- La calibracion esta ligada a los pesos BF16 de la revision `d5f01a3ea75f088947be3aae039f4ad52837dfde`; usar otra precision o checkpoint invalida la base y las puntuaciones y exige recalibrar.
- El fichero debe cargarse con `torch.load(..., weights_only=True)`; cargarlo de otra forma introduce riesgo de ejecucion de codigo no deseado.
- La licencia Apache 2.0 del fichero de calibracion no sustituye a la del modelo base: al derivarse de sus pesos, debe cumplirse tambien la licencia del modelo base.
- El repositorio figura con 0 descargas y 0 likes y sin pipeline declarado, por lo que no hay evidencia publica de uso en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- Los rangos medios distintos de 2, 4, 8 y 16 se asignan con la misma regla, pero no aparecen verificados en la tabla del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-micro-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion portable: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
