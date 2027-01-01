# rafisbm/disk-failure-forecast

## Resumen
`rafisbm/disk-failure-forecast` es un modelo de clasificacion tabular basado en LightGBM (gradient boosting sobre arboles de decision) desarrollado por el usuario rafisbm. Recibe las lecturas SMART de un disco duro y devuelve la probabilidad de que el disco falle en los proximos 30 dias, junto con las variables que mas contribuyen a la prediccion. El objetivo es priorizar que discos vaciar o sustituir primero en flotas de discos SATA.

El modelo consta de 400 arboles potenciados empaquetados en un fichero de texto de 2,9 MB. Acepta la salida directa de `smartctl` o una tabla con el formato de Backblaze. Segun la model card, con el 1 % de la flota marcada detecta el 61 % de los discos que fallan en 30 dias y el 81 % de los que presentan alguna senal de aviso en SMART.

Su relevancia practica radica en que supera de forma medible las reglas heuristicas habituales (por ejemplo, "cualquier contador SMART 5, 187, 188, 197 o 198 mayor que cero", que marca el 8,6 % de la flota para capturar el 74 % de los fallos con una tasa de acierto muy baja) y aporta una calibracion de probabilidades util para planificar ventanas de mantenimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting con arboles de decision (LightGBM, 400 arboles) |
| Parametros totales | No disponible en terminos de parametros neuronales; el artefacto pesa 2,9 MB en formato de texto |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (clasificacion tabular sobre una fila de variables SMART por disco y dia) |
| Tipos de cuantizacion | No disponible; no es un modelo de pesos flotantes cuantizables |
| Idiomas soportados | No disponible (no procesa texto libre; consume columnas numericas y categorias SMART) |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero de texto de LightGBM (2,9 MB, 400 arboles) |

## Arquitectura y entrenamiento
El modelo es un ensamblado de 400 arboles de decision potenciados (gradient boosting) entrenado con LightGBM sobre variables derivadas de lecturas SMART de discos SATA. La model card explica que la mayor parte de la mejora frente a lineas base procede de la ingenieria de caracteristicas (las mismas entradas alimentan una regresion logistica solo 2,6 puntos por detras al 1 % de flota marcada), y que los arboles aportan su ventaja principal cuando solo se puede actuar sobre muy pocos discos: 25 % de deteccion frente a 19 % de la regresion logistica al 0,1 % de la flota.

El entrenamiento se realizo con datos publicos de Backblaze hasta diciembre de 2025. Las decisiones de diseno se tomaron con fechas hasta marzo de 2026 y la evaluacion final se hizo una unica vez sobre seis fechas comprendidas entre el 2026-04-01 y el 2026-08-29, con 2,1 millones de pares disco-dia y 2.173 fallos, sin balanceo de clases. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es coherente con la naturaleza tabular del modelo. La salida incluye las principales razones de cada prediccion, es decir, la importancia de las variables SMART que alimentan la probabilidad.

## Capacidades
- Clasificacion binaria tabular: estima la probabilidad de fallo de un disco duro SATA en los proximos 30 dias.
- Interpretabilidad por variables: devuelve las principales razones (atributos SMART) que motivan la puntuacion.
- Ingesta de formatos operativos: lectura de salida de `smartctl` o de tablas con el esquema de Backblaze.
- Calibracion de probabilidades orientada a umbrales de operacion (por ejemplo, marcar el 0,1 %, 0,5 %, 1 % o 2 % de la flota).
- Analisis de tendencias SMART: se apoya en el incremento de contadores como 5, 187, 188, 197 y 198 en los ultimos 30 dias.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling ni agentes y no procesa imagenes, audio o codigo.
- Ambito de dispositivo limitado: disenado para discos SATA; la model card indica explicitamente que no sirve para SSD, NVMe ni SAS.

## Casos de uso
- Priorizacion de mantenimiento preventivo en flotas de servidores: ejecutar el modelo diariamente sobre las lecturas SMART de cada disco y vaciar o sustituir los que superen un umbral fijado (por ejemplo, 1 % de la flota marcada), lo que en la evaluacion permitio anticipar el 61 % de los fallos a 30 dias con 16 discos marcados por cada fallo capturado.
- Validacion de discos antes de reasignar carga o retirar un nodo: usar la probabilidad de fallo para decidir si un disco pasa a un rol menos critico o se envia a banco de pruebas, aprovechando que el 6 % de los discos marcados al 1 % falla realmente en 30 dias y el 16 % en 90.
- Integracion en plataformas SRE y sistemas de alertas: el modelo consume directamente la salida de `smartctl` y puede embeberse en un job periodico que alimente dashboards o abra tickets cuando un disco supera el umbral de riesgo.
- Analisis post mortem y auditoria de incidentes: reconstruir con las "principales razones" que emitio el modelo por que se marco un disco antes de su fallo, comparando contadores SMART incrementales frente a valores absolutos.
- Evaluacion comparativa de proveedores de discos: ejecutar el modelo sobre histologicos de Backblaze o de la propia flota para estimar la tasa de fallo esperada por modelo de disco a 30 y 90 dias, complementando las tasas de fallo historicas.
- Planificacion de ventanas de mantenimiento por lotes: usar escenarios de flag a 0,1 %, 0,5 % o 1 % para dimensionar cuantos discos se pueden vaciar y probar al mes y cuanto riesgo se mitiga en funcion de la capacidad operativa.
- Formacion y calibracion de equipos de operaciones: servir como referencia documentada de la diferencia entre reglas heuristicas (cualquier contador mayor que cero) y modelos calibrados con umbrales ajustables.

## Benchmarks y rendimiento
La model card aporta resultados sobre 2,1 millones de pares disco-dia de seis fechas entre el 2026-04-01 y el 2026-08-29 (2.173 fallos, sin balanceo). Porcentaje de discos que fallan en 30 dias y son detectados, segun la fraccion de flota marcada:

| Metodo | 0,1 % | 0,5 % | 1 % | 2 % |
|---|---:|---:|---:|---:|
| Este modelo | 25 % | 51 % | 61 % | 68 % |
| Regresion logistica, mismas entradas | 19 % | 48 % | 58 % | 65 % |
| Regla manual: dias de los ultimos 30 con subida de un contador | 9 % | 36 % | 52 % | 63 % |
| Recuento total de errores | 9 % | 27 % | 39 % | 52 % |
| Cualquiera de SMART 5, 187, 188, 197, 198 mayor que cero | 1 % | 4 % | 9 % | 17 % |
| El chequeo SMART del propio disco indica fallo | 1 % | 3 % | 5 % | 6 % |
| Tasa de fallo historica del modelo de disco | 0 % | 1 % | 2 % | 5 % |

Desglose segun senales de aviso en SMART (1 % de flota marcada):

| Situacion el dia del pronostico | Cuota de fallos | Detectados por el modelo | Detectados por la regla manual |
|---|---:|---|---:|
| Un contador subio en los ultimos 30 dias | 62 % | 92 % (90-93) | 84 % |
| Contador mayor que cero pero sin subida | 12 % | 26 % (21-31) | 0 % |
| Todo a cero | 25 % | 3 % (2-4) | 0 % |

Consecuencias sobre los discos marcados:

| Flota marcada | Fallan en 30 dias | Fallan en 90 dias | Marcados por fallo detectado | Dias de aviso, mediana (mitad central) |
|---|---:|---:|---:|---|
| 0,1 % | 26 % | 53 % | 4 | 13 (7-22) |
| 0,5 % | 10 % | 26 % | 10 | 14 (8-23) |
| 1 % | 6 % | 16 % | 16 | 15 (8-24) |
| 2 % | 4 % | 10 % | 28 | 15 (8-24) |

Ejecutado a diario con un umbral fijo que marca alrededor del 1 %, el modelo habia listado al menos una vez al 73 % de los discos que fallaron (entre 7 y 90 dias antes), mientras que el 2,4 % de los discos sanos aparecieron listados en algun momento del trimestre.

## Requisitos de hardware
- Inferencia en CPU: el artefacto es un fichero de texto de 2,9 MB con 400 arboles; la inferencia es trivial en cualquier CPU moderna, con consumo de memoria del orden de decenas de MB y latencia del orden de milisegundos por fila.
- No requiere GPU; no hay estimacion de VRAM publicada porque no procede para un modelo de gradient boosting. Cualquier GPU (o su ausencia) es indiferente.
- Escalado: al ser un modelo tabular ligero, la limitacion practica es el volumen de lecturas SMART a procesar, no el hardware. En un portatil se pueden procesar cientos de miles de filas por minuto sin optimizacion reseñable (no hay cifras de throughput publicadas).
- Despliegue: biblioteca `lightgbm` en Python o su importacion desde C++, Java, R o Rust; carga directa del fichero de texto del modelo. No aplica servido con vLLM, llama.cpp, Ollama o TGI, que son para modelos de lenguaje.
- Integracion recomendada: un cron diario que recoja la salida de `smartctl` por disco, la transforme al esquema esperado y llame al modelo, aplicando un umbral fijado segun la capacidad operativa de la organizacion.

## Comparativa con modelos similares
No se han documentado modelos publicos equivalentes en la informacion disponible; la propia model card unicamente compara contra lineas base construidas con las mismas entradas y reglas heuristics. A modo de resumen de esas lineas base:

| Alternativa | Tipo | Deteccion al 1 % de flota | Licencia | Disponibilidad |
|---|---|---:|---|---|
| `rafisbm/disk-failure-forecast` | LightGBM, 400 arboles | 61 % | Apache 2.0 | Hugging Face |
| Regresion logistica sobre las mismas entradas | Modelo lineal | 58 % | No aplica | Reproducible a partir de la metodologia descrita |
| Regla manual de subidas de contadores | Heuristica | 52 % | No aplica | Implementable directamente sobre `smartctl` |
| Regla "contador mayor que cero" | Heuristica | 9 % | No aplica | Implementable directamente sobre `smartctl` |
| Tasa de fallo historica del modelo de disco | Estadistica | 2 % | No aplica | Publica (Backblaze) |

## Limitaciones y advertencias
- Ambito de dispositivo: entrenado solo con discos duros SATA de Backblaze. No debe usarse con SSD, NVMe ni SAS.
- Parcialmente predice una decision operativa: Backblaze marca un disco como fallido tras retirarlo o al desaparecer del reporte diario, y los errores SMART han sido un motivo de retirada (en 2014 indicaban programar el reemplazo en cuanto SMART 187 superase cero). Por tanto, parte del 81 % de deteccion de discos con senales de aviso puede reflejar cuando un operador retira un disco, no cuando muere por si solo. Si se sustituyen discos solo cuando dejan de funcionar, el rendimiento puede ser menor.
- Discos sin senales de aviso: aproximadamente uno de cada cuatro fallos no muestra ninguna senal SMART. Con el 1 % de flota marcada solo se detecta el 3 % de esos fallos; en dos rondas de busqueda con 39 y 29 variantes ninguna configuracion supero el 11 % de deteccion en ambos periodos de validacion.
- Falsos positivos elevados: en el punto de 1 % casi la mayoria de los discos marcados no falla en 30 dias (solo el 6 %). La accion recomendada es vaciar y probar, no descartar por la puntuacion.
- No sustituye a los backups ni a la redundancia: incluso con el 2 % de flota marcada se escapa el 32 % de los fallos.
- Generalizacion dudosa fuera de datos de centro de datos de Backblaze: debe recalibrarse contra fallos reales propios antes de confiar en el umbral.
- Sesgo temporal y de censura: los datos de entrenamiento terminan en diciembre de 2025 y las etiquetas de fallo dependen de la politica de retirada del operador, lo que introduce un sesgo de etiquetado no cuantificado.
- Sin informacion de idiomas ni de sesgos sociales; al no manejar texto libre, no aplican las advertencias habituales de modelos de lenguaje, pero tampoco hay documentacion sobre sesgos de dominio.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de aviso de licencia al redistribuir el artefacto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rafisbm/disk-failure-forecast
- Blog de Backblaze sobre estadisticas SMART citado en la model card: https://www.backblaze.com/blog/hard-drive-smart-stats/
- Datos publicos de Backblaze (fuente de entrenamiento y evaluacion, referenciada en la model card): no disponible como enlace directo en la informacion proporcionada
- Repositorio de codigo o paper del modelo: no disponible
