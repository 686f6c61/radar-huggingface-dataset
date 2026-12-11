# Oursdesvosges/coilstellaration-phys-resnet-loopfree-universal

## Resumen

PhysResNet-LoopFree v4 (Universal) es un modelo de inferencia en formato ONNX desarrollado por el usuario Oursdesvosges para el benchmark CoilStellaration del dataset `proxima-fusion/coilstellaration`, orientado al diseno de bobinas de stellarator en el contexto de investigacion en fusion nuclear. No se trata de un modelo de lenguaje, sino de una red neuronal fisicamente informada (physics-informed neural network) que resuelve un problema inverso de ingenieria: dado un contorno de plasma y unos requisitos fisicos, generar la geometria de las bobinas y las corrientes necesarias.

El modelo combina una arquitectura ResNet universal multi-topologia (PhysResNet, con soporte para `NFP` en {2..5} y `N_C` en {4..8}, cubriendo 17 topologias) con una capa NeuralRegcoil de precision `fp64` y 16 etapas de un grafo de optimizacion aumentada de Lagrange con gradiente conjugado multi-Mu desenrolladas en forma de linea recta. Se exporta como un unico fichero ONNX de 26,78 MiB, con opset 17, sin operaciones de bucle (`Loop = 0`) y sin ficheros `.data` externos, lo que facilita su despliegue en el runner oficial del leaderboard.

Su relevancia radica en que obtiene una puntuacion global de 0,9448 en el conjunto `split="eval"` oficial, con un 85,89% de factibilidad estricta en la pista `fixed_shape` y un 84,61% en `variable_shape`, sobre un total de 10.829 equilibrios evaluados. Es un artefacto muy especializado, de nicho cientifico, y no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhysResNet universal multi-topologia + ConformalAtlasInit + NeuralRegcoilLayer fp64 + 16 etapas desenrolladas de ALBodyStepMem3Dyn (CG multi-Mu, augmented Lagrangian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresion geometrica, no secuencial) |
| Tipos de cuantizacion | no disponible (exportado en fp64 dentro del grafo ONNX) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX unico (`phys_resnet_loopfree_universal.onnx`, opset 17, 26,78 MiB, sin ficheros `.data` externos) |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card como "Family A v4 — 0-Loop Universal Neural-REGCOIL + Conformal Atlas + Planar Clearance-Circle Warm-Start + 16-Stage Unrolled MEMORY=3 fp64 Multi-Mu CG Augmented-Lagrangian Graph". En la practica, el modelo fusiona una red ResNet (Stage-D PhysResNet) que procesa el contorno del plasma y los requisitos, una capa NeuralRegcoil de tres lambdas `[40, 40]` en `fp64`, un candidato analitico de circulo de holgura planar como warm-start, y un grafo de optimizacion desenrollado de 16 etapas que ejecuta un gradiente conjugado multi-Mu con Lagrangiano aumentado. El grafo usa `K=8`, `lm_n_coil_pts=128`, cuadratura de medio periodo en 4 fases escalada por `N_c`, `MEMORY=3` con arrastre, `abs_gap`, Hessiano look-ahead `eps_h`, `pdist_lm` en 4 fases con `pdist_cov_periods=1.50`, `NJ=3` dinamico en `NFP` y `FAR_HOLD=1`, y una puerta de verificacion `42x42x192`.

El entrenamiento y la seleccion se realizaron con fuga de datos cero: el modelo se selecciono estrictamente sobre `val_holdout_suite.pkl` (validacion retenida del `split="train"`, N = 810), sin usar el `split="eval"`. El checkpoint elegido fue `v4w4_lfu_a2.onnx`, con cero operaciones de bucle. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplica en este dominio). La innovacion tecnica principal es la exportacion 100% libre de bucles de un solver iterativo de 16 etapas, lo que permite ejecutarlo en ONNX Runtime con `CPUExecutionProvider` de forma determinista.

## Capacidades

- Generacion de geometria de bobinas de stellarator (`coil_x_n`, `coil_y_n`, `coil_z_n`) y corrientes (`currents`) a partir de un contorno de plasma y requisitos fisicos.
- Soporte universal de topologias: `NFP` en {2..5} y `N_C` en {4..8}, cubriendo las 17 topologias del benchmark.
- Cumplimiento de restricciones fisicas verificadas: `v_cc`, `v_cp`, `v_kappa` y `v_B`, con umbral `<= 1e-3` y cero fallos en 10.829 equilibrios.
- Inferencia determinista en CPU mediante ONNX Runtime (`CPUExecutionProvider`), sin GPU ni dependencias externas.
- Grafo libre de bucles (`Loop = 0`), lo que garantiza compatibilidad con runners ONNX restrictivos.
- No soporta tool calling, agentes, razonamiento multi-paso generico ni capacidades multilingues; su alcance es exclusivamente el problema inverso de CoilStellaration.

## Casos de uso

- Optimizacion de bobinas en diseno de stellarators: dado un contorno de plasma (`boundary_r_cos`, `boundary_z_sin`) y unos requisitos (`requirement_metrics`), el modelo devuelve la geometria de bobina y las corrientes en una sola pasada ONNX, adecuado para barridos parametricos masivos en pipelines de diseno.
- Evaluacion automatica en el leaderboard CoilStellaration: el fichero ONNX es directamente compatible con el runner oficial del leaderboard, por lo que sirve como submission reproducible y auditable.
- Exploracion de topologias variables: al soportar `NFP` en {2..5} y `N_C` en {4..8}, permite comparar configuraciones de campo y numero de bobinas sin reentrenar, util en estudios de compromiso entre factibilidad y complejidad mecanica.
- Filtrado previo en bucles de optimizacion de mayor fidelidad: con latencias de ~700 ms a ~4 s por shard en 8 vCPU, el modelo puede actuar como surrogado rapido que descarte candidatos inviables antes de un solver fisico completo.
- Investigacion en metodos physics-informed: el grafo desenrollado de 16 etapas con Lagrangiano aumentado y CG multi-Mu es un caso de estudio reproducible para quien investigue solvers diferenciables exportables a ONNX.
- Validacion de robustez en estratos de dificultad: las metricas desglosadas por `loose`, `medium` y `tight` permiten usar el modelo como referencia para medir la degradacion de factibilidad en regimenes exigentes (por ejemplo, `tight` con 60,18% de factibilidad estricta en `fixed_shape`).

## Benchmarks y rendimiento

Resultados oficiales del `split="eval"` (`bench_version=1.0`, `overall_score=0.9448`):

| Pista / estrato | N | Puntuacion media | Mediana | p10 | Fact. >= 0,9 | Fact. estricta | Latencia 8 vCPU |
|---|---:|---:|---:|---:|---:|---:|---:|
| `fixed_shape` | 2.771 | 0,9481 | 1,0000 | 0,8142 | 85,89% | 78,67% | 701,6 ms (med. 924,0 ms) |
| `fixed_shape/loose` | 1.026 | 0,9945 | 1,0000 | 1,0000 | 98,54% | 97,66% | 1362,6 ms (shard) |
| `fixed_shape/medium` | 861 | 0,9302 | 1,0000 | 0,7160 | 82,23% | 75,03% | 3793,3 ms (shard) |
| `fixed_shape/tight` | 884 | 0,9115 | 1,0000 | 0,6903 | 74,77% | 60,18% | 4064,4 ms (shard) |
| `variable_shape` | 8.058 | 0,9415 | 1,0000 | 0,7844 | 84,61% | 77,04% | 1818,0 ms (med. 1595,9 ms) |
| `variable_shape/loose` | 2.697 | 0,9940 | 1,0000 | 1,0000 | 98,29% | 97,03% | 1784,7 ms (shard) |
| `variable_shape/medium` | 2.660 | 0,9293 | 1,0000 | 0,7259 | 82,97% | 75,00% | 3621,0 ms (shard) |
| `variable_shape/tight` | 2.701 | 0,9010 | 1,0000 | 0,6453 | 72,57% | 59,09% | 4145,7 ms (shard) |

Cumplimiento por restriccion (umbral `<= 1e-3`, cero fallos en 10.829 equilibrios):

| Restriccion | `fixed_shape` (N = 2.771) | `variable_shape` (N = 8.058) |
|---|---:|---:|
| `v_cc` | 93,40% | 92,12% |
| `v_cp` | 85,67% | 83,43% |
| `v_kappa` | 92,93% | 92,58% |
| `v_B` | 90,00% | 90,94% |

Validacion retenida sin fuga (`val_holdout_suite.pkl`):

| Pista | N | Puntuacion media | Factibilidad estricta |
|---|---:|---:|---:|
| `fixed_shape` | 360 | 0,9575 | 77,78% |
| `variable_shape` | 450 | 0,9445 | 74,89% |

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el grafo usa `CPUExecutionProvider` de ONNX Runtime, sin requisitos de GPU.
- VRAM estimada: 0 GB; el modelo pesa 26,78 MiB en disco y opera en `fp64`, por lo que el consumo de RAM es modesto (del orden de cientos de MB incluyendo tensores intermedios).
- GPU recomendadas: no aplica; no se documenta soporte CUDA/TensorRT.
- Cabe en cualquier maquina consumer: se ejecuta en portatiles y contenedores sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado y unico documentado); compatible con el runner oficial del leaderboard CoilStellaration. No se mencionan vLLM, llama.cpp ni TGI (no aplican a este dominio).
- Latencia y throughput: ~701,6 ms de media (mediana 924,0 ms) por shard en `fixed_shape` y ~1818,0 ms (mediana 1595,9 ms) en `variable_shape` sobre 8 vCPU; los estratos `medium` y `tight` suben a ~3,6-4,1 s por shard.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos del benchmark CoilStellaration con los que comparar parametros, contexto o licencia. El propio leaderboard del dataset `proxima-fusion/coilstellaration` seria la fuente natural de comparacion, pero no se aportan datos de otras submissions.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de lenguaje ni de proposito general; solo resuelve el problema inverso de geometria de bobinas de stellarator.
- Rendimiento degradado en el estrato `tight`: la factibilidad estricta cae al 60,18% (`fixed_shape`) y 59,09% (`variable_shape`), frente a >97% en `loose`. No es adecuado como unico solver en regimenes exigentes.
- La restriccion `v_cp` es la mas debil (85,67% y 83,43%), por lo que la separacion entre bobinas puede fallar en configuraciones complejas.
- Riesgo de extrapolacion: el modelo esta entrenado para `NFP` en {2..5} y `N_C` en {4..8}; fuera de ese rango no hay garantia de validez.
- Seleccion sobre validacion retenida de 810 muestras: aunque la fuga de datos es cero, el tamano de validacion es limitado y puede no capturar todos los regimenes.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo depende de la definicion del benchmark CoilStellaration; verificar terminos del dataset `proxima-fusion/coilstellaration` antes de uso industrial.
- Preprecision `fp64` en el grafo: puede no ser compatible con aceleradores que solo soportan `fp16`/`fp32` de forma nativa.
- Autor unico sin historial publico de descargas ni likes; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Oursdesvosges/coilstellaration-phys-resnet-loopfree-universal
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
