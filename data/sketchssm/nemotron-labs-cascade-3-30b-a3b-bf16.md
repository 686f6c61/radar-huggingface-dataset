# SketchSSM/Nemotron-Labs-Cascade-3-30B-A3B-BF16

## Resumen

SketchSSM/Nemotron-Labs-Cascade-3-30B-A3B-BF16 es un repositorio de calibración publicado por el usuario SketchSSM (vinculado al proyecto SketchSSM de SNU-ARC) para el modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA. No contiene pesos de modelo: es un fichero `calibration.pt` de 6.692.293 bytes que almacena la base de sketches compartida por grupo (campo `omega`, float32, forma 23x8x63x128), las puntuaciones de asignación Full-Gram y el índice de capas recurrentes calibradas del modelo base. Su función es habilitar la compresión de rango por cabeza en las capas Mamba-2 del modelo base cuando se sirve con soporte SketchSSM en vLLM.

La relevancia es práctica: el modelo base, de tipo híbrido Nemotron-H con 30B de parámetros totales y 3B activos (arquitectura Mixture-of-Experts con capas recurrentes Mamba-2), puede reducir el coste de sus estados recurrentes aplicando una base de proyección de bajo rango por cabeza, y este fichero aporta la calibración necesaria para derivar las tablas de rango y los frames ordenados para un rango medio objetivo (por ejemplo, 8). Está calibrado específicamente sobre los pesos BF16 del checkpoint `382ac0c7`, de modo que su validez depende de ese checkpoint y esa precisión.

Al tratarse de un artefacto auxiliar y no de un modelo autónomo, muchas especificaciones típicas (contexto, idiomas, cuantización) no aplican o no están disponibles en la información proporcionada. La licencia es Apache 2.0, igual que el repositorio SketchSSM, con la advertencia de que al derivarse de los pesos del modelo base debe usarse también bajo la licencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base híbrido tipo Nemotron-H con capas recurrentes Mamba-2 (state-space model); el repositorio es un fichero de calibración, no un modelo |
| Parámetros totales | 30B en el modelo base (30B-A3B); el fichero de calibración no contiene pesos |
| Parámetros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos del modelo base usados para calibrar); el artefacto es float32 en la base `omega` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: `calibration.pt` (PyTorch checkpoint cargable con `torch.load(..., weights_only=True)`); el modelo base usa safetensors/checkpoint estándar, no especificado |

Datos específicos del fichero de calibración:

| Campo | Valor |
|---|---|
| Capas recurrentes | 23 (capas 0, 2, 4, 7, 9, 11, 14, 16, 18, 21, 23, 25, 28, 30, 32, 35, 37, 39, 41, 44, 46, 48, 50) |
| Cabezas de estado por capa | 64 |
| Dimensión K / V | 128 / 64 |
| Grupos de base por capa | 8 |
| Ventana W | 16 |
| Factor erase | no |
| Tope de rango de asignación | 42 |
| Forma de `omega` | (23, 8, 63, 128), float32 |
| Tamaño de fichero | 6.692.293 bytes |

## Arquitectura y entrenamiento

El modelo base, nvidia/Nemotron-Labs-Cascade-3-30B-A3B, es un modelo híbrido de la familia Nemotron-H: combina capas de atención/MLP con capas recurrentes Mamba-2 (state-space model) y un diseño Mixture-of-Experts con 30B parámetros totales y 3B activos. El fichero de este repositorio no entrena un modelo nuevo, sino que calibra las 23 capas recurrentes del modelo base (identificadas por índice de capa) para el método SketchSSM, que aproxima las matrices de estado mediante una base de sketches compartida por grupo y asigna rangos por cabeza según puntuaciones Full-Gram.

La calibración se produjo con el pipeline público del repositorio SketchSSM (release 0.1.15) y el `collect.yaml` de este mismo repositorio, mediante los comandos `sketchssm.calibration calibrate`, `package` y `manifest`. Se usaron los pesos BF16 del checkpoint `382ac0c782af4bf77e1648df08cbfd219b99dcf1`; la base y las puntuaciones dependen de los pesos, por lo que el fichero no es transferible a otras precisiones sin recalibrar. Para rangos medios de 2, 4, 8 y 16 se verifican tablas concretas: por ejemplo, con rango medio 8 se obtienen 42 cabezas densas y 1430 cabezas sketch, y con rango medio 16, 285 densas y 1187 sketch. No hay información sobre datos de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- El artefacto en sí no genera texto ni razona: es una calibración portátil para comprimir los estados recurrentes Mamba-2 del modelo base.
- Permite derivar tablas de rango por cabeza y frames ordenados para cualquier rango medio solicitado, con verificación frente a la tabla del bundle.
- Habilita el uso de SketchSSM en el servidor vLLM mediante `--sketchssm` y `--sketchssm-mean-rank`.
- Compatible con el paquete SketchSSM para exportar frames (`python -m sketchssm.calibration export`).
- Registra el índice de capa de cada capa recurrente calibrada (23 capas).
- No dispone de capacidades propias de tool calling, agentes, visión, audio o multilingüismo; dichas capacidades, si existen, corresponden al modelo base, del que no se aportan datos en esta información.

## Casos de uso

- Servicio de inferencia eficiente del modelo base con vLLM: arrancar `vllm serve nvidia/Nemotron-Labs-Cascade-3-30B-A3B --sketchssm SketchSSM/Nemotron-Labs-Cascade-3-30B-A3B-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32` para reducir el tamaño de los estados recurrentes Mamba-2 con la calibración exacta del checkpoint.
- Optimización de memoria en despliegues con estado SSM: usar el rango medio 2 o 4 para escenarios donde el cuello de botella es la caché de estados (1472 o 1461 cabezas sketch, respectivamente) y el presupuesto de VRAM es ajustado.
- Despliegues de mayor fidelidad: seleccionar rango medio 16 (285 cabezas densas y 1187 sketch) cuando se prioriza preservar capacidad del modelo frente a la compresión máxima.
- Integración en pipelines de investigación sobre SSM: exportar frames con `sketchssm.calibration export` para analizar el efecto del rango por cabeza en capas recurrentes concretas.
- Evaluación reproducible del método SketchSSM: el `manifest.json` incluye SHA-256 y resultados verificados, útil para auditorías de calidad de compresión en publicaciones o informes técnicos.
- Reproducción de la calibración: reejecutar `calibrate`, `package` y `manifest` con `collect.yaml` para generar una nueva calibración cuando cambie el checkpoint o la precisión (por ejemplo, al pasar a FP8 o a una revisión distinta del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos verificados son de asignación de rangos:

| Rango medio | Cabezas densas | Cabezas sketch |
|---|---|---|
| 2 | 0 | 1472 |
| 4 | 11 | 1461 |
| 8 | 42 | 1430 |
| 16 | 285 | 1187 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base (30B-A3B) y de la cuantización elegida, no del fichero de calibración (6,4 MB).
- GPU recomendadas para el modelo base: no disponible en la información proporcionada.
- Ajuste en GPU de consumo: no disponible; el modelo base de 30B totales/3B activos suele requerir al menos una GPU de gama alta, pero no se aportan cifras.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`), y el paquete SketchSSM 0.1.15 para exportar frames; otros backends no están documentados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada identifica como único modelo relacionado el base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, y no hay datos de otros modelos comparables ni de sus métricas.

## Limitaciones y advertencias

- El fichero no contiene pesos: no es un modelo ejecutable por sí mismo, requiere el checkpoint BF16 `382ac0c782af4bf77e1648df08cbfd219b99dcf1` de nvidia/Nemotron-Labs-Cascade-3-30B-A3B.
- La calibración depende de los pesos y de la precisión: si se cambia el checkpoint o se sirve en otra precisión, hay que recalibrar; usarlo con otros pesos invalida las tablas.
- Licencia Apache 2.0 para el fichero, pero al derivarse de los pesos del modelo base debe cumplirse también la licencia del modelo base; revisar sus términos antes de uso comercial.
- Solo están verificados explícitamente los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no se confirman como verificados.
- No hay información sobre sesgos, alucinación, idiomas o contexto, ya que se trata de un artefacto de calibración y no de un modelo generativo.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, sin que ello indique calidad; es un artefacto recién subido.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/Nemotron-Labs-Cascade-3-30B-A3B-BF16
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
