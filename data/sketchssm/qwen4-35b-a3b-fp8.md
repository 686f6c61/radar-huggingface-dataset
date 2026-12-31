# SketchSSM/Qwen4-35B-A3B-FP8

## Resumen

Repositorio de calibración para SketchSSM aplicado a `Qwen/Qwen4-35B-A3B-FP8`, un modelo base de tipo Gated DeltaNet (state-space model híbrido) de 35.000 millones de parámetros con 3.000 millones activos, publicado por Qwen con pesos en FP8. El paquete `calibration.pt` no contiene pesos del modelo: incluye la base de sketch compartida por grupos (`omega`, float32, forma `(30, 16, 78, 128)`) y las puntuaciones de asignación Full-Gram a partir de las cuales se derivan la tabla de rango por cabeza y los frames ordenados para cualquier rango medio solicitado.

La relevancia de esta publicación es operativa: SketchSSM reduce el coste de memoria y cómputo de las capas recurrentes del modelo mediante una aproximación por sketch de bajo rango, y este fichero de 19.779.525 bytes (unos 19,8 MB) permite que vLLM, con su soporte `--sketchssm`, asigne rangos en el momento de carga del modelo sin recalibrar. Está calibrado exclusivamente con los pesos FP8 de la revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e`, por lo que no es portable a otras precisiones o checkpoints.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, tamaño de 0,0 GB y fue creado y actualizado el 31 de diciembre de 2026. Se publica bajo licencia Apache 2.0, autoría de SketchSSM (SNU-ARC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model con Gated DeltaNet (modelo base Qwen4 35B-A3B FP8); este repo contiene solo datos de calibración SketchSSM, no pesos |
| Parametros totales | 35.000 millones (según el nombre del modelo base; no detallado en la información disponible) |
| Parametros activos | 3.000 millones (según el nombre del modelo base, patrón MoE; no detallado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos del modelo base); el fichero de calibración contiene `omega` en float32, forma (30, 16, 78, 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (y la del modelo base, al derivarse de sus pesos) |
| Formato de pesos | `calibration.pt` (torch, cargable con `torch.load(..., weights_only=True)`); no contiene pesos; el modelo base usa safetensors FP8 (no confirmado en la información disponible) |

Detalles adicionales del fichero de calibración:

| Campo | Valor |
|---|---|
| Modelo base | Qwen4 35B-A3B FP8 (Gated DeltaNet) |
| Capas recurrentes | 30 (capas del modelo 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22, 24, 25, 26, 28, 29, 30, 32, 33, 34, 36, 37, 38) |
| Cabezas de estado por capa | 32 |
| Dimensiones K / V | 128 / 128 |
| Grupos de base por capa | 16 |
| Ventana W | 16 |
| Factor de borrado | sí |
| Tope de rango de asignación | 60 |
| Forma de `omega` | float32, (30, 16, 78, 128) |
| Tamano de fichero | 19.779.525 bytes |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 35B-A3B en formato FP8 cuya arquitectura recurrente se basa en Gated DeltaNet, un state-space model con compuertas. Los datos de calibración describen 30 capas recurrentes sobre las 40 capas totales implícitas en los índices (0–38, con huecos en 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39), cada una con 32 cabezas de estado y dimensiones de clave y valor de 128. SketchSSM agrupa las cabezas en 16 grupos de base por capa y aproxima las actualizaciones de estado con una base de sketch compartida, con ventana W=16 y factor de borrado, lo que permite asignar rangos efectivos distintos por cabeza (hasta un tope de 60) y reducir el coste de las capas recurrentes.

La calibración se generó con el pipeline público de SketchSSM (release 0.1.15) y el fichero `collect.yaml` del repositorio, mediante tres pasos: `calibrate` (recolección con los pesos FP8 en la revisión indicada), `package` (empaquetado a `calibration.pt`, que reasigna todos los rangos medios configurados y falla si alguna tabla no coincide con la del bundle) y `manifest`. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO; el proceso aquí documentado es de calibración post-entrenamiento, no de entrenamiento.

Rangos medios verificados (derivan tablas idénticas a las del bundle):

| Rango medio | Cabezas densas | Cabezas con sketch |
|---|---|---|
| 2 | 0 | 960 |
| 4 | 0 | 960 |
| 8 | 0 | 960 |
| 16 | 20 | 940 |

## Capacidades

- No es un modelo generativo: el artefacto publicado es un fichero de calibración (base de sketch y puntuaciones de asignación Full-Gram) sin pesos.
- Habilita la inferencia acelerada del modelo base `Qwen/Qwen4-35B-A3B-FP8` en vLLM con `--sketchssm`, asignando rangos por cabeza al cargar el modelo según el rango medio solicitado.
- Soporta la exportación de frames ordenados mediante el paquete `sketchssm.calibration export` para un rango medio dado.
- Registra el índice de capa del modelo de cada capa recurrente calibrada (30 capas), necesario para alinear la asignación de rangos con la arquitectura.
- Verificación automática de integridad: `manifest.json` incluye el SHA-256 de `calibration.pt` y los resultados de los rangos medios verificados.
- No aplican capacidades de texto, razonamiento, código, visión, tool calling ni multilingüismo, que corresponderían al modelo base y no están documentadas en la información disponible.

## Casos de uso

- Despliegue de Qwen4 35B-A3B FP8 en producción con vLLM: sirviendo con `vllm serve ... --sketchssm SketchSSM/Qwen4-35B-A3B-FP8 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32`, los rangos se asignan en la carga del modelo sin recalibrar, lo que permite reducir el coste de las 30 capas recurrentes con un esfuerzo de integración mínimo.
- Ajuste de la relación calidad/coste en inferencia: eligiendo rangos medios bajos (2, 4, 8) se obtienen 960 cabezas con sketch y 0 densas por modelo; con rango medio 16 aparecen 20 cabezas densas y 940 con sketch, de modo que un equipo puede barrer configuraciones y medir el impacto en calidad y latencia sobre su carga real.
- Exportación offline de frames para pipelines propios: `python -m sketchssm.calibration export --calibration calibration/calibration.pt --mean-rank 8 --out frames.pt` genera los frames ordenados que pueden consumirse fuera de vLLM en un runtime propio de Gated DeltaNet.
- Investigación en compresión de state-space models: el fichero expone las puntuaciones Full-Gram y la base `omega` por capa y grupo, útil para analizar la distribución de importancia entre cabezas y grupos y validar métodos de asignación de rango alternativos.
- Auditoría de reproducibilidad: verificar la integridad del paquete con el SHA-256 de `manifest.json` y comprobar que la reasignación con el pipeline 0.1.15 reproduce las tablas del bundle para los rangos medios 2, 4, 8 y 16.
- Integración en imágenes de contenedor: al ocupar 19,8 MB, el fichero se puede hornear en la imagen de despliegue y montar en el arranque del servidor vLLM, evitando descargas en tiempo de ejecución y recálculos de calibración que costarían horas de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de verificación reportados son de equivalencia numérica del pipeline de calibración para los rangos medios 2, 4, 8 y 16 (cabezas densas 0, 0, 0 y 20; cabezas con sketch 960, 960, 960 y 940).

## Requisitos de hardware

- VRAM del artefacto: prácticamente despreciable; `calibration.pt` ocupa 19.779.525 bytes (unos 18,9 MiB) y se carga en CPU. La base `omega` en float32 con forma (30, 16, 78, 128) ocupa aproximadamente 19,2 MB (30 × 16 × 78 × 128 × 4 bytes).
- VRAM para uso real: la de `Qwen/Qwen4-35B-A3B-FP8` en vLLM, que no está detallada en la información disponible. Con 35.000 millones de parámetros en FP8 el peso rondaría los 35 GB más overhead de activaciones y caché de estado SSM en float32 (`--mamba-ssm-cache-dtype float32`).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo base (35B FP8), cabe esperar que requiera GPU de centro de datos (A100/H100 con 80 GB o similares) y no GPU de consumo, pero no hay dato confirmado en el repositorio.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete Python `sketchssm` (release 0.1.15) para exportar frames. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchSSM/Qwen4-35B-A3B-FP8 (este repo) | Sin pesos; calibración para base de 35B con 3B activos | Datos de calibración para Gated DeltaNet | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales, 3B activos | Gated DeltaNet, pesos FP8 | no disponible | no disponible en esta ficha | Hugging Face, revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e` |
| Otros paquetes de calibración de SSM/Mamba | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada datos de rendimiento de Qwen4 35B-A3B ni de modelos comparables para establecer una comparación de calidad frente a alternativas de distinto tamaño o familia.

## Limitaciones y advertencias

- No es un modelo utilizable por sí solo: `calibration.pt` no contiene pesos, por lo que sin `Qwen/Qwen4-35B-A3B-FP8` no puede realizar inferencia.
- Dependencia estricta del checkpoint: la base y las puntuaciones de asignación dependen de los pesos; el fichero solo es válido para la revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e` en FP8. Para otra precisión (por ejemplo BF16) hay que recalibrar.
- Uso doble de licencias: el fichero se publica bajo Apache 2.0, pero al derivarse de los pesos del modelo base debe cumplirse también la licencia de este; la licencia del base no está confirmada en la información disponible.
- Repositorio sin validación comunitaria: 0 descargas, 0 likes y creado el mismo día de la consulta (31 de diciembre de 2026), lo que implica ausencia de pruebas independientes de funcionamiento en producción.
- Riesgo de alucinación y sesgos: no evaluables en este artefacto; dependerán del modelo base y de si la aproximación por sketch degrada la calidad en rangos medios bajos, aspecto no cuantificado en el repositorio.
- Idiomas y contexto: no disponibles; no hay información sobre límites de contexto ni cobertura lingüística.
- Requiere `--trust-remote-code` en vLLM para el modelo base y un runtime (vLLM o `sketchssm`) que soporte el mecanismo; no hay garantía de compatibilidad con versiones anteriores a la del flujo documentado (SketchSSM 0.1.15).
- Cualquier uso en producción debería validar la reasignación de rangos con el comando `package`, que falla si las tablas derivadas no coinciden con las del bundle.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/Qwen4-35B-A3B-FP8
- Repositorio GitHub de SketchSSM (SNU-ARC): https://github.com/SNU-ARC/SketchSSM
- Guía de calibración (fichero de calibración portable): https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e`)
- Ficheros del repositorio: `calibration.pt` y `manifest.json` (SHA-256 y resultados verificados)
- Configuración de calibración: `collect.yaml` en el repositorio
