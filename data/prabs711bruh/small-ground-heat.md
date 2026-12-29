# Prabs711bruh/small-ground-heat

## Resumen

Small ground heat es una familia de dos modelos de vision por computador para teledeteccion que estiman la temperatura de la superficie terrestre (LST, land surface temperature) a 30 m de resolucion espacial a partir de una imagen satelital HLS L30 y la temperatura del aire. Lo desarrolla el usuario Prabs711bruh y publica los pesos bajo licencia Apache 2.0. Cada modelo tiene 0,92 millones de parametros (3,7 MB) y esta especializado en una ciudad concreta: Lucknow y Delhi.

El problema que resuelve es la estimacion de LST sin acceso a las bandas termicas del satelite: la red recibe seis bandas reflectivas (B02, B03, B04, B05, B06 y B07) y la temperatura del aire, y predice la diferencia respecto a esta ultima. La arquitectura es una U-Net pequena entrenada con destilacion de conocimiento desde IBM Granite land surface temperature (207 millones de parametros), lo que permite reducir el tamano del modelo en mas de dos ordenes de magnitud manteniendo un error absoluto medio de 1,48 °C en Lucknow y 1,19 °C en Delhi sobre dias despejados de 2024 a 2026 no vistos en entrenamiento.

Su relevancia practica radica en que puede ejecutarse en la CPU de un portatil y en que el repositorio incluye el pipeline completo (descarga de datos, entrenamiento y prediccion) para reentrenar el modelo en cualquier otra ciudad. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional pequena (encoder-decoder) para regresion densa por pixel |
| Parametros totales | 0,92 millones (aproximadamente 3,7 MB por modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 6 x H x W con H y W multiplos de 224) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; los pesos se distribuyen en safetensors de 3,7 MB) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una U-Net que toma un tensor de entrada de forma (6, H, W) con las bandas HLS L30 B02, B03, B04, B05, B06 y B07 en reflectancia multiplicada por 10000 (valor 0 en pixeles nublados), junto con la temperatura del aire en grados Celsius procedente de ERA5-Land. La red nunca ve las bandas termicas y predice la diferencia entre la temperatura del suelo y la temperatura del aire. La inferencia por defecto aplica solapamiento de parches (smooth=True) para evitar artefactos en los bordes; sobre una muestra de 25 dias de test el error fue aproximadamente 0,02 °C menor que con smooth=False.

El entrenamiento combina dos senales: el error frente a la temperatura del suelo medida por Landsat (las dos bandas termicas) y 0,5 veces el error frente a un profesor. El profesor es IBM Granite land surface temperature (207 millones de parametros), cuyas predicciones se corrigen primero con una recta ajustada sobre los dias con medida real. La funcion de perdida es, por tanto, suma del error contra la medida y 0,5 veces el error contra el profesor. Se entrenaron 600 pasos, unos 4 minutos en un Apple M4. Los datos son imagenes Landsat claras (NASA HLS L30) hasta 2022 sobre un area de 27 x 27 km por ciudad; Lucknow dispone de 10 dias con medida real y Delhi de 81.

## Capacidades

- Estimacion de temperatura de la superficie terrestre a 30 m de resolucion a partir de seis bandas reflectivas y la temperatura del aire.
- Prediccion de la anomalia termica respecto al aire, lo que permite reconstruir la LST absoluta sumando la temperatura del aire de entrada.
- Generacion de mapas de calor en PNG y GeoTIFF (abrible en QGIS) mediante el script predict.py.
- Inferencia en CPU de portatil gracias a los 0,92 millones de parametros.
- Reentrenamiento para nuevas ciudades con los scripts data.py y train.py, incluyendo la opcion de destilacion desde un profesor.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni capacidades multilingues.

## Casos de uso

- Estudios de isla de calor urbana: el modelo genera mapas de LST a 30 m para Lucknow y Delhi en dias despejados de manana, lo que permite comparar la temperatura superficial entre barrios y zonas verdes sin descargar ni procesar las bandas termicas de Landsat.
- Planificacion de arbolado y refrigeracion urbana: al predecir la diferencia respecto a la temperatura del aire, se pueden identificar las zonas con mayor sobrecalentamiento relativo y priorizar intervenciones.
- Monitorizacion agricola: la LST a 30 m es un indicador de estres hidrico; el modelo permite obtener mapas diarios de temperatura superficial en la region de cobertura a partir de imagenes HLS ya disponibles.
- Integracion en pipelines de teledeteccion: el script predict.py descarga automaticamente la imagen clara mas cercana a la fecha y guarda un GeoTIFF, lo que facilita su inclusion en flujos de trabajo con QGIS o en procesos automatizados.
- Prototipado rapido en portatil: con 3,7 MB de pesos y ejecucion en CPU, es adecuado para docencia, pruebas de concepto y validacion de metodologias antes de escalar a modelos mayores.
- Transferencia a nuevas ciudades: el repositorio incluye data.py y train.py para descargar escenas, entrenar con medidas reales o con un profesor y obtener un modelo especifico para otra zona, con un coste de entrenamiento de minutos.
- Evaluacion de la destilacion de conocimiento: el modelo sirve como caso de estudio reproducible para comparar el rendimiento de una red pequena con y sin profesor en un problema de regresion geoespacial.

## Benchmarks y rendimiento

| Modelo | Dias con medida real | Error absoluto medio | Dias de test |
|---|---|---|---|
| lucknow | 10 | 1,48 °C | 46 |
| delhi | 81 | 1,19 °C | 97 |

Los dias de test son dias despejados de 2024 a 2026 no usados en entrenamiento. El error es la diferencia absoluta media frente a la temperatura del suelo medida por Landsat, con smooth=False.

Efecto del profesor con solo 10 dias de medida real:

| Configuracion | Lucknow (46 dias de test) | Delhi (97 dias de test) |
|---|---|---|
| IBM Granite tal cual | 2,51 °C | 2,06 °C |
| IBM Granite con correccion lineal ajustada con los 10 dias | 1,74 °C | 1,35 °C |
| IBM Granite reentrenado con los 10 dias (una ejecucion) | 1,57 °C | no probado |
| Este modelo sin profesor | 1,73 °C | 1,63 °C |
| Este modelo con Granite como profesor | 1,49 °C | 1,39 °C |

Las filas de este modelo son la media de 3 ejecuciones en Lucknow y 2 en Delhi. El profesor ayudo en todas ellas. Los datos de entrenamiento de Granite incluian Delhi pero no Lucknow. En Lucknow, la diferencia entre este modelo con profesor (1,49 °C) y Granite reentrenado con los mismos 10 dias (1,57 °C) es demasiado pequena para declarar un ganador con 46 dias. El archivo de Lucknow subido corresponde a la primera de sus tres ejecuciones; el de Delhi uso 81 dias medidos, con los que el profesor apenas aporto (1,21 °C sin profesor y 1,19 °C con profesor, una ejecucion cada uno).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; los pesos ocupan 3,7 MB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no se requieren; el autor indica que funciona en la CPU de un portatil. Cualquier GPU consumer (por ejemplo, RTX 4090) aceleraria la inferencia, aunque no se documentan requisitos especificos.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: scripts Python propios del repositorio (predict.py, model.py); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El entrenamiento de 600 pasos tarda unos 4 minutos en un Apple M4; no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Error (LST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Small ground heat (lucknow) | 0,92 M | 6 bandas reflectivas + temperatura del aire | 1,48 °C (46 dias) | Apache 2.0 | Hugging Face |
| Small ground heat (delhi) | 0,92 M | 6 bandas reflectivas + temperatura del aire | 1,19 °C (97 dias) | Apache 2.0 | Hugging Face |
| IBM Granite land surface temperature | 207 M | no detallado en la informacion disponible | 2,51 °C en Lucknow y 2,06 °C en Delhi sin ajuste; 1,74 °C y 1,35 °C con correccion lineal | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de estimacion de LST a 30 m en la documentacion proporcionada.

## Limitaciones y advertencias

- Predice la temperatura de la superficie del suelo, no la temperatura del aire.
- Solo es valido para dias despejados y para el paso de Landsat a ultima hora de la manana.
- Cada modelo esta entrenado para su ciudad; otras zonas requieren entrenamiento propio.
- Los puntos mas calientes se subestiman en torno a 2 °C de media.
- Genera un mapa del dia de la imagen; no hace pronostico.
- La entrada debe tener H y W multiplos de 224 y valores de reflectancia multiplicados por 10000, con 0 en pixeles nublados.
- El modelo de Lucknow se entreno con solo 10 dias con medida real, por lo que su robustez fuera de la distribucion de esos dias es limitada.
- El servicio gratuito de Open-Meteo, usado para la temperatura del aire, es solo para uso no comercial; los datos ERA5-Land son CC BY 4.0 y los datos satelitales NASA HLS proceden de Microsoft Planetary Computer.
- No se documentan sesgos especificos, pero el entrenamiento se limita a un area de 27 x 27 km por ciudad y a imagenes hasta 2022.
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de predicciones poco fiables en condiciones atmosfericas o estacionales no representadas en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Prabs711bruh/small-ground-heat
- Profesor IBM Granite land surface temperature: https://huggingface.co/ibm-granite/granite-geospatial-land-surface-temperature
- Open-Meteo: https://open-meteo.com
- NASA HLS (via Microsoft Planetary Computer): no se proporciona URL directa en la informacion disponible.
- ERA5-Land (Copernicus Climate Change Service): no se proporciona URL directa en la informacion disponible.
