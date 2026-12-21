# noemacee/coilstellaration-hybrid-lm-universal-fast

## Resumen

`coilstellaration-hybrid-lm-universal-fast` es un modelo híbrido de optimización numérica publicado por el usuario `noemacee` para el benchmark CoilStellaration de Proxima Fusion, orientado al diseño de bobinas de stellarators para fusión por confinamiento magnético. No es un modelo de lenguaje generativo convencional: combina una red neuronal equivariante de "warm-start" (que predice bobinas y corrientes iniciales en armónicos de Fourier de orden 7) con un solver Levenberg-Marquardt desplegado (unrolled) en formato ONNX.

El modelo soporta los dos tracks del benchmark (`fixed_shape` y `variable_shape`) con 4.928.009 parámetros y un tamaño de artefacto de 43,30 MiB. Su propuesta es un compromiso explícito velocidad/precisión: sacrifica aproximadamente 0,8 puntos porcentuales de factibilidad estricta en `variable_shape` a cambio de una latencia entre un 16 % y un 25 % menor en CPU de un solo núcleo respecto a `noemacee/coilstellaration-hybrid-lm-universal`.

Es relevante porque demuestra un patrón de despliegue poco habitual: sustituir un bucle de optimización física iterativo por un grafo ONNX parcialmente desplegado y ejecutable en CPU con un solo hilo, sin GPU, manteniendo tasas de éxito superiores al 96 % en evaluación estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: red neuronal equivariante de warm-start (coil-token NN) + solver LM/AL-LM desplegado en grafo ONNX |
| Parametros totales | 4.928.009 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (artefacto ONNX en float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) |
| Tamano del artefacto | 43,30 MiB |
| Tracks soportados | `fixed_shape`, `variable_shape` |
| Entradas | `boundary_r_cos`, `boundary_z_sin`, `requirement_metrics`, `n_field_periods`, `n_coils_per_half_period` |
| Salidas | `coil_x_n`, `coil_y_n`, `coil_z_n`, `currents` |
| Dataset de entrenamiento | `proxima-fusion/coilstellaration` (solo split `train`) |
| Repositorio | Tamaño reportado 0.0 GB, 0 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura tiene dos etapas encadenadas. La primera es una red neuronal equivariante de tipo coil-token que predice bobinas y corrientes iniciales en armónicos de Fourier de orden 7 para configuraciones arbitrarias de `(n_field_periods, n_coils_per_half_period)`. Esta red se entrenó estrictamente con el split `train` del dataset `proxima-fusion/coilstellaration`.

La segunda etapa es un solver Levenberg-Marquardt / augmented Lagrangian desplegado en un grafo dinámico de 4 buckets. Calcula residuales de campo magnético Biot-Savart por etapas sobre una malla primal de 1.800 puntos más una malla escalonada de tipo tablero de ajedrez de 30x30. Incluye espaciado bobina-bobina exacto y bidireccional con proyección de segmentos (`P_cc=224` con puntos medios de arista), holgura continua bobina-plasma, curvatura densa con barrera anti-cúspide, resoluciones de Cholesky recursivo con equilibrado de Jacobi, reutilización de cuerdas de tipo Shamanskii, aceleración geodésica, seguimiento lexicográfico de factibilidad y una etapa final de LM con Lagrangian aumentado.

Las innovaciones destacables son la combinación de un warm-start aprendido con un solver físico desplegado, y la reutilización de factorizaciones (Shamanskii) para reducir el coste por iteración. Los márgenes de parada del solver y los hiperparámetros de las etapas se ajustaron localmente contra el evaluador del benchmark (`eval_oracle.py`), lo que conviene tener en cuenta como posible fuente de sobreajuste al evaluador.

## Capacidades

- Predicción de bobinas de stellarator (geometría 3D) y corrientes a partir de la frontera del plasma y los requisitos de diseño.
- Soporte de dos tracks del benchmark: `fixed_shape` y `variable_shape`.
- Generalización a configuraciones variables de `n_field_periods` y `n_coils_per_half_period` mediante entradas enteras explícitas.
- Optimización física diferenciable desplegada: residuales de campo magnético, espaciado bobina-bobina, holgura bobina-plasma y curvatura con barrera anti-cúspide.
- Ejecución en CPU de un solo núcleo con ONNX Runtime (`CPUExecutionProvider`), sin dependencia de GPU.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Warm-start de optimizaciones de bobinas en pipelines de diseño de stellarators: el modelo devuelve una configuración inicial de Fourier de orden 7 y corrientes que reduce el número de iteraciones del solver físico posterior.
- Evaluación rápida de configuraciones candidatas en CPU: con latencias de 248 a 562 ms por caso en un solo núcleo, permite cribar cientos de geometrías de plasma antes de lanzar optimizaciones costosas en GPU o clúster.
- Integración en CI/CD de código de física de fusión: al ser un artefacto ONNX de 43,30 MiB con contrato de entradas/salidas fijo, se puede versionar y ejecutar como test de regresión de calidad de bobinas en cada commit.
- Servicio de inferencia en entornos sin GPU: despliegue en contenedores CPU con `onnxruntime` y un hilo por proceso, adecuado para servidores modestos o nodos de borde en laboratorios.
- Generación de datasets sintéticos de bobinas factibles: ejecutando el modelo sobre muestras de fronteras de plasma se obtienen pares (frontera, bobinas) para entrenar o validar otros modelos de surrogate.
- Estudio de compromisos precisión/latencia: comparar esta variante `fast` con la variante `universal` permite elegir el punto de operación según el presupuesto de tiempo del pipeline (por ejemplo, 352 ms frente a 429 ms en `variable_shape` con n=60).
- Validación de restricciones de diseño en `fixed_shape`: con 100 % de aprobación estricta en las 60 muestras evaluadas, sirve como referencia de línea base para comparar nuevos solvers.

## Benchmarks y rendimiento

Evaluación local con `eval/eval_oracle.py` usando el scoring DESC de `coilstellaration` en un núcleo de CPU fijado (`OMP_NUM_THREADS=1`, cero casos fallidos, cero errores de contrato ONNX):

| Track | Split de evaluación | Strict Pass | Loose | Medium | Tight | Mean Score | Tiempo CPU 1 núcleo |
|---|---|---:|---:|---:|---:|---:|---:|
| `variable_shape` | `n=750` (250/estrato) | 97,73 % (733/750) | 100,0 % | 98,8 % | 94,4 % | 0,9973 | 562 ms |
| `variable_shape` | `n=300` (100/estrato) | 99,00 % (297/300) | 100,0 % | 100,0 % | 97,0 % | 0,9969 | 429 ms |
| `variable_shape` | `n=60` (20/estrato, mediana de 3) | 96,67 % (58/60) | 100,0 % | 100,0 % | 90,0 % | 0,9986 | 352 ms |
| `fixed_shape` | `n=60` (20/estrato, mediana de 3) | 100,0 % (60/60) | 100,0 % | 100,0 % | 100,0 % | 1,0000 | 248 ms |

Tasas de aprobación por métrica en `variable_shape` (`n=750`): curvatura 99,73 %, bobina-bobina 99,07 %, error de campo 98,00 %, `feas@0.9 = 99,33 %`.

Comparación declarada por el autor: aproximadamente 0,8 puntos porcentuales menos de factibilidad estricta en `variable_shape` y entre un 16 % y un 25 % menos de latencia en CPU de un solo núcleo frente a `noemacee/coilstellaration-hybrid-lm-universal`.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto ONNX ocupa 43,30 MiB y se ejecuta en CPU.
- GPU recomendadas: no aplica. El autor evalúa con `CPUExecutionProvider` y un hilo (`intra_op_num_threads=1`, `inter_op_num_threads=1`).
- Cabe en cualquier CPU moderna; no se han publicado requisitos mínimos de memoria RAM ni de conjunto de instrucciones.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`) en CPU; el modelo se descarga con `huggingface_hub.hf_hub_download`.
- Latencia estimada: 248 ms por caso en `fixed_shape` y entre 352 y 562 ms por caso en `variable_shape`, según el tamaño del split y el estrato, en un núcleo de CPU fijado.
- Throughput: no disponible de forma explícita; se puede derivar aproximadamente de las latencias anteriores (del orden de 1,8 a 4 casos por segundo por núcleo).

## Comparativa con modelos similares

| Modelo | Parámetros | Tracks | Strict Pass (`variable_shape`) | Latencia CPU 1 núcleo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `noemacee/coilstellaration-hybrid-lm-universal-fast` | 4.928.009 | `fixed_shape`, `variable_shape` | 96,67 %–99,00 % según split | 352–562 ms | MIT | Hugging Face (ONNX) |
| `noemacee/coilstellaration-hybrid-lm-universal` | No disponible | No disponible | Aproximadamente 0,8 pp por encima de la variante `fast` | 16–25 % superior a la variante `fast` | No disponible | Hugging Face |
| Otros solvers del benchmark CoilStellaration | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento lingüístico ni capacidades multilingües.
- Los márgenes de parada del solver y los hiperparámetros de las etapas se ajustaron localmente contra el evaluador del benchmark (`eval_oracle.py`), lo que puede introducir sesgo hacia ese evaluador concreto.
- La red de warm-start se entrenó solo con el split `train` de `proxima-fusion/coilstellaration`; el rendimiento fuera de la distribución de ese dataset no está caracterizado.
- El autor declara una pérdida de aproximadamente 0,8 puntos porcentuales de factibilidad estricta en `variable_shape` frente a la variante `universal`; para casos donde la factibilidad estricta sea crítica conviene usar la variante `universal`.
- La tasa de aprobación estricta varía entre splits (96,67 %, 97,73 % y 99,00 %), por lo que las métricas deben interpretarse con el tamaño y la composición del estrato.
- El repositorio reporta 0 descargas y 0 likes, sin pipeline declarado ni idiomas; no hay señales de adopción ni mantenimiento comunitario.
- Licencia MIT: permite uso comercial y modificación, pero no se han documentado avisos adicionales sobre uso en producción de física de fusión.
- No se han publicado requisitos mínimos de hardware, versiones de `onnxruntime` soportadas ni perfil de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noemacee/coilstellaration-hybrid-lm-universal-fast
- Variante `universal`: https://huggingface.co/noemacee/coilstellaration-hybrid-lm-universal
- Código fuente: https://github.com/noemacee/coilstellaration-bench-work
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: `proxima-fusion/coilstellaration`
