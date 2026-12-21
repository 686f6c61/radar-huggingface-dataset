# noemacee/coilstellaration-hybrid-lm-universal

## Resumen

`coilstellaration-hybrid-lm-universal` es un modelo híbrido desarrollado por el usuario noemacee que combina una red neuronal equivariante de warm-start con un solver físico de Levenberg-Marquardt desenrollado, todo compilado en un único grafo ONNX en FP32 de 44,79 MiB y 4.919.205 parámetros. Su propósito no es la generación de texto, sino resolver problemas de diseño de bobinas para reactores de fusión tipo stellarator dentro del benchmark CoilStellaration-Bench de Proxima Fusion, cubriendo tanto la pista `fixed_shape` como `variable_shape`.

El modelo predice formas e intensidades iniciales de filamentos de Fourier de orden 7 a partir de la frontera de plasma normalizada, los requisitos de diseño, el número de periodos de campo y el número de bobinas por semiperiodo. A partir de esa inicialización, un solver de Levenberg-Marquardt aumentado con lagrangianos y física diferenciable refina la solución hasta cumplir restricciones de campo magnético, curvatura, separación bobina-plasma y separación bobina-bobina.

Es relevante porque demuestra un enfoque híbrido aprendizaje-física para ingeniería inversa en fusión: alcanza un 98,53% de aprobación estricta en `variable_shape` (n=750) y un 100% en `fixed_shape` (n=60), con tiempos de evaluación de 261-671 ms en un único núcleo de CPU, sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: red neuronal equivariante de warm-start (coil-token network) + solver LM/AL-LM desenrollado en grafo ONNX |
| Parametros totales | 4.919.205 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo FP32 en ONNX) |
| Idiomas soportados | no disponible (modelo numérico/científico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, FP32) |

## Arquitectura y entrenamiento

La arquitectura se compone de dos etapas acopladas en un único grafo ONNX. Primero, una red neuronal equivariante de tipo coil-token network recibe la frontera de plasma normalizada (`boundary_r_cos`, `boundary_z_sin`), las métricas de requisitos, `n_field_periods` y `n_coils_per_half_period`, y predice formas e intensidades iniciales de filamentos de Fourier de orden 7. Los pesos neuronales se destilaron exclusivamente sobre el split `train` del dataset `proxima-fusion/coilstellaration`, usando profesores generados por el solver y pérdidas físicas diferenciables.

La segunda etapa es un solver Levenberg-Marquardt y AL-LM desenrollado con un grafo dinámico de 4 buckets que despacha según `(n_field_periods, n_coils_per_half_period)`. Incluye cribado rápido 16x16 con fallback a una semilla geométrica limpia, salidas tempranas cuando las cuatro restricciones ya superan márgenes de seguridad, evaluación escalonada de campo normal Biot-Savart sobre una rejilla de tablero de ajedrez alineada con DESC (`40x21` primal + `40x20` escalonada, `P_bs=64`), jacobianos `SO(3)` dinámicos con tres niveles de filas activas, separación bobina-bobina bidireccional proyectada por segmentos (`P_cc=224`), holgura bobina-plasma continua proyectada en superficie, curvatura densa con guarda anti-cúspide, resoluciones Cholesky recursivas con equilibrado de Jacobi, reutilización de cuerdas Shamanskii y aceleración geodésica. En colas difíciles se escala a una etapa AL-LM centrada en factibilidad.

## Capacidades

- Predicción de formas e intensidades iniciales de bobinas de stellarator a partir de la frontera de plasma y requisitos de diseño.
- Resolución de problemas de factibilidad física con cuatro restricciones simultáneas: error de campo magnético, curvatura, separación bobina-plasma y separación bobina-bobina.
- Soporte de dos pistas del benchmark: `fixed_shape` y `variable_shape`.
- Despacho dinámico según `n_field_periods` y `n_coils_per_half_period` mediante 4 buckets.
- Salidas consistentes en FP32 con contrato ONNX verificado (cero errores de contrato reportados).
- Ejecución en CPU de un solo núcleo (`OMP_NUM_THREADS=1`), sin dependencia de GPU.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido habitual.

## Casos de uso

- Diseño de bobinas para stellarators en fase de exploración: el modelo genera una semilla factible en milisegundos que puede alimentar un solver físico de mayor fidelidad (DESC u otro) como punto de partida.
- Cribado masivo de configuraciones en pipelines de optimización: con 261-671 ms por caso en un núcleo, permite evaluar miles de fronteras de plasma y requisitos en paralelo sin GPU.
- Búsqueda de equilibrios en el borde de Pareto: la etapa AL-LM final está diseñada para colas difíciles, útil cuando se necesita factibilidad estricta en configuraciones variable-shape exigentes.
- Integración en servicios de inferencia ligeros: al ser un único ONNX de 44,79 MiB, puede desplegarse en contenedores sin dependencias de PyTorch ni CUDA, por ejemplo con ONNX Runtime en CPU.
- Validación rápida en investigación: útil para comprobar si una frontera de plasma propuesta es compatible con bobinas factibles antes de lanzar optimizaciones costosas.
- Generación de profesores sintéticos: los scripts del repositorio (`generate_teachers.py`) permiten reutilizar el solver para producir datos de entrenamiento en nuevos regímenes.
- Benchmarking reproducible: permite replicar las métricas de aprobación estricta y las tasas por métrica sobre el split de evaluación con `eval/eval_oracle.py`.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados con `eval/eval_oracle.py` y scoring DESC de `coilstellaration` en un único núcleo de CPU (`OMP_NUM_THREADS=1`):

| Track | Split | Strict Pass | Loose | Medium | Tight | Mean Score | Tiempo 1-core CPU |
|---|---|---:|---:|---:|---:|---:|---:|
| `variable_shape` | n=750 (250/estrato) | 98,53% (739/750) | 100,0% | 99,6% | 96,0% | 0,9982 | 671 ms |
| `variable_shape` | n=60 (20/estrato, 3x mediana) | 96,67% (58/60) | 100,0% | 100,0% | 90,0% | 0,9975 | 468 ms |
| `fixed_shape` | n=60 (20/estrato, 3x mediana) | 100,0% (60/60) | 100,0% | 100,0% | 100,0% | 1,0000 | 261 ms |

Tasas de aprobación por métrica en `variable_shape` (n=750): error de campo 99,60%, curvatura 99,73%, bobina-plasma 99,47%, bobina-bobina 99,07% (`feas@0.9 = 99,47%`).

## Requisitos de hardware

- VRAM: no aplica en el modo de referencia; la inferencia se ejecuta en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Tamaño en disco: 44,79 MiB para `model.onnx` en FP32.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y no requiere acelerador.
- Cabe en cualquier CPU moderna; el benchmark se midió en un único núcleo con `OMP_NUM_THREADS=1`.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integrable en servicios Python; se descarga con `huggingface_hub.hf_hub_download`.
- Latencia reportada: 261 ms por caso en `fixed_shape` (n=60) y 468-671 ms por caso en `variable_shape` (n=60 y n=750 respectivamente), en un núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Pistas | Strict Pass | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| `noemacee/coilstellaration-hybrid-lm-universal` | Híbrido NN + solver LM ONNX | 4.919.205 | fixed_shape, variable_shape | 100% / 98,53% | MIT | Hugging Face |
| `noemacee/coilstellaration-hybrid-lm-universal-fast` | Híbrido NN + solver LM ONNX (variante rápida) | no disponible | variable_shape | no disponible (menor precisión en colas difíciles según la model card) | no disponible | Hugging Face |
| Solver DESC puro (referencia upstream) | Solver físico numérico | no aplica | ambas | no disponible en la información | no disponible | Upstream `coilstellaration` |

No se han identificado otros modelos comparables en la información disponible. La única alternativa mencionada explícitamente es la variante `-fast` del mismo autor, orientada a un compromiso más rápido con menor precisión en los casos más difíciles.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto, código o razonamiento general.
- Los pesos neuronales y los profesores de destilación se generaron exclusivamente del split `train` de `proxima-fusion/coilstellaration`; el rendimiento fuera de esa distribución no está caracterizado.
- Los márgenes de parada del solver y los hiperparámetros de etapa se iteraron localmente contra el evaluador del benchmark (`eval_oracle.py`), lo que puede introducir sesgo hacia el conjunto de evaluación.
- La pista `variable_shape` muestra una caída notable en la categoría Tight (96,0% en n=750 y 90,0% en n=60), por lo que los equilibrios más exigentes son el punto débil.
- La variante `-fast` existe precisamente porque la universal prioriza factibilidad estricta a costa de velocidad; en producción con restricciones de latencia conviene comparar ambas.
- Solo se distribuye en FP32 ONNX; no hay versiones cuantizadas ni pesos en otros formatos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset `proxima-fusion/coilstellaration` y del benchmark asociado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noemacee/coilstellaration-hybrid-lm-universal
- Variante rápida: https://huggingface.co/noemacee/coilstellaration-hybrid-lm-universal-fast
- Repositorio de código fuente: https://github.com/noemacee/coilstellaration-bench-work
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
