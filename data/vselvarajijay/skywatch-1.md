# vselvarajijay/skywatch-1

## Resumen

Skywatch-1 es un modelo de mundo (world model) auto-supervisado de 47,2 millones de parámetros que modela el espacio aéreo en un radio de 60 millas náuticas alrededor de un aeropuerto. Desarrollado por vselvarajijay y publicado como vista previa de investigación, recibe las últimas dos horas de tráfico (informes ADS-B) junto con el último parte meteorológico y predice la posición de cada aeronave entre 1 y 15 minutos hacia delante, además de generar embeddings por aeronave y del espacio aéreo completo.

Su interés radica en la arquitectura JEPA (Joint-Embedding Predictive Architecture): aprende prediciendo el embedding de lo que viene después en lugar de reconstruir los informes ADS-B crudos. Como sus entradas no incluyen nombres de aeropuertos, configuraciones de pista ni procedimientos, el modelo puede evaluarse en aeropuertos nunca vistos, algo que el autor demuestra en Seattle (KSEA), Boston (KBOS) y Honolulu (PHNL). Con 384 dimensiones de embedding y una ventana de contexto de dos horas (8 ventanas de 15 minutos), es una alternativa compacta y desplegable en CPU frente a modelos de forecasting de series temporales genéricas.

La licencia es de tipo "research-preview" (licencia: other) y el propio autor advierte explícitamente que no debe usarse para vuelo, control de tráfico aéreo ni ninguna aplicación de seguridad. El checkpoint es temprano y sus pesos e interfaces pueden cambiar sin aviso; conviene fijar una revisión concreta (`step-2000`, `step-16000`) para reproducir resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint-Embedding Predictive Architecture), auto-supervisada; predicción en espacio de embeddings |
| Parametros totales | 47.206.391 (47,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Últimas 2 horas de tráfico, representadas como 8 ventanas pasadas de 15 minutos; ventana total de 12 ventanas (las 4 posteriores permiten comparar ventana y predicción) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, 189 MB de descarga) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada/salida numérica) |
| Licencia | research-preview (licencia: other) |
| Formato de pesos | safetensors / PyTorch (biblioteca pytorch) |

## Arquitectura y entrenamiento

Skywatch-1 es un JEPA de 47,2 M de parámetros entrenado de forma auto-supervisada. Aprende a predecir el embedding del siguiente tramo de tráfico en lugar de reconstruir las coordenadas ADS-B brutas, lo que le permite trabajar con escenarios no vistos. Cada muestra contiene 12 ventanas de 15 minutos: el modelo consume las 8 pasadas y `window` incluye también las 4 futuras para poder comparar representación y predicción. El embedding de cada ventana tiene 384 dimensiones; el `context` de las dos últimas horas es `[B, 384]` y la predicción de la hora siguiente es `[B, 4, 384]` a 15, 30, 45 y 60 minutos. Las cabezas de predicción devuelven por aeronave posición en kilómetros este/norte y altitud en miles de pies, velocidad respecto al suelo (`gs_kt`), rumbo (`track_deg`), razón de ascenso/descenso (`vrate_kfpm`), una mezcla de 5 componentes a 5, 10 y 15 minutos y probabilidades de resultado (en el aire dentro del área, en tierra, fuera del área, fuera de cobertura).

El dataset de entrenamiento no está detallado en la información disponible más allá de que se usó un modelo anterior entrenado con 22 regiones y 22 días. Las pruebas se realizaron con datos del 14 de noviembre al 13 de diciembre de 2026 en tres aeropuertos celebrados (held-out): KSEA, KBOS y PHNL. No hay datos disponibles sobre composición de datos, número de tokens de entrenamiento, uso de RLHF/DPO ni otras innovaciones técnicas adicionales. La descarga de pesos ocupa 189 MB y el repositorio completo 0,4 GB.

## Capacidades

- Predicción de trayectoria por aeronave a 1, 2, 5, 10 y 15 minutos (posición en km este/norte, altitud en kft, velocidad, rumbo y razón vertical).
- Predicción de resultados discretos: probabilidad de que cada aeronave esté en el aire en el área, en tierra, fuera del área o fuera de cobertura.
- Emisiones de embeddings de aeronave individuales (`[M, 384]`) y de ventana completa de espacio aéreo (`[B, T, 384]`), útiles para clasificación, clustering o detección de anomalías.
- Predicción de contexto futuro del espacio aéreo a 15, 30, 45 y 60 minutos.
- Transferencia a aeropuertos no vistos, ya que las entradas no contienen nombres de aeropuerto, pistas ni procedimientos.
- Inferencia en CPU o GPU; el quickstart tarda unos segundos en CPU tras la descarga.
- Manejo de tráfico multi-aeronave (atención sobre todo el tráfico y la meteorología).
- No es un modelo de lenguaje: no hay soporte de tool calling, agentes, capacidades multilingües ni generación de texto.

## Casos de uso

- Análisis de flujo de tráfico aéreo: usar `embed_semanal`-equivalentes (embeddings de ventana) y las predicciones a 15-60 minutos para estudiar cómo evoluciona el tráfico alrededor de un aeropuerto y comparar horas punta frente a valle.
- Investigación de predicción de trayectorias: evaluar y comparar algoritmos contra baselines en aeropuertos desconocidos, aprovechando la ausencia de datos sensibles (pistas, procedimientos) en las entradas.
- Detección de anomalías (propuesta no evaluada): usar los embeddings por aeronave o las discrepancias con las predicciones para señalar go-arounds, patrones de espera (holding) o rumbo inusual; el autor indica que es un uso natural pero no validado.
- Clustering y análisis del espacio aéreo: agrupar aeronaves o ventanas por similitud de embedding para segmentar patrones de tráfico o descubrir regímenes operativos.
- Investigación sobre representaciones auto-supervisadas: sondear qué información aprenden los embeddings (altitud, rumbo, tipo de maniobra) con clasificadores lineales ligeros.
- Prototipado de herramientas de investigación en terminal: alimentar paneles exploratorios (vía el código `skywatch`) con predicciones y embeddings sobre datos ADS-B descargables, sin necesidad de GPU.
- Evaluación de transferencia de dominio: medir el rendimiento del modelo en aeropuertos nunca vistos frente a baselines triviales (línea recta) y modelos entrenados en más regiones.

## Benchmarks y rendimiento

Evaluación en aeropuertos no vistos (Seattle KSEA, Boston KBOS, Honolulu PHNL). Error mediano de posición (km) frente a una línea recta trazada desde el último informe, para todas las aeronaves oídas en el minuto previo a cada corte. Mes de test: 14 de noviembre a 13 de diciembre de 2026. Menor es mejor.

| Adelanto | Seattle: modelo | Seattle: línea recta | Boston: modelo | Boston: línea recta | Honolulu: modelo | Honolulu: línea recta |
|---|---|---|---|---|---|---|
| 1 min | 0,24 km | 0,33 km | 0,39 km | 0,52 km | 0,39 km | 0,53 km |
| 2 min | 0,68 km | 1,15 km | 0,93 km | 1,46 km | 1,10 km | 1,67 km |
| 5 min | 2,40 km | 7,77 km | 3,08 km | 8,26 km | 3,66 km | 9,03 km |
| 10 min | 5,15 km | 25,15 km | 6,87 km | 23,75 km | 8,35 km | 27,47 km |
| 15 min | 7,32 km | 42,35 km | 9,94 km | 37,99 km | 11,38 km | 43,84 km |

A 5 minutos el error se reduce aproximadamente a un tercio del de la línea recta. La model card advierte que la línea recta es un baseline débil y remite a la sección de evaluación del repositorio para un baseline más estricto y para los puntos débiles. No hay datos de benchmarks publicados en la información disponible sobre MMLU, HumanEval, GSM8K ni métricas de lenguaje.

## Requisitos de hardware

- VRAM: no disponible como cifra oficial; los pesos ocupan 189 MB, por lo que cabe sin problemas en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con al menos unos pocos GB de VRAM; el modelo funciona también en CPU, con la inferencia del quickstart en unos segundos.
- GPU de consumo: cabe en cualquier tarjeta consumer (p. ej., RTX 3060 o superior) sin problemas de memoria.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp ni Ollama; la vía oficial es la librería Python `skywatch` (PyTorch) con `sw.load(device="cpu")` o `"cuda"`.
- Latencia y throughput: no disponibles de forma explícita; la model card indica "unos segundos en CPU" tras descargar pesos y datos.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. Los baselines reportados son la línea recta y un "modelo anterior" entrenado con 22 regiones y 22 días; el modelo anterior no es una alternativa pública y no se dispone de sus especificaciones. Por tanto, la comparativa con modelos de la misma categoría queda como "no disponible".

## Limitaciones y advertencias

- No usar para vuelo, control de tráfico aéreo ni ninguna aplicación de seguridad; el autor lo declara explícitamente.
- Es un checkpoint temprano ("research preview"); pesos, resultados e interfaces pueden cambiar sin aviso. Hay que fijar una revisión (`step-2000`, `step-16000`) para reproducibilidad.
- Las cabezas de posición se entrenaron solo con aeronaves oídas en los 60 segundos previos al corte; hay que revisar el campo `fresh` y descartar las predicciones no frescas.
- Las predicciones son para el corte más minutos × 60 − 10 segundos (10 segundos menos de la marca nominal), para alinear con el objetivo de entrenamiento.
- El error a 5 minutos ronda los 2,4-3,7 km y a 15 minutos los 7,3-11,4 km según el aeropuerto: notablemente mejor que la línea recta, pero insuficiente para aplicaciones operativas.
- La detección de anomalías no está evaluada en este checkpoint.
- Sesgos y composición de datos de entrenamiento no disponibles.
- Licencia "research-preview" (other): hay que revisar los términos exactos en el repositorio antes de cualquier uso comercial.
- Si se prueba en un aeropuerto no incluido en la evaluación, hay que validar primero los pronósticos allí.
- El repositorio pesa 0,4 GB y el modelo tiene 98 descargas y 0 likes en el Hub: proyecto poco contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vselvarajijay/skywatch-1
- Repositorio de código: https://github.com/vselvarajijay/skywatch
- Datos de test: https://huggingface.co/datasets/vselvarajijay/skywatch-1-data
- Reportar problemas: https://github.com/vselvarajijay/skywatch/issues/new/choose
- Código de inferencia: https://github.com/vselvarajijay/skywatch/blob/main/skywatch/inference.py
