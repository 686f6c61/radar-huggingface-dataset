# Oursdesvosges/coilstellaration-phys-resnet-loopfree-fixed

## Resumen

PhysResNet-LoopFree v4 (Fixed-Shape) es un modelo neuronal fisicamente informado (PINN) empaquetado como grafo ONNX autocontenido, desarrollado por el usuario Oursdesvosges para el benchmark CoilStellaration de Proxima Fusion. El modelo resuelve el problema inverso de diseno de bobinas para reactores de fusión de tipo stellarator: dado un contorno de plasma y unos requisitos de campo magnético, predice la geometría tridimensional de las bobinas y las corrientes necesarias para generarlo.

La propuesta técnica combina una red ResNet condicionada por FiLM con capas diferenciables de tipo REGCOIL, un atlas conforme de inicialización y un proceso de optimización Augmented-Lagrangian desenrollado en 20 etapas, todo exportado como un único grafo ONNX de 29,96 MiB sin bucles explícitos (Loop = 0) y ejecutable en CPU mediante CPUExecutionProvider. Esta restricción de "loop-free" facilita el despliegue en runners estándar y evita dependencias de operadores de control de flujo.

El modelo reporta un overall_score de 0,9770 en el split oficial de evaluación del benchmark, con un 93,40 % de casos factibles por encima de 0,9 y un 89,90 % de factibilidad estricta sobre 2.771 casos. Su relevancia radica en que demuestra que un pipeline de optimización física diferenciable puede comprimirse en un artefacto ONNX portable de menos de 50 MiB, apto para evaluación estandarizada en entornos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet fisicamente informada (PhysResNetBackbone) con 3 etapas correctoras diferenciables, condicionada por FiLM; atlas conforme de inicialización; capa NeuralRegcoil de 3 lambdas; 20 etapas desenrolladas de Augmented-Lagrangian (ALBodyStepMem3Dyn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresion geometrica, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado directamente a ONNX en fp64 para el grafo de optimizacion) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 17), archivo unico phys_resnet_loopfree_fixed.onnx de 29,96 MiB, sin ficheros .data externos |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "Family A v4" e integra varias piezas en un unico grafo computacional. El núcleo es un PhysResNetBackbone condicionado mediante FiLM (Feature-wise Linear Modulation) con tres CorrectorStage diferenciables, que se fusiona con un ConformalAtlasInit para la inicialización de la geometría de bobinas. Sobre esa base se aplica una NeuralRegcoilLayer con tres multiplicadores de Lagrange de forma [40, 40] en fp64, un candidato analítico de círculo de holgura planar y un pulido de warm-start top-2 (ws_polish_top2=1). Finalmente, se ejecutan 20 etapas rectas desenrolladas de Augmented-Lagrangian (ALBodyStepMem3Dyn) con K=9, lm_n_coil_pts=128, cuadratura de medio periodo en 4 fases con arrastre de ecuaciones normales MEMORY=3 en fp64, abs_gap, Hessiano look-ahead eps_h, segmento tangente v_cc, pdist_lm en 4 fases, NJ=3 y FAR_HOLD=1.

El entrenamiento y la selección se realizaron sobre el dataset proxima-fusion/coilstellaration (revision f505cc890ff2f5cf24a6d68f4b5156d0a3fecb5c). La selección del checkpoint se hizo estrictamente sobre val_holdout_suite.pkl (split="train" retenido, N=360), sin fuga del split="eval". El resultado es el fichero v4_lff_c2.onnx con cero operadores Loop. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este dominio). La innovación principal es la exportación 100 % loop-free del pipeline de optimización física, que permite ejecutarlo en runners ONNX estándar sobre CPU.

## Capacidades

- Predicción de geometría de bobinas tridimensionales (coil_x_n, coil_y_n, coil_z_n) y corrientes (currents) a partir de contornos de plasma y requisitos de campo.
- Resolución del problema inverso de diseño de bobinas para stellarators con restricciones físicas múltiples (v_cc, v_cp, v_kappa, v_B).
- Optimización Augmented-Lagrangian diferenciable desenrollada en 20 etapas dentro del propio grafo.
- Ejecución en CPU mediante CPUExecutionProvider sin dependencias de GPU ni ficheros externos.
- Inferencia determinista y portable en formato ONNX opset 17.
- No soporta tool calling, function calling, agentes ni razonamiento multi-turno (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, visión, audio ni modo thinking.

## Casos de uso

- Diseño exploratorio de bobinas en stellarators: el modelo genera geometrías de bobina y corrientes factibles a partir de un contorno de plasma, sirviendo como punto de partida rápido antes de simulaciones de mayor fidelidad.
- Evaluación comparativa en el benchmark CoilStellaration: se integra directamente en el runner ONNX oficial del leaderboard, permitiendo reproducir el overall_score de 0,9770 sobre el split eval.
- Filtrado previo en pipelines de optimización: al producir soluciones con alta factibilidad estricta (89,90 %), reduce el número de candidatos que pasan a simulaciones costosas de campo magnético.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con CPUExecutionProvider y un único fichero de 29,96 MiB, es adecuado para servidores de evaluación o CI con recursos limitados.
- Generación de warm-starts para optimizadores externos: las salidas del modelo pueden inicializar solvers de física de plasma más lentos, acelerando la convergencia.
- Investigación en PINNs para fusión: sirve como referencia reproducible de cómo comprimir un pipeline de optimización física diferenciable en un grafo ONNX loop-free.
- Análisis de sensibilidad por estrato de dificultad: los resultados desglosados (loose, medium, tight) permiten estudiar el comportamiento del modelo según la dureza de las restricciones.

## Benchmarks y rendimiento

Resultados oficiales del split="eval" (bench_version=1.0, overall_score=0,9770):

| Track / estrato | N | Score medio | Mediana | p10 | Feas >= 0,9 | Feas estricta | Latencia 8 vCPU / shard |
|---|---:|---:|---:|---:|---:|---:|---:|
| fixed_shape | 2.771 | 0,9770 | 1,0000 | 0,9930 | 93,40 % | 89,90 % | 1163,7 ms (mediana 1633,4 ms) |
| fixed_shape/loose | 1.026 | 0,9961 | 1,0000 | 1,0000 | 98,93 % | 98,15 % | 2046,8 ms (shard) |
| fixed_shape/medium | 861 | 0,9694 | 1,0000 | 0,9298 | 91,29 % | 85,95 % | 6521,4 ms (shard) |
| fixed_shape/tight | 884 | 0,9623 | 1,0000 | 0,8761 | 89,03 % | 84,16 % | 7745,3 ms (shard) |

Cumplimiento por restricción (<= 1e-3, N=2.771): v_cc 97,98 %, v_cp 93,54 %, v_kappa 95,34 %, v_B 97,73 % (0 casos fallidos).

Validación sin fuga (val_holdout_suite.pkl):

| Track | N | Score medio | Feas estricta | Loose / Med / Tight estricta |
|---|---:|---:|---:|---|
| fixed_shape | 360 | 0,9822 | 89,72 % | 99,17 % / 85,83 % / 84,17 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU mediante CPUExecutionProvider).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no es el objetivo.
- Cabe en cualquier equipo consumer: el artefacto ocupa 29,96 MiB y no requiere GPU.
- Opciones de despliegue: ONNX Runtime con CPUExecutionProvider; compatible con el runner ONNX del leaderboard de proxima-fusion/coilstellaration.
- Latencia: 1163,7 ms de media y 1633,4 ms de mediana por shard en 8 vCPU; hasta 7745,3 ms en el estrato tight.
- Throughput estimado: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El benchmark CoilStellaration cuenta con otros participantes, pero no se detallan sus especificaciones en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysResNet-LoopFree v4 | no disponible | no aplica | overall_score 0,9770 en fixed_shape | apache-2.0 | ONNX en Hugging Face |
| Alternativas del leaderboard CoilStellaration | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de dominio: solo resuelve el problema inverso de bobinas de stellarator; no es un modelo de lenguaje ni de propósito general.
- Datos de entrenamiento no detallados: no se especifica el número de muestras de entrenamiento ni la composición exacta del dataset, lo que limita la reproducibilidad del entrenamiento.
- Restricción de forma fija: la variante es "fixed_shape"; no se garantiza su generalización a otras topologías de plasma o configuraciones fuera del benchmark.
- Dependencia de la revisión del dataset: los resultados están ligados a la revisión f505cc890ff2f5cf24a6d68f4b5156d0a3fecb5c de proxima-fusion/coilstellaration.
- Factibilidad no perfecta: un 10,10 % de casos no alcanza factibilidad estricta en el split eval, y el estrato tight baja al 84,16 %.
- Latencia variable: hasta 7,7 s por shard en el estrato tight sobre 8 vCPU, lo que puede ser limitante en pipelines de alto volumen.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero no se documentan sesgos en la distribución geométrica de las soluciones.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar la licencia del dataset subyacente para uso en producción.
- Sin garantías de validez física fuera del benchmark: las salidas deben validarse con simulaciones de campo magnético antes de cualquier aplicación real en diseño de reactores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oursdesvosges/coilstellaration-phys-resnet-loopfree-fixed
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Proxima Fusion (organización): https://huggingface.co/proxima-fusion
