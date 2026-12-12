# StructBench/deforming-plate

## Resumen

StructBench/deforming-plate es un checkpoint de referencia publicado dentro del benchmark StructBench, una suite de verificación y validación para modelos sustitutos (surrogate models) aprendidos que predicen respuesta estructural. No es un modelo de lenguaje: es un modelo neuronal entrenado para simular la deformación de una placa bajo carga, es decir, un emulador de simulador de elementos finitos. Lo desarrolla Qilin Li y se distribuye con licencia Apache-2.0 junto al código del benchmark en su versión v0.4.0 (ADR-0074, cláusula 8).

El repositorio contiene un único checkpoint registrado de la familia MGN (MeshGraphNet), con esquema autorregresivo, entrenado en un run identificado por el commit `eb39994` con fecha 2026-08-17. El artefacto principal es `model-best-1750000.pt`, acompañado de `config.json`, estadísticas de normalización, ficheros `metrics-<split>.json` de los splits evaluados y un `SHA256SUMS` para verificación de integridad.

Su relevancia es metodológica: el benchmark fija checkpoints "bendecidos" para que la comunidad pueda reproducir exactamente las métricas publicadas del caso `deforming_plate`, evitando la deriva entre resultados reportados y resultados reproducibles. El resultado principal declarado es un error relativo L2 de desplazamiento en rollout de test de 0,5013, una cifra alta que refleja la dificultad del régimen autorregresivo en este problema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MGN (MeshGraphNet), esquema autorregresivo sobre malla |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafo/malla, no secuencial de texto) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en punto flotante) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con `config.json` y estadísticas de normalización |

## Arquitectura y entrenamiento

La familia MGN corresponde a MeshGraphNet, una red neuronal sobre grafos que opera directamente sobre la malla del dominio: los nodos representan puntos de la malla con sus características físicas y las aristas codifican la conectividad local. El modelo aprende a predecir el siguiente estado de la simulación, y en evaluación se ejecuta en modo autorregresivo (rollout), realimentando sus propias predicciones paso a paso. El checkpoint publicado corresponde al paso de entrenamiento 1.750.000 (`model-best-1750000.pt`), seleccionado como mejor modelo del run `eb39994`.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens o episodios, ni sobre el uso de técnicas de ajuste fino por refuerzo o preferencias (no aplicables en este dominio). La evaluación se realiza con la CLI `structbench-train --mode rollout`, que reconstruye el simulador a partir del `config.json` incluido en el propio bundle, lo que garantiza que la configuración de normalización y simulación coincide con la del entrenamiento.

## Capacidades

- Predicción autorregresiva de campos de desplazamiento en una placa sometida a deformación, sobre malla.
- Emulación de simulador de elementos finitos para el caso concreto `deforming_plate`.
- Ejecución en modo rollout multi-paso, realimentando predicciones propias.
- Verificación de integridad de artefactos mediante `SHA256SUMS`.
- Evaluación reproducible a través de la CLI de StructBench y del registro de resultados del benchmark.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modalidades de texto, visión o audio.

## Casos de uso

- Reproducción de resultados del benchmark: descargar el bundle con `hf download StructBench/deforming-plate --revision v0.4.0` y ejecutar la CLI para regenerar las métricas de los splits puntuados y contrastarlas con los `metrics-<split>.json` incluidos.
- Línea base para nuevos surrogate models: usar el error relativo L2 de rollout de test (0,5013) como referencia contra la que comparar arquitecturas propias en el mismo caso.
- Validación de pipelines de evaluación: comprobar que la infraestructura propia de inferencia y scoring produce los mismos números que el checkpoint bendecido antes de escalar a otros casos.
- Estudio de estabilidad autorregresiva: analizar cómo se acumula el error a lo largo del rollout con un checkpoint de referencia fijo, aislando el efecto de la arquitectura del de la implementación.
- Docencia e investigación en surrogate modelling: material reproducible para cursos o artículos sobre emulación de simuladores físicos con grafos de malla.
- Auditoría de integridad de artefactos: verificar hashes SHA-256 y consistencia entre `config.json`, estadísticas de normalización y pesos antes de integrar el modelo en un pipeline mayor.

## Benchmarks y rendimiento

| Métrica | Split | Valor |
|---|---|---|
| rollout_rel_l2_disp | test | 0,5013 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con otras familias dentro del mismo caso.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un checkpoint pequeño, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponible; al tratarse de un modelo sobre grafo de malla, cabe esperar que quepa en GPUs de consumo, aunque no hay confirmación en la documentación.
- Compatibilidad con GPU de consumo: probable por el tamaño del repositorio, pero no confirmada.
- Opciones de despliegue: la vía oficial es la CLI `structbench-train` del repositorio StructBench; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Esquema | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StructBench/deforming-plate | MGN | autorregresivo | rollout_rel_l2_disp 0,5013 (test) | Apache-2.0 | Hugging Face + GitHub |
| Otros checkpoints StructBench | no disponible en la información | no disponible | no disponible | Apache-2.0 (código) | no disponible |
| Surrogate models externos para placas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros checkpoints o modelos comparables dentro del mismo benchmark ni fuera de él.

## Limitaciones y advertencias

- El checkpoint está especializado exclusivamente en el caso `deforming_plate`; no es reutilizable para otras geometrías o condiciones de contorno sin reentrenamiento.
- El error relativo L2 de rollout en test es elevado (0,5013), lo que indica una acumulación de error considerable en predicciones multi-paso; no debe interpretarse como un surrogate de precisión industrial.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni capacidades conversacionales.
- La evaluación oficial sobrescribe el `metrics-<split>.json` descargado; es necesario conservar una copia para comparar con los resultados originales.
- Los artefactos deben verificarse contra `SHA256SUMS` antes de su uso; la documentación lo indica explícitamente.
- No se documentan sesgos, riesgos de alucinación en el sentido lingüístico, ni restricciones adicionales de la licencia Apache-2.0 más allá de las habituales (atribución y conservación del aviso).
- No hay información sobre el dominio de validez físico del modelo (rangos de carga, materiales, mallados) más allá del caso del benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/StructBench/deforming-plate
- Repositorio de código y benchmark: https://github.com/qilinli/StructBench
- Registro de resultados del caso: https://github.com/qilinli/StructBench/blob/v0.4.0/docs/benchmarks/deforming_plate.md
- DOI del software: https://doi.org/10.5281/zenodo.24214777
