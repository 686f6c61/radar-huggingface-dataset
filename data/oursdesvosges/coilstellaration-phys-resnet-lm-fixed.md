# Oursdesvosges/coilstellaration-phys-resnet-lm-fixed

## Resumen

PhysResNet-LM v5 (Fixed-Shape) es un modelo de optimización física para el diseno de bobinas de reactores de fusión tipo stellarator, desarrollado por el usuario Oursdesvosges para el benchmark CoilStellaration de Proxima Fusion. No es un modelo de lenguaje en el sentido convencional pese a su nombre: es una red neuronal physics-informed que combina un ResNet condicionado por FiLM con un solver de programación cuadrática secuencial (SQP) en punto flotante de doble precisión, empaquetado como un único fichero ONNX autocontenido de 33 MiB.

El modelo resuelve el problema inverso de generar geometrías de bobinas (coordenadas x, y, z y corrientes) que satisfagan simultáneamente restricciones de campo magnético, curvatura, separación entre bobinas y distancia al plasma, dado un contorno de plasma y unos requisitos de métricas. Integra un atlas conforme de inicialización, un módulo de bypass planar de holgura y un mecanismo de reparación basado en Dual-FISTA con equilibrado de filas para proyectar soluciones infactibles hacia la región factible.

Es relevante porque obtiene una puntuación media de 0,9915 sobre 2.771 casos del split de evaluación oficial, con un 95,78% de factibilidad estricta, ejecutándose en CPU convencional (8 vCPU) con latencias medianas de 968 ms en el estrato loose y hasta 14 s en los estratos tight. Todo el modelo cabe en un solo fichero ONNX de 33 MiB, sin ficheros de datos externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet physics-informed condicionado por FiLM (3 CorrectorStage) + solver SQP Dual-FISTA en fp64, empaquetado como grafo ONNX con Loop |
| Parámetros totales | no disponible (fichero ONNX de 33,00 MiB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; entradas tensoriales de contorno y métricas) |
| Tipos de cuantización | no disponible (pesos en fp64 dentro del grafo ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numérico/físico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, fichero único `phys_resnet_lm_fixed.onnx`, sin ficheros `.data` externos) |

## Arquitectura y entrenamiento

La arquitectura se organiza en varias capas. En la base hay un `PhysResNet` condicionado por FiLM con tres `CorrectorStage` diferenciables, fusionado con un `ConformalAtlasInit` para el arranque en caliente. Sobre eso se apoya una capa `NeuralRegcoilLayer` en fp64 con tres multiplicadores lambda `[40, 40]`, un `PlanarFastBypassModule` de holgura analítica y un solver principal implementado como `Loop` ONNX con `K=9`, `max_iters=64`, factorización de Cholesky bloqueada en fp64 (`blocked_chol_fp64`), `lm_n_coil_pts=128`, `chk_res=48` y `chk_n_coil_pts=192`. Tras el bucle de Augmented Lagrangian se aplica una reparación SQP gated con Dual-FISTA (4 rondas, 24 iteraciones Nesterov FISTA en fp64) con equilibrado exacto de normas de fila y Jacobianos de conjunto activo Top-K puntuales sobre campo, curvatura, separación al plasma y segmentos tangentes de bobina.

El entrenamiento no está documentado en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas). Lo que sí se especifica es la metodología de selección: el modelo se eligió estrictamente sobre `val_holdout_suite.pkl` (split de validación retenido, N=360, sin fuga del split de evaluación) como `v5w3_lmf_b2.onnx`, con una puntuación media de 0,9950 y un 97,50% de factibilidad estricta en ese conjunto. El dataset base es `proxima-fusion/coilstellaration` en la revisión `f505cc890ff2f5cf24a6d68f4b5156d0a3fecb5c`.

Las innovaciones técnicas destacables incluyen: cuadratura de superficie en 4 fases con escalado por `N_c` y memoria de Jacobiano `MEMORY=3` en fp64; suelo absoluto de holgura (`abs_gap`); Hessiano look-ahead PSD desacoplado (`eps_h`); distancia bobina-bobina de segmentos tangentes 2D-BLAS con Jacobiano analítico por teorema de la envolvente; poda de simetría de imagen cercana con `NFP` dinámico y `NJ=3`; y bypass planar de círculo de holgura.

## Capacidades

- Generación de geometrías de bobinas para stellarators: produce coordenadas `coil_x_n`, `coil_y_n`, `coil_z_n` y corrientes `currents` a partir de un contorno de plasma y métricas de requisitos.
- Satisfacción de restricciones físicas múltiples: campo magnético (`v_B`), curvatura (`v_kappa`), separación bobina-plasma (`v_cp`) y separación bobina-bobina (`v_cc`), con cumplimiento por restricción superior al 97,8% en el split de evaluación.
- Optimización con Augmented Lagrangian en fp64: el solver interno resuelve el problema de minimización con restricciones mediante AL y reparación SQP.
- Reparación de factibilidad: el módulo Dual-FISTA proyecta soluciones infactibles hacia la región factible mediante minimización de desplazamiento con restricciones lineales.
- Inferencia en CPU: el grafo ONNX está diseñado para ejecutarse con `CPUExecutionProvider`, sin necesidad de GPU.
- Compatibilidad con el runner ONNX del leaderboard de `proxima-fusion/coilstellaration`: las entradas y salidas coinciden con la interfaz oficial.
- No soporta tool calling, agentes, razonamiento multi-paso lingüístico ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Optimización de bobinas en diseno de stellarators: dado un contorno de plasma y unos requisitos de métricas, el modelo genera una configuración de bobinas factible que puede integrarse en un pipeline de diseno conceptual para evaluar rápidamente variantes geométricas.
- Evaluación de factibilidad en producción de diseno: el modelo puede ejecutarse sobre lotes de contornos para filtrar configuraciones que no cumplen las restricciones físicas antes de pasar a simulaciones de mayor fidelidad, gracias a su factibilidad estricta del 95,78%.
- Benchmarking reproducible: al ser un fichero ONNX único de 33 MiB compatible con el runner oficial, sirve como referencia reproducible en comparaciones de algoritmos de optimización de bobinas.
- Prototipado en CPU sin GPU: equipos sin acceso a aceleradores pueden ejecutar el modelo en 8 vCPU con latencias medianas por debajo de 1 s en el estrato loose, lo que permite iterar en estaciones de trabajo convencionales.
- Investigación en optimización con restricciones: la combinación de AL, SQP y Dual-FISTA con equilibrado de filas es reutilizable como referencia para problemas de optimización física con restricciones no lineales.
- Integración en pipelines de CI/CD de investigación: el modelo puede ejecutarse como paso de verificación automática en repositorios de diseno de reactores, validando que las geometrías generadas cumplen las tolerancias (`<= 1e-3`) antes de fusionar cambios.
- Educación y divulgación: el modelo permite demostrar en un entorno controlado cómo un solver physics-informed resuelve un problema inverso de diseno de bobinas con restricciones reales.

## Benchmarks y rendimiento

Resultados oficiales del split `eval` (`bench_version=1.0`, `overall_score=0.9915`):

| Track / estrato | N | Puntuación media | Mediana | p10 | Factibilidad >= 0.9 | Factibilidad estricta | Latencia 8 vCPU / shard |
|---|---:|---:|---:|---:|---:|---:|---:|
| `fixed_shape` | 2.771 | 0,9915 | 1,0000 | 1,0000 | 98,16% | 95,78% | 1740,3 ms (mediana 968,4 ms) |
| `fixed_shape/loose` | 1.026 | 0,9991 | 1,0000 | 1,0000 | 99,71% | 99,42% | 2400,1 ms (shard) |
| `fixed_shape/medium` | 861 | 0,9850 | 1,0000 | 1,0000 | 97,10% | 93,26% | 13095,9 ms (shard) |
| `fixed_shape/tight` | 884 | 0,9889 | 1,0000 | 1,0000 | 97,40% | 94,00% | 14035,1 ms (shard) |

Cumplimiento por restricción (`<= 1e-3`, N=2.771): `v_cc` 99,21%, `v_cp` 97,87%, `v_kappa` 97,98%, `v_B` 98,38%, con 0 casos fallidos.

Validación retenida sin fuga (`val_holdout_suite.pkl`):

| Track | N | Puntuación media | Factibilidad estricta |
|---|---:|---:|---:|
| `fixed_shape` | 360 | 0,9950 | 97,50% |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con `CPUExecutionProvider`. El fichero ONNX ocupa 33,00 MiB, por lo que la memoria RAM necesaria es reducida (del orden de cientos de MiB incluyendo buffers del solver).
- GPU recomendadas: no se documentan; el modelo está optimizado para CPU. Podría ejecutarse en GPU vía ONNX Runtime con `CUDAExecutionProvider`, pero no se proporcionan datos de rendimiento en ese modo.
- CPU: el benchmark oficial usa 8 vCPU; latencias medianas de 968,4 ms en el estrato loose y hasta 14 s en los estratos tight.
- Cabe en cualquier equipo consumer: no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), compatible con el runner ONNX del leaderboard de `proxima-fusion/coilstellaration`.
- Latencia y throughput: 1740,3 ms de media por shard en `fixed_shape` (mediana 968,4 ms); 2400,1 ms en loose, 13095,9 ms en medium y 14035,1 ms en tight.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (optimización de bobinas de stellarators con solver physics-informed empaquetado como ONNX) para establecer una comparación de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el benchmark CoilStellaration y en el track `fixed_shape`; no es generalizable a otros problemas de optimización sin reentrenamiento.
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas simbólicas ni razonamiento lingüístico.
- El rendimiento depende del estrato: la factibilidad estricta cae al 93,26% en medium y al 94,00% en tight, frente al 99,42% en loose.
- Las latencias en los estratos medium y tight (13-14 s por shard en 8 vCPU) pueden ser prohibitivas para aplicaciones interactivas.
- La información de entrenamiento (datos, número de ejemplos, metodología) no está documentada, lo que dificulta evaluar sesgos o generalización fuera del benchmark.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar la compatibilidad con la licencia del dataset `proxima-fusion/coilstellaration` y con las condiciones del benchmark.
- El modelo se seleccionó sobre un conjunto de validación retenido de 360 casos; el rendimiento en distribuciones de plasma fuera de ese conjunto no está garantizado.
- No se documentan sesgos físicos conocidos ni riesgos de alucinación en el sentido habitual, pero el solver puede devolver soluciones infactibles en casos límite (4,22% de casos no estrictamente factibles en `fixed_shape`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oursdesvosges/coilstellaration-phys-resnet-lm-fixed
- Dataset CoilStellaration de Proxima Fusion: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Repositorio del benchmark CoilStellaration: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible en la información proporcionada
