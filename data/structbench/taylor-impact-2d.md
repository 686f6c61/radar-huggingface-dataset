# StructBench/taylor-impact-2d

## Resumen

`StructBench/taylor-impact-2d` no es un modelo de lenguaje, sino un checkpoint de referencia (surrogate model) del benchmark StructBench, orientado a la simulación de respuesta estructural en problemas de impacto bidimensional. Lo publica Qilin Li bajo la organización StructBench como parte de la release de código `v0.4.0` (ADR-0074, cláusula 8), junto con el código de entrenamiento y evaluación (licencia Apache-2.0). El checkpoint concreto disponible es un modelo de la familia CGN con esquema autorregresivo, identificado como `model-best-096000.pt`.

El problema que resuelve es el de aproximar la respuesta de un simulador físico (probablemente un solver de elementos finitos o similar) para el caso `taylor_impact_2d`, evitando el coste computacional de ejecutar la simulación completa en cada consulta. El resultado principal reportado es un `rollout_rel_l2_disp` de 0,1299 en el split `test_interp`, métrica de error relativo L2 en desplazamientos bajo evaluación de tipo rollout.

Es relevante para investigadores en ingeniería estructural y aprendizaje científico que necesiten un punto de partida reproducible y verificable (con `SHA256SUMS` y `config.json` resuelto) para comparar sus propios surrogates. No es un modelo de propósito general: no procesa lenguaje natural, no tiene tokenizador ni ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CGN (familia `cgn`), esquema autorregresivo; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre campos/series del simulador) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model-best-096000.pt`) |
| Tamano del repo | 0.0 GB (segun Hugging Face) |
| Version de codigo asociada | `v0.4.0` (ADR-0074, clausula 8) |
| Commit de entrenamiento | `7be9d4b` |
| Fecha de entrenamiento | 2026-07-08 |
| SHA-256 del checkpoint | `4950d798a774be111d7096a16a112d38385d44e7832c7577bb1fa82eb7b76060` |
| Metrica principal | `test_interp rollout_rel_l2_disp` = 0,1299 |
| Libreria | pytorch |
| Region | us |

## Arquitectura y entrenamiento

La model card identifica la familia como `cgn` con esquema autorregresivo. No se especifica en la informacion disponible el numero de capas, dimensiones ocultas, tipo de bloque (¿GNN, transformer, convolucional?) ni el numero de parametros. El esquema autorregresivo implica que el modelo predice el siguiente estado del campo a partir de los anteriores, lo que justifica la evaluacion en modo `rollout`: se ejecuta la prediccion de forma iterada sobre una trayectoria completa y se mide el error acumulado, no solo el error a un paso.

El checkpoint corresponde al paso 96.000 (`model-best-096000.pt`) del run `7be9d4b`, con fecha 2026-07-08. El bundle incluye `config.json` resuelto, estadisticas de normalizacion (cuando el modelo las usa), `metrics-<split>.json` de los splits puntuados y un `SHA256SUMS` que cubre esos ficheros. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, ni sobre si se aplico RLHF/DPO (no aplica en este dominio). La innovacion tecnica destacable es el propio protocolo de verificacion: el CLI `structbench-train --mode rollout` reconstruye el simulador a partir del `config.json` del bundle descargado, de modo que la evaluacion es reproducible sin depender de un entorno externo.

## Capacidades

- Prediccion de la respuesta estructural para el caso `taylor_impact_2d` (impacto bidimensional) como surrogate del simulador.
- Evaluacion en modo `rollout` sobre trayectorias completas, midiendo error relativo L2 en desplazamientos.
- Verificacion de integridad de los ficheros descargados mediante `SHA256SUMS`.
- Reproduccion del entorno de evaluacion a partir del `config.json` incluido en el bundle.
- Puntuacion sobre splits predefinidos (`test_interp` reportado; otros splits segun `metrics-<split>.json`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan capacidades de vision, audio ni modo "thinking".

## Casos de uso

- Aceleracion de estudios parametricos de impacto: sustituir el solver de elementos finitos por el surrogate en barridos de parametros geometricos o de material, reduciendo el coste por evaluacion a una pasada de inferencia PyTorch.
- Validacion de pipelines de surrogate modeling: usar el bundle como referencia "bendecida" (blessed) para comprobar que un pipeline propio reproduce la metrica `rollout_rel_l2_disp` reportada (0,1299) antes de publicar resultados.
- Benchmarking interno de nuevos surrogates: comparar un modelo propio contra este checkpoint bajo el mismo protocolo `structbench-train --mode rollout` y el mismo `config.json`.
- Docencia e investigacion en ingenieria estructural computacional: disponer de un caso reproducible de impacto 2D con metrica estandarizada para practicas de surrogate modeling.
- Integracion en bucles de diseno optimo: emplear el surrogate como evaluador rapido dentro de un optimizador (por ejemplo, optimizacion de forma) donde el solver completo seria prohibitivo.
- Auditoria de reproducibilidad: verificar el SHA-256 del checkpoint y de los ficheros del bundle antes de incorporarlos a un pipeline de produccion o a una publicacion.
- Regresion continua de codigo cientifico: usar el bundle como test de integracion del CLI de StructBench en CI, comprobando que la release `v0.4.0` produce las metricas esperadas.

## Benchmarks y rendimiento

| Split | Metrica | Valor |
|---|---|---|
| `test_interp` | `rollout_rel_l2_disp` | 0,1299 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a este dominio). Solo se reporta la metrica propia del benchmark para el split `test_interp`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo aparece como 0.0 GB, lo que sugiere un checkpoint muy pequeno, pero no se confirma el numero de parametros.
- GPU recomendadas: no disponibles. Dado el caracter de surrogate y el tamano aparente, es probable que quepa en GPUs consumer (RTX 3060/4090) e incluso en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: probablemente si, sin confirmacion oficial.
- Opciones de despliegue: inferencia via PyTorch y CLI `structbench-train` del repositorio StructBench; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card solo publica un unico checkpoint (familia CGN, esquema autorregresivo) para el caso `taylor_impact_2d`, y no se referencian otros surrogates comparables ni en la informacion proporcionada ni en la documentacion enlazada. La comparacion natural seria contra el propio simulador de referencia (coste y precision), pero no se aportan cifras de dicho solver.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre el caso `taylor_impact_2d`; no es transferible a otros problemas estructurales sin reentrenamiento.
- Error no despreciable: `rollout_rel_l2_disp` de 0,1299 implica aproximadamente un 13 % de error relativo L2 en desplazamientos bajo rollout; inaceptable para certificacion estructural y util solo como aproximacion.
- Evaluacion en rollout: el error puede acumularse a lo largo de la trayectoria; el valor reportado corresponde a ese regimen, no a prediccion a un paso.
- Sin datos de sesgo: no aplica en el sentido de sesgos sociales, pero si existe riesgo de sesgo hacia la distribucion de casos de entrenamiento (no documentada).
- Riesgo de extrapolacion: al ser un surrogate entrenado sobre casos canonicos, su comportamiento fuera del rango de parametros de entrenamiento no esta garantizado.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias; verificar el `SHA256SUMS` antes de confiar en los ficheros.
- Reproducibilidad dependiente de la version: el bundle esta atado a la release `v0.4.0`; usar otra version del CLI puede invalidar la comparacion de metricas.
- La evaluacion sobrescribe el `metrics-<split>.json` descargado; conservar una copia si se quiere comparar con los valores originales.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StructBench/taylor-impact-2d
- Repositorio de codigo y definiciones del benchmark: https://github.com/qilinli/StructBench
- Pagina de resultados del benchmark `taylor_impact_2d`: https://github.com/qilinli/StructBench/blob/v0.4.0/docs/benchmarks/taylor_impact_2d.md
- DOI del software (Zenodo): https://doi.org/10.5281/zenodo.24214777
