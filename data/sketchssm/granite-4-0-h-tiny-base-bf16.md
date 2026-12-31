# SketchSSM/granite-4.0-h-tiny-base-BF16

## Resumen

`SketchSSM/granite-4.0-h-tiny-base-BF16` no es un modelo de lenguaje en sentido estricto, sino un fichero de calibración portable (`calibration.pt`, 2.049.477 bytes) para el modelo base `ibm-granite/granite-4.0-h-tiny-base` de IBM, una arquitectura híbrida con capas recurrentes Mamba-2. Lo publica el usuario SketchSSM, vinculado al repositorio SNU-ARC/SketchSSM, y su propósito es habilitar la compresión SketchSSM (una técnica de reducción de rango por cabeza de estado en capas SSM) sobre ese checkpoint concreto en precisión BF16.

El fichero contiene la base de sketch compartida por grupo y las puntuaciones de asignación Full-Gram a partir de las cuales se derivan la tabla de rangos por cabeza y los frames ordenados para cualquier rango medio solicitado, además del índice de capa de cada capa recurrente calibrada. No contiene pesos del modelo. Su relevancia es práctica: permite desplegar Granite 4.0 H Tiny Base con vLLM usando `--sketchssm` y reducir el coste de memoria y cómputo de las capas Mamba-2 sin recalibrar.

La calibración se realizó con los pesos BF16 del checkpoint en la revisión `f95c8e83b06c12f877486f18d2e2d109ab252bd0`, por lo que el fichero solo es válido con esa revisión y precisión. La licencia es Apache 2.0, heredada del repositorio SketchSSM y sujeta además a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model híbrido (Mamba-2) del modelo base Granite 4.0 H Tiny Base; el fichero es un artefacto de calibración SketchSSM |
| Parametros totales | no disponible (el fichero de calibración no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (calibrado con pesos BF16); no se documentan otras precisiones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta también a la licencia del modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); no contiene pesos del modelo |

Parámetros específicos del fichero de calibración:

| Campo | Valor |
|---|---|
| Modelo base | Granite 4.0 H Tiny Base (Mamba-2) |
| Capas recurrentes calibradas | 36 (capas 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26, 27, 28, 29, 30, 31, 32, 33, 34, 36, 37, 38, 39) |
| Cabezas de estado por capa | 48 |
| Dimensión de clave K / valor V | 128 / 64 |
| Grupos de base por capa | 1 |
| Ventana W | 16 |
| Factor de borrado | no |
| Límite de rango de asignación | 42 |
| Base `omega` | float32, forma (36, 1, 63, 128) |
| Tamaño del fichero | 2.049.477 bytes |
| Revisión del checkpoint calibrado | `f95c8e83b06c12f877486f18d2e2d109ab252bd0` |
| Versión de SketchSSM usada | release 0.1.15 |

## Arquitectura y entrenamiento

El modelo subyacente, Granite 4.0 H Tiny Base, emplea una arquitectura híbrida con capas recurrentes Mamba-2 (state-space model) intercaladas con capas de atención; el fichero de calibración identifica 36 capas recurrentes sobre un total de 40 capas de modelo (las capas 5, 15, 25 y 35 no aparecen en la lista de capas recurrentes). Cada capa recurrente tiene 48 cabezas de estado con dimensión de clave K = 128 y dimensión de valor V = 64.

SketchSSM aplica una base de sketch compartida por grupo (un grupo por capa) y una asignación de rango por cabeza derivada de puntuaciones Full-Gram, con ventana W = 16 y sin factor de borrado. La base `omega` se almacena en float32 con forma (36, 1, 63, 128). Para un rango medio dado se derivan la tabla de rangos por cabeza y los frames ordenados; el pipeline de empaquetado reasigna cada rango medio configurado y falla si la tabla resultante no coincide con la del bundle, lo que actúa como verificación de integridad. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO en la información disponible.

## Capacidades

- El fichero no es un modelo generativo: no genera texto, código ni realiza razonamiento por sí mismo.
- Habilita la compresión SketchSSM de las capas Mamba-2 del modelo base, reduciendo el rango efectivo por cabeza de estado según el rango medio solicitado.
- Exportación de frames para un rango medio arbitrario mediante el paquete SketchSSM (`python -m sketchssm.calibration export`).
- Integración con vLLM mediante el flag `--sketchssm` y `--sketchssm-mean-rank`, con caché SSM en float32 (`--mamba-ssm-cache-dtype float32`).
- Verificación de integridad mediante `manifest.json`, que lista el SHA-256 de `calibration.pt` y los resultados de reasignación.
- Rangos medios verificados: rango 2 y 4 (0 cabezas densas, 1728 cabezas con sketch), rango 8 (17 densas, 1711 con sketch) y rango 16 (284 densas, 1444 con sketch).
- No se documentan capacidades de tool calling, agentes, multilingüismo ni visión en el artefacto.

## Casos de uso

- Despliegue de Granite 4.0 H Tiny Base con vLLM en modo SketchSSM: servir el modelo base con `vllm serve ibm-granite/granite-4.0-h-tiny-base --sketchssm SketchSSM/granite-4.0-h-tiny-base-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32` para reducir el coste de las capas recurrentes sin recalibrar.
- Investigación en compresión de SSM: usar el fichero como punto de partida reproducible para estudiar el efecto del rango medio (2, 4, 8, 16) en la calidad del modelo base.
- Exportación de frames para pipelines propios: descargar `calibration.pt` y ejecutar `python -m sketchssm.calibration export --mean-rank N` para obtener frames que integrar en un runtime personalizado.
- Validación de integridad en CI: comprobar el SHA-256 de `calibration.pt` contra `manifest.json` antes de desplegar, evitando usar calibraciones corruptas o de otra revisión.
- Reproducción del pipeline de calibración: ejecutar `sketchssm.calibration calibrate`, `package` y `manifest` con `collect.yaml` del repositorio para regenerar el artefacto y comparar resultados.
- Evaluación comparativa de rangos: desplegar el modelo con distintos `--sketchssm-mean-rank` y medir latencia, memoria y calidad para elegir el compromiso adecuado en producción.
- Base para calibraciones derivadas: servir como referencia para calibrar otras precisiones o checkpoints del mismo modelo (por ejemplo, cuantizaciones), ya que la base y las puntuaciones dependen de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta la verificación de que, para los rangos medios 2, 4, 8 y 16, las tablas derivadas coinciden con las del bundle y los frames exportados coinciden con los del camino de exportación del bundle.

| Rango medio | Cabezas densas | Cabezas con sketch |
|---|---|---|
| 2 | 0 | 1728 |
| 4 | 0 | 1728 |
| 8 | 17 | 1711 |
| 16 | 284 | 1444 |

## Requisitos de hardware

- VRAM para el fichero de calibración: insignificante (2.049.477 bytes, aproximadamente 2 MB).
- VRAM para el modelo base: no disponible en la información proporcionada; depende del checkpoint Granite 4.0 H Tiny Base y de su precisión (BF16 en la calibración).
- GPU recomendadas: no disponible. El despliegue documentado es con vLLM y `--mamba-ssm-cache-dtype float32`, lo que requiere una GPU compatible con vLLM y kernels Mamba-2.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`), y el paquete SketchSSM para exportar frames. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El artefacto es un fichero de calibración específico para un checkpoint concreto de Granite 4.0 H Tiny Base y no existen alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias

- El fichero no contiene pesos: no puede usarse de forma autónoma para inferencia; requiere el checkpoint `ibm-granite/granite-4.0-h-tiny-base` en la revisión `f95c8e83b06c12f877486f18d2e2d109ab252bd0`.
- La calibración depende de los pesos: usar otra precisión o checkpoint invalida la base y las puntuaciones; hay que recalibrar con ese checkpoint.
- Solo se han verificado los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no están verificados en el manifiesto.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es 0.0 GB, lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- La licencia Apache 2.0 del fichero está sujeta además a la licencia del modelo base; verificar las condiciones de uso comercial del checkpoint de IBM antes de desplegar.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma o contexto del modelo base en la información disponible.
- El campo `pipeline` y los idiomas no están disponibles en la ficha de Hugging Face.
- El despliegue con vLLM requiere soporte SketchSSM y caché SSM en float32, lo que puede aumentar el consumo de memoria frente a otras configuraciones.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-tiny-base-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny-base
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración portable: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
