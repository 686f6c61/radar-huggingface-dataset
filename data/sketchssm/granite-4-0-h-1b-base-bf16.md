# SketchSSM/granite-4.0-h-1b-base-BF16

## Resumen

`SketchSSM/granite-4.0-h-1b-base-BF16` no es un modelo de lenguaje en si, sino un fichero de calibracion portable (`calibration.pt`) para el modelo base `ibm-granite/granite-4.0-h-1b-base` de IBM, una arquitectura hibrida Mamba-2 de 1.000 millones de parametros. Lo publica el usuario SketchSSM y deriva del repositorio de investigacion SketchSSM (SNU-ARC), que implementa una tecnica de compresion de estado recurrente mediante bases de sketch compartidas por grupo y asignacion de rango por cabeza (Full-Gram allocation).

El fichero contiene la base de sketch (`omega`, float32, forma 36x1x63x128), las puntuaciones de asignacion de rango y el indice de capas recurrentes calibradas (36 capas de las 40 totales), pero no contiene pesos del modelo. Su proposito es habilitar la inferencia con rangos reducidos por cabeza en vLLM (flag `--sketchssm`) o mediante el paquete `sketchssm`, reduciendo el coste de memoria y computo del estado SSM sin recalibrar en cada despliegue.

Es relevante porque permite aplicar compresion selectiva a un modelo hibrido Mamba-2 de tamano pequeno (1B) con licencia Apache 2.0, un nicho donde las alternativas de compresion de estado recurrente son escasas. El fichero ocupa 2.049.477 bytes (aproximadamente 2 MB) y esta calibrado especificamente con los pesos BF16 en la revision `8d34631309affca6f6f8350684ddcb8994b0dc31`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 (state-space model) con capas recurrentes y atencion; 36 capas recurrentes de 40 |
| Parametros totales | 1B (modelo base Granite 4.0 H 1B Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (calibracion recogida con pesos BF16); el fichero de calibracion es float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (fichero de calibracion y modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, `torch.load(..., weights_only=True)`); no contiene pesos del modelo |

Parametros especificos de la calibracion:

| Campo | Valor |
|---|---|
| Cabezas de estado por capa | 48 |
| Dimension de clave K / valor V | 128 / 64 |
| Grupos de base por capa | 1 |
| Ventana W | 16 |
| Factor de borrado | no |
| Limite de rango de asignacion | 42 |
| Base `omega` | float32, forma (36, 1, 63, 128) |
| Tamano de fichero | 2.049.477 bytes |

## Arquitectura y entrenamiento

El modelo base `granite-4.0-h-1b-base` emplea una arquitectura hibrida que combina capas recurrentes Mamba-2 (state-space model) con capas de atencion. Segun la calibracion, 36 de las 40 capas del modelo son recurrentes (indices 0-4, 6-14, 16-24, 26-34 y 36-39), cada una con 48 cabezas de estado y dimensiones K=128 / V=64. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de SketchSSM consiste en comprimir el estado recurrente de cada cabeza mediante una base de sketch compartida por grupo (aqui, un grupo por capa) y asignar rangos por cabeza segun puntuaciones Full-Gram. La calibracion se genero con el pipeline publico de SketchSSM (release 0.1.15) y el fichero `collect.yaml` del repositorio, mediante los comandos `calibrate`, `package` y `manifest`. El paso `package` reasigna cada rango medio configurado y falla si alguna tabla no coincide con la del bundle, lo que garantiza consistencia. Se han verificado los rangos medios 2, 4, 8 y 16, con 1728, 1720, 1662 y 1448 cabezas en modo sketch respectivamente (y 0, 8, 66 y 280 cabezas densas).

## Capacidades

- El fichero no ejecuta inferencia por si mismo; habilita la compresion de estado recurrente del modelo base Granite 4.0 H 1B Base.
- Generacion de texto y razonamiento: heredadas del modelo base (no detalladas en la informacion proporcionada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: exportacion de frames por rango medio y carga en vLLM con `--sketchssm` y `--mamba-ssm-cache-dtype float32`.

## Casos de uso

- Despliegue de Granite 4.0 H 1B Base con estado SSM comprimido en vLLM: se sirve el modelo con `vllm serve ibm-granite/granite-4.0-h-1b-base --sketchssm SketchSSM/granite-4.0-h-1b-base-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32`, reduciendo el estado recurrente almacenado por cabeza (1662 cabezas en modo sketch frente a 66 densas para rango medio 8).
- Inferencia en entornos con VRAM limitada: al comprimir el estado recurrente, el modelo 1B puede ejecutarse en GPUs consumer con menor huella de cache SSM, aunque no se han publicado cifras concretas de VRAM en la informacion disponible.
- Experimentacion academica en compresion de state-space models: el fichero permite reproducir los rangos verificados (2, 4, 8, 16) y comparar la calidad del modelo base con distintos niveles de compresion.
- Integracion en pipelines de evaluacion de modelos hibridos: exportando frames con `python -m sketchssm.calibration export --mean-rank N` se pueden generar variantes del modelo para benchmarks controlados.
- Servicio de generacion de texto en produccion con requisitos de latencia ajustados: al reducir el estado recurrente, se disminuye el coste de memoria por secuencia en despliegues multi-usuario.
- Calibracion de otros checkpoints: el pipeline documentado (`calibrate`, `package`, `manifest`) sirve como referencia para calibrar variantes del modelo en otras precisiones, aunque este fichero concreto solo es valido para los pesos BF16 en la revision indicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 1B parametros; en BF16 los pesos ocupan aproximadamente 2 GB, pero no se detallan requisitos de cache SSM ni de atencion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` para exportar frames.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada. Como referencia estructural, el modelo base Granite 4.0 H 1B Base (1B parametros, licencia Apache 2.0) puede compararse con otros modelos de 1B como Llama 3.2 1B o Qwen2.5 1.5B, pero no se han proporcionado cifras de parametros, contexto, rendimiento ni disponibilidad de esas alternativas en esta busqueda, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Granite 4.0 H 1B Base + SketchSSM | 1B | no disponible | Apache 2.0 | Hibrido Mamba-2; calibracion de compresion de estado |
| Alternativas 1B (Llama 3.2 1B, Qwen2.5 1.5B) | no disponible | no disponible | no disponible | Datos no proporcionados en esta busqueda |

## Limitaciones y advertencias

- El fichero `calibration.pt` no contiene pesos del modelo: no es utilizable de forma autonoma sin descargar `ibm-granite/granite-4.0-h-1b-base`.
- La calibracion depende de los pesos: solo es valida para la revision `8d34631309affca6f6f8350684ddcb8994b0dc31` en BF16. Para otra precision o checkpoint debe recalibrarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El pipeline de SketchSSM se encuentra en release 0.1.15; cambios de version pueden afectar la compatibilidad del formato.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- Licencia Apache 2.0 para el fichero de calibracion, pero al derivar de los pesos del modelo base debe cumplirse tambien la licencia de este (Apache 2.0 segun la informacion disponible).
- Para produccion, verificar la compatibilidad de la version de vLLM con el flag `--sketchssm` y el tipo de cache `float32`, ya que no se documentan requisitos minimos de version.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-1b-base-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
