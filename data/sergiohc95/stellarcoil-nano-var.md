# SergioHC95/stellarcoil-nano-var

## Resumen

StellarCoil-Nano-Var es un modelo neuronal ultracompacto en formato ONNX que predice un conjunto de bobinas (coilset) para el benchmark CoilStellaration, orientado al diseno de stellarators en el ambito de la fusion por confinamiento magnetico. Lo desarrolla el usuario SergioHC95 y se publica bajo licencia Apache 2.0, con un unico artefacto `model.onnx` de 113.795 bytes (111,1 KiB).

El modelo resuelve un problema de generacion directa de geometrias de bobinas en una sola pasada: a partir de los coeficientes de la frontera de plasma (`boundary_r_cos`, `boundary_z_sin`) y de cuatro metricas de requisitos, produce los coeficientes de Fourier de cada bobina y las corrientes normalizadas. Con solo 28.124 parametros y 15 operadores ONNX estandar (opset 20, IR 10, sin operadores personalizados ni subgrafos), cubre las dos pistas del benchmark: `fixed_shape` (NFP = 3, Nc = 5) y `variable_shape` (NFP = 2-5, Nc = 4-8).

Su relevancia radica en que sirve como linea base extremadamente ligera y de baja latencia (del orden de 16-21 microsegundos en CPU x86_64) para el benchmark CoilStellaration, y en que reporta mejoras medibles frente a un modelo comparable (`TennysonM/coilstellaration-coillean-nano`) en instancias emparejadas del split `val_test`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward en ONNX (concatenacion + capa `Gemm + ReLU` de 128 unidades + proyeccion a coeficientes de Fourier) |
| Parametros totales | 28.124 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion sobre vector de entrada fijo de 90 dimensiones) |
| Tipos de cuantizacion | No disponible (artefacto ONNX en precision estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo fisico-numerico, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, opset 20, IR 10) |

## Arquitectura y entrenamiento

La arquitectura es una red feed-forward muy compacta implementada con 15 operadores ONNX nativos. La entrada concatena y aplana los coeficientes `boundary_r_cos` y `boundary_z_sin` en un vector de 90 dimensiones; cuatro metricas de requisitos en bruto se transforman mediante una potencia aprendida para condicionar una capa oculta de anchura 128 (`Gemm + ReLU`). A continuacion se selecciona un tensor de puerta multiplicativa por bobina, indexado por `(NFP, Nc)` y empaquetado con forma `[n_coils, 128]`, que modula la representacion oculta. La proyeccion final genera 27 coeficientes de Fourier (3 ejes x 9 modos de un `FourierXYZCoil` de orden N = 4) por bobina, con forma de salida `[n_coils, 9]` para `coil_x_n`, `coil_y_n` y `coil_z_n`, y `[n_coils]` para las corrientes. Las corrientes se emiten como valores normalizados aprendidos.

El entrenamiento se realizo estrictamente sobre el split `train` del dataset `proxima-fusion/coilstellaration`, con particiones internas disjuntas por frontera (`train_fit`, `val_dev`, `val_test`). Segun la model card, no hubo exposicion alguna al split oficial `eval` durante el entrenamiento, el ajuste de hiperparametros ni la seleccion del modelo. No se documentan en la informacion disponible detalles sobre numero de tokens, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Prediccion de conjuntos de bobinas para stellarators en una sola pasada (single-pass) a partir de coeficientes de frontera de plasma.
- Soporte de dos pistas del benchmark CoilStellaration: `fixed_shape` (NFP = 3, Nc = 5) y `variable_shape` (NFP = 2-5, Nc = 4-8).
- Representacion de bobinas mediante `FourierXYZCoil` de orden N = 4 (9 modos por eje) y emision de corrientes normalizadas por bobina.
- Condicionamiento por metricas de requisitos mediante una transformacion de potencia aprendida sobre cuatro metricas.
- Inferencia portable sin dependencias personalizadas: ONNX opset 20, IR 10, ejecutable en runtime ONNX estandar.
- Inferencia de baja latencia en CPU (microsegundos por instancia).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni multilingues.

## Casos de uso

- Generacion rapida de coilset inicial en pipelines de optimizacion de stellarators: el modelo produce una solucion de partida en microsegundos que puede alimentar un optimizador mas costoso como semilla, reduciendo el numero de iteraciones necesarias.
- Filtrado y priorizacion de fronteras de plasma: dado un lote de fronteras candidatas, el modelo evalua en una sola pasada una prediccion de bobinas y permite descartar configuraciones inviables antes de lanzar simulaciones fisicas.
- Benchmarking reproducible de metodos de generacion de bobinas: al ejecutarse en ONNX estandar y sin operadores personalizados, facilita comparaciones emparejadas sobre las pistas `fixed_shape` y `variable_shape`.
- Despliegue en entornos con recursos muy limitados: con 28.124 parametros y 111,1 KiB de artefacto cabe en CPU de un solo hilo o en dispositivos embebidos, util para prototipado y demostraciones interactivas.
- Evaluacion exploratoria de configuraciones `variable_shape`: la indexacion por `(NFP, Nc)` permite consultar rapidamente distintas combinaciones de periodo de campo y numero de bobinas sin reentrenar.
- Linea base para investigacion en aprendizaje surrogado para fusion: sirve como referencia minima de parametros y latencia contra la que medir modelos mas grandes en la generacion de coilsets.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 1.000 instancias estratificadas del split `val_test` por pista, con 0 fallos en ambas pistas y evaluacion emparejada frente a `TennysonM/coilstellaration-coillean-nano`:

| Pista (n = 1.000) | Factibilidad estricta (StellarCoil-Nano-Var vs. coillean-nano) | Puntuacion media (StellarCoil-Nano-Var vs. coillean-nano) |
|---|---:|---:|
| `variable_shape` ALL | 0,2800 vs. 0,2540 (+0,0260, z = +4,14) | 0,4414 vs. 0,4161 (+0,0253, z = +8,73) |
| `fixed_shape` ALL | 0,3150 vs. 0,2870 (+0,0280, z = +4,36) | 0,4545 vs. 0,4300 (+0,0245, z = +9,49) |

Latencia en CPU x86_64 (pares alternados en procesos frescos frente a `coillean-nano`, pista `variable_shape`):

| Configuracion | Ratio | StellarCoil-Nano-Var | coillean-nano |
|---|---:|---:|---:|
| 8 hilos | 0,910x | 16,3 us | 18,4 us |
| 4 hilos | 0,951x | 21,0 us | 22,5 us |

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el artefacto ONNX ocupa 111,1 KiB y el modelo es ejecutable en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte de runtime ONNX (por ejemplo, familias NVIDIA A100, H100 o RTX 4090) puede ejecutarlo, aunque no aporta ventaja frente a CPU dada la latencia en microsegundos.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo y tambien en CPU sin aceleracion.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX opset 20 e IR 10; no se documentan conversiones a GGUF, vLLM, TGI ni Ollama porque el modelo no es de lenguaje.
- Latencia y throughput estimados: 16,3 us por inferencia en CPU x86_64 de 8 hilos y 21,0 us en 4 hilos para `variable_shape`; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Pistas soportadas | Factibilidad estricta (`variable_shape`) | Puntuacion media (`variable_shape`) | Licencia / formato |
|---|---|---|---|---|---|
| StellarCoil-Nano-Var | 28.124 | `fixed_shape`, `variable_shape` | 0,2800 | 0,4414 | Apache 2.0 / ONNX |
| TennysonM/coilstellaration-coillean-nano | No disponible | No disponible | 0,2540 | 0,4161 | No disponible |

La model card no menciona otros modelos comparables aparte de `coillean-nano`; no hay datos disponibles sobre alternativas adicionales.

## Limitaciones y advertencias

- Modelo de dominio especifico (stellarators): no procesa texto, imagenes ni otros datos; cualquier uso fuera del benchmark CoilStellaration no es aplicable.
- Riesgo de alucinacion en sentido fisico: las predicciones son salidas de una red neuronal sin garantia de factibilidad fisica; la tasa de factibilidad estricta reportada es del 0,28-0,315, por lo que la mayoria de las configuraciones generadas no cumplen los criterios estrictos.
- Sesgo derivado de los datos: entrenado exclusivamente con el split `train` de `proxima-fusion/coilstellaration` y con particiones internas disjuntas por frontera, por lo que puede generalizar peor fuera de la distribucion del dataset.
- Ambito de configuracion limitado: `fixed_shape` restringido a NFP = 3, Nc = 5 y `variable_shape` a NFP = 2-5, Nc = 4-8; otras combinaciones quedan fuera del soporte documentado.
- Representacion fija de bobinas: orden de Fourier N = 4 (9 modos por eje), lo que limita la expresividad geometrica de las bobinas generadas.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no existe validacion externa independiente de los resultados reportados.
- No se documentan cuantizaciones, ni pruebas en GPU, ni evaluacion respecto al split oficial `eval` del benchmark.
- La model card reporta evaluacion local con `metrics_utils_v2` oficial; conviene reproducirla de forma independiente antes de usar los numeros en produccion o en publicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-nano-var
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: `proxima-fusion/coilstellaration` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Modelo comparable: `TennysonM/coilstellaration-coillean-nano` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Ewers et al., CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation, arXiv:2611.12689
- Cadena et al., ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimization benchmarks, arXiv:2506.19583
