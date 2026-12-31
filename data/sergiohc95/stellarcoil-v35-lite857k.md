# SergioHC95/stellarcoil-v35-lite857k

## Resumen

StellarCoil-V35-Lite857k es un solver híbrido de bobinas (coilset) para el benchmark CoilStellaration, publicado por SergioHC95. Combina un pequeño modelo neuronal de "warm start" con un motor físico adjunto de Biot-Savart colapsado por simetría y reparación de restricciones geométricas, todo empaquetado en un único grafo ONNX. Resuelve un problema específico de ingeniería de fusión: generar configuraciones de bobinas válidas para stellarators tanto en la pista `fixed_shape` como en `variable_shape`.

El modelo es extremadamente ligero: 900.813 parámetros top-level (901.163 recursivos) y un archivo `model.onnx` de 2.370.097 bytes (2,26 MiB). Su relevancia radica en que demuestra que un modelo sub-1M puede alcanzar feasibilidad estricta superior al 97 % en instancias retenidas del benchmark, con latencias de decenas de milisegundos en CPU, lo que lo hace viable en entornos sin GPU.

Los datos de entrenamiento provienen exclusivamente del split `train` del dataset `proxima-fusion/coilstellaration`, con particiones internas disjuntas por frontera (`m_fit`, `m_cal`, `m_val`) y sin exposición al split oficial `eval`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido: red neuronal equivariante física (warm start) + motor adjunto de Biot-Savart colapsado por simetría y reparación de restricciones geométricas en grafo ONNX |
| Parametros totales | 900.813 top-level (901.163 recursivos float) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de optimización física, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 2.370.097 bytes, SHA-256 `61e0e6ec6debe7f00854f9a5648f45e79140ef12326c670903d9efa1ecfbdda6`) |

## Arquitectura y entrenamiento

La arquitectura es un híbrido en un único grafo ONNX que acopla una red neuronal equivariante de warm start con un motor físico adjunto dentro del grafo. El motor realiza cálculo de Biot-Savart colapsado por simetría y reparación de restricciones geométricas, produciendo como salidas las variables `coil_x_n`, `coil_y_n`, `coil_z_n` y `currents`. Soporta las 17 celdas `(n_field_periods, n_coils_per_half_period)` en ambas pistas, `fixed_shape` y `variable_shape`.

El entrenamiento y la calibración se realizan estrictamente sobre particiones internas disjuntas por frontera derivadas del split `train` de `proxima-fusion/coilstellaration` con `seed=42`, separadas en `m_fit`, `m_cal` y `m_val`. El autor declara cero exposición al split oficial `eval` durante entrenamiento, ajuste de hiperparámetros o selección de modelo. No se documenta en la información disponible el número de tokens ni la composición detallada de los datos, ni el uso de RLHF o DPO (no aplica en el sentido habitual para un modelo de optimización física).

## Capacidades

- Generación de configuraciones de bobinas (`coil_x_n`, `coil_y_n`, `coil_z_n`, `currents`) para stellarators.
- Soporte de las pistas `fixed_shape` y `variable_shape` en las 17 celdas `(n_field_periods, n_coils_per_half_period)`.
- Warm start neuronal equivariante acoplado con optimización adjunta en el propio grafo ONNX.
- Reparación de restricciones geométricas integrada en el grafo.
- Ejecución standalone en CPU (el autor reporta latencias de 72,3–127,8 ms en `2vcpu_2T`).
- Integración con el benchmark CoilStellaration (métricas oficiales DESC `metrics_utils_v2`).
- No se documentan capacidades de texto, visión, tool calling ni razonamiento general; no aplican a este modelo.

## Casos de uso

- Benchmark y evaluación de solvers de coilset: el modelo puede emplearse como baseline o entrada en el CoilStellaration Benchmark, generando soluciones en milisegundos por instancia en CPU y permitiendo comparar feasibilidad estricta y puntuación media frente a otros métodos.
- Generación de warm starts para optimizadores clásicos de stellarator: las salidas del modelo neuronal sirven como inicialización cercana a la solución, reduciendo iteraciones y tiempo de convergencia en el motor adjunto posterior.
- Exploración rápida de configuraciones de campo magnético: al cubrir las 17 celdas `(n_field_periods, n_coils_per_half_period)` y ambas pistas, permite barridos de parámetros en investigación de diseño de bobinas sin coste de GPU.
- Prototipado en entornos sin GPU: con un ONNX de 2,26 MiB y latencias en CPU de 72–128 ms, puede desplegarse en portátiles o servidores modestos para validar pipelines de ingeniería.
- Filtrado previo en pipelines de datos: el alto ratio de feasibilidad estricta (0,974–0,982 en `m_val`) permite usar el modelo como generador/validador rápido de candidatos antes de pasar por verificaciones físicas más caras.
- Reproducción y pruebas de integración continua: al ser un único ONNX determinista con hash SHA-256 publicado, encaja en tests de regresión de pipelines de física computacional.
- Demostración en Hugging Face Spaces: el autor proyecta un wall-clock total de ~7.371 s (< 14.400 s disponibles) en el espacio del benchmark para evaluar el conjunto completo.

## Benchmarks y rendimiento

Verificación retenida en `m_val` con métricas oficiales DESC `metrics_utils_v2`, sobre 1.000 instancias estratificadas proporcionalmente que cubren las 72/72 celdas `(stratum, NFP, Nc, q±)`, con 0 fallos y 0 NaN:

| Pista (`n`) | Feasibilidad estricta | Puntuación media | Tight (estricta / media) | Medium (estricta / media) | Loose (estricta / media) |
|---|---:|---:|---:|---:|---:|
| `fixed_shape` (333) | 0.9820 | 0.9945 | 0.9746 / 0.9945 | 0.9810 / 0.9918 | 0.9909 / 0.9970 |
| `variable_shape` (1.000) | 0.9740 | 0.9924 | 0.9609 / 0.9920 | 0.9758 / 0.9892 | 0.9871 / 0.9963 |

Latencia en CPU x86_64 (proceso fresco alterno, `2vcpu_2T`): 127,8 ms en `fixed_shape` y 72,3 ms en `variable_shape`.

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el grafo ONNX pesa 2,26 MiB y está pensado para ejecución en CPU.
- GPU recomendadas: no se especifican; no se requiere GPU.
- Cabe en GPU consumer: irrelevante por tamaño, apto incluso para ejecución exclusivamente en CPU.
- Latencias documentadas: 127,8 ms (`fixed_shape`) y 72,3 ms (`variable_shape`) en CPU `2vcpu_2T` con procesos frescos alternos.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX); no se documentan contenedores específicos como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Throughput y proyecciones: el autor estima un wall-clock total de ~7.371 s (< 14.400 s) para la evaluación completa en el espacio del benchmark.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. El modelo es un solver especializado de coilset para el CoilStellaration Benchmark con menos de 1M parámetros; no se documentan alternativas del mismo tamaño o tarea.

## Limitaciones y advertencias

- Es un modelo especializado en el dominio de stellarator coilset; no es un modelo de lenguaje ni tiene capacidades de texto, visión o conversación.
- La verificación declarada se limita al split `m_val` interno derivado de `train`; no hay exposición ni evaluación publicada sobre el split oficial `eval`.
- Los datos de entrenamiento y calibración provienen exclusivamente de `proxima-fusion/coilstellaration` (`seed=42`), por lo que el rendimiento fuera de esa distribución no está documentado.
- No se documentan sesgos ni tasas de alucinación en el sentido de modelos generativos; los fallos se miden como fallos de factibilidad (0 fallos / 0 NaN en `m_val`).
- No se especifican tipos de cuantización ni rutas de portabilidad a otros frameworks; únicamente se distribuye `model.onnx`.
- Licencia Apache-2.0: permite uso comercial y modificación siempre que se conserve la atribución y el aviso de licencia.
- El repositorio de Hugging Face presenta tamaño de 0,0 GB y 0 descargas en el momento de la consulta; conviene verificar la disponibilidad real de `model.onnx` antes de la integración.
- No se documentan idiomas soportados ni casos fuera del benchmark; cualquier uso fuera de coilset/stellarator no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-v35-lite857k
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset `proxima-fusion/coilstellaration`: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Paper CoilStellaration (arXiv:2611.12689): https://arxiv.org/abs/2611.12689
- Paper ConStellaration (arXiv:2506.19583): https://arxiv.org/abs/2506.19583
