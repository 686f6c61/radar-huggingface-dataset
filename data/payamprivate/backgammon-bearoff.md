# payamprivate/backgammon-bearoff

## Resumen

Backgammon Bear-off es una red neuronal tabular de muy pequeno tamano (11 KB en formato ONNX) desarrollada por el usuario payamprivate. Estima el numero esperado de turnos propios necesarios para completar el "bear-off" en una posicion de backgammon, medida inmediatamente antes de tirar los dados, asumiendo dados justos, ausencia de contacto y una estrategia que minimiza el tiempo esperado de finalizacion.

El modelo resuelve un problema concreto de analisis de finales de partida: cuantificar el impacto de la distribucion de fichas en el tiempo de salida. Por ejemplo, dos fichas en el punto 1 y dos en el punto 6 suman 12 pips, pero el primero tarda 2,11 turnos de media frente a los 5,27 turnos de una pila de doce fichas en el punto 1. La relevancia practica reside en que aproxima con precision la funcion de valor de un solucionador por programacion dinamica exhaustivo, permitiendo ejecutar estimaciones en CPU sin necesidad de consultar una tabla completa.

El modelo se distribuye junto con la tabla de referencia exacta (positions.csv, 54.263 filas) y scripts de Python para inferencia y reproduccion. No es un modelo de lenguaje ni un transformer: es un regresor tabular sobre seis entradas enteras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tabular (MLP sobre 6 entradas enteras) en formato ONNX |
| Parametros totales | no disponible (el fichero ONNX ocupa 11 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 6 valores) |
| Tipos de cuantizacion | no disponible (el modelo se distribuye ya en ONNX float32) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx), con tabla de referencia adicional en CSV |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal tabular de seis entradas que recibe, para cada posicion, el numero de fichas en los puntos 1 a 6 (contados desde el punto mas cercano a la salida) y devuelve una unica salida float32 con el numero esperado de turnos futuros. La capa de estandarizacion esta incluida dentro del propio grafo ONNX, de modo que el consumidor debe pasar recuentos enteros sin normalizar por 15. El contrato de entrada es una matriz float32 de forma (batch, 6) con valores enteros que suman entre 1 y 15; la salida es una matriz float32 de forma (batch, 1). La posicion vacia (tablero sin fichas) queda fuera del conjunto de entrenamiento y debe devolverse como cero directamente. El grafo ONNX no realiza validacion; el helper en Python comprueba los recuentos y limita las predicciones no vacias a un minimo de uno.

Los objetivos de entrenamiento se generaron de forma sintetica y exhaustiva, sin historiales de jugadores, capturas ni salidas de motores de produccion. El generador enumera todas las configuraciones no vacias de seis puntos con hasta 15 fichas indistinguibles, lo que produce 54.263 filas en positions.csv. Cada valor se obtiene mediante programacion dinamica: el tablero vacio vale cero y, como cualquier movimiento reduce la distancia restante, las posiciones pequenas se resuelven primero. Para cada tirada se consideran los movimientos legales en ambos ordenes de dados (incluidos cuatro movimientos en dobles), se toma el minimo valor esperado entre los tableros alcanzables, se promedia sobre las 36 tiradas ordenadas equiprobables y se suma uno por el turno jugado. Son expectativas exhaustivas calculadas en coma flotante, sin rollouts aleatorios. La generacion y la validacion se realizan con C++17 (generate.cpp con recuentos empaquetados) y Python (validate.py enumera movimientos con distancias individuales y verifica las 209... [texto truncado en la fuente]). El entrenamiento se ejecuta con train.py y la representacion grafica con plot.py.

## Capacidades

- Estimacion del numero esperado de turnos propios para completar el bear-off a partir de la distribucion de fichas en los puntos 1 a 6.
- Inferencia por lotes: acepta una matriz (batch, 6) y devuelve (batch, 1) en una sola llamada.
- Ejecucion local en CPU mediante ONNX Runtime sin dependencias de GPU.
- Modo exacto alternativo: el script estimate.py con la opcion --exact consulta positions.csv y devuelve el valor del solucionador de programacion dinamica.
- No procesa texto, no tiene capacidades de generacion, razonamiento simbolico, codigo, vision ni audio.
- No soporta tool calling, function calling ni comportamiento de agente.
- No dispone de capacidades multilingues; la etiqueta de idioma "en" es administrativa.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Analisis de finales de partida en herramientas de entrenamiento: el modelo permite comparar en milisegundos el tiempo esperado de salida de dos configuraciones con el mismo numero de pips, como las dos fichas en el punto 1 frente a la pila de doce, para ilustrar el coste de los pips desperdiciados.
- Prototipado de herramientas didacticas de backgammon: al cargar el ONNX una sola vez y enviar lotes de posiciones, se pueden generar tablas o graficos interactivos que muestren como varia el tiempo esperado segun la distribucion de fichas.
- Comparacion de una red neuronal con un solucionador exacto: el repositorio incluye positions.csv y estimate.py --exact, lo que permite medir el error de la red frente al valor de programacion dinamica en cualquier posicion concreta.
- Evaluacion de politicas de movimiento en el bear-off: dado que el modelo estima el valor de cada posicion alcanzable, puede integrarse en un bucle que compare el valor esperado tras cada movimiento legal y seleccione el que minimiza el tiempo de salida.
- Validacion de motores o bots de backgammon: sirve como referencia ligera para detectar desviaciones grandes en la evaluacion de posiciones de salida sin contacto, especialmente en pilas extremas donde el error de la red es mayor.
- Educacion e investigacion sobre programacion dinamica: el par generate.cpp y validate.py, junto con el ejemplo verificable a mano (tres fichas en el punto 1 dan 1 + 30/36 = 1,8333 turnos), permite reproducir el proceso completo de generacion de objetivos y entrenamiento.
- Integracion en aplicaciones de escritorio o web: al ser un ONNX de 11 KB ejecutable en CPU, puede embeberse en un cliente ligero que estime tiempos de salida sin servidor ni GPU.

## Benchmarks y rendimiento

El conjunto de prueba contiene 10.853 tableros distintos elegidos uniformemente sin reemplazo. Todas las metricas usan las predicciones brutas del fichero ONNX exportado y los errores se expresan en turnos respecto al valor esperado del solucionador.

| Metodo | Error absoluto medio | Error cuadratico medio | Percentil 95 del error absoluto |
|---|---:|---:|---:|
| Regresion lineal sobre el recuento de pips | 0,4061 | 0,5298 | 1,0900 |
| Red neuronal de seis recuentos | 0,0194 | 0,0319 | 0,0540 |

La linea base solo dispone del total de pips; la red ve ademas como se distribuyen las fichas, por lo que la comparacion mide el beneficio del enfoque completo, incluidos esos inputs adicionales.

Desglose del error por numero de fichas restantes:

| Fichas restantes | Tableros de prueba | Error absoluto medio |
|---|---:|---:|
| 1-3 | 15 | 0,0706 |
| 4-7 | 348 | 0,0245 |
| 8-11 | 2.136 | 0,0200 |
| 12-15 | 8.354 | 0,0190 |

El mayor error del conjunto de prueba fue de 0,370 turnos: para 14 fichas en el punto 1 la red estimo 6,492 frente a 6,122 del solucionador. El muestreo uniforme de configuraciones favorece posiciones muy cargadas, de modo que solo 15 ejemplos de prueba tienen tres fichas o menos; los resultados miden interpolacion sobre un espacio de estados finito, no rendimiento sobre partidas humanas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El modelo es un ONNX de 11 KB que se ejecuta con CPUExecutionProvider.
- GPU recomendadas: no aplica; no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos portatiles y entornos sin acelerador.
- Opciones de despliegue: ONNX Runtime (Python, con onnxruntime), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un modelo tabular ONNX.
- Latencia y throughput estimados: no se publican cifras concretas. La evaluacion por lotes mediante una unica llamada a session.run sugiere latencias de microsegundos a milisegundos por lote en CPU, pero no hay mediciones en la informacion disponible.
- Dependencias de ejecucion: huggingface_hub, numpy y onnxruntime. El modo exacto solo necesita Python y positions.csv.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. La alternativa mas directa dentro del propio repositorio es el solucionador exacto por programacion dinamica (positions.csv con 54.263 filas), que ofrece el valor exacto para cualquier posicion no vacia de hasta 15 fichas en seis puntos, a cambio de almacenar y consultar una tabla en lugar de ejecutar una red de 11 KB. La linea base de regresion lineal sobre el recuento de pips aparece en los benchmarks como referencia de error (0,4061 de MAE frente a 0,0194 de la red).

## Limitaciones y advertencias

- Sesgo de muestreo: el conjunto de prueba se eligio uniformemente sobre configuraciones, lo que sobrerrepresenta posiciones cargadas; solo 15 tableros tienen tres fichas o menos. El rendimiento en posiciones poco pobladas esta menos respaldado.
- Error en pilas extremas: el mayor error observado fue de 0,370 turnos para 14 fichas en el punto 1. En configuraciones muy apiladas conviene consultar la tabla exacta.
- Supuestos del modelo: dados justos, sin contacto entre fichas y juego que minimiza el tiempo esperado. No es valido para posiciones con contacto ni para estrategias que no optimicen el tiempo de salida.
- Posicion vacia: el tablero sin fichas esta fuera del conjunto de entrenamiento y debe devolverse cero manualmente.
- Sin validacion en el grafo: el ONNX no comprueba los recuentos de entrada; el helper de Python valida y limita las predicciones no vacias a un minimo de uno.
- La salida es una media sobre futuros posibles; una partida individual siempre consume un numero entero de turnos.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- El modelo no procesa texto ni datos no tabulares; no debe emplearse fuera del dominio de posiciones de bear-off de seis puntos con hasta 15 fichas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/payamprivate/backgammon-bearoff
- Fichero ONNX: https://huggingface.co/payamprivate/backgammon-bearoff/blob/main/model.onnx
- Tabla de referencia exacta: https://huggingface.co/payamprivate/backgammon-bearoff/blob/main/positions.csv
- Script de estimacion: https://huggingface.co/payamprivate/backgammon-bearoff/blob/main/estimate.py
- Generador en C++: https://huggingface.co/payamprivate/backgammon-bearoff/blob/main/generate.cpp
- Validacion: https://huggingface.co/payamprivate/backgammon-bearoff/blob/main/validate.py
- Entrenamiento: https://huggingface.co/payamprivate/backgammon-bearoff/blob/main/train.py
- Grafica comparativa: https://huggingface.co/payamprivate/backgammon-bearoff/blob/main/comparison.svg
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
