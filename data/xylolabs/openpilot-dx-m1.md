# Xylolabs/openpilot-DX-M1

## Resumen

openpilot-DX-M1 es un paquete de binarios compilados en formato `.dxnn` (INT8) que porta dos modelos de `commaai/openpilot` v0.11.2 —`driving_supercombo.onnx` y `dmonitoring_model.onnx`— al acelerador NPU DEEPX DX-M1. Lo desarrolla Xylolabs y no constituye un modelo nuevo entrenado desde cero, sino una conversión y cuantización de los modelos de conducción autónoma y monitorización del conductor de openpilot para que se ejecuten íntegramente en hardware de borde. La compilación se realizó con DX-COM v2.5.1 (`opt_level=1`) y la partición resultante es 100 % NPU (420/420 y 248/248 capas), sin caídas a CPU.

El modelo principal, `driving_supercombo`, tiene 34,30 M de parámetros y produce la planificación de trayectoria, la velocidad del ego, la detección de vehículo líder, las líneas de carril y los bordes de la vía. El modelo secundario, `dmonitoring_model`, con 3,62 M de parámetros, estima la orientación y posición de la cara, la probabilidad de rostro, la posición de los ojos y la probabilidad de somnolencia. Ambos están pensados para ejecutarse en tiempo real a 20 Hz (presupuesto de 50 ms) sobre una NPU de bajo consumo.

La relevancia actual reside en que demuestra la viabilidad de ejecutar la pila de percepción de openpilot en un acelerador de borde dedicado (DX-M1 en formato M.2 PCIe Gen3 x4), con latencias de 11,67 ms y 12,01 ms end-to-end y una precisión respecto a FP16 con coseno de 0,997 y 0,991 respectivamente. Es material de referencia para quienes investigan despliegue de modelos de conducción en NPUs de bajo consumo, no un modelo generativo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de percepción de openpilot (supercombo para conducción y dmonitoring para monitorización del conductor), compiladas a binario DXNN INT8 |
| Parametros totales | 34,30 M (`driving_supercombo`); 3,62 M (`dmonitoring_model`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelos de percepción por frame) |
| Tipos de cuantizacion | INT8 (calibración IQR, MinMax y EMA sobre 300 frames de 3 vehículos) |
| Idiomas soportados | no disponible (no aplica; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.dxnn` (binario compilado para DEEPX DX-M1); ONNX de origen |
| Entrada | Imágenes 1928x1208 (ruta Kia EV6 comma 3X) |
| Tamano en disco | 92,03 MiB (`driving_supercombo`); 3,97 MiB (`dmonitoring_model`) |
| Partición NPU | 420/420 capas (`driving_supercombo`); 248/248 capas (`dmonitoring_model`) |
| Memoria NPU DRAM | 200,9 MB y 162,1 MB respectivamente; 363 MB en ejecución secuencial (9,0 % de 3,92 GiB) |
| Hardware objetivo | DEEPX DX-M1 M.2 PCIe Gen3 x4, 3 núcleos @ 1000 MHz, LPDDR5 3,92 GiB |
| Software | DX-COM v2.5.1, DX-RT v3.5.0, driver v2.7.0, firmware v2.7.6 |

## Arquitectura y entrenamiento

Los modelos originales son las redes de percepción de openpilot v0.11.2: `driving_supercombo` es una red multi-tarea que, a partir de una imagen de cámara, emite simultáneamente la trayectoria planificada, la velocidad del ego, la detección del vehículo líder, las líneas de carril y los bordes de la carretera; `dmonitoring_model` es una red de monitorización del conductor que estima orientación y posición facial, probabilidad de rostro, posición ocular y probabilidad de somnolencia. No se dispone de detalles sobre la arquitectura interna (tipo de backbone, número de capas, composición del dataset de entrenamiento original) en la información proporcionada.

El trabajo de Xylolabs no reentrena los modelos: convierte los ONNX a binarios `.dxnn` mediante DX-COM v2.5.1 con `opt_level=1` y cuantización INT8. La calibración se realizó con 300 frames procedentes de tres vehículos (Tesla Model Y, Rivian R1 y RAM 1500) y se generaron tres variantes: IQR (300 frames), MinMax (300 frames) y EMA (300 frames) para el modelo de monitorización. La innovación técnica destacable es la partición completa en NPU (sin fallback a CPU) y la validación en bucle cerrado, realimentando `hidden_state` y `action` durante 200 frames para comprobar la estabilidad del estado recurrente.

## Capacidades

- Planificación de trayectoria de conducción: emite la ruta prevista a 0-3 s con error absoluto medio de 0,322 m en x y 0,060 m en y respecto a FP16.
- Estimación de velocidad del ego: MAE de 0,408 m/s frente a FP16.
- Detección de vehículo líder: coseno de 0,99922 respecto a FP16.
- Detección de líneas de carril y bordes de carretera: MAE en y de 0,599 m y 0,739 m respectivamente.
- Monitorización del conductor: orientación facial (MAE 1,28°), posición (MAE 0,0029), probabilidad de rostro (MAE 0,0033), posición ocular (MAE 0,0091) y probabilidad de somnolencia (MAE 0,0003).
- Ejecución en tiempo real: 85,46 FPS en modo single y 240,61 FPS en modo async para `driving_supercombo`; 83,17 y 134,05 FPS para `dmonitoring_model`.
- Ejecución secuencial de ambos modelos en 23,69 ms, dentro del presupuesto de 50 ms a 20 Hz.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de percepción visual, no un modelo de lenguaje.

## Casos de uso

- Conducción autónoma asistida en vehículo: integrar `driving_supercombo_iqr300.dxnn` en la pila de openpilot sobre una NPU DX-M1 para generar trayectoria y control a 20 Hz, aprovechando su latencia de 11,67 ms y su partición 100 % NPU.
- Monitorización del conductor en cabina: usar `dmonitoring_model_ema300.dxnn` para detectar somnolencia y orientación facial en tiempo real, con MAE de 0,0003 en `sleep_prob` y 1,28° en orientación, adecuado para sistemas de alerta al conductor.
- Validación de cuantización INT8 en pipelines de percepción: comparar las variantes IQR y MinMax sobre el mismo modelo para elegir la calibración con menor degradación (coseno 0,99711 frente a 0,99706 en crudo).
- Despliegue en hardware de borde de bajo consumo: el consumo de 363 MB de NPU DRAM (9,0 % de 3,92 GiB) y temperaturas de 46-50 °C permiten integrar ambos modelos en un sistema embebido M.2 sin refrigeración activa agresiva.
- Investigación en bucle cerrado: realimentar `hidden_state` y `action` para estudiar la estabilidad del estado recurrente en INT8 (coseno 0,99401 a 200 frames), útil para evaluar el comportamiento a largo plazo de la cuantización.
- Benchmarking cruzado de NPUs: el repositorio `npu-benchmarks` de Xylolabs permite comparar el rendimiento de DX-M1 con otros aceleradores en la misma tarea de conducción.
- Prototipado de sistemas ADAS en vehículos de pruebas: al ser binarios ligeros (92,03 MiB y 3,97 MiB) y con licencia MIT, se pueden desplegar rápidamente en plataformas comma 3X o similares para pruebas de campo.

## Benchmarks y rendimiento

Latencia y throughput medidos en DX-M1 M.2 PCIe Gen3 x4 (10 warmup, 100 single / 200 async):

| Archivo | NPU DRAM | Cómputo NPU | Latencia E2E | FPS single | FPS async | Temp. |
|---|---:|---:|---:|---:|---:|---:|
| `driving_supercombo_iqr300.dxnn` | 200,9 MB | 6,99 ms | 11,67 ms | 85,46 | 240,61 | 46-50 °C |
| `driving_supercombo_minmax300.dxnn` | 200,9 MB | 7,00 ms | 11,97 ms (bucle cerrado) | 82,15 | 239,04 | 50 °C |
| `dmonitoring_model_ema300.dxnn` | 162,1 MB | 1,31 ms | 12,01 ms | 83,17 | 134,05 | 46-50 °C |

Precisión frente a FP16 ONNX Runtime (ruta Kia EV6 comma 3X, 1928x1208):

| Archivo y prueba | Coseno crudo | Métricas clave vs FP16 |
|---|---:|---|
| `driving_supercombo_iqr300` (30 frames) | 0,99711 | `plan` cos 0,99837; MAE ruta 0-3 s 0,322 m x / 0,060 m y; vel ego MAE 0,408 m/s; `lead` cos 0,99922; `lane_lines` y MAE 0,599 m; `road_edges` y MAE 0,739 m |
| `driving_supercombo_minmax300` (30 frames) | 0,99706 | `plan` cos 0,99831; MAE ruta 0-3 s 0,314 m x / 0,062 m y; vel ego MAE 0,396 m/s; `lead` cos 0,99921; `lane_lines` y MAE 0,655 m; `road_edges` y MAE 0,768 m |
| `driving_supercombo_minmax300` (200 frames, bucle cerrado) | 0,99401 | `plan` cos 0,99711; MAE 0-3 s 0,673 m x / 0,065 m y; vel ego 12,71 vs 12,75 m/s; coseno frame 199 0,99406 |
| `dmonitoring_model_ema300` (30 frames) | 0,99142 | `face_descs` cos 0,99987; orient MAE 1,28°; pos MAE 0,0029; `face_prob` MAE 0,0033; `left_eye` MAE 0,0091; `sleep_prob` MAE 0,0003 |

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2 PCIe Gen3 x4, con 3 núcleos a 1000 MHz y LPDDR5 de 3,92 GiB.
- Memoria NPU: 200,9 MB para `driving_supercombo` y 162,1 MB para `dmonitoring_model`; 363 MB en ejecución secuencial (9,0 % de la memoria disponible).
- No requiere GPU convencional: los binarios `.dxnn` están compilados específicamente para DX-M1 y no se ejecutan en CUDA, ROCm ni CPU estándar.
- Software necesario: DX-RT v3.5.0, driver v2.7.0 y firmware v2.7.6; el comando de ejecución es `dxrun` (por ejemplo, `dxrun -m driving_supercombo_iqr300.dxnn -s -v -l 100 -w 10`).
- Throughput: 85,46 FPS single y 240,61 FPS async para `driving_supercombo`; 83,17 y 134,05 FPS para `dmonitoring_model`; 23,69 ms secuenciales para ambos, dentro del presupuesto de 50 ms a 20 Hz.
- No cabe en GPU de consumo (RTX 4090, etc.) porque el formato `.dxnn` es específico de la NPU DEEPX; para ejecutar los ONNX originales en GPU habría que usar el runtime ONNX correspondiente, no estos binarios.
- Temperatura de operación observada: 46-50 °C, lo que sugiere viabilidad en entornos embebidos sin refrigeración extrema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Hardware | Rendimiento |
|---|---|---|---|---|---|
| openpilot-DX-M1 (este) | 34,30 M + 3,62 M | Imagen 1928x1208 | MIT | NPU DEEPX DX-M1 | 11,67 / 12,01 ms E2E; coseno 0,997 / 0,991 vs FP16 |
| openpilot v0.11.2 original (ONNX) | 34,30 M + 3,62 M | Imagen 1928x1208 | MIT | GPU/CPU genérica vía ONNX Runtime | FP16 de referencia; sin datos de latencia en la información disponible |
| Modelos de conducción en otras NPUs | no disponible | no disponible | no disponible | no disponible | Datos cruzados en el repositorio `npu-benchmarks` de Xylolabs, no incluidos aquí |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada; la comparativa se limita al modelo original en FP16 y a la referencia cruzada del repositorio de benchmarks de Xylolabs.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-step; cualquier uso en esos dominios es inadecuado.
- La validación de precisión se realizó sobre una única ruta de prueba (Kia EV6 comma 3X, 1928x1208) y la calibración con frames de Tesla Model Y, Rivian R1 y RAM 1500; el comportamiento en otras condiciones de iluminación, climatología o vehículos no está documentado.
- El bucle cerrado de 200 frames muestra degradación del coseno (0,99401 frente a 0,99711 en 30 frames) y un aumento del MAE de ruta en x (0,673 m frente a 0,322 m), lo que indica acumulación de error en el estado recurrente.
- Los binarios `.dxnn` solo se ejecutan en DEEPX DX-M1 con las versiones de firmware, driver y runtime indicadas; no son portables a otras NPUs ni a GPU.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas de trayectoria o de detección de somnolencia en dominios fuera de la distribución de calibración.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de openpilot, hereda las limitaciones del dataset original de comma.ai, no detallado aquí.
- Licencia MIT permite uso comercial, pero el modelo subyacente de openpilot y las responsabilidades de seguridad en conducción autónoma deben evaluarse por separado; este paquete no incluye garantías de seguridad funcional.
- No se han publicado resultados de benchmarks en la información disponible más allá de los de latencia y precisión frente a FP16 recogidos arriba.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DX-M1
- Código y pipeline de compilación: https://github.com/XylolabsInc/dxm1-openpilot
- Benchmarks: BENCHMARKS.md (referenciado en la model card, dentro del repositorio de GitHub)
- Manifiesto: MANIFEST.json (referenciado en la model card, dentro del repositorio de GitHub)
- Benchmarks cruzados de NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
