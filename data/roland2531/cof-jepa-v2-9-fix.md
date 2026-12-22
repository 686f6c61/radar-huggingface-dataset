# Roland2531/COF-JEPA-v2.9-Fix

## Resumen

COF-JEPA (`v2.9` y `v2.9-Fix`) es un conjunto de checkpoints de PyTorch para una política visuomotora de manipulación robótica, publicados por el autor Roland2531 junto con un preprint y un addendum suplementario alojados en GitHub y Zenodo. El modelo se enmarca en la familia de world models basados en JEPA (Joint Embedding Predictive Architecture) y emplea una arquitectura object-centric con rectified flow para la generación de acciones, orientada a tareas de manipulación multi-vista en el benchmark LIBERO.

El repositorio incluye cinco controladores de la Tabla 1 del paper más un backbone visual congelado de etapa 1, todos entrenados desde cero exclusivamente con demostraciones nativas limpias de LIBERO (`seed=0`, sin aumentación visual ni entrenamiento OOD). El checkpoint más destacado, `Swap 7`, alcanza 876/1.000 episodios en la evaluación cerrada de LIBERO, con 4.751.324 parámetros desplegados y un tamaño de 22,45 MB.

Su relevancia radica en que demuestra que políticas visuomotoras compactas (del orden de 4,7 millones de parámetros) pueden competir en tareas de manipulación robótica estándar sin necesidad de modelos fundacionales de gran escala, facilitando el despliegue en hardware de robot real con requisitos de cómputo muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Object-centric JEPA con rectified flow para la política de acción (world model + controlador) |
| Parametros totales | 4.751.324 (variante `Swap 7`); 4.736.509 (variantes `v2.9a-2`, `Swap 1`, `Swap 4`, `Swap 4c`); 1.119.688 (backbone visual congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precisión nativa) |
| Idiomas soportados | no disponible (modelo visuomotor, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (state dict autocontenido con `model_state`, `lang_basis`, `prop_mean`, `prop_std`, `config`) |

## Arquitectura y entrenamiento

COF-JEPA combina un backbone visual congelado de etapa 1 (`stage1_v25_vision.pt`, 1,1 M de parámetros) con un controlador object-centric que opera sobre campos visuales locales jerárquicos y supervisión auto-supervisada con histéresis causal. La generación de acciones utiliza rectified flow con un esquema determinista de 2 pasos ODE (`n_ode_steps=2`, `noise_scale=0.0`) y `k_exec=4` pasos de ejecución por decisión.

El entrenamiento se realizó estrictamente desde cero sobre demostraciones nativas limpias de LIBERO (`seed=0`), sin aumentación visual ni datos OOD, respetando las restricciones C1–C5 y C7 documentadas en el addendum `v2.9-Fix`. La variante `Swap 7` añade `ExecResidual`, una pérdida `L_brake`, un 2 % de reintentos y una ventana H8, lo que eleva la puntuación de 869 a 876 sobre 1.000 episodios. Las variantes `Swap 1`, `Swap 4` y `Swap 4c` exploran distintas alineaciones del reloj HDF5 post-acción y compuertas de visibilidad de muñeca (aprendida, con umbral `tau=0.75`).

## Capacidades

- Control visuomotor de manipulación robótica multi-vista en entornos LIBERO.
- Generación de acciones mediante rectified flow con ODE determinista de 2 pasos.
- Razonamiento de mundo implícito (world model) basado en JEPA object-centric.
- Recuperación operativa tras fallos (*Miss*) mediante reintentos: 2/46 (4,35 %, IC Wilson 95 % [1,2 %, 14,5 %]) en `Swap 7`.
- Evaluación en escenarios nativos, OOD visual, OOD físico y fallos en bucle cerrado de 18 pasos.
- No dispone de capacidades lingüísticas, de visión general, tool calling ni agentes multi-paso en el sentido de los LLM.

## Casos de uso

- Manipulación robótica en bucle cerrado sobre LIBERO: el modelo actúa como política visuomotora que recibe observaciones multi-vista y emite acciones de 4 pasos (`k_exec=4`), adecuado por su puntuación de 876/1.000 episodios en estados no vistos.
- Investigación en world models JEPA: sirve como referencia reproducible (checkpoints con SHA-256 auditado, seed fijo) para comparar arquitecturas object-centric frente a enfoques densos.
- Despliegue en robots de bajo coste: con 4,75 M de parámetros y 22,45 MB por checkpoint, cabe en GPUs de consumo e incluso en hardware embebido con PyTorch, lo que lo hace apto para brazos manipuladores con cómputo limitado.
- Recuperación ante fallos en tareas de agarre: la lógica de reintento (2 % en `Swap 7`) y la compuerta de visibilidad de muñeca permiten recuperarse de *Miss* en manipulación real.
- Benchmarking de robustez OOD: los conjuntos de evaluación (200 OOD visual, 200 OOD físico, 200 fallos en bucle cerrado) permiten medir generalización de políticas visuomotoras en condiciones de distribución desplazada.
- Reproducción académica: el repositorio incluye el evaluador oficial de 1.000 episodios (`scripts/libero_1000_eval_fast.py`), útil para validar resultados de investigación en manipulación con LIBERO y MuJoCo.
- Prototipado de controladores object-centric: la separación entre backbone congelado y controlador entrenable facilita experimentar con nuevas cabezas de política sin reentrenar la representación visual.

## Benchmarks y rendimiento

| Checkpoint | Parámetros | LIBERO 1.000 episodios | Tamaño | Notas |
|---|---:|---:|---:|---|
| `stage1_v25_vision.pt` | 1.119.688 | Backbone compartido | 20,64 MB | Backbone visual congelado |
| `cof_jepa_v29a2_746.pt` | 4.736.509 | 746/1.000 (74,6 %) | 22,38 MB | Pico del paper principal, `action_offset=0` |
| `cof_jepa_v29fix_swap1_854.pt` | 4.736.509 | 854/1.000 (85,4 %) | 22,38 MB | Alineación HDF5 post-acción, `action_offset=1` |
| `cof_jepa_v29fix_swap4_869.pt` | 4.736.509 | 869/1.000 (86,9 %) | 22,38 MB | Compuerta de visibilidad aprendida; pico OOD+Fallos 522/600 |
| `cof_jepa_v29fix_swap4c_859.pt` | 4.736.509 | 859/1.000 (85,9 %) | 22,38 MB | Compuerta umbralizada, `tau=0.75` |
| `cof_jepa_v29fix_swap7_876.pt` | 4.751.324 | 876/1.000 (87,6 %) | 22,45 MB | Pico `v2.9-Fix`: `ExecResidual` + `L_brake` + 2 % retry + H8 |

Todas las puntuaciones son evaluaciones en bucle cerrado con una sola semilla (`seed=0`) sobre estados de desarrollo retenidos `[35..44]` (400 nativos + 200 OOD visual + 200 OOD físico + 200 fallos en bucle cerrado de 18 pasos; 0/1.000 éxitos con acción cero emparejada en todas las filas). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por checkpoint (22,45 MB de pesos en precisión nativa más buffers de observación y estado MuJoCo), aunque el entorno de simulación LIBERO/robosuite/MuJoCo domina el consumo real.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; el cuello de botella es la simulación física, no el modelo.
- Opciones de despliegue: PyTorch nativo con el evaluador oficial (`scripts/libero_1000_eval_fast.py`), LIBERO, `robosuite==1.4.1` y `mujoco`; no se documentan exportaciones a GGUF, ONNX, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la evaluación oficial usa `--workers 8` para paralelizar episodios en CPU/GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COF-JEPA `v2.9-Fix` (Swap 7) | 4,75 M | no disponible | 876/1.000 (87,6 %) | MIT | Hugging Face + Zenodo + GitHub |
| COF-JEPA `v2.9a-2` | 4,74 M | no disponible | 746/1.000 (74,6 %) | MIT | Hugging Face + Zenodo + GitHub |
| Políticas fundacionales de manipulación (p. ej. familias tipo Diffusion Policy / OpenVLA) | no disponible en la información | no disponible | no disponible en la información | variable | variable |
| Otros world models JEPA para robótica | no disponible en la información | no disponible | no disponible en la información | variable | variable |

No se dispone de datos comparativos publicados en la información proporcionada frente a alternativas externas de la misma categoría; la única comparación rigurosa disponible es interna entre las cinco variantes de COF-JEPA incluidas en el repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el entrenamiento se restringe a demostraciones nativas de LIBERO, por lo que la distribución de tareas y objetos está acotada a ese benchmark.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones incorrectas o *Miss* en agarre (2/46 recuperaciones en `Swap 7`, IC Wilson 95 % [1,2 %, 14,5 %]).
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje natural; `lang_basis` se incluye como tensor auxiliar, pero no se documenta soporte multilingüe.
- Restricciones de licencia: MIT, permite uso comercial con atribución; sin embargo, el código depende de LIBERO, robosuite y MuJoCo, cuyas licencias deben revisarse por separado.
- Caveats para producción: las puntuaciones son de una sola semilla (`seed=0`) y sobre estados de desarrollo retenidos `[35..44]`; no hay validación multi-semilla ni en robot físico documentada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un único contribuidor, lo que reduce la madurez del ecosistema.
- Los checkpoints están autocontenidos en `.pt`; no se ofrecen versiones cuantizadas ni formatos alternativos, lo que limita su integración con runtimes de inferencia optimizados.
- El addendum `v2.9-Fix` describe ajustes posteriores al paper principal; conviene citar la versión exacta (v1.1.0, DOI `10.5281/zenodo.25513026`) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Roland2531/COF-JEPA-v2.9-Fix
- GitHub (código y papers): https://github.com/ruina37520198-a11y/COF-JEPA-Public
- Zenodo concepto (todas las versiones): https://doi.org/10.5281/zenodo.25499489
- Zenodo v1.1.0 (con addendum `v2.9-Fix`): https://doi.org/10.5281/zenodo.25513026
- Zenodo v1.0.0 (archivo congelado `paper_v29`): https://doi.org/10.5281/zenodo.25499490
- ORCID del autor: https://orcid.org/0009-0005-2916-6121
- LIBERO (benchmark): https://github.com/Lifelong-Robot-Learning/LIBERO
