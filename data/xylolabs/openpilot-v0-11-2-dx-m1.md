# Xylolabs/openpilot-v0.11.2-DX-M1

## Resumen

Xylolabs/openpilot-v0.11.2-DX-M1 es un paquete de binarios INT8 en formato `.dxnn` derivados de los modelos de conduccion autonoma de `commaai/openpilot` v0.11.2, concretamente `driving_supercombo.onnx` y `dmonitoring_model.onnx`. Lo desarrolla Xylolabs y esta pensado para ejecutarse sobre la NPU DEEPX DX-M1, una aceleradora de borde con 3 nucleos a 1000 MHz y 3,92 GiB de LPDDR5. No es un modelo de lenguaje: es una compilacion de inferencia optimizada de dos redes de percepcion y planificacion para asistencia a la conduccion.

El modelo principal, `driving_supercombo`, tiene 34,30 millones de parametros y produce salidas de planificacion de trayectoria (`plan`), velocidad del ego, vehiculo lider (`lead`), lineas de carril (`lane_lines`) y bordes de carretera (`road_edges`). El segundo, `dmonitoring_model`, con 3,62 millones de parametros, realiza monitorizacion del conductor: descripciones faciales, orientacion de cabeza, posicion, probabilidad de rostro, ojos y probabilidad de sueno. Ambos se compilan con DX-COM v2.5.1 (`opt_level=1`) y se particionan completamente en la NPU (420/420 y 248/248 nodos, sin caidas a CPU).

La relevancia actual esta en la cuantizacion INT8 con calibracion sobre datos reales de tres vehiculos y en las metricas de fidelidad frente a FP16, que se acercan al original con cosenos superiores a 0,99. El paquete ocupa 0,2 GB y esta publicado con licencia MIT, lo que facilita su evaluacion en plataformas empotradas de automocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de percepcion y planificacion de openpilot v0.11.2, compiladas a `.dxnn` INT8 para NPU DEEPX DX-M1 |
| Parametros totales | 34,30 M (`driving_supercombo`) + 3,62 M (`dmonitoring_model`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision y control, no de texto) |
| Tipos de cuantizacion | INT8 (calibracion IQR, MinMax y EMA sobre 300 frames de 3 vehiculos) |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | MIT |
| Formato de pesos | `.dxnn` (binarios compilados desde ONNX con DX-COM v2.5.1, `opt_level=1`) |

## Arquitectura y entrenamiento

Los modelos originales son redes de vision y planificacion de openpilot v0.11.2, distribuidas como `driving_supercombo.onnx` y `dmonitoring_model.onnx`. Este repositorio no reentrena ni modifica los pesos: compila los ONNX a binarios INT8 `.dxnn` para la NPU DEEPX DX-M1 mediante DX-COM v2.5.1 con `opt_level=1`. La particion resultante es completa en NPU, con 420/420 nodos en `driving_supercombo` y 248/248 en `dmonitoring_model`, sin ejecucion en CPU.

La calibracion de cuantizacion se realizo con 300 frames procedentes de rutas de Tesla Model Y, Rivian R1 y RAM 1500, usando tres estrategias distintas: IQR, MinMax y EMA. Se generan tres artefactos: `driving_supercombo_iqr300.dxnn` (92,03 MiB), `driving_supercombo_minmax300.dxnn` (92,03 MiB) y `dmonitoring_model_ema300.dxnn` (3,97 MiB). La validacion de precision se hizo sobre una ruta retenida de Kia EV6 con camara comma 3X a 1928x1208, comparando las salidas INT8 en DX-M1 contra FP16 en ONNX Runtime. `driving_supercombo` mantiene un estado oculto y una accion autoregresivos (`hidden_state`, `action`), lo que permite evaluacion en bucle cerrado realimentando sus propias salidas.

## Capacidades

- Planificacion de trayectoria: genera `plan` con prediccion de camino a 0-3 s en coordenadas x/y.
- Estimacion de velocidad del ego (`ego vel`).
- Deteccion y seguimiento del vehiculo lider (`lead`).
- Deteccion de lineas de carril (`lane_lines`) y bordes de carretera (`road_edges`).
- Inferencia autoregresiva en bucle cerrado mediante realimentacion de `hidden_state` y `action`.
- Monitorizacion del conductor: descripciones faciales (`face_descs`), orientacion de cabeza, posicion, probabilidad de rostro, ojos y probabilidad de sueno (`sleep_prob`).
- Ejecucion completa en NPU de borde (DEEPX DX-M1) sin caidas a CPU.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento textual: no es un modelo de lenguaje.

## Casos de uso

- Asistencia a la conduccion en vehiculos de serie: `driving_supercombo` produce trayectoria, velocidad y deteccion de carriles con latencia E2E de 11,67 ms, adecuada para el bucle de control a 20 Hz de openpilot.
- Monitorizacion de fatiga del conductor: `dmonitoring_model` estima `sleep_prob` y orientacion de cabeza con MAE de 0,0003 en probabilidad de sueno y 1,28 grados en orientacion, integrable en sistemas de alerta en cabina.
- Sistemas ADAS empotrados de bajo consumo: la NPU DX-M1 usa 363 MB de DRAM para ambos modelos en secuencia (9,0 % de 3,92 GiB), lo que permite desplegar en hardware de automocion con presupuesto de memoria limitado.
- Validacion y regresion de pipelines de compilacion: los binarios IQR, MinMax y EMA permiten comparar estrategias de calibracion contra FP16 con metricas objetivas (coseno, MAE) antes de fijar una version de produccion.
- Prototipado de conduccion autonoma en plataformas de borde: el paquete MIT y el pipeline de build publico en GitHub facilitan reproducir la compilacion y adaptarla a otras NPU.
- Investigacion en cuantizacion INT8 para vision en automocion: los datos de fidelidad en bucle abierto y cerrado sirven como referencia para estudiar la degradacion de modelos de planificacion tras cuantizar.
- Evaluacion de latencia y throughput en NPU: con 85,46 FPS en single y 240,61 FPS en async para `driving_supercombo`, sirve para dimensionar cargas de inferencia en flotas o en laboratorio.

## Benchmarks y rendimiento

Latencia medida en DX-M1 M.2 PCIe Gen3 x4, 3,92 GiB LPDDR5, 3 nucleos a 1000 MHz, firmware v2.7.6, DX-RT v3.5.0, driver v2.7.0; 10 warmups, 100 iteraciones single / 200 async.

| Archivo | DRAM NPU | Computo NPU | Latencia E2E | FPS single | FPS async | Temp. |
|---|---:|---:|---:|---:|---:|---:|
| `driving_supercombo_iqr300.dxnn` | 200,9 MB | 6,99 ms | 11,67 ms | 85,46 | 240,61 | 46-50 C |
| `driving_supercombo_minmax300.dxnn` | 200,9 MB | 7,00 ms | 11,97 ms (bucle cerrado) | 82,15 | 239,04 | 50 C |
| `dmonitoring_model_ema300.dxnn` | 162,1 MB | 1,31 ms | 12,01 ms | 83,17 | 134,05 | 46-50 C |

Ejecucion secuencial de ambos modelos: 23,69 ms sobre un presupuesto de 50 ms a 20 Hz, con 363 MB de DRAM NPU (9,0 % de 3,92 GiB).

Precision frente a FP16 ONNX Runtime en ruta Kia EV6 retenida (1928x1208):

| Archivo y prueba | Coseno bruto | Metricas clave vs FP16 |
|---|---:|---|
| `driving_supercombo_iqr300.dxnn` (30 frames) | 0,99711 | `plan` cos 0,99837; MAE camino 0-3 s 0,322 m x / 0,060 m y; MAE vel ego 0,408 m/s; `lead` cos 0,99922; `lane_lines` y MAE 0,599 m; `road_edges` y MAE 0,739 m |
| `driving_supercombo_minmax300.dxnn` (30 frames) | 0,99706 | `plan` cos 0,99831; MAE camino 0-3 s 0,314 m x / 0,062 m y; MAE vel ego 0,396 m/s; `lead` cos 0,99921; `lane_lines` y MAE 0,655 m; `road_edges` y MAE 0,768 m |
| `driving_supercombo_minmax300.dxnn` (bucle cerrado, 200 frames) | 0,99401 | `hidden_state` y `action` autoregresivos (frames 140-199): `plan` cos 0,99711; MAE 0-3 s 0,673 m x / 0,065 m y; vel ego 12,71 vs 12,75 m/s; cos frame 199 0,99406 |
| `dmonitoring_model_ema300.dxnn` (30 frames) | 0,99142 | `face_descs` cos 0,99987; orient MAE 1,28 grados; pos MAE 0,0029; `face_prob` MAE 0,0033; `left_eye` MAE 0,0091; `sleep_prob` MAE 0,0003 |

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, formato M.2 PCIe Gen3 x4, 3 nucleos a 1000 MHz, 3,92 GiB LPDDR5.
- Memoria NPU: 200,9 MB para `driving_supercombo`, 162,1 MB para `dmonitoring_model`; 363 MB en ejecucion secuencial.
- No esta pensado para GPU de consumo (RTX 4090, etc.); requiere el runtime DX-RT v3.5.0 y driver v2.7.0.
- Despliegue mediante `dxrun` (herramienta del stack DX-RT); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 85,46 FPS single y 240,61 FPS async en `driving_supercombo`; 83,17 FPS single y 134,05 FPS async en `dmonitoring_model`.
- Consumo termico observado: 46-50 C en operacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / hardware | Latencia | Licencia |
|---|---:|---|---:|---|
| Xylolabs/openpilot-v0.11.2-DX-M1 | 34,30 M + 3,62 M | `.dxnn` INT8, DEEPX DX-M1 | 11,67 ms E2E | MIT |
| commaai/openpilot v0.11.2 (ONNX original) | 34,30 M + 3,62 M | ONNX FP16, CPU/GPU | no disponible | MIT |
| Otros binarios NPU de openpilot | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de otros binarios NPU equivalentes de openpilot en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento simbolico, codigo, tool calling ni agentes.
- La precision se valido sobre una unica ruta retenida (Kia EV6); el comportamiento en otras condiciones de iluminacion, climatologia o geografia no esta documentado.
- La calibracion INT8 uso 300 frames de Tesla Model Y, Rivian R1 y RAM 1500; un dominio distinto puede degradar la fidelidad frente a FP16.
- En bucle cerrado la MAE del camino en x crece hasta 0,673 m (frente a 0,314-0,322 m en bucle abierto), lo que refleja acumulacion de error autoregresivo.
- Dependencia estricta del stack DEEPX (DX-COM v2.5.1, DX-RT v3.5.0, driver v2.7.0); no es portable a otras NPU o GPU sin recompilacion.
- Uso en automocion: el modelo es una pieza de percepcion y planificacion, no un sistema de seguridad certificado; requiere validacion funcional y de seguridad independiente.
- Licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright y el archivo NOTICE.
- No se han documentado sesgos especificos ni tasas de alucinacion (no aplica en el sentido de modelos generativos), pero la deteccion de carriles y vehiculos lider puede fallar en escenarios adversos no cubiertos por la validacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-v0.11.2-DX-M1
- Codigo y pipeline de build: https://github.com/XylolabsInc/dxm1-openpilot
- Benchmarks: BENCHMARKS.md (referenciado en el repositorio)
- Manifiesto: MANIFEST.json (referenciado en el repositorio)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia del modelo original: https://github.com/commaai/openpilot
