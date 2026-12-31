# SergioHC95/stellarcoil-zero-v10-1p

## Resumen

StellarCoil-Zero-v10-1p (variante `fixed_shape`) es un solver algebraico de bobinas para stellarators empaquetado como grafo ONNX autocontenido, desarrollado por SergioHC95 para el benchmark CoilStellaration. No es una red neuronal entrenada: contiene exactamente 1 parámetro escalar y 0 nodos `Constant`, de modo que toda la generación y optimización de bobinas se ejecuta mediante física analítica pura (inicialización toroidal y optimización in-graph con Biot-Savart y restricciones geométricas).

El problema que aborda es la generación de conjuntos de bobinas (`coil_x_n`, `coil_y_n`, `coil_z_n`, `currents`) para una pista concreta del benchmark: `fixed_shape` con `n_field_periods=3` y `n_coils_per_half_period=5`. Su relevancia radica en que logra una tasa de factibilidad estricta del 99,02 % sobre las 2.743 filas retenidas de `val_test` sin sobreajuste aprendido y sin exposición al split oficial de evaluación, con un tiempo de cómputo proyectado para HF Spaces de 1,36–1,45 h frente al límite de 4,00 h.

El modelo se distribuye como un único archivo `model.onnx` de 221.550 bytes (0,21 MiB) bajo licencia Apache 2.0, creado y actualizado el 31 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de fisica analitica pura (inicializacion toroidal + optimizacion in-graph Biot-Savart con restricciones geometricas); no es un transformer ni un MoE |
| Parametros totales | 1 parametro escalar de nivel superior (1 parametro recursivo en todos los subgrafos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto es un grafo ONNX de precision fija; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (modelo numerico de fisica de plasmas, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 221.550 bytes, SHA-256 `94722de18b1bfa195ff2e5f6cb2f68d98cf4c136891154c6109add37dcda8d94`) |

## Arquitectura y entrenamiento

La arquitectura es un grafo ONNX autocontenido de fisica analitica pura. El modelo genera inicializaciones analiticas de bobinas toroidales y ejecuta dentro del propio grafo la optimizacion con ley de Biot-Savart y restricciones geometricas, devolviendo las coordenadas de las bobinas (`coil_x_n`, `coil_y_n`, `coil_z_n`) y las corrientes (`currents`). Cuenta con 1 parametro escalar y 0 nodos `Constant`, por lo que no existen pesos aprendidos ni constantes ocultas en subgrafos; el propio autor lo etiqueta como `official == recursive == 1`.

No hay entrenamiento en el sentido habitual: no se documentan tokens de entrenamiento, composicion de dataset, RLHF, DPO ni ninguna fase de ajuste supervisado. La validacion se denomina `no_eval_training` y se realizo exclusivamente con particiones disjuntas de frontera extraidas del split `train` del dataset `proxima-fusion/coilstellaration` (`val_dev`, `val_test`), con cero exposicion al split oficial `eval`. La pista soportada es `fixed_shape` (`NFP=3`, `Nc=5`); las demas pistas del benchmark no estan cubiertas segun la model card.

## Capacidades

- Generacion analitica de inicializaciones de conjuntos de bobinas toroidales para la pista `fixed_shape` (`n_field_periods=3`, `n_coils_per_half_period=5`).
- Optimizacion in-graph de bobinas mediante integracion de Biot-Savart y restricciones geometricas, devolviendo `coil_x_n`, `coil_y_n`, `coil_z_n` y `currents`.
- Evaluacion de factibilidad estricta y puntuacion frente a metricas oficiales del benchmark (verificacion declarada con `metrics_utils_v2` de DESC, `desc-opt==0.17.1`).
- Ejecucion autocontenida en CPU x86_64 como grafo ONNX, sin dependencias de pesos externos ni llamadas a servicios.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas simbolicas, vision, audio, tool calling, function calling, capacidades de agente ni soporte multilingue: es un modulo de computo numerico especializado.

## Casos de uso

- Evaluacion en el benchmark CoilStellaration (`fixed_shape`): el modelo actua como participante que recibe cada fila del split `val_test` y devuelve un coilset factible sin ajuste adicional, lo que permite medir factibilidad estricta (0,9902 sobre 2.743 filas) y puntuacion media (0,99989) con la utilidad oficial `metrics_utils_v2`.
- Generacion de inicializaciones para optimizadores aguas abajo: el grafo produce soluciones analiticas directamente utiles como punto de partida para un optimizador como `desc-opt==0.17.1`, reduciendo el coste de convergencia al partir de bobinas ya factibles en el 99,02 % de los casos.
- Prototipaje de pipelines de control de forma en estudios de stellarators: investigadores que necesitan un coilset base para `NFP=3`, `Nc=5` pueden obtenerlo en 578–1.323 ms en CPU x86_64 segun hilos (`2T`, `4T`, `8T`), sin GPU.
- Validacion reproducible de benchmarks de fisica: al ser un grafo ONNX determinista sin pesos aprendidos, sirve como referencia de linea base (`official == recursive == 1`, 0 nodos `Constant`) frente a la que comparar modelos con pesos entrenados en tareas de CoilStellaration.
- Integracion en servicios de evaluacion con presupuesto acotado: la latencia de 578 ms en 8 hilos y la proyeccion de 4.882–5.207 s para el recorrido completo de `fixed_shape` en HF Spaces caben dentro del limite de 4,00 h del entorno.
- Auditoria de sesgo de datos en el benchmark: funciona como control cero-aprendizaje; si un modelo entrenado no supera las metricas de esta linea base algebraica en `fixed_shape`, la mejora atribuible al aprendizaje es discutible.
- Pruebas de portabilidad ONNX en hardware heterogeneo: un unico archivo de 0,21 MiB puede desplegarse en CPU, entornos embebidos o runtimes ONNX Runtime sin requisitos de VRAM, lo que simplifica la reproduccion de resultados entre equipos.

## Benchmarks y rendimiento

Resultados declarados sobre la particion retenida `val_test` de `fixed_shape` (todas las `n = 2.743` filas, 312 fronteras de plasma unicas, equilibrio DESC resuelto y 0 fallos / 0 NaN):

| Estrato (`n`) | Factibilidad estricta | Puntuacion media | `feas@0.9` |
| --- | ---: | ---: | ---: |
| ALL `fixed_shape` (2.743) | 0,9902 (2.716 / 2.743) | 0,99989 | 1,0000 |
| Tight (796) | 0,9874 (786 / 796) | 0,99983 | 1,0000 |
| Medium (887) | 0,9842 (873 / 887) | 0,99984 | 1,0000 |
| Loose (1.060) | 0,9972 (1.057 / 1.060) | 0,99998 | 1,0000 |
| `q > 0` (940) | 0,9989 | 0,99999 | 1,0000 |
| `q < 0` (1.803) | 0,9856 | 0,99984 | 1,0000 |

Latencia en CPU x86_64 (proceso nuevo intercalado): 1.323 ms con 2 hilos, 860 ms con 4 hilos y 578 ms con 8 hilos. Tiempo de reloj proyectado para `fixed_shape` en HF Spaces: 4.882–5.207 s (1,36–1,45 h frente al limite de 4,00 h). No se documentan resultados frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el artefacto es un grafo ONNX de 221.550 bytes que se ejecuta en CPU sin pesos de red neuronal.
- GPU recomendadas: no disponibles ni necesarias; el autor solo reporta mediciones en CPU x86_64.
- Compatibilidad con GPU de consumo: no procede segun la informacion disponible, ya que no se documenta uso de GPU ni requisitos de VRAM.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), dentro de los cuales el grafo es autocontenido; el benchmark de referencia lo evalua junto a `desc-opt==0.17.1` y `metrics_utils_v2` en el espacio `proxima-fusion/coilstellaration-bench`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: 1.323 ms (2 hilos), 860 ms (4 hilos) y 578 ms (8 hilos) por ejecucion en CPU x86_64; 4.882–5.207 s de reloj proyectado para las 2.743 filas de `fixed_shape` en HF Spaces.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria (solvers de coilset para CoilStellaration). La model card solo cita los trabajos de referencia del benchmark (Ewers et al., arXiv:2611.12689; Cadena et al., arXiv:2506.19583), sin resultados numericos de terceros con los que contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-Zero-v10-1p | 1 (escalar algebraico) | No aplica | Factibilidad estricta 0,9902 y puntuacion media 0,99989 en `val_test` | Apache 2.0 | ONNX, 0,21 MiB |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cobertura restringida a una sola pista: `fixed_shape` (`NFP=3`, `Nc=5`). No se documenta soporte para otras configuraciones del benchmark.
- Cero aprendizaje: al tratarse de fisica analitica con 1 parametro escalar, no puede mejorar con mas datos; el 0,98 % restante de filas no factibles en `val_test` (27 de 2.743) refleja el techo del metodo algebraico, no un margen de ajuste.
- Concentracion de fallos: los estratos `Tight` y `Medium` muestran peor factibilidad (0,9874 y 0,9842) que `Loose` (0,9972), y `q < 0` rinde peor (0,9856) que `q > 0` (0,9989); conviene esperar tasas de exito menores en casos apretados o con helicidad negativa.
- Las metricas son autoinformadas por el autor en la model card; a fecha de consulta el repositorio presenta 0 descargas y 0 likes, sin validacion independiente publicada.
- La evaluacion se ha realizado con `desc-opt==0.17.1` y `metrics_utils_v2`; cambios de version en esas utilidades pueden alterar la comparabilidad de las cifras.
- Licencia Apache 2.0: uso comercial y modificaciones permitidas con atribucion y con las obligaciones habituales de la licencia; no se documentan restricciones adicionales de campo de uso.
- Riesgo de alucinacion: no aplica en sentido generativo, pero las salidas numericas no incluyen verificacion interna de factibilidad expuesta al usuario; el consumidor debe validar `coil_x_n`, `coil_y_n`, `coil_z_n` y `currents` con las utilidades del benchmark.
- Sesgo conocido: no se documenta analisis de sesgo; el rendimiento depende directamente de la distribucion del dataset `proxima-fusion/coilstellaration` y de sus equilibrios DESC.
- Idiomas: no aplica ni esta documentado; el artefacto no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-zero-v10-1p
- Demo del benchmark: https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset: `proxima-fusion/coilstellaration`
- Paper de referencia: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation* (arXiv:2611.12689)
- Paper de referencia: Cadena et al., *ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimization benchmarks* (arXiv:2506.19583)
