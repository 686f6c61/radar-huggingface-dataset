# Xylolabs/chronos-3-base-CoreML

## Resumen

chronos-3-base-CoreML es la conversion a Core ML en int8 de chronos-3-base de Amazon, un modelo fundacional especializado en prediccion de series temporales que no requiere entrenamiento especifico sobre el dominio objetivo. El paquete esta optimizado para el Apple Neural Engine y permite pronosticar hasta 8 series relacionadas de forma conjunta, incorporando valores futuros conocidos (precios, festivos) y hasta 1.024 pasos hacia delante.

El modelo original resuelve el problema del forecasting de series temporales sin ajuste fino: se usa directamente sobre datos nuevos. Esta variante Core ML mantiene la precision del original en FP32 con una degradacion media inferior al 0,5 % en perdida de cuantil y MASE, y acelera la inferencia en hardware Apple respecto a CPU y GPU.

Es relevante ahora porque habilita inferencia local de un modelo de forecasting de ~449 MB en Macs con Apple silicon, sin dependencias de nube ni GPU dedicada, con latencias de decenas o centenas de milisegundos por llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de forecasting de series temporales; el paquete es Core ML int8) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 puntos de historial; hasta 1.024 pasos de pronostico; hasta 8 series simultaneas |
| Tipos de cuantizacion | int8 (Core ML) |
| Idiomas soportados | no aplica (series temporales); no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete int8, ~449 MB) |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura interna del modelo base en la informacion disponible. Lo que si se conoce es que chronos-3-base es un modelo de forecasting de series temporales preentrenado por Amazon, que opera de forma zero-shot sobre series nuevas sin reentrenamiento. El paquete Core ML realiza cuantizacion a int8 para ejecucion en el Neural Engine de Apple, con una relacion base_model_relation: quantized respecto a amazon/chronos-3-base.

En cuanto al proceso de inferencia, la version Core ML reproduce el comportamiento del original: promedia dos pasadas por defecto (desactivando symmetric_averaging=False se reduce a la mitad el tiempo), devuelve 103 cuantiles (de 0,1 % a 99,9 %) en la API Python y aplica upsampling previo a las series de hasta 1.024 puntos, igual que el modelo original. No hay informacion sobre datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Pronostico de series temporales zero-shot sin entrenamiento sobre los datos objetivo.
- Pronostico conjunto de hasta 8 series relacionadas en una sola llamada.
- Incorporacion de valores futuros conocidos (precios, festivos, variables exogenas).
- Horizonte de prediccion de hasta 1.024 pasos hacia delante.
- Ventana de historial de hasta 8.192 puntos.
- Salida probabilistica con 103 cuantiles (0,1 % a 99,9 %) desde la API Python; el script forecast.py imprime los cuantiles 10 %, 50 % y 90 %.
- Gestion de valores ausentes (celdas vacias) y series equiespaciadas.
- Ejecucion acelerada en Apple Neural Engine, con fallback a CPU y GPU.
- No soporta, en esta variante: control por texto (steering) ni pronostico de sumas, maximos o minimos, que requieren el modelo original.

## Casos de uso

- Prediccion de ventas minoristas en local: el script forecast.py permite pasar un CSV de ventas y obtener cuantiles 10/50/90 a 30 filas vista, util para planificacion de stock sin infraestructura de servidor.
- Gestion de inventario en Mac de escritorio: con hasta 8 series simultaneas (por ejemplo, 8 SKU), se pueden generar pronosticos conjuntos aprovechando correlaciones entre productos.
- Planificacion energetica: series horarias con 720 pasos de horizonte y hasta 8.192 puntos de historial, adecuadas para demanda electrica o precio mayorista con patrones estacionales.
- Deteccion temprana de anomalias operativas: comparar el cuantil 50 % previsto frente a observaciones reales en sensores industriales o de infraestructura, ejecutando todo en local.
- Analisis financiero en portatil: pronostico de precios o volumenes con inclusion de valores futuros conocidos (calendario de festivos, vencimientos), con latencias de 62 ms a 1,6 s en M4.
- Prototipado e investigacion en series temporales: evaluar rapido el comportamiento zero-shot de un modelo fundacional en datasets propios antes de invertir en infraestructura de inferencia en servidor.
- Aplicaciones de escritorio para macOS con privacidad de datos: al ejecutarse en Neural Engine sin llamadas a la nube, encaja en flujos donde los datos de negocio no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card publica comparativas de precision frente al original en FP32, en una pasada y con intervalos de confianza del 95 %. Valores inferiores son mejores (diferencia porcentual; menor es mejor).

| Test | Pronosticos | Perdida de cuantil | MASE |
|---|---:|---:|---:|
| 14 conjuntos, hasta 2.048 puntos de historial | 2.670 | +0,28 % [+0,01 %, +0,56 %] | +0,18 % [+0,08 %, +0,29 %] |
| 14 conjuntos, hasta 8.192 puntos de historial | 2.670 | +0,42 % [+0,06 %, +0,76 %] | +0,23 % [+0,12 %, +0,33 %] |
| ETT, 7 series en una llamada | 280 | +0,10 % [+0,01 %, +0,20 %] | +0,09 % [-0,00 %, +0,18 %] |
| 5 conjuntos horarios, 720 pasos | 162 | -0,04 % [-0,19 %, +0,11 %] | -0,23 % [-0,46 %, -0,03 %] |
| ETT, 7 series en una llamada, 720 pasos | 42 | +0,29 % [+0,05 %, +0,55 %] | +0,15 % [-0,03 %, +0,36 %] |

Los conjuntos son de GIFT-Eval, ejecutados en el Neural Engine de un Apple M4. El MASE empeora mas en M4 horario (2,7 % en Neural Engine y 0,9 % en GPU), donde la GPU es la opcion recomendada para esos datos. El detalle completo esta en BENCHMARKS.md del repositorio.

Tiempos medianos por llamada en Apple M4 (series de hasta 1.024 puntos se reescalan primero, como en el original):

| Llamada | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| 1 serie, 512 puntos, 48 pasos | 62 ms | 167 ms | 192 ms |
| 1 serie, 2.048 puntos, 48 pasos | 28 ms | 93 ms | 112 ms |
| 1 serie, 8.192 puntos, 48 pasos | 136 ms | 306 ms | 349 ms |
| 7 series, 2.048 puntos, 48 pasos | 288 ms | 722 ms | 1,6 s |
| 7 series, 7.168 puntos, 720 pasos | 1,6 s | 3,3 s | 5,6 s |

No se han publicado resultados de benchmarks frente a otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- Requiere Apple silicon con macOS 15 o superior.
- Almacenamiento: ~449 MB para el paquete Core ML; el repositorio ocupa 0,4 GB.
- Memoria: no se especifica un minimo de RAM, pero el modelo esta disenado para el Apple Neural Engine, presente en todos los chips de la serie M.
- Aceleracion recomendada: Neural Engine (mejor latencia en la mayoria de pruebas); GPU como alternativa en datos horarios con derivas grandes (M4 horario: 0,9 % de degradacion en GPU frente a 2,7 % en Neural Engine).
- Tiempos de compilacion: la primera ejecucion tarda 33 s; las siguientes, 1,4 s. Cada tamano de entrada nuevo se compila una vez, entre 5 y 47 s.
- Despliegue: coremltools y huggingface_hub; se descarga forecast.py con hf download. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a Core ML).
- Throughput y latencia: ver tabla de la seccion de benchmarks (62 ms a 1,6 s segun la llamada).
- No cabe en GPU consumer de NVIDIA; el despliegue es exclusivamente en hardware Apple.

## Comparativa con modelos similares

| Modelo | Tipo | Historial maximo | Horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronos-3-base-CoreML (este) | Core ML int8, Neural Engine | 8.192 puntos | 1.024 pasos | Apache-2.0 | Hugging Face, repo 0,4 GB |
| amazon/chronos-3-base | Modelo original FP32 | 8.192 puntos (mismo) | 1.024 pasos (mismo) | Apache-2.0 | Hugging Face |
| Otros modelos de forecasting | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es frente al modelo original amazon/chronos-3-base: la version Core ML mantiene precision (diferencia media de +0,28 % a +0,42 % en perdida de cuantil) y reduce la latencia en Apple silicon, pero pierde las capacidades de steering por texto y de pronostico de sumas, maximos o minimos.

## Limitaciones y advertencias

- Restriccion de plataforma: solo macOS 15 o superior en Apple silicon; no ejecuta en Linux, Windows ni GPU NVIDIA.
- Capacidades reducidas frente al original: no soporta steering con texto ni pronosticos de sumas, maximos o minimos; estas funciones requieren amazon/chronos-3-base.
- Precision reducida: degradacion de hasta +0,42 % en perdida de cuantil y +0,23 % en MASE; en series horarias con derivas grandes (M4 horario) el MASE empeora 2,7 % en Neural Engine.
- Hasta 8 series en una llamada; si se necesitan mas, hay que repartir en varias llamadas.
- Requiere series equiespaciadas y en orden; las celdas vacias se interpretan como valores ausentes.
- Tiempo de compilacion de 5 a 47 s la primera vez que se usa cada tamano de entrada.
- No hay datos de sesgo ni de tasas de alucinacion en la informacion disponible; en forecasting conviene validar los cuantiles en datos propios antes de uso en produccion.
- Licencia Apache-2.0: permite uso comercial con atribucion; revisar LICENSE y NOTICE del repositorio.
- El modelo es una conversion comunitaria (Xylolabs) del original de Amazon; las garantias de soporte recaen en el publicador del paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-12-28: es un lanzamiento muy reciente sin validacion externa acumulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/chronos-3-base-CoreML
- Modelo original: https://huggingface.co/amazon/chronos-3-base
- Repositorio de assets y utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE en el repositorio de Hugging Face
- Aviso legal: NOTICE en el repositorio de Hugging Face
