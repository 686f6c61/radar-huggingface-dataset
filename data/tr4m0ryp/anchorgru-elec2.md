# Tr4m0ryp/anchorgru-elec2

## Resumen

anchorgru-elec2 es una red neuronal recurrente muy pequena (489 pesos, estado oculto de 8 dimensiones) desarrollada por Tr4m0ryp que no predice desde cero, sino que corrige una probabilidad ya existente. El modelo recibe una probabilidad previa (prior) generada por una regresion logistica semanal sobre la fila actual, lee las ultimas 24 horas de historial (48 medias horas) y aplica una correccion acotada entre -2,5 y +2,5 en escala de log-odds. La tarea concreta es clasificacion binaria sobre el conjunto elec2 (precios electricos de Nueva Gales del Sur): determinar si el precio actual esta por encima de su media de las ultimas 24 horas.

El modelo se enmarca en el paquete anchorgru, una propuesta de aprendizaje residual con anclaje (anchor + correccion acotada) pensada para escenarios donde ya existe una probabilidad razonable y se quiere mejorarla sin reentrenar desde cero. Con solo 489 pesos, el interes no esta en el rendimiento absoluto sobre elec2 (donde una formula trivial obtiene log-loss 0,034), sino en demostrar y permitir reutilizar el metodo de correccion. Los pesos se publican en safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (recurrente) con prior logistico externo y correccion acotada en log-odds |
| Parametros totales | 489 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 pasos (48 medias horas, submuestreadas cada 2 pasos) de 10 caracteristicas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; la tarea es numerica, no linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura combina un prior estadistico y una red recurrente. El prior es una regresion logistica ajustada por semana (bloques de 336 filas) sobre 2.000 filas anteriores, usando funciones de rango por columna (200 cuantiles) de 7 variables de la fila actual: dia, hora, dos precios, dos demandas y la transferencia entre dos estados. La red GRU tiene estado oculto de 8 dimensiones y procesa 24 pasos de 10 numeros (5 columnas normalizadas respecto al valor mas reciente y 5 indicadores de presencia), con relleno de huecos por ultimo valor visto. La salida es un escalar acotado por 2,5 * tanh(...) que se suma al log-odds del prior; si menos del 25 % de los 48 pasos tienen algun valor, la correccion se anula y se devuelve el prior intacto.

El entrenamiento usa perdida de entropia cruzada binaria con un termino de penalizacion L2 sobre la magnitud de la correccion, con lambda elegido entre {0, 0.1, 0.3, 1, 3, 10} sobre el 20 % final de las filas de entrenamiento (en elec2 se eligio "sin coste extra" en cinco de los seis modelos). El lote es de 128. Los pesos de salida se inicializan a cero, de modo que un modelo sin entrenar devuelve exactamente el prior. La metrica es log-loss en nats, con error estandar obtenido por bootstrap de semanas completas (336 filas, 2.000 remuestreos).

## Capacidades

- Clasificacion binaria tabular/secuencial sobre series temporales de medias horas.
- Correccion calibrada de una probabilidad previa en escala de log-odds, con desplazamiento acotado a +/-2,5 (un paso de +2,5 convierte 50 % en 92 %).
- Manejo de valores ausentes mediante relleno por ultimo valor visto e indicadores de presencia, con retorno al prior si falta demasiado historial.
- Aprendizaje residual con anclaje: parte del prior y solo se aleja cuando el historial lo justifica.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Estudio y reproduccion del metodo anchorgru: los pesos permiten probar la correccion residual sin reentrenar, comparando el prior logistico con la salida corregida sobre elec2.
- Correccion de scores de riesgo en produccion: dado un score ya calibrado por otro equipo, la red puede ajustarlo con el historial reciente de la variable objetivo sin rehacer el modelo base.
- Clasificacion de series temporales de alta frecuencia (medias horas) en dominios con estacionalidad diaria, como precios o demanda electrica, donde el historial de 24 horas aporta senal.
- Integracion en pipelines tabulares con LightGBM o regresion logistica: el modelo puede actuar como capa de recalibracion sobre las probabilidades de un modelo existente.
- Prototipado rapido en entornos con recursos minimos: 489 pesos permiten inferencia en CPU sin dependencias pesadas, util para validar ideas antes de escalar.
- Analisis de sensibilidad de la penalizacion lambda: el diseno permite estudiar cuanto debe moverse la probabilidad respecto al prior en distintos conjuntos de datos.

## Benchmarks y rendimiento

| Metodo | Log-loss en 12.000 filas de test |
|---|---|
| Prior (regresion logistica semanal) | 0,560 |
| anchorgru-elec2 (GRU + prior) | 0,215 |
| LightGBM sobre entradas crudas | 0,457 |
| LightGBM sobre entradas del modelo | 0,290 |
| Formula trivial (precio actual menos media de 24 h) | 0,034 |

La diferencia de log-loss del modelo frente al prior es de -0,345 con error estandar 0,020 (bootstrap por semanas). El autor advierte explicitamente que la formula trivial obtiene 0,034 en las mismas filas y que el modelo debe usarse para estudiar o reutilizar el metodo de correccion, no para resolver elec2.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (489 parametros en safetensors); el cuello de botella es el prior logistico y el preprocesado, no la red.
- GPU recomendadas: ninguna en particular; el modelo cabe en cualquier GPU consumer o incluso en CPU.
- Cabe en consumer GPU: si, en cualquier RTX o integrada, y tambien en CPU.
- Opciones de despliegue: PyTorch (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; por el tamano (489 pesos, 24 pasos de estado oculto 8) se espera latencia de microsegundos a milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| anchorgru-elec2 | 489 | 24 pasos (48 medias horas) | GRU residual sobre prior logistico | Apache 2.0 |
| LightGBM (referencia del autor) | no disponible | fila actual | Gradient boosting sobre entradas crudas o del modelo | no disponible |
| Regresion logistica semanal (prior) | no disponible | fila actual | Modelo lineal calibrado por semana | no disponible |

No se dispone de comparativas con otros modelos publicados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que en elec2 una formula trivial (precio actual menos media de 24 horas) obtiene log-loss 0,034, muy inferior al 0,215 del modelo; no debe usarse para "resolver" elec2.
- La correccion esta acotada a +/-2,5 en log-odds, por lo que el modelo no puede corregir priors muy mal calibrados mas alla de ese margen.
- Depende de un prior logistico entrenado por semana sobre 2.000 filas; si el prior es defectuoso o el regimen cambia, la correccion puede no compensarlo.
- Si menos del 25 % de los 48 pasos tienen valores, la correccion se anula y se devuelve el prior sin cambios.
- Entrenado exclusivamente sobre elec2 (precios electricos de Nueva Gales del Sur); no hay evidencia de generalizacion a otros dominios o paises.
- La etiqueta de idioma es "en", pero la tarea es numerica; no hay capacidades linguisticas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo no incluye garantias de rendimiento fuera de elec2.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de sobreajuste al conjunto y de mala calibracion fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Tr4m0ryp/anchorgru-elec2
- Repositorio del paquete anchorgru: https://github.com/tr4m0ryp/anchorgru
