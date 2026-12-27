# vselvarajijay/Airspace-JEPA

## Resumen

Airspace-JEPA es un modelo de mundo ("world model") auto-supervisado del espacio aereo en torno a aeropuertos, desarrollado por vselvarajijay y publicado como vista previa de investigacion (research preview). A partir de los ultimos 15 minutos de trafico dentro de un radio de 60 millas nauticas de un aeropuerto, junto con la meteorologia mas reciente, pronostica la posicion, velocidad, rumbo y tasa vertical de cada aeronave entre 1 y 15 minutos hacia delante; y a partir de las ultimas dos horas predice los embeddings de todo el espacio aereo para la hora siguiente. Es el modelo que impulsa el proyecto Skywatch (antes denominado Skywatch-1 hasta el 27 de diciembre de 2026).

Tecnicamente es una arquitectura JEPA (Joint-Embedding Predictive Architecture) de unos 47,2 millones de parametros que aprende prediciendo el *embedding* de lo que viene a continuacion en lugar de reconstruir las tramas ADS-B crudas. No utiliza nombres de aeropuertos, disposicion de pistas ni procedimientos en sus entradas, por lo que puede transferirse a aeropuertos nunca vistos (se evalua en Seattle, Boston y Honolulu). Su relevancia actual radica en que demuestra que un modelo compacto (189 MB de pesos) puede superar ampliamente a una linea recta (baseline trivial) en prediccion de trayectorias a corto y medio plazo, con inferencia viable en CPU en unos segundos.

La publicacion es reciente (diciembre de 2026), con 115 descargas y sin "likes", y va acompanada de un repositorio de codigo y un conjunto de datos de prueba en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint-Embedding Predictive Architecture), con cabeceras decodificadoras de posicion, estado y desenlace |
| Parametros totales | 47.206.391 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8 ventanas pasadas de 15 minutos (ultimas 2 horas); cada muestra contiene 12 ventanas (8 pasadas + 4 siguientes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de series temporales, no de lenguaje) |
| Licencia | Other / research-preview |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Airspace-JEPA se basa en una arquitectura JEPA que aprende predicciones en espacio de embedding en lugar de reconstruir las observaciones crudas de ADS-B. Internamente produce embeddings de dimension 384 para ventanas de 15 minutos y un embedding por aeronave de dimension 384 (tras atender a todo el trafico y la meteorologia), ademas de un "patch" propio de 192 dimensiones correspondiente al ultimo minuto. Las cabeceras especificas (sin condicionar a acciones) decodifican posicion en coordenadas locales (km al este, km al norte, altitud en miles de pies), velocidad terrestre, rumbo y tasa vertical, y una mezcla de 5 componentes para horizontes de 5, 10 y 15 minutos, ademas de probabilidades de desenlace en cuatro categorias (en vuelo en el area, en tierra, fuera del area, fuera de cobertura).

El autor matiza que el modelo no se entrena solo en espacio de embedding: las cabeceras pequeñas que decodifican posición, estado y desenlace se entrenan de forma conjunta, y sus gradientes llegan al codificador; se distingue explicitamente el efecto de la perdida de embedding por si sola. El horizonte de prediccion es de 1, 2, 5, 10 y 15 minutos por aeronave, y a nivel de espacio aereo predice los siguientes 60 minutos en cuatro pasos (15, 30, 45 y 60 minutos) a partir de un contexto de dos horas. No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO, aunque se menciona que el conjunto de prueba cubre del 14 de noviembre al 13 de diciembre de 2026.

## Capacidades

- Prediccion de trayectorias de aeronaves a 1, 2, 5, 10 y 15 minutos hacia delante (posicion, velocidad terrestre, rumbo y tasa vertical) para todas las aeronaves detectadas en el ultimo minuto.
- Prediccion de distribuciones de desenlace (en vuelo, en tierra, fuera del area, fuera de cobertura) y mezcla de 5 componentes para 5, 10 y 15 minutos.
- Prediccion de embeddings del espacio aereo (ventana actual y las dos horas previas) y de los siguientes 60 minutos en pasos de 15 minutos.
- Embeddings por aeronave que incorporan el atencion sobre todo el trafico y la meteorologia.
- Transferencia a aeropuertos no vistos: las entradas no incluyen nombres de aeropuerto, pistas ni procedimientos.
- Indicador `fresh` para filtar aeronaves con reportes recientes (ultimos 60 s).
- Inferencia en CPU o GPU; salida en unidades fisicas convertibles a latitud/longitud mediante utilidades del repositorio.
- No condicionado a acciones: predice trafico, no planifica; no es un modelo de lenguaje ni de vision.

## Casos de uso

- Investigacion en prediccion de trayectorias: pronosticar la posicion de aeronaves a 5-15 minutos en aeropuertos con datos ADS-B, usando los pronosticos por aeronave y las metricas de error publicadas como referencia.
- Prediccion de flujo de trafico aereo: a partir de las ultimas dos horas, obtener embeddings del espacio aereo y su evolucion a una hora, para estudiar congestion y flujos en distintos aeropuertos.
- Transferencia a nuevos aeropuertos: desplegar el modelo en aeropuertos no incluidos en entrenamiento (se evalua en Seattle, Boston y Honolulu) sin reentrenar gracias a que las entradas no contienen metadatos del aeropuerto.
- Analisis del aprendizaje auto-supervisado: sondear que capturan los embeddings de aeronaves y ventanas (posicion, estado, contexto de trafico) como base para experimentos de representacion.
- Deteccion de anomalias (uso propuesto no evaluado): identificar aproximaciones frustradas, esperas o trayectorias inusuales comparando pronosticos con observaciones reales; el autor senala que es un uso natural pero no se ha evaluado en este checkpoint.
- Integracion en pipelines de investigacion: usar la API Python (`embed_windows`, `aircraft_embeddings`, `own_forecasts`) para generar caracteristicas de trafico aereo que alimenten modelos posteriores de analisis o visualizacion.
- Evaluacion reproducible: ejecutar `examples/evaluate.py` y fijar revisiones concretas (`step-16000`, `step-2000`) para reproducir tablas de error en aeropuertos de prueba.

## Benchmarks y rendimiento

Error mediano de posicion (km) en aeropuertos no vistos, frente a una linea recta desde el ultimo reporte; menor es mejor. Mes de prueba: 14 de noviembre a 13 de diciembre de 2026.

| Adelanto | Seattle: modelo | Seattle: linea recta | Boston: modelo | Boston: linea recta | Honolulu: modelo | Honolulu: linea recta |
|---|---|---|---|---|---|---|
| 1 min | 0.24 km | 0.33 km | 0.39 km | 0.52 km | 0.39 km | 0.53 km |
| 2 min | 0.68 km | 1.15 km | 0.93 km | 1.46 km | 1.10 km | 1.67 km |
| 5 min | 2.40 km | 7.77 km | 3.08 km | 8.26 km | 3.66 km | 9.03 km |
| 10 min | 5.15 km | 25.15 km | 6.87 km | 23.75 km | 8.35 km | 27.47 km |
| 15 min | 7.32 km | 42.35 km | 9.94 km | 37.99 km | 11.38 km | 43.84 km |

A 5 minutos el modelo reduce el error a aproximadamente un tercio del de la linea recta. El propio autor advierte de que la linea recta es un baseline debil y remite a la seccion de evaluacion del repositorio para un baseline mas estricto y para conocer los puntos debiles. No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan 189 MB (repo de 0,4 GB), por lo que la huella de inferencia es muy reducida.
- GPU recomendadas: no se indican modelos concretos; el autor senala que una GPU es opcional ("A GPU is optional") y admite `device="cpu"` o `device="cuda"`.
- Cabe en cualquier GPU de consumo y tambien en CPU: tras la primera descarga (pesos de 189 MB y un dia de trafico de Seattle de 35 MB), la inferencia tarda unos segundos en CPU.
- Opciones de despliegue: mediante la libreria `skywatch` del repositorio (`pip install -e .`) y las funciones `sw.load`, `sw.dataset`, `sw.collate`, `sw.embed_windows`, `sw.aircraft_embeddings` y `sw.own_forecasts`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican al no ser un modelo de lenguaje).
- Latencia y throughput: "unos segundos en CPU" para la inferencia tras la carga; no se proporcionan cifras de latencia ni throughput en GPU.

## Comparativa con modelos similares

No se han proporcionado datos sobre modelos comparables de la misma categoria (world models / prediccion de trayectorias ADS-B). Se indica "no disponible".

## Limitaciones y advertencias

- **No apto para vuelo, control de trafico aereo ni ningun uso de seguridad.** El autor lo advierte explicitamente.
- Es un checkpoint temprano ("early checkpoint"): pesos, resultados e interfaces pueden cambiar sin aviso; fijar una revision si se necesitan numeros reproducibles.
- Licencia "research-preview" (licencia "other"): restricciones de uso comercial no detalladas en la informacion disponible; verificar antes de cualquier uso en produccion.
- Check `fresh`: las cabeceras de posicion solo se entrenaron con aeronaves escuchadas en los 60 s previos al corte; los pronosticos para las demas deben tratarse como poco fiables.
- Los tiempos de pronostico estan 10 s por debajo del minuto indicado (corte + minutos x 60 - 10 s), lo que coincidio con el objetivo de entrenamiento en el 77% de las aeronaves en muestras de prueba.
- No condicionado a acciones: predice trafico, no planifica; no sirve para planificacion operativa.
- No evaluado para deteccion de anomalias (aproximaciones frustradas, esperas, trayectorias inusuales), aunque se propone como uso futuro.
- El baseline de comparacion (linea recta) es debil; el propio autor recomienda consultar evaluaciones mas estrictas en el repositorio.
- Riesgo de sesgos y alucinacion no disponibles en la informacion proporcionada; al operar sobre series temporales, los errores se manifiestan como desviaciones de posicion y estado, no como texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vselvarajijay/Airspace-JEPA
- Codigo (proyecto Skywatch): https://github.com/vselvarajijay/skywatch
- Datos de prueba: https://huggingface.co/datasets/vselvarajijay/Airspace-JEPA-data
- Reportar problemas: https://github.com/vselvarajijay/skywatch/issues/new/choose
- Modulo de inferencia: https://github.com/vselvarajijay/skywatch/blob/main/skywatch/inference.py
