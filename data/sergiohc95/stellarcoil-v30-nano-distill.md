# SergioHC95/stellarcoil-v30-nano-distill

## Resumen

StellarCoil-v30-Nano-Distill es un modelo ONNX de muy pequeno tamano (30.846 parametros, fichero de 0,13 MiB) desarrollado por SergioHC95 para la generacion de conjuntos de bobinas (coilsets) en el benchmark CoilStellaration, orientado al diseno de stellarators en fisica de fusion. Resuelve el problema de producir coilsets de forma casi instantanea (0,034-0,039 ms por inferencia en x86_64 nativo con 2 hilos) mediante un enfoque de destilacion desde solvers de Newton exactos, en lugar de ejecutar optimizaciones iterativas costosas.

El modelo cubre dos pistas (`fixed_shape` y `variable_shape`) en las 17 celdas `(NFP, Nc)` del benchmark, con una arquitectura ResMLP de marco toroidal local rotado, precision FP32 pura y skip analitico del eje de plasma. Su relevancia radica en que permite evaluar rapidamente candidatos de geometria de bobinas dentro de un pipeline de optimizacion o cribado masivo, con una puerta de factibilidad estricta en validacion de 0,3483 (`fixed_shape`) y 0,3210 (`variable_shape`), y una puntuacion media de 0,5200 y 0,5147 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP de marco toroidal local rotado con skip analitico del eje de plasma, pure-FP32 (ONNX) |
| Parametros totales | 30.846 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de regresion geometria-a-coilset, no textual) |
| Tipos de cuantizacion | no disponible (0 operaciones INT8; solo FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 0,13 MiB, SHA-256 prefijo `1dcbf841`) |

## Arquitectura y entrenamiento

El modelo es una red ResMLP compacta de 30.846 parametros que opera en un marco toroidal local rotado, con una conexion residual analitica (skip) del eje de plasma. No contiene nodos Constant ni operaciones de cuantizacion INT8, lo que explica su baja latencia nativa (0,0335-0,0390 ms con 2 hilos en x86_64). Genera coilsets directamente en una sola pasada sobre dos pistas, `fixed_shape` y `variable_shape`, cubriendo las 17 celdas `(NFP, Nc)`.

El entrenamiento se realizo por destilacion desde objetivos exactos obtenidos con un solver de Newton limpio (clean-room) sobre fronteras de plasma no pertenecientes al conjunto `eval`. Los datos provienen de `proxima-fusion/coilstellaration` (`split="train"`, subconjunto `train_fit` disjunto por frontera) y de fronteras de plasma limpias y deduplicadas extraidas de `proxima-fusion/constellaration` con verificacion de solapamiento nulo (`8-gauge L_inf > 1e-3`). El modelo no tuvo exposicion alguna al conjunto `eval` oficial (`no_eval_training`).

## Capacidades

- Generacion de coilsets de stellarator en una sola pasada para las pistas `fixed_shape` y `variable_shape`.
- Cobertura de las 17 celdas `(NFP, Nc)` del benchmark CoilStellaration.
- Inferencia ultrarrapida en ONNX nativo FP32 (0,0335-0,0390 ms en x86_64, 2 hilos).
- Equivariancia fisica respecto a geometria toroidal mediante marco local rotado y skip analitico.
- Salida compatible con la metrica oficial DESC (`metrics_utils_v2`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Cribado masivo de candidatos de coilsets: con 0,039 ms por inferencia se pueden evaluar millones de geometrias en segundos, filtrando por factibilidad estricta antes de lanzar un solver de Newton exacto sobre los candidatos prometedores.
- Inicializacion de optimizaciones iterativas: usar la salida del modelo como punto de partida en solvers de optimizacion de bobinas permite reducir el numero de iteraciones necesarias para alcanzar factibilidad.
- Evaluacion rapida de pipelines de diseno en entornos de investigacion: integrable como paso de pre-filtrado en un pipeline de exploracion de geometrias de stellarator en CPU, sin necesidad de GPU.
- Prototipado de experimentos de benchmarking: util para ejecutar barridos sobre las 17 celdas `(NFP, Nc)` en tiempo real en una maquina de investigacion, facilitando la comparacion de configuraciones.
- Despliegue en entornos edge o servidores sin acelerador: el fichero de 0,13 MiB y la inferencia FP32 pura permiten ejecutarlo en cualquier CPU x86_64 sin dependencias pesadas de GPU.
- Validacion de modelos mas grandes por destilacion: sirve como referencia ligera para comparar la calidad de modelos mas costosos en las mismas pistas y celdas.

## Benchmarks y rendimiento

Resultados de verificacion en `m_val` (celebrado, no visto en entrenamiento) con la metrica oficial DESC `metrics_utils_v2`:

| Track | Factibilidad estricta | Puntuacion media | Inferencia nativa x86_64 2T | Dual Gate-5 Est (< 14.400 s) |
|---|---:|---:|---:|---|
| `fixed_shape` | 0,3483 | 0,5200 | 0,0390 ms | 6.600 s (1,83 h) |
| `variable_shape` | 0,3210 | 0,5147 | 0,0335 ms | incluido en la fila anterior |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica practicamente; el peso del modelo es de 0,13 MiB en FP32, por lo que cabe en memoria de CPU sin problema.
- GPU recomendadas: no se requiere GPU; el modelo esta optimizado para ejecucion nativa en CPU x86_64 con 2 hilos.
- Cabe en cualquier GPU de consumo (y en practicamente cualquier dispositivo); no se documentan requisitos minimos porque no es necesario acelerador.
- Opciones de despliegue: ONNX Runtime en CPU x86_64; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de estas caracteristicas).
- Latencia y throughput estimados: 0,0335-0,0390 ms por inferencia en x86_64 nativo con 2 hilos; el throughput no se documenta explicitamente pero implica decenas de miles de inferencias por segundo por hilo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (generadores de coilsets de stellarator).

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo genera coilsets para el benchmark CoilStellaration y no es aplicable a tareas generales de IA.
- Factibilidad estricta limitada: 0,3483 en `fixed_shape` y 0,3210 en `variable_shape`; una fraccion mayoritaria de salidas no cumple los criterios estrictos de factibilidad.
- Al ser un modelo destilado de solvers exactos, puede degradarse fuera de la distribucion de fronteras de plasma utilizada en entrenamiento.
- No se documentan sesgos conocidos fuera del dominio fisico.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales documentadas, pero el modelo no es un modelo de lenguaje y no debe emplearse como tal.
- El modelo no ha visto el conjunto `eval` oficial (`no_eval_training`), por lo que sus metricas en `m_val` pueden no reflejar exactamente el rendimiento en `eval`.
- No se documentan limitaciones de idioma ni de contexto porque no aplican a esta arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-v30-nano-distill
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset ConStellaration: https://huggingface.co/datasets/proxima-fusion/constellaration
- Paper CoilStellaration: arXiv:2611.12689
- Paper ConStellaration: arXiv:2506.19583
