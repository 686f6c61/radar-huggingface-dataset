# Oursdesvosges/coilstellaration-phys-resnet-lm-universal

## Resumen

PhysResNet-LM v5 (Universal, Space-Fast) es un modelo de inferencia empaquetado como un unico fichero ONNX de 17,18 MiB, desarrollado por el usuario Oursdesvosges para el benchmark CoilStellaration de Proxima Fusion. No es un modelo de lenguaje en el sentido habitual, pese a la terminologia de la model card: resuelve un problema de optimizacion inversa de geometria de bobinas para reactores de fusion tipo stellarator, tomando como entrada la frontera del plasma y una serie de requisitos fisicos y devolviendo la geometria 3D de las bobinas y sus corrientes.

El modelo combina una red ResNet fisicamente informada (PhysResNet) de etapa D con un modulo de bypass planar rapido, una capa Neural-REGCOIL para el warm-start, un solver de punto interior aumentado de Lagrange implementado como grafo ONNX con bucles, y un paso de reparacion SQP basado en Dual-FISTA. Cubre las 17 topologias del benchmark (NFP entre 2 y 5, N_C entre 4 y 8) y esta disenado para ejecutarse en CPU pura mediante CPUExecutionProvider, con latencias ponderadas del orden de 600-760 ms por shard en 8 vCPU.

Su relevancia es acotada pero concreta: demuestra que es posible empaquetar un pipeline completo de optimizacion fisica (no solo una red neuronal) dentro de un unico grafo ONNX sin ficheros externos, cumpliendo el limite de 50 MiB del benchmark y proyectando el uso dentro del presupuesto de 14.400 s de wall-clock. No hay datos publicados sobre capacidades linguisticas, ya que el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhysResNet etapa D (multi-topologia) + PlanarFastBypassModule + NeuralRegcoilLayer + solver CG multi-Mu en bucle ONNX + reparacion Dual-FISTA SQP |
| Parametros totales | no disponible (pesos empaquetados en 17,18 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo no linguistico) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en fp32/fp64 segun capa, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, unico fichero `.onnx`, sin ficheros `.data` externos) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline hibrido de aprendizaje y optimizacion numerica. La parte aprendida es una ResNet fisicamente informada (Stage-D PhysResNet) que opera sobre las 17 topologias del benchmark, complementada por un PlanarFastBypassModule que cortocircuita mediante un `If` de nivel superior los casos de circulo planar faciles en 11-20 ms. El warm-start se realiza con una NeuralRegcoilLayer de una sola lambda con malla `[40, 40]` en fp64 y una inicializacion ConformalAtlasInit con los dos mejores candidatos.

Sobre esa inicializacion se ejecuta un solver de punto interior aumentado de Lagrange implementado como un `Loop` ONNX de K=8 con `max_iters=32`, CG multi-Mu en fp64 de 16 iteraciones, 128 puntos de bobina, ciclado de 4 fases con `MEMORY=3`, `NJ=3` y `FAR_HOLD=1`, y comprobaciones de residuo `chk_res=42` con 192 puntos. Tras el bucle principal se aplica una reparacion SQP Dual-FISTA de 2 rondas y 20 iteraciones de FISTA de Nesterov en fp64, con equilibrado exacto de normas de fila y Jacobianos de conjunto activo punto a punto dependientes de `(NFP, N_c)`. La seleccion del checkpoint se hizo estrictamente sobre `val_holdout_suite.pkl` (N=810, split train, sin fuga del split eval), escogiendo `v5w4_lmu_c1.onnx` con 0,9721 global. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento mas alla de la referencia al dataset `proxima-fusion/coilstellaration` (revision `f505cc890ff2f5cf24a6d68f4b5156d0a3fecb5c`).

## Capacidades

- Resolucion del problema inverso de bobinas para stellarators: dada una frontera de plasma y requisitos fisicos, devuelve geometria de bobinas (`coil_x_n`, `coil_y_n`, `coil_z_n`) y corrientes.
- Cobertura de 17 topologias del benchmark (NFP en {2..5}, N_C en {4..8}).
- Cumplimiento de restricciones fisicas: `v_cc`, `v_cp`, `v_kappa` y `v_B` con umbral `<= 1e-3` y cero fallos en 10.829 equilibrios del split eval.
- Inferencia en CPU pura via `CPUExecutionProvider`, sin GPU ni dependencias externas.
- Ejecucion como grafo ONNX autocontenido, compatible con el runner ONNX del leaderboard de CoilStellaration.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso linguistico, vision, audio ni capacidades multilingues; es un modelo de dominio especifico de fisica de plasmas.
- No dispone de modo thinking ni de generacion de texto.

## Casos de uso

- Evaluacion en el leaderboard CoilStellaration: el modelo se carga directamente con el runner ONNX oficial del benchmark y produce las salidas esperadas (`coil_x_n`, `coil_y_n`, `coil_z_n`, `currents`) para las pistas `fixed_shape` y `variable_shape`, lo que permite reproducir la puntuacion publicada de 0,9690 global.
- Generacion rapida de configuraciones iniciales de bobinas: gracias al PlanarFastBypassModule, los casos de circulo planar se resuelven en 11-20 ms, lo que sirve para descartar rapidamente configuraciones triviales antes de lanzar optimizaciones mas costosas.
- Filtrado previo en pipelines de diseno: con latencias de 619,6 ms (fixed_shape) y 759,5 ms (variable_shape) por shard en 8 vCPU, el modelo puede usarse como cribador para descartar candidatos inviables antes de simulaciones fisicas de alta fidelidad.
- Estudio de sensibilidad de restricciones: al devolver cumplimiento por restriccion (`v_cc`, `v_cp`, `v_kappa`, `v_B`), permite analizar que familia de requisitos es mas limitante en cada topologia.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con un unico fichero ONNX de 17 MiB, encaja en contenedores ligeros, nodos de computo sin acelerador o entornos de CI para validacion automatica de propuestas de bobinas.
- Reproduccion de investigacion en fusion: sirve como baseline reproducible y de bajo coste para comparar nuevas estrategias de optimizacion de bobinas frente a un pipeline fisicamente informado ya validado.
- Analisis de robustez por estrato: los resultados desglosados por `loose`, `medium` y `tight` permiten estudiar el comportamiento del modelo en regimenes de restriccion creciente sin reentrenar.

## Benchmarks y rendimiento

Resultados oficiales del split `eval` (`bench_version=1.0`, `overall_score=0.9690`):

| Pista / estrato | N | Media | Mediana | p10 | Feas >= 0.9 | Strict feas | Latencia 8 vCPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| `fixed_shape` | 2.771 | 0,9723 | 1,0000 | 0,9726 | 92,75% | 88,16% | 619,6 ms (med 538,1 ms) |
| `fixed_shape/loose` | 1.026 | 0,9939 | 1,0000 | 1,0000 | 98,64% | 97,76% | 1.038,3 ms (shard) |
| `fixed_shape/medium` | 861 | 0,9638 | 1,0000 | 0,9098 | 90,01% | 84,44% | 4.793,7 ms (shard) |
| `fixed_shape/tight` | 884 | 0,9556 | 1,0000 | 0,8757 | 88,57% | 80,66% | 6.070,1 ms (shard) |
| `variable_shape` | 8.058 | 0,9656 | 1,0000 | 0,9380 | 91,50% | 86,22% | 759,5 ms (med 570,0 ms) |
| `variable_shape/loose` | 2.697 | 0,9962 | 1,0000 | 1,0000 | 99,07% | 98,22% | 1.093,1 ms (shard) |
| `variable_shape/medium` | 2.660 | 0,9556 | 1,0000 | 0,8791 | 89,55% | 83,76% | 3.258,8 ms (shard) |
| `variable_shape/tight` | 2.701 | 0,9450 | 1,0000 | 0,8063 | 85,86% | 76,68% | 5.465,5 ms (shard) |

Holdout de validacion sin fuga (`val_holdout_suite.pkl`):

| Pista | N | Media | Strict feas |
|---|---:|---:|---:|
| `fixed_shape` | 360 | 0,9735 | 88,61% |
| `variable_shape` | 450 | 0,9707 | 84,00% |

Cumplimiento por restriccion (`<= 1e-3`, cero fallos en 10.829 equilibrios):

| Pista | N | v_cc | v_cp | v_kappa | v_B |
|---|---:|---:|---:|---:|---:|
| `fixed_shape` | 2.771 | 96,07% | 91,63% | 95,53% | 95,85% |
| `variable_shape` | 8.058 | 94,91% | 89,65% | 95,48% | 95,26% |

Comparacion con la baseline propia del autor: v5 es un 58,0% mas pequeno (17,18 MiB frente a 40,93 MiB) y un 10,0% mas rapido en 8 vCPU (723,7 ms frente a 804,1 ms ponderados) que la baseline Space-finished v2.2 (`4f89feef`). No se han publicado resultados de benchmarks frente a otros modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU via `CPUExecutionProvider` y no requiere GPU.
- GPU recomendadas: no aplica. El artefacto ONNX no declara ejecucion en CUDA/TensorRT.
- CPU: funciona en 8 vCPU con latencias ponderadas de 723,7 ms; los shards mas exigentes (`fixed_shape/tight`, `variable_shape/tight`) alcanzan 6.070,1 ms y 5.465,5 ms respectivamente.
- Memoria del proceso: no disponible explicitamente; el fichero ONNX ocupa 17,18 MiB y el repo completo 0,2 GB.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (unico backend documentado); compatible con el runner ONNX del leaderboard de CoilStellaration.
- Throughput y latencia: 619,6 ms de media en `fixed_shape` (mediana 538,1 ms) y 759,5 ms en `variable_shape` (mediana 570,0 ms) sobre 8 vCPU.
- Cabe en cualquier maquina consumer con CPU moderna; no se requiere GPU dedicada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de terceros en la documentacion proporcionada. La unica comparacion publicada es con la baseline del propio autor:

| Modelo | Tamano | Latencia ponderada (8 vCPU) | Score global | Licencia |
|---|---:|---:|---:|---|
| PhysResNet-LM v5 (Universal, Space-Fast) | 17,18 MiB | 723,7 ms | 0,9690 | Apache 2.0 |
| Baseline Space-finished v2.2 (`4f89feef`) | 40,93 MiB | 804,1 ms | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en el benchmark CoilStellaration; no es un modelo de lenguaje y no debe evaluarse con metricas tipo MMLU, HumanEval o GSM8K.
- La puntuacion global de 0,9690 deja margen de mejora: el estrato `variable_shape/tight` baja a 0,9450 de media y 76,68% de strict feasibility.
- El cumplimiento por restriccion no es perfecto: `v_cp` es la restriccion mas debil (91,63% en `fixed_shape`, 89,65% en `variable_shape`), lo que sugiere mayor riesgo de violacion en esa familia.
- La seleccion del checkpoint se hizo sobre `val_holdout_suite.pkl`; aunque se declara cero fuga del split `eval`, la cercania entre validacion (0,9721) y eval (0,9690) es alta y conviene vigilar posibles sesgos de seleccion.
- La latencia depende fuertemente del estrato: los casos `tight` superan los 5-6 s por shard, lo que puede ser limitante en pipelines con muchos candidatos.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el modelo no procesa lenguaje natural.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se declaran restricciones adicionales.
- El modelo asume el esquema de entradas/salidas del runner ONNX del benchmark; integrarlo fuera de ese esquema requiere adaptar el pre y postprocesado.
- No se especifican los datos exactos de entrenamiento ni el numero de tokens/equilibrios usados, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/Oursdesvosges/coilstellaration-phys-resnet-lm-universal
- Dataset del benchmark: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Revision del dataset citada: `f505cc890ff2f5cf24a6d68f4b5156d0a3fecb5c`
- Baseline del autor citada: `4f89feef`
- Checkpoint seleccionado: `v5w4_lmu_c1.onnx`
- Repositorio, paper o demo adicionales: no disponibles en la informacion proporcionada.
