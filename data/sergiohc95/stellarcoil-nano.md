# SergioHC95/stellarcoil-nano

## Resumen

StellarCoil-Nano (`fixed_shape`) es un predictor neuronal de bobinas (coilset) para el benchmark CoilStellaration, desarrollado por el usuario SergioHC95 y publicado bajo licencia Apache 2.0. Se trata de un modelo de inferencia en un solo paso que, a partir de la geometría de la frontera del plasma estrellarador (`boundary_r_cos`, `boundary_z_sin`) y de cuatro metricas de requisitos, predice directamente los coeficientes de Fourier de las bobinas y sus corrientes normalizadas. Su proposito es sustituir o acelerar el bucle de optimizacion clasico en el diseno de estrellaradores de fusion, ofreciendo una aproximacion inicial de bajo coste computacional.

El modelo es extremadamente compacto: 16.297 parametros, un grafo ONNX de solo 10 operadores y un archivo de 66.034 bytes (64,5 KiB) con opset 20 e IR 10, sin operadores personalizados ni subgrafos. La arquitectura es una red de tipo perceptron multicapa minimalista: entrada de 90 dimensiones, capa oculta de 128 unidades con `Gemm + ReLU`, condicionamiento mediante transformacion de potencia aprendida de las metricas de requisitos, una compuerta multiplicativa aprendida por bobina de forma `[5, 128]` y proyeccion a 27 coeficientes de Fourier (3 ejes x 9 modos) y a las corrientes de las 5 bobinas.

Su relevancia radica en la eficiencia y en la verificacion publicada: se evaluo sobre 1.000 instancias retenidas de `val_test` del track `fixed_shape` obteniendo una puntuacion media de 0,5037 y una tasa de factibilidad estricta de 0,3420, frente a 0,4300 y 0,2870 del modelo comparable `TennysonM/coilstellaration-coillean-nano`. Aun asi, es un modelo de nicho con cero descargas y cero likes en el momento de la ficha, por lo que su adopcion practica es todavia incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward en ONNX (10 operadores): capa `Gemm + ReLU` de 128 unidades, condicionamiento por transformacion de potencia de 4 metricas, compuerta multiplicativa aprendida por bobina `[5, 128]` y proyeccion lineal a coeficientes de Fourier |
| Parametros totales | 16.297 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de prediccion en un solo paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (formato ONNX de precision nativa) |
| Idiomas soportados | no disponible (modelo de fisica/regresion sobre datos numericos, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 20, IR 10, modelo unico de 66.034 bytes / 64,5 KiB) |

## Arquitectura y entrenamiento

El modelo implementa una red neuronal de regresion de un solo paso con representacion de bobinas `FourierXYZCoil` de orden `N = 4`, que corresponde a `2N + 1 = 9` modos de Fourier por eje de bobina. La salida tiene forma `[5, 9]` para cada uno de `coil_x_n`, `coil_y_n` y `coil_z_n`, y `[5]` para el vector `currents`. El pipeline recibe las coordenadas de la frontera del plasma (`boundary_r_cos`, `boundary_z_sin`), las concatena y aplana en una entrada de 90 dimensiones, aplica la capa oculta `Gemm + ReLU` (128 unidades), modulariza la activacion con una transformacion de potencia aprendida sobre los cuatro valores de `requirement_metrics`, aplica una compuerta multiplicativa especifica para cada una de las cinco bobinas y proyecta a 27 coeficientes de Fourier mas las corrientes normalizadas.

El entrenamiento se realizo estrictamente con la particion `train` del dataset `proxima-fusion/coilstellaration`, mediante divisiones internas disjuntas por frontera (`train_fit`, `val_dev`, `val_test`). La model card afirma que no hubo exposicion a la particion oficial `eval` durante el entrenamiento, el ajuste de hiperparametros ni la seleccion de modelo. No se documenta el numero de tokens ni el volumen de datos, algo inocuo en un modelo de regresion sobre datos de fisica. El track soportado es `fixed_shape`, con `n_field_periods = 3` y `n_coils_per_half_period = 5`. No se mencionan tecnicas de RLHF, DPO u otras tecnicas de alineacion, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de geometria de bobinas para estrellaradores en el track `fixed_shape`: devuelve coeficientes de Fourier de orden 4 en los tres ejes y las corrientes normalizadas.
- Inferencia en un solo paso: no requiere optimizacion iterativa de bucle externo, lo que reduce drasticamente el coste frente a metodos de optimizacion clasica.
- Condicionamiento por requisitos: incorpora cuatro metricas de `requirement_metrics` mediante una transformacion de potencia aprendida, permitiendo adaptar la salida a restricciones especificadas.
- Compuertas por bobina: el mecanismo de gating `[5, 128]` permite un tratamiento diferenciado de cada una de las cinco bobinas de la media vuelta.
- Portabilidad en ONNX: sin operadores personalizados ni subgrafos, compatible con ejecutores ONNX estandar en CPU.
- Latencia muy baja: entre 13,2 y 13,8 microsegundos por inferencia en x86_64 segun los datos publicados.
- No soporta generacion de texto, razonamiento verbal, codigo, vision ni tool calling: es un modelo de fisica numerico.
- No dispone de modo de pensamiento ni etiquetas think; no aplica.

## Casos de uso

- Arranque de optimizacion en el diseno de estrellaradores: dado un nuevo plasma de frontera, el modelo genera en un solo paso un coilset inicial con coeficientes de Fourier y corrientes, que despues puede refinarse con un optimizador clasico. La latencia de microsegundos permite generar candidatos masivamente.
- Evaluacion de sensibilidad de diseno: al modificar las metricas de requisitos y observar como cambian las corrientes y la geometria de las bobinas, se puede explorar rapidamente el espacio de diseno sin lanzar optimizaciones completas.
- Remuestreo y aumento de datos para investigacion en fusion: el modelo sirve como generador rapido de pares frontera-coilset sobre miles de fronteras de plasma, util en estudios de aprendizaje por refuerzo o comparativas de solvers.
- Bateria de pruebas y regresion en pipelines de investigacion: al ser un modelo deterministico en un solo paso y de tamaño de 64,5 KiB, se puede usar como caso de prueba para validar cambios en utilidades de metricas o en el benchmark CoilStellaration.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecutarlo en portatiles y en contenedores minimos dentro de despliegues en laboratorios o el portátil de investigacion, donde no cabe un optimizador completo.
- Comparacion metodologica de arquitecturas: por su minimo coste y su contrastado rendimiento frente a `coillean-nano`, sirve como linea base para medir mejoras de arquitecturas mas grandes o de optimizadores dedicados en el benchmark.
- Investigacion docente y prototipado rapido: al caber en un archivo de 64,5 KiB y no requerir GPU, permite ilustrar el uso de redes neuronales en problemas de fisica de plasmas con ejecucion directa en CPU.

## Benchmarks y rendimiento

La model card aporta mediciones realizadas sobre 1.000 instancias retenidas y estratificadas de `val_test` del track `fixed_shape` (0 fallos), emparejadas sobre las mismas instancias frente a `TennysonM/coilstellaration-coillean-nano`, con la herramienta oficial DESC `metrics_utils_v2`.

| Estrato (`n`) | Factibilidad estricta (`StellarCoil-Nano` vs. `coillean-nano`) | Puntuacion media (`StellarCoil-Nano` vs. `coillean-nano`) |
|---|---:|---:|
| Todos (`1.000`) | 0,3420 vs. 0,2870 (+0,0550, z = +6,98) | 0,5037 vs. 0,4300 (+0,0736, z = +20,36) |
| Loose (`386`) | 0,7979 vs. 0,6917 | 0,9252 vs. 0,8688 |
| Medium (`324`) | 0,1049 vs. 0,0617 | 0,3533 vs. 0,2486 |
| Tight (`290`) | 0,0000 vs. 0,0000 | 0,1106 vs. 0,0487 |

Las cifras de latencia se publican en el formato de pares de procesos alternos frente a `coillean-nano`: 0,824x (1 hilo: 13,3 µs), 0,825x (4 hilos: 13,2 µs) y 0,916x (8 hilos: 13,8 µs). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval o similares) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU en la configuracion publicada, ya que la model card verifica latencia en x86_64 CPU. A cualquier GPU le basta un espacio minimo para el grafo y las entradas.
- GPU recomendadas: no es necesario usar GPU; con una Placa de CPU x86_64 moderna se obtienen los 13,2 a 13,8 microsegundos publicados. En caso de usar GPU, cualquier tarjeta consumer es suficiente (por ejemplo RTX 4090, RTX 3090 o incluso GPUs integradas basicas).
- Cabe en consumidor: si, es un modelo de 64,5 KiB en disco y 16.297 parametros, ejecutable en cualquier sistema x86_64 (incluido CPU sin GPU). Incluso cabe en un equipo de bajo coste.
- Opciones de despliegue: ONNX Runtime, con ejecutores estandar compatibles con opset 20 e IR 10. No se recomienda ni publica soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no aplican.
- Latencia y throughput estimados: 13,3 µs con 1 hilo, 13,2 µs con 4 hilos y 13,8 µs con 8 hilos en x86_64, segun la model card. No se documenta throughput, aunque por extrapolacion directa el orden de magnitud es de decenas de miles de inferencias por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-Nano (`fixed_shape`) | 16.297 (ONNX, 64,5 KiB) | CoilStellaration, track `fixed_shape` | Factibilidad estricta 0,3420; puntuacion media 0,5037 (1.000 val_test) | Apache 2.0 | Hugging Face: `SergioHC95/stellarcoil-nano` |
| `TennysonM/coilstellaration-coillean-nano` | no disponible | Mismo dominio, track `fixed_shape` | Factibilidad estricta 0,2870; puntuacion media 0,4300 | no disponible | Hugging Face: `TennysonM/coilstellaration-coillean-nano` |
| `coillean` (no nano, si existe) | no disponible | Mismo dominio | no disponible en la informacion disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializacion estricta al track `fixed_shape` con `n_field_periods = 3` y `n_coils_per_half_period = 5`: no cubre otras configuraciones del benchmark.
- No es un modelo de lenguaje: no admite prompts, generacion de texto ni tool calling; su uso es exclusivamente de regresion sobre datos numericos de fisica.
- La model card no documenta sesgos, alucinaciones en sentido linguistico ni comportamiento fuera de la distribucion de `train` del dataset `proxima-fusion/coilstellaration`.
- En el estrato `Tight` la tasa de factibilidad estricta es 0,0000 tanto en este modelo como en el comparado, lo que indica que las instancias mas restringidas no se resuelven de forma fiable con esta arquitectura en un solo paso.
- En el estrato `Medium` la factibilidad estricta baja a 0,1049, un rendimiento claramente moderado.
- Los datos verificados proceden de una evaluacion local por el propio autor del modelo; no hay evidencia independiente publicada en el momento de esta ficha.
- No se documentan restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial con atribucion, pero no se aporta informacion sobre patentes ni condiciones adicionales del benchmark.
- Cero descargas y cero likes en el momento de esta ficha, lo que limita la evidencia externa de validacion por terceros.
- No se documenta el número de instancias de entrenamiento ni el muestreo, por lo que no es posible estimar el sesgo de la cobertura del espacio de fronteras.
- El formato ONNX opset 20 puede no ser aceptado por ejecutores antiguos; verificar compatibilidad antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-nano
- Benchmark (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Modelo comparable: https://huggingface.co/TennysonM/coilstellaration-coillean-nano
- Paper CoilStellaration (referencia citada): arXiv:2611.12689
- Paper ConStellaration (referencia citada): arXiv:2506.19583
