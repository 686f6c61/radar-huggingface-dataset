# SketchSSM/Nemotron-3.5-Lightning-30B-A3B-NVFP4

## Resumen

SketchSSM/Nemotron-3.5-Lightning-30B-A3B-NVFP4 no es un modelo completo, sino un fichero de calibración portátil (`calibration.pt`, 6.692.293 bytes) para el modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4, un híbrido Mamba-2/transformer de 30.000 millones de parámetros totales y 300 millones activos (patrón MoE). Lo publica SketchSSM, el repositorio de SNU-ARC que implementa compresión de estados recurrentes mediante sketch incremental, y está asociado a una revisión concreta del checkpoint base (`bee7596271d1495f6992ae224aefde4410e816b8`).

El fichero no contiene pesos: almacena la base de sketches compartida por grupos y las puntuaciones de asignación Full-Gram, a partir de las cuales se derivan las tablas de rango por cabeza y los frames ordenados para cualquier rango medio solicitado. Su relevancia es práctica: permite aplicar reducción de estado en las capas recurrentes de un modelo de 30B sin reentrenar ni recalibrar el checkpoint original, manteniendo la compatibilidad con vLLM mediante el flag `--sketchssm`.

El repo registra 0 descargas y 0 likes en el momento de la consulta, así que se trata de un artefacto técnico reciente y de nicho, no de un modelo listo para uso general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fichero de calibración SketchSSM para un modelo híbrido state-space (Mamba-2) con capas recurrentes y activación dispersa; el modelo base declara 23 capas recurrentes |
| Parametros totales | No disponible en la ficha (el nombre del modelo base indica 30B-A3B: 30B totales, 3B activos) |
| Parametros activos | No disponible en la ficha (el nombre del modelo base indica 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El checkpoint base se distribuye en NVFP4; el fichero de calibración contiene un tensor `omega` en float32 con forma (23, 8, 63, 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (fichero de calibración); rige además la licencia del modelo base |
| Formato de pesos | `calibration.pt` (torch.load con `weights_only=True`); no contiene pesos del modelo |

Parámetros específicos del fichero de calibración:

| Campo | Valor |
|---|---|
| Modelo base | Nemotron 3.5 Lightning 30B-A3B (Mamba-2) |
| Capas recurrentes | 23 (índices 0, 2, 4, 7, 9, 11, 14, 16, 18, 21, 23, 25, 28, 30, 32, 35, 37, 39, 41, 44, 46, 48, 50) |
| Cabezas de estado por capa | 64 |
| Dimensión de clave K / valor V | 128 / 64 |
| Grupos de base por capa | 8 |
| Ventana W | 16 |
| Factor de borrado | no |
| Tope de rango de asignación | 42 |
| Tamaño del fichero | 6.692.293 bytes |
| Revisión del checkpoint base | `bee7596271d1495f6992ae224aefde4410e816b8` |

## Arquitectura y entrenamiento

El artefacto es una calibración de SketchSSM, técnica del repositorio SNU-ARC/SketchSSM que aproxima los estados recurrentes de un modelo state-space mediante una base de sketches compartida por grupos. Para cada capa recurrente (23 en total) se almacena una base `omega` en precisión float32 y las puntuaciones de asignación Full-Gram, que permiten derivar una tabla de rango por cabeza y ordenar los frames para un rango medio objetivo. El modelo subyacente declarado es un Nemotron 3.5 Lightning 30B-A3B con arquitectura Mamba-2 (etiquetada también como `nemotron-h` en los tags del repo).

La calibración se obtuvo con el pipeline público de SketchSSM (release 0.1.15) y el fichero `collect.yaml` incluido en el repositorio, mediante los subcomandos `calibrate`, `package` y `manifest`. El paso `package` reasigna cada rango medio configurado a partir del contenido empaquetado y falla si alguna tabla no coincide con la del bundle. La base y las puntuaciones dependen de los pesos, por lo que el fichero es válido únicamente para el checkpoint NVFP4 en la revisión indicada; para otra precisión o checkpoint hay que recalibrar. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de RLHF/DPO en la documentación disponible.

## Capacidades

- Habilita la compresión de estado recurrente (reducción de rango por cabeza) en las 23 capas recurrentes del modelo base durante la carga en vLLM, sin reentrenamiento.
- Asignación determinista de rangos por cabeza a partir de las puntuaciones Full-Gram, con verificación de consistencia en el empaquetado.
- Exportación de frames para un rango medio arbitrario mediante la CLI de SketchSSM y vLLM.
- Verificación de integridad mediante `manifest.json` con hashes SHA-256.
- No incorpora capacidades de generación de texto, razonamiento, código, visión ni tool calling por sí mismo: todas dependen del modelo base.
- Rangos medios verificados: 2 (0 cabezas densas, 1472 con sketch), 4 (3 densas, 1469), 8 (25 densas, 1447) y 16 (282 densas, 1190); otros rangos se asignan con la misma regla.

## Casos de uso

- Despliegue de Nemotron 3.5 Lightning 30B-A3B en vLLM con compresión de estado: servir el modelo con `--sketchssm` y `--sketchssm-mean-rank` para reducir el coste de memoria y de cómputo de las capas Mamba-2 sin tocar los pesos NVFP4.
- Investigación en eficiencia de modelos state-space: comparar el impacto de distintos rangos medios (2, 4, 8, 16) en calidad y throughput sobre el mismo checkpoint, reutilizando la calibración sin recalibrar.
- Integración en pipelines CI/CD de evaluación: el fichero y el `manifest.json` permiten fijar una calibración concreta y verificar su hash antes de desplegar.
- Reproducibilidad experimental: al estar generado con el pipeline público 0.1.15 y `collect.yaml`, otro grupo puede regenerar el bundle y comparar tablas de asignación.
- Punto de partida para calibrar variantes propias: sustituir el checkpoint y recalibrar con el mismo flujo para obtener el fichero correspondiente a otra cuantización.
- Validación de compatibilidad entre revisiones del checkpoint: comprobar si una nueva revisión del modelo base invalida la base de sketches y las puntuaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación solo reporta la tabla de rangos medios verificados (número de cabezas densas frente a cabezas con sketch para rangos medios 2, 4, 8 y 16) y no incluye métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- El fichero de calibración ocupa 6,69 MB y puede cargarse en CPU; no requiere GPU por sí mismo.
- La inferencia corresponde al modelo base Nemotron 3.5 Lightning 30B-A3B en NVFP4: su huella de VRAM no está indicada en la información disponible, pero un reparto de pesos NVFP4 de 30B totales más cachés de estado Mamba-2 excede lo habitual en GPUs de consumo.
- No se especifican GPUs recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- Despliegue documentado: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`).
- Exportación y análisis de frames: paquete `sketchssm` y descarga del fichero con `hf download`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamaño | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchSSM/Nemotron-3.5-Lightning-30B-A3B-NVFP4 | Calibración SketchSSM | 6,69 MB | Base de sketches y puntuaciones Full-Gram para 23 capas recurrentes | Apache 2.0 (más licencia del modelo base) | Hugging Face, repo público |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | Modelo base (pesos NVFP4) | 30B totales / 3B activos (según nombre) | Pesos del modelo híbrido Mamba-2 | No disponible en la ficha | Hugging Face, checkpoint de NVIDIA |
| Otros ficheros de calibración SketchSSM para otros checkpoints | Calibración SketchSSM | No disponible | Base de sketches y puntuaciones específicas del checkpoint | Apache 2.0 | Repositorio SNU-ARC/SketchSSM |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría, por lo que la comparativa se limita a tipo de artefacto, tamaño y licencia.

## Limitaciones y advertencias

- El fichero no contiene pesos: no es un modelo ejecutable por sí mismo y no puede evaluarse su calidad de forma aislada.
- La calibración es específica del checkpoint NVFP4 en la revisión `bee7596271d1495f6992ae224aefde4410e816b8`; usarla con otra precisión o revisión produce resultados incorrectos y exige recalibrar.
- Se deriva de los pesos del modelo base, por lo que su uso queda sujeto también a la licencia del modelo base, además de Apache 2.0.
- El repo tiene 0 descargas y 0 likes y fue creado el 2026-12-31: no hay evidencia pública de uso en producción ni de validación por terceros.
- No se documentan idiomas soportados, longitud de contexto ni sesgos del modelo base en la información disponible.
- Riesgo de alucinación y sesgos del modelo base: no evaluables a partir de esta ficha.
- Requiere la versión 0.1.15 del pipeline de SketchSSM y soporte `--sketchssm` en vLLM; otras versiones pueden no ser compatibles con el formato del fichero.
- El uso de un rango medio bajo (por ejemplo 2) reduce el número de cabezas densas a 0 y degrada la representación; el impacto real en calidad no está publicado.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración (fichero portátil): https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
