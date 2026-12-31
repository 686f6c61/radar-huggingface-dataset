# SketchSSM/granite-4.0-h-1b-BF16

## Resumen

SketchSSM/granite-4.0-h-1b-BF16 no es un modelo de lenguaje en sentido estricto, sino un fichero de calibración portable (`calibration.pt`, 2.049.477 bytes) para el modelo base ibm-granite/granite-4.0-h-1b de IBM, una arquitectura híbrida basada en Mamba-2. Lo publica el usuario SketchSSM, vinculado al repositorio SNU-ARC/SketchSSM, y contiene la base de sketches compartida por grupo, las puntuaciones de asignación Full-Gram y el índice de capas recurrentes calibradas; no incluye pesos del modelo.

El fichero permite aplicar la técnica SketchSSM (una forma de compresión de estado en modelos de espacio de estados) a las 36 capas recurrentes del modelo Granite 4.0 H 1B, con 48 cabezas de estado por capa, dimensión de clave K=128, dimensión de valor V=64, ventana W=16 y un tope de rango de asignación de 42. Se usa junto a soporte de SketchSSM en vLLM (`--sketchssm`) o con el paquete `sketchssm` para exportar frames a un rango medio determinado.

Su relevancia es práctica: permite reducir el coste de memoria y cómputo del estado recurrente de un modelo Mamba-2 de 1B parámetros sin reentrenar, siempre que se use exactamente con el checkpoint BF16 de Granite 4.0 H 1B en la revisión indicada. La licencia es Apache 2.0, heredada del repositorio SketchSSM y sujeta además a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibración para modelo base híbrido con capas recurrentes Mamba-2 (Granite 4.0 H 1B); no es un modelo en sí |
| Parametros totales | No disponible (el fichero no contiene pesos; el modelo base es de 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (calibrado con pesos BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta además a la licencia del modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); incluye `omega` en float32 con forma (36, 1, 63, 128) |

## Arquitectura y entrenamiento

El fichero de calibración se generó con el pipeline público del repositorio SketchSSM (release 0.1.15) y el `collect.yaml` del repositorio, usando los pesos BF16 de `ibm-granite/granite-4.0-h-1b` en la revisión `d18cca4c121edb87d022116d281ce212c9136f57`. El proceso consta de tres pasos: `calibrate` (recolección de la base de sketches y puntuaciones de asignación), `package` (empaquetado en `calibration.pt`, con reasignación de todos los rangos medios configurados y verificación de que las tablas coinciden) y `manifest` (generación de `manifest.json` con hashes SHA-256).

Los datos contenidos describen 36 capas recurrentes (capas 0-4, 6-14, 16-24, 26-34 y 36-39 del modelo), 48 cabezas de estado por capa, K=128, V=64, 1 grupo de base por capa, ventana W=16, sin factor de borrado y tope de rango de asignación de 42. La base `omega` tiene forma (36, 1, 63, 128) en float32. Se han verificado los rangos medios 2, 4, 8 y 16, con 1728, 1719, 1642 y 1437 cabezas en modo sketch respectivamente (y 0, 9, 86 y 291 cabezas densas).

## Capacidades

- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo.
- Proporciona la base de sketches y las puntuaciones de asignación necesarias para comprimir el estado recurrente de las capas Mamba-2 del modelo base Granite 4.0 H 1B.
- Permite derivar, para cualquier rango medio, la tabla de rangos por cabeza y los frames ordenados.
- Integración con vLLM mediante las opciones `--sketchssm` y `--sketchssm-mean-rank`, junto con `--mamba-ssm-cache-dtype float32`.
- Exportación de frames mediante el paquete `sketchssm` (`python -m sketchssm.calibration export`).
- Verificación de integridad mediante `manifest.json` con SHA-256.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento propios.

## Casos de uso

- Despliegue de Granite 4.0 H 1B con estado recurrente comprimido en vLLM: servir el modelo con `--sketchssm SketchSSM/granite-4.0-h-1b-BF16 --sketchssm-mean-rank 8` para reducir el coste de memoria del estado Mamba-2 manteniendo la calidad del checkpoint BF16.
- Evaluación de la relación calidad-compresión: comparar los rangos medios 2, 4, 8 y 16 (con 1728, 1719, 1642 y 1437 cabezas en sketch) para elegir el punto de operación adecuado en una tarea concreta.
- Exportación offline de frames: generar `frames.pt` para un rango medio concreto y cargarlo en un pipeline propio que no use vLLM, por ejemplo un servidor de inferencia basado en PyTorch.
- Investigación en modelos de espacio de estados: reproducir el pipeline de calibración (`calibrate`, `package`, `manifest`) con `collect.yaml` para estudiar la asignación Full-Gram por cabeza en arquitecturas Mamba-2.
- Integración en pipelines de CI: validar la integridad de la calibración con `manifest.json` y los SHA-256 antes de desplegar el modelo en producción.
- Benchmarking de inferencia con estado comprimido: medir latencia y throughput de Granite 4.0 H 1B con distintos rangos medios en hardware consumer o de datacenter para dimensionar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye las tablas de rangos medios verificados (cabezas densas y cabezas en sketch para rangos 2, 4, 8 y 16), que son datos de asignación, no métricas de calidad o rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Granite 4.0 H 1B (1B parámetros) y del rango medio elegido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` para exportar frames.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchSSM/granite-4.0-h-1b-BF16 | Fichero de calibración SketchSSM para Granite 4.0 H 1B | No aplica (2.049.477 bytes) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| ibm-granite/granite-4.0-h-1b | Modelo base híbrido Mamba-2, 1B | 1B | No disponible | No disponible en la información proporcionada | Hugging Face |
| SNU-ARC/SketchSSM (repositorio) | Código y pipeline de calibración | No aplica | No aplica | Apache 2.0 | GitHub |

No se dispone de información sobre otros ficheros de calibración SketchSSM comparables en la información proporcionada.

## Limitaciones y advertencias

- El fichero no contiene pesos del modelo: no puede usarse de forma autónoma para inferencia.
- La base de sketches y las puntuaciones de asignación dependen de los pesos: debe usarse exactamente con `ibm-granite/granite-4.0-h-1b` en la revisión `d18cca4c121edb87d022116d281ce212c9136f57` y en precisión BF16; para otro checkpoint o precisión hay que recalibrar.
- Solo se han verificado los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no constan como verificados.
- La licencia Apache 2.0 del fichero está sujeta además a la licencia del modelo base, que no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB pese a que el fichero ocupa 2.049.477 bytes; conviene verificar la integridad con `manifest.json`.
- No hay información sobre sesgos, alucinación, idiomas ni contexto, ya que el fichero no es un modelo de lenguaje.
- La fecha de creación indicada (2026-12-31) es futura respecto a la información habitual de Hugging Face; conviene comprobar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-1b-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
