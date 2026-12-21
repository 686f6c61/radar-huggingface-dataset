# noemacee/coilstellaration-hybrid-lm-fixed

## Resumen

`coilstellaration-hybrid-lm-fixed` es un modelo híbrido de red neuronal equivariante más solver físico de Levenberg-Marquardt desplegado como un único grafo ONNX en FP32 puro. Lo publica el usuario noemacee en Hugging Face y está diseñado específicamente para la pista `fixed_shape` (`nfp=3`, `n_coils=5`) del benchmark CoilStellaration-Bench de Proxima Fusion, orientado al diseño de bobinas de stellarators para fusión.

El modelo recibe la frontera normalizada del plasma y las restricciones objetivo, y devuelve un conjunto de filamentos de Fourier de orden 7 para 5 bobinas junto con sus corrientes. Con 3.680.372 parámetros y un repositorio de 19,48 MiB, alcanza un 98,63 % de factibilidad estricta sobre las 2.771 instancias de la partición de evaluación completa de `fixed_shape`, con una latencia media de 279 ms por caso en un único núcleo de CPU.

Su relevancia radica en que combina un warm-start neuronal equivariante con un solver físico desplegado íntegramente en ONNX, lo que permite ejecutar la optimización de bobinas en CPU sin GPU y sin dependencias de frameworks de deep learning, algo poco habitual en este tipo de problemas de física computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante de tokens de bobina (warm-start) + solver Levenberg-Marquardt / augmented Lagrangian desenrollado, exportado como grafo ONNX único |
| Parametros totales | 3.680.372 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 puro (sin cuantizacion; el grafo ONNX se distribuye en FP32) |
| Idiomas soportados | no disponible (no aplica; modelo numerico de fisica) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura tiene dos etapas encadenadas dentro de un mismo grafo ONNX. La primera es un warm-start neuronal equivariante: una red de tokens de bobina de forma fija que predice un conjunto inicial de filamentos de Fourier de orden 7 para 5 bobinas y sus corrientes a partir de la frontera del plasma normalizada y las restricciones objetivo. La segunda es un solver LM / AL-LM compacto desenrollado que refina esa solución inicial.

El solver incluye varias optimizaciones técnicas: tablas de evaluación de superficie `(cos, sin)` de dos matrices para mantener el grafo por debajo de 20 MiB; una rejilla Biot-Savart de tablero de ajedrez alineada con DESC (`40x21` primal + `40x20` escalonada, `P_bs=64`) con jacobianos `SO(3)` de filas activas dinámicas en tres niveles (`24/64/160`); espaciado bidireccional bobina-bobina por punto medio (`P_cc=224`, Top-2 pares más cercanos); holgura bobina-plasma proyectada sobre la superficie; curvatura densa (`P_cv=288`) con barrera anti-cúspide; amortiguación espectral cuadrática; regularización de longitud de arco en el espacio nulo tangencial; detección automática de semillas atrapadas `16x16` con reinicios geométricos; seguimiento lexicográfico de la mejor factibilidad; y rescate final con LM de Lagrangian aumentado.

Los pesos del warm-start neuronal se entrenaron exclusivamente con la partición `train` del dataset `proxima-fusion/coilstellaration`. Los márgenes de parada del solver y los hiperparámetros de cada etapa se iteraron localmente contra el evaluador del benchmark (`eval_oracle.py`). No se especifica en la información disponible el número de tokens ni la composición detallada del dataset de entrenamiento.

## Capacidades

- Predicción de configuraciones de bobinas de stellarator (5 bobinas, filamentos de Fourier de orden 7) y sus corrientes a partir de la frontera del plasma y restricciones objetivo.
- Optimización física integrada: el grafo ONNX incluye el solver LM / AL-LM completo, no solo la red neuronal.
- Evaluación de restricciones geométricas y físicas: curvatura, error de campo, holgura bobina-plasma, espaciado bobina-bobina.
- Detección automática de semillas atrapadas y reinicios geométricos.
- Ejecución en CPU de un solo núcleo con ONNX Runtime (`CPUExecutionProvider`).
- No soporta tool calling, agentes, razonamiento multi-paso conversacional ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Diseño de bobinas para stellarators en la pista `fixed_shape`: el modelo devuelve directamente un conjunto de 5 bobinas y corrientes que cumplen las restricciones de factibilidad estricta en el 98,63 % de los casos de la partición de evaluación, lo que permite generar candidatos iniciales viables sin partir de cero.
- Warm-start para solvers de optimización de mayor fidelidad: al producir una solución inicial ya factible, se puede alimentar a optimizadores físicos más costosos (por ejemplo, DESC completo) para reducir el número de iteraciones necesarias.
- Evaluación rápida de configuraciones de plasma: con 279 ms por caso en CPU de un solo núcleo, es viable explorar miles de fronteras de plasma en minutos para filtrar candidatos antes de simulaciones caras.
- Integración en pipelines de CI/CD de investigación en fusión: al ser un único archivo ONNX de 19,48 MiB con licencia MIT, se puede versionar y ejecutar en entornos sin GPU como paso de validación de configuraciones.
- Generación de datasets sintéticos de bobinas factibles: el modelo puede producir soluciones etiquetadas como factibles para entrenar o validar otros modelos de diseño de bobinas.
- Despliegue en entornos de recursos limitados: la ejecución en CPU con ONNX Runtime permite usar el modelo en portátiles o servidores sin acelerador, útil para grupos de investigación sin acceso a clústeres GPU.
- Reproducción y comparación en el benchmark CoilStellaration-Bench: sirve como referencia de línea base para la pista `fixed_shape` con métricas publicadas por estrato (loose, medium, tight).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la partición de evaluación de `fixed_shape`, evaluados con `eval/eval_oracle.py` y scoring DESC de `coilstellaration` en un único núcleo de CPU fijado (`OMP_NUM_THREADS=1`):

| Track | Eval Split | Strict Pass | Loose | Medium | Tight | Mean Score | 1-Core CPU Time |
|---|---|---:|---:|---:|---:|---:|---:|
| `fixed_shape` | `n=2771` (split completo) | 98,63 % (2733/2771) | 99,90 % (1025/1026) | 98,95 % (852/861) | 96,83 % (856/884) | 0,9974 | 279 ms |
| `fixed_shape` | `n=60` (20/estrato, mediana de 3) | 100,0 % (60/60) | 100,0 % | 100,0 % | 100,0 % | 1,0000 | 208 ms |

Tasas de paso por métrica en el split completo (`n=2.771`): curvatura 99,71 %, error de campo 99,35 %, holgura bobina-plasma 99,17 %, espaciado bobina-bobina 99,13 % (`feas@0.9 = 99,06 %`, `tight p10 = 1,0000`, tiempo total de evaluación 16,2 min). Cero casos fallidos y cero errores de contrato ONNX según la model card.

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecución en CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no disponibles ni necesarias; el grafo ONNX de 19,48 MiB puede ejecutarse en cualquier CPU.
- Cabe en cualquier equipo: 19,48 MiB de disco y 3.680.372 parámetros en FP32.
- Opciones de despliegue: ONNX Runtime (proveedor CPU, configuración de un hilo intra-op e inter-op según el ejemplo de la model card); no se indican otras opciones de despliegue.
- Latencia y throughput: 279 ms de media por caso en un único núcleo de CPU sobre el split completo de 2.771 instancias; 208 ms en el subconjunto de 60 casos. Tiempo total de evaluación del split completo: 16,2 minutos.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Se trata de un modelo específico para la pista `fixed_shape` del benchmark CoilStellaration-Bench y no se dispone de datos de otras soluciones comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a la pista `fixed_shape` (`nfp=3`, `n_coils=5`); no cubre otras pistas del benchmark ni otras configuraciones de número de periodos de campo o número de bobinas.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento conversacional, tool calling ni multilingüismo.
- Las tasas de factibilidad publicadas corresponden a la partición de evaluación del benchmark; el rendimiento en configuraciones fuera de la distribución de entrenamiento no está documentado.
- Los pesos del warm-start se entrenaron solo con la partición `train` de `proxima-fusion/coilstellaration`; no se especifica la composición ni el tamaño del dataset.
- Los márgenes de parada del solver y los hiperparámetros se ajustaron contra el evaluador del benchmark, lo que puede introducir sesgo hacia esa métrica concreta.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrecen garantías ni soporte.
- No se han documentado sesgos, riesgos de alucinación en el sentido habitual (no aplica a un modelo numérico), ni limitaciones de contexto o idioma relevantes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/noemacee/coilstellaration-hybrid-lm-fixed
- Código fuente: https://github.com/noemacee/coilstellaration-bench-work (`export_fixed_solver.py`, `train_fixed_warmstart.py`)
- Benchmark CoilStellaration-Bench (Proxima Fusion): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: `proxima-fusion/coilstellaration`
