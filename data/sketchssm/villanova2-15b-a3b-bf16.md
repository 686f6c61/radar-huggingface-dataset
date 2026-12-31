# SketchSSM/Villanova2-15B-A3B-BF16

## Resumen

SketchSSM/Villanova2-15B-A3B-BF16 es un fichero de calibración portable de SketchSSM para el modelo base VillanovaAI/Villanova2-15B-A3B, un modelo de 15B de parámetros totales y 3B activos con arquitectura Gated DeltaNet, una family de modelos de espacio de estados (SSM). Lo publica el usuario SketchSSM, vinculado al repositorio SNU-ARC/SketchSSM, bajo licencia Apache 2.0.

El artefacto no contiene pesos del modelo: contiene la base de sketches compartida por grupo, las puntuaciones de asignación Full-Gram de las que se derivan la tabla de rangos por cabeza y los frames ordenados para cualquier rango medio, además del índice de capa de cada capa recurrente calibrada. Resuelve el problema de comprimir el estado recurrente de las 21 capas Gated DeltaNet del modelo base con una asignación de rango por cabeza, sin necesidad de recalibrar en cada despliegue.

Es relevante porque habilita el soporte de SketchSSM en vLLM (flag `--sketchssm`) y el export de frames con el paquete `sketchssm`, permitiendo servir el modelo base con estado recurrente comprimido. La calibración se recogió con pesos BF16 de la revisión `506434ce573c46b0c881ad8b4b89392866be03ec` del modelo base, por lo que está ligada a esos pesos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet (state-space-model) sobre el modelo base; fichero de calibración SketchSSM, no contiene pesos |
| Parametros totales | 15B (modelo base Villanova2-15B-A3B); el fichero de calibración no tiene parámetros de modelo |
| Parametros activos | 3B (modelo base, segun el sufijo A3B del ID) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | calibración recogida con pesos BF16; no se documentan otros tipos |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (fichero de calibración); sujeto además a la licencia del modelo base |
| Formato de pesos | `calibration.pt` (PyTorch, `torch.load(..., weights_only=True)`); sin pesos; `omega` en float32 con forma (21, 16, 78, 128) |

## Arquitectura y entrenamiento

El modelo base emplea Gated DeltaNet, un SSM recurrente con 21 capas recurrentes (capas 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22, 24, 25 y 26), 32 cabezas de estado por capa y dimensiones de clave K = 128 y de valor V = 128. El fichero de calibración organiza la base en 16 grupos por capa, con ventana W = 16, factor de borrado (erase factor) activado y tope de rango de asignación de 60.

La calibración se generó con el pipeline público de SketchSSM (release 0.1.15) y el `collect.yaml` del repositorio: `calibrate`, `package` y `manifest`. El paso `package` reasigna cada rango medio configurado a partir del contenido empaquetado y falla si alguna tabla no coincide con la del bundle. El fichero incluye `manifest.json` con el SHA-256 de `calibration.pt` y los resultados verificados. No se documentan datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- El fichero de calibración no genera texto por sí mismo: habilita la compresión de estado recurrente de las 21 capas Gated DeltaNet del modelo base.
- Derivación de la tabla de rangos por cabeza y de los frames ordenados para cualquier rango medio a partir de la base de sketches y las puntuaciones Full-Gram.
- Asignación de rangos verificada para los rangos medios 2, 4, 8 y 16: para rango 2 y 4, 0 cabezas densas y 672 en sketch; para rango 8, 2 densas y 670 en sketch; para rango 16, 42 densas y 630 en sketch.
- Integración con vLLM mediante `--sketchssm` y `--sketchssm-mean-rank`, con caché SSM en `float32` (`--mamba-ssm-cache-dtype float32`).
- Export de frames con `python -m sketchssm.calibration export`.
- Capacidades de generación de texto, razonamiento, código o visión del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue del modelo base con estado recurrente comprimido en vLLM: servir `VillanovaAI/Villanova2-15B-A3B` con `--sketchssm SketchSSM/Villanova2-15B-A3B-BF16 --sketchssm-mean-rank 8` para reducir el coste de memoria y cómputo del estado SSM manteniendo la asignación de rango por cabeza.
- Export de frames para un rango medio concreto en pipelines propios: usar `sketchssm.calibration export` para generar `frames.pt` y cargarlos en un motor de inferencia personalizado sin recalibrar.
- Investigación en compresión de modelos lineales/SSM: comparar calidades de salida entre rangos medios 2, 4, 8 y 16 para caracterizar el compromiso entre compresión y fidelidad.
- Validación reproducible: usar `manifest.json` con el SHA-256 de `calibration.pt` y las tablas verificadas para auditar que el despliegue usa la calibración correcta.
- Integración en CI/CD de despliegues: descargar la calibración con `hf download` y verificar checksum antes de arrancar el servidor vLLM.
- Entrenamiento o ajuste posterior sobre el modelo base: reutilizar la calibración como referencia de asignación de rangos al comparar checkpoints derivados de la misma revisión de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del fichero de calibración: despreciable; el fichero ocupa 13.846.725 bytes (aproximadamente 13,2 MiB).
- VRAM para el modelo base Villanova2-15B-A3B: no disponible en la información proporcionada (15B totales, 3B activos, pesos BF16).
- GPU recomendadas: no disponibles; el fichero de calibración no impone requisitos de GPU, pero su uso con vLLM depende del modelo base.
- Cabe en GPU consumer: no disponible para el modelo base; la calibración no requiere GPU.
- Opciones de despliegue: vLLM con soporte SketchSSM (`vllm serve ... --sketchssm ... --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` para export de frames.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Tipo de artefacto |
|---|---|---|---|---|
| SketchSSM/Villanova2-15B-A3B-BF16 | 15B / 3B (base) | no disponible | Apache 2.0 (+ licencia base) | Calibración SketchSSM, sin pesos |
| VillanovaAI/Villanova2-15B-A3B | 15B / 3B | no disponible | no disponible en la información | Modelo base Gated DeltaNet |
| Otros calibraciones SketchSSM | no disponible | no disponible | Apache 2.0 (repositorio) | Calibración SketchSSM |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El fichero no contiene pesos del modelo: no es utilizable por sí mismo para inferencia.
- La calibración está ligada a los pesos BF16 de la revisión `506434ce573c46b0c881ad8b4b89392866be03ec` del modelo base; para otra precisión o checkpoint hay que recalibrar.
- El uso del fichero está sujeto, además de a Apache 2.0, a la licencia del modelo base.
- Los datos de idiomas, contexto, sesgos y alucinación del modelo base no están disponibles en la información proporcionada.
- El repositorio figura con tamaño 0.0 GB y 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado.
- No se han publicado benchmarks ni métricas de calidad de la compresión.
- No se documentan restricciones de uso comercial específicas más allá de las licencias citadas.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/Villanova2-15B-A3B-BF16
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
