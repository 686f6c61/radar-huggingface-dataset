# Shunqiang-Feng/BeamFormer

## Resumen

BeamFormer es un conjunto de modelos ligeros en formato ONNX orientados a la gestion de haces en comunicaciones inalambricas de onda milimetrica (mmWave). En concreto, predicen el espectro de haz completo (la intensidad de senal en cada direccion) a partir de un pequeno numero de mediciones de haz, lo que permite reducir el coste de barrido y acelerar la seleccion de haz en sistemas MIMO masivos.

El modelo lo desarrolla Shunqiang-Feng y se publica bajo licencia MIT. Los ficheros disponibles en el repositorio son las variantes pequenas que ejecutan en el navegador dentro de la pagina de demostracion del proyecto, entrenadas con canales sinteticos generados durante el entrenamiento; el autor advierte de que no son los modelos evaluados en el articulo cientifico asociado (DOI 10.1145/3745756.3809229).

Su relevancia actual reside en que empaqueta una tarea de estimacion de canal/beamforming en artefactos ONNX de precision mixta (pesos en media precision) con metadatos JSON que describen geometria de antena, fases y ganancias de los haces, y direcciones de salida. El repositorio ocupa 1,8 GB e incluye cuatro configuraciones segun el array de antenas y el numero de haces medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en formato ONNX; no se detalla la topologia en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | pesos almacenados en media precision (FP16) en los ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de senal, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`NAME.onnx`) con metadatos en JSON (`NAME.json`) |

Variantes incluidas en el repositorio:

| Variante | Array de antenas | Haces medidos |
|---|---|---|
| `16x16-64` | 16×16, separacion de media longitud de onda | 64 |
| `16x16-32` | 16×16, separacion de media longitud de onda | 32 |
| `8x8-64` | 8×8 | 64 |
| `rings-64` | 64 antenas dispuestas en cuatro anillos | 64 |

Interfaz de entrada y salida: la entrada es `rss` con forma `[1, beams]` (potencia lineal dividida por su maximo) y la salida es `spectrum`, un valor relativo por direccion. El JSON auxiliar contiene las posiciones de las antenas en longitudes de onda (`array`), fase y ganancia de los haces a medir (`phase`, `gain`), y las direcciones de salida (`thetas`, `phis`, en grados, con `theta` variando mas rapido).

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, tipo de bloque ni numero de parametros); solo indica que los modelos se distribuyen como grafos ONNX con pesos en media precision. Tampoco se detallan hiperparametros de entrenamiento, funcion de perdida, ni si se emplearon tecnicas de regularizacion o aumento de datos.

En cuanto a datos, el autor senala que estos modelos pequenos se entrenaron con canales sinteticos generados durante el propio entrenamiento, y que no son los modelos evaluados en el articulo asociado. El conjunto de datos de ray-tracing en bruto, los datos de la demo y los ficheros de evaluacion de artefactos con los modelos del articulo se publican por separado en el dataset `Shunqiang-Feng/BeamFormer-Dataset`.

## Capacidades

- Prediccion del espectro de haz: estima la potencia relativa de senal en un conjunto de direcciones (definidas por `thetas` y `phis` en el JSON) a partir de un numero reducido de mediciones de haz (`rss`).
- Gestion de haces para mmWave: soporta configuraciones con arrays 16×16, arrays 8×8 y arrays circulares de 64 antenas en cuatro anillos.
- Operacion con pocos haces medidos: variantes con 32 y 64 mediciones de entrada, lo que reduce el barrido respecto a medir todo el codigo de haz.
- Inferencia ligera en navegador: los artefactos estan pensados para ejecutarse en la pagina de demostracion del proyecto (runtime ONNX en el cliente).
- Metadatos embebidos en JSON: geometria de antenas en longitudes de onda, fases y ganancias de los haces y rejilla direccional de salida.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni multilingues: es un modelo numerico especifico de dominio.

## Casos de uso

- Demostracion interactiva en navegador: cargar el `.onnx` y el `.json` en la pagina del proyecto y mostrar en tiempo real el espectro de haz estimado tras introducir vectores `rss` de 32 o 64 mediciones, sin backend.
- Seleccion rapida de haz en enlaces mmWave: medir un subconjunto de haces (32 o 64) y usar la salida `spectrum` para elegir la direccion de mayor potencia relativa, reduciendo el tiempo de barrido frente a explorar todo el codigo.
- Alineacion inicial de haz en estaciones base con arrays 16×16: la variante `16x16-32` permite estimar el perfil angular completo con la mitad de mediciones que la `16x16-64`.
- Escenarios con arrays compactos 8×8: la variante `8x8-64` cubre equipos de usuario o pequenas celdas con 64 antenas y 64 haces medidos.
- Topologias circulares: `rings-64` modela 64 antenas repartidas en cuatro anillos, util para prototipos con geometrias no rectangulares.
- Integracion en pipelines de investigacion: los ONNX se pueden cargar con ONNX Runtime (CPU o GPU) dentro de simuladores para evaluar politicas de beam management junto al dataset de ray-tracing.
- Prototipado de clientes web de gestion de haz: el formato JSON con `array`, `phase`, `gain`, `thetas` y `phis` permite validar geometria y rejilla direccional antes de desplegar el modelo en un receptor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que estos modelos de navegador son pequenos, entrenados con canales sinteticos y no son los modelos evaluados en el articulo (DOI 10.1145/3745756.3809229); tampoco se aportan cifras de latencia, throughput ni precision.

## Requisitos de hardware

- VRAM estimada: no disponible; no se publica el numero de parametros. El repositorio completo ocupa 1,8 GB e incluye cuatro variantes y sus JSON, por lo que cada variante individual es sustancialmente menor que ese tamano.
- GPUs recomendadas: no disponibles. El formato ONNX permite ejecucion en CPU y en GPU mediante ONNX Runtime, pero no se documenta hardware de referencia.
- GPU de consumo: no disponible; no hay datos para confirmar que quepa o no en GPUs de gama de consumo concretas.
- Opciones de despliegue: ONNX Runtime (Python, C++ o Web) y navegador mediante el runtime ONNX de la pagina de demostracion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (prediccion de espectro de haz en mmWave en ONNX), por lo que la comparativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeamFormer (16x16-64, 16x16-32, 8x8-64, rings-64) | no disponible | no aplica (modelo numerico) | no disponible | MIT | Hugging Face (`Shunqiang-Feng/BeamFormer`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los modelos publicados no son los evaluados en el articulo: el autor indica que son las variantes pequenas de la demo y que se entrenaron con canales sinteticos generados durante el entrenamiento, por lo que su rendimiento en canales reales no esta acreditado.
- No se publica la arquitectura ni el numero de parametros, lo que dificulta estimar coste, precision y requisitos de memoria.
- Sin idiomas, contexto ni capacidades de texto: no es un modelo de lenguaje y no debe usarse para tareas de generacion o razonamiento.
- Posible sensibilidad a la normalizacion de entrada: la entrada `rss` requiere estar expresada como potencia lineal dividida por su maximo; cualquier desviacion en el preprocesado altera la salida relativa `spectrum`.
- Dependencia estricta de los metadatos JSON: fases, ganancias, posiciones de antena y rejilla direccional deben corresponder a la variante usada; un desajuste entre `.onnx` y `.json` invalida la prediccion.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, pero no se ofrecen garantias sobre exactitud ni idoneidad en produccion.
- Precision limitada por pesos en media precision: no se documenta el impacto en la exactitud de `spectrum` ni si existe una variante FP32 de referencia.
- Uso en produccion: el autor no describe pruebas de robustez, calibracion ni evaluacion en entornos con interferencia o mobiliario, por lo que se recomienda validar con el dataset de ray-tracing antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Shunqiang-Feng/BeamFormer
- Dataset asociado: https://huggingface.co/datasets/Shunqiang-Feng/BeamFormer-Dataset
- Codigo: https://github.com/Shunqiang-Feng/BeamFormer
- Articulo (DOI): https://doi.org/10.1145/3745756.3809229
