# SketchSSM/granite-4.0-h-350m-BF16

## Resumen

SketchSSM/granite-4.0-h-350m-BF16 es un fichero de calibración portable del proyecto SketchSSM (SNU-ARC) para el modelo base ibm-granite/granite-4.0-h-350m, un modelo híbrido de IBM basado en Mamba-2 y transformer con 350 millones de parámetros. No contiene pesos del modelo: incluye la base de sketches compartida por grupo, las puntuaciones de asignación Full-Gram para derivar la tabla de rangos por cabeza y el índice de capas recurrentes calibradas.

El paquete resuelve el problema de la compresión de estados recurrentes en arquitecturas de espacio de estados (SSM): en lugar de almacenar el estado completo de cada cabeza, SketchSSM proyecta el estado sobre una base de dimensión reducida con un rango asignable por cabeza. Esta versión concreta fue calibrada con los pesos BF16 del checkpoint `3b17b717b8f2f5d305b0a92c1491e239aeda19c8` de Granite 4.0 H 350M y cubre 28 capas recurrentes (capas de modelo 0-9, 11, 12, 14, 15, 16, 18-26 y 28-31).

Es relevante porque permite reducir el coste de memoria y de cómputo del estado SSM en inferencia con vLLM (bandera `--sketchssm`) sin reentrenar el modelo, y porque el fichero es reproducible: se genera con el pipeline público de SketchSSM 0.1.15 y se valida contra tablas verificadas para rangos medios de 2, 4, 8 y 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base hibrilo Mamba-2 con capas recurrentes SSM; el fichero es una calibración SketchSSM (state-space-model) |
| Parametros totales | 350M (modelo base Granite 4.0 H 350M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (pesos de calibracion); el fichero no contiene pesos cuantizados |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `calibration.pt` (PyTorch, 792.005 bytes, carga con `torch.load(..., weights_only=True)`); no contiene pesos del modelo |

## Arquitectura y entrenamiento

El calibrado se aplica a las 28 capas recurrentes del modelo base Granite 4.0 H 350M (Mamba-2), con 48 cabezas de estado por capa, dimensión de clave K = 128 y dimensión de valor V = 32. La base de sketches `omega` tiene forma (28, 1, 31, 128) en float32, con un grupo de base por capa, ventana W = 16, sin factor de borrado (erase factor: no) y un tope de rango de asignación de 21.

La recolección de calibración se realizó con los pesos BF16 del checkpoint indicado mediante el pipeline público de SketchSSM (release 0.1.15) y el `collect.yaml` del repositorio: `calibrate`, `package` y `manifest`. El paso `package` reasigna cada rango medio configurado a partir del contenido empaquetado y falla si alguna tabla no coincide con la tabla del bundle. Para los rangos medios verificados, las tablas derivadas y los frames exportados coinciden con los del bundle: rango medio 2 (2 cabezas densas, 1342 cabezas sketch), 4 (35 densas, 1309 sketch), 8 (185 densas, 1159 sketch) y 16 (556 densas, 788 sketch).

## Capacidades

- Compresión de estados SSM en inferencia: reduce el número de cabezas que mantienen estado completo (densas) y aplica proyección sketch al resto, con rango asignado por cabeza.
- Asignación de rangos por rango medio: cualquier rango medio distinto de 2, 4, 8 o 16 se asigna con la misma regla de Full-Gram.
- Exportación de frames para un rango medio concreto mediante la CLI de SketchSSM (`python -m sketchssm.calibration export`).
- Integración con vLLM mediante `--sketchssm` y `--sketchssm-mean-rank`, con caché SSM en float32 (`--mamba-ssm-cache-dtype float32`).
- Verificación de integridad mediante `manifest.json`, que lista el SHA-256 de `calibration.pt` y los resultados de las tablas.
- El fichero no es un modelo generativo: no realiza generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües por sí mismo; esas capacidades pertenecen al modelo base Granite 4.0 H 350M.

## Casos de uso

- Servicio deGranite 4.0 H 350M en vLLM con estado SSM comprimido: lanzar `vllm serve ibm-granite/granite-4.0-h-350m --sketchssm SketchSSM/granite-4.0-h-350m-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32` para servir el modelo con un perfil de memoria de estado reducido (185 cabezas densas y 1159 sketch en rango medio 8).
- Evaluación de compromiso precisión/memoria: barrer rangos medios (2, 4, 8, 16) para medir el impacto de la compresión del estado SSM en calidad y latencia antes de fijar una configuración de producción.
- Despliegue en GPU de gama media o consumer: usar el rango medio 2 (2 cabezas densas, 1342 sketch) para minimizar el estado recurrente cuando la memoria es la restricción principal, manteniendo el modelo base en BF16.
- Investigación sobre compresión de SSM: reproducir la calibración con `collect.yaml` y el pipeline SketchSSM 0.1.15 para validar que `package` reproduce las tablas del bundle y estudiar la asignación Full-Gram por cabeza.
- Integración en pipelines de exportación offline: generar `frames.pt` con `python -m sketchssm.calibration export --mean-rank <r>` y distribuirlos junto con el checkpoint BF16 en entornos sin acceso a la calibración online.
- Auditoría y trazabilidad del artefacto: verificar con `manifest.json` el SHA-256 de `calibration.pt` y la correspondencia de las tablas verificadas en despliegues regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El fichero únicamente documenta tablas de asignación de rangos (cabezas densas frente a sketch por rango medio) y la coincidencia de estas con las del bundle; no incluye métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM para el fichero de calibración: despreciable (792.005 bytes en disco; la base `omega` es float32 de forma (28, 1, 31, 128)).
- VRAM para el modelo base: debe cargarse ibm-granite/granite-4.0-h-350m en BF16 (350M parámetros); el ahorro real depende del estado SSM comprimido y del rango medio elegido. No se proporcionan cifras de VRAM exactas en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base (350M), es apto para GPU consumer, pero el fichero no especifica modelos concretos.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y la CLI del paquete `sketchssm.calibration` para exportar frames. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | SketchSSM/granite-4.0-h-350m-BF16 | ibm-granite/granite-4.0-h-350m (base) | Otros artefactos SketchSSM |
|---|---|---|---|
| Tipo | Fichero de calibración (sin pesos) | Modelo completo (pesos) | Ficheros de calibración por checkpoint |
| Parametros | 350M (referidos al modelo base) | 350M | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (según el repositorio base) | Apache 2.0 (repositorio SketchSSM) |
| Requisito de pesos | Requiere los pesos BF16 del revision `3b17b717b8f2f5d305b0a92c1491e239aeda19c8` | Incluye los pesos | Depende del checkpoint calibrado |
| Uso principal | Compresión de estado SSM en inferencia con vLLM | Inferencia del modelo | Compresión de estado SSM para otros modelos |

No se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El fichero no contiene pesos: no es un modelo autónomo y no puede ejecutarse sin ibm-granite/granite-4.0-h-350m.
- Dependencia de revisión y precisión: la base `omega` y las puntuaciones de asignación dependen de los pesos BF16 del revision `3b17b717b8f2f5d305b0a92c1491e239aeda19c8`; para otra precisión o checkpoint hay que recalibrar.
- Rango medio: los rangos verificados son 2, 4, 8 y 16; otros rangos se asignan con la misma regla, pero no se documenta verificación para ellos.
- Licencia: el fichero se distribuye bajo Apache 2.0, pero al derivarse de los pesos del modelo base debe usarse también bajo la licencia del modelo base.
- El repositorio aparece con 0 descargas, 0 likes y tamaño de repo 0.0 GB en el momento de la consulta; no hay evidencia de adopción ni de benchmarks de calidad.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada; corresponden al modelo base y deben evaluarse con su documentación.
- Soporte de despliegue restringido a vLLM con `--sketchssm` y a la CLI de SketchSSM; no se documentan otros motores.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-350m-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración portable: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
- Ficheros del repositorio: `calibration.pt`, `manifest.json`, `collect.yaml` (en el repo de Hugging Face)
