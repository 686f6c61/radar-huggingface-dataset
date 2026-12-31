# SergioHC95/stellarcoil-sp-fix-s-r2

## Resumen

StellarCoil-SP-Fix-S-R2 (`fixed_shape`) es un generador de conjuntos de bobinas para stellarators de fusión formulado como un modelo ONNX de paso único y equivariante a la física, entrenado para la pista `fixed_shape` (`NFP=3`, `Nc=5`) del benchmark CoilStellaration. Lo desarrolla el usuario SergioHC95 y se publica bajo licencia Apache 2.0.

El modelo resuelve el problema inverso de generar configuraciones de bobinas viables a partir de una frontera de plasma, sustituyendo bucles de optimización iterativa por una inferencia de unos 0,18 ms (proyección en Hugging Face Spaces) y 0,21 ms medidos en x86_64 con 8 hilos. Con 1.834.129 parámetros y un artefacto de 1,94 MiB, es lo bastante pequeño para ejecutarse en CPU sin GPU dedicada.

Su relevancia actual reside en que el entrenamiento se realizó con higiene estricta respecto al conjunto de evaluación oficial (`no_eval_training`), con verificación verbatim sobre 1.000 muestras estratificadas de `val_test` empleando las utilidades oficiales de DESC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP en marco toroidal local rotado, con skip analítico del eje de plasma y calibración afín de requisitos split-half de 0 operaciones |
| Parametros totales | 1.834.129 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de paso único; no es un modelo de secuencia) |
| Tipos de cuantizacion | INT8 por canal (x86_64) |
| Idiomas soportados | No disponible (modelo físico-numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 2.032.432 bytes / 1,94 MiB) |
| Pista del benchmark | `fixed_shape` (`NFP=3`, `Nc=5`) |
| SHA-256 del artefacto | `d0d918590d41cb7826b4cea931226b9bee2af4c981e7f90316994364a4186cc1` |

## Arquitectura y entrenamiento

La arquitectura es un ResMLP que opera en un marco toroidal local rotado, con una conexión residual analítica del eje de plasma y una calibración afín de requisitos basada en split-half sin operaciones. La salida se cuantiza a INT8 por canal para ejecución en x86_64. El modelo es de paso único (single-pass): produce directamente los parámetros del coilset sin optimización iterativa posterior.

El entrenamiento empleó exclusivamente `train_fit` del split `train` de `proxima-fusion/coilstellaration`, con fronteras de plasma disjuntas por construcción, aumentado con fronteras limpias y deduplicadas del conjunto no-`eval` extraídas de `proxima-fusion/constellaration` (verificadas con `8-gauge L_inf > 1e-3` y solapamiento nulo frente a `eval`, `val_dev` y `val_test`). El autor declara exposición cero al conjunto `eval` oficial. No se especifica en la información disponible el número de tokens, el volumen exacto de muestras de entrenamiento ni si hubo etapas de RLHF/DPO (no aplica a un modelo físico-numérico).

## Capacidades

- Generación de conjuntos de bobinas de stellarator a partir de una frontera de plasma en la pista `fixed_shape` (`NFP=3`, `Nc=5`).
- Inferencia de paso único en formato ONNX, ejecutable en CPU x86_64 sin dependencias de GPU.
- Cuantización INT8 por canal, con huella de memoria inferior a 2 MiB.
- Equivariancia física incorporada mediante el marco toroidal local rotado y la conexión residual del eje de plasma.
- Latencia muy baja: 0,2118 ms en x86_64 con 8 hilos y 0,1820 ms proyectados en Hugging Face Spaces.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no tratarse de un modelo lingüístico.
- Cumple restricciones de ingeniería mediante la calibración afín de requisitos split-half.

## Casos de uso

- Exploración rápida de diseños en el benchmark CoilStellaration: el modelo evalúa en menos de 0,22 ms por candidata una frontera de plasma `fixed_shape`, lo que permite cribar miles de configuraciones en pocos minutos antes de lanzar optimizadores costosos.
- Generación de inicializaciones para optimizadores de bobinas: las salidas del modelo (feasibilidad estricta del 65,80 % en `val_test`) sirven como punto de partida para métodos iterativos que refinan soluciones con criterios de ingeniería más exigentes.
- Evaluación en entornos sin GPU: al ocupar 1,94 MiB y ejecutarse en CPU, permite reproducir experimentos o ejecutar inferencia en portátiles, contenedores ligeros o nodos de clúster sin acelerador.
- Integración en demostraciones interactivas (Hugging Face Spaces): la latencia proyectada de 0,1820 ms hace viable generar coilset al vuelo mientras el usuario modifica la frontera de plasma.
- Cribado bajo múltiples umbrales de factibilidad: con tasas estrictas del 43,24 % (tight), 61,81 % (medium) y 94,63 % (loose), el modelo puede alimentar variantes del benchmark donde se relajen los criterios de estricta factibilidad.
- Educación e investigación sobre fusión por confinamiento magnético: proporciona un oráculo rápido y abierto (Apache 2.0) para estudiar la relación entre geometría de plasma y configuraciones de bobinas sin necesidad de infraestructura de optimización.
- Reproducibilidad de experimentos en el benchmark: el artefacto ONNX con SHA-256 identificado permite verificar resultados de forma determinista en pipelines de CI.

## Benchmarks y rendimiento

Resultados sobre `val_test` (`n = 1.000`, estratificado) con las utilidades oficiales `metrics_utils_v2` de DESC:

| Pista | Factibilidad estricta | Puntuación media | Tight / Med / Loose estricta | Latencia x86_64 8T → proyección HF |
|---|---:|---:|---|---|
| `fixed_shape` (1.000) | 0,6580 | 0,8781 | 43,24 % / 61,81 % / 94,63 % | 0,2118 ms → 0,1820 ms |

No se han publicado en la información disponible resultados frente a modelos similares en otras métricas (MMLU, HumanEval, GSM8K u otras) al no tratarse de un modelo lingüístico.

## Requisitos de hardware

- VRAM estimada: ~0 MiB (inferencia en CPU); el artefacto ONNX ocupa 1,94 MiB en disco.
- GPU recomendadas: no requiere GPU; ejecutable en cualquier CPU x86_64. Opcionalmente, puede ejecutarse en cualquier GPU vía runtime ONNX.
- Cabe en cualquier GPU de consumo y en la mayoría de dispositivos embebidos con soporte ONNX, dado su tamaño inferior a 2 MiB.
- Opciones de despliegue: ONNX Runtime (x86_64 recomendado por la cuantización INT8 por canal), Hugging Face Spaces (latencia proyectada 0,1820 ms) y contenedores ligeros con Python + onnxruntime.
- Latencia y throughput medidos: 0,2118 ms por inferencia en x86_64 con 8 hilos (aproximadamente 4.700 inferencias/s en un solo hilo de cómputo paralelo, supeditado al coste de cargar las entradas); proyección de 0,1820 ms en Hugging Face Spaces.

## Comparativa con modelos similares

No se dispone de información sobre modelos alternativos comparables de generación de coilset en la información proporcionada.

| Modelo | Dominio | Parámetros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-SP-Fix-S-R2 | Generación de bobinas CoilStellaration (`fixed_shape`) | 1.834.129 | ONNX (INT8) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance restringido: el modelo solo cubre la pista `fixed_shape` con `NFP=3` y `Nc=5`; no genera configuraciones para otras pistas del benchmark.
- Factibilidad no perfecta: en `val_test` la factibilidad estricta media es del 65,80 % (43,24 % en régimen tight); el 34,20 % restante de las salidas no es estrictamente factible y requiere post-procesado u optimización.
- Especialización física: la salida puede ser incorrecta fuera de la distribución de fronteras similar a la de los conjuntos de entrenamiento; la información no detalla el alcance de generalización a geometrías atípicas o extremas.
- No apto para uso lingüístico ni conversacional: carece de contexto, tokenizador de texto y capacidades de razonamiento simbólico.
- Cuantización INT8: la cuantización por canal puede introducir errores numéricos aproximados frente a una versión en punto flotante; en ingeniería de fusión conviene validar la factibilidad de cada salida con las métricas oficiales.
- Licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones de campo de uso; aun así, deben verificarse las obligaciones de atribución sobre los datos y benchmarks citados (arXiv:2611.12689 y arXiv:2506.19583).
- Advertencia de producción: el rendimiento está medido sobre 1.000 muestras de `val_test`; la varianza en conjuntos de tamaños reducidos u otras distribuciones no se especifica en la información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-sp-fix-s-r2
- Benchmark CoilStellaration (Hugging Face Spaces): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset `proxima-fusion/coilstellaration`: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset `proxima-fusion/constellaration`: https://huggingface.co/datasets/proxima-fusion/constellaration
- Paper CoilStellaration (Ewers et al.): https://arxiv.org/abs/2611.12689
- Paper ConStellaration (Cadena et al.): https://arxiv.org/abs/2506.19583
