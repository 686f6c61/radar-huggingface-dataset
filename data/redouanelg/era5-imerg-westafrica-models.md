# redouanelg/era5-imerg-westafrica-models

## Resumen

El repositorio `redouanelg/era5-imerg-westafrica-models` contiene tres redes neuronales entrenadas para el *downscaling* estadistico de precipitacion diaria sobre Africa Occidental, publicadas en el articulo "Statistical Downscaling of Daily Precipitation from ERA5 Atmospheric Fields to IMERG over West Africa" (Sagna, Lguensat y Diatta, 2026, arXiv:2610.16816). El modelo transforma campos diarios de ERA5 a 0,25 grados en precipitacion diaria a 0,1 grados (unos 11 km) sobre la region 4-23 grados N y 18 grados W-16 grados E, durante la estacion de monzon de junio a octubre, tomando como referencia IMERG V07 Final Run.

El paquete incluye dos U-Net de 29,0 M de parametros (una sin precipitacion de ERA5 como entrada y otra que la incorpora) y el generador de una GAN residual Wasserstein de 7,2 M de parametros que modela el residual sobre la prediccion de la U-Net con precipitacion. Ademas se distribuyen las tablas de *quantile mapping* mensual por pixel y un modulo de inferencia autocontenido (`downscale.py`).

Su relevancia radica en que ofrece una alternativa ligera y reproducible (0,4 GB de repositorio, inferencia en CPU de escritorio en torno a 0,3 s por dia con una U-Net y 1,2 s con 10 miembros de la GAN) a la interpolacion directa de ERA5, con mejoras sustanciales en RMSE, correlacion y scores de precipitacion extrema frente a la precipitacion de ERA5 interpolada. Es un caso de uso de IA aplicada a clima, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres redes: U-Net (perfect prognosis) de 29,0 M; U-Net + precipitacion de ERA5 de 29,0 M; generador de GAN residual Wasserstein construido sobre la segunda U-Net, de 7,2 M |
| Parametros totales | 29,0 M (cada U-Net) y 7,2 M (generador GAN) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de 19 canales sobre rejilla de 79 x 143 puntos ERA5 (3,75-23,25 grados N, 18,75 grados W-16,75 grados E), salida de 190 x 340 a 0,1 grados |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo geoespacial, no linguistico) |
| Licencia | CC BY 4.0 para pesos y tablas; MIT para `downscale.py` |
| Formato de pesos | safetensors (`unet.safetensors`, `unet_tp.safetensors`, `gan_generator.safetensors`) y `quantile_mapping.npz` para las tablas de cuantiles |

## Arquitectura y entrenamiento

Las dos U-Net operan sobre 18 campos de niveles de presion (geopotencial, temperatura, humedad especifica, humedad relativa y las dos componentes del viento a 850, 700 y 500 hPa, en medias diarias de los analisis horarios de ERA5) mas elevacion y fraccion de tierra; la variante `unet_tp` anade la precipitacion diaria total de ERA5. Los predictores se estandarizan con las medias y desviaciones del conjunto de entrenamiento y se interpolan bilinealmente a la rejilla de 0,1 grados. El entrenamiento usa una perdida asimetrica (Doury et al., 2024) que penaliza la subestimacion de lluvia intensa, optimizador AdamW y decaimiento coseno de la tasa de aprendizaje durante 40 epocas, conservando la epoca con menor perdida de validacion.

El generador GAN predice el residual entre log(1 + IMERG) y log(1 + prediccion de `unet_tp`) a partir de las entradas, esa prediccion y ruido gaussiano. Se entrena con perdida Wasserstein con penalizacion de gradiente, una perdida de contenido sobre la media del ensemble y una restriccion de intensidad (Rampal et al., 2025) durante 200 epocas; cada miembro del ensemble requiere una pasada del generador. El *quantile mapping* es empirico, mensual y por pixel, agrupando la vecindad de 5 x 5 pixeles y los meses contiguos, con cuantiles en pasos del 1 % hasta el 99, ajustado sobre predicciones e IMERG de 2019-2020. Los periodos son: entrenamiento 2000-2018, validacion 2019-2020 y test 2021-2024 (junio-octubre).

## Capacidades

- Downscaling espacial de precipitacion diaria de 0,25 grados a 0,1 grados (aproximadamente 11 km) sobre Africa Occidental.
- Generacion determinista de campos de precipitacion diaria mediante U-Net, con y sin precipitacion de ERA5 como predictor adicional.
- Generacion de ensembles estocasticos mediante la GAN residual (un miembro por pasada, con control de semilla).
- Correccion de distribucion mediante *quantile mapping* mensual por pixel.
- Prediccion de eventos de lluvia intensa con metricas de verificacion espacial (FSS a 20 mm/dia, CSI a 40 mm/dia).
- No dispone de tool calling, soporte de agentes, capacidades multilingues ni entrada multimodal (texto, imagen o audio).

## Casos de uso

- Analisis climatico regional: el modelo produce series diarias de precipitacion a 11 km sobre el dominio 4-23 grados N y 18 grados W-16 grados E durante la estacion de monzon, con mejor correlacion (0,613 en la U-Net) frente a la interpolacion directa de ERA5 (0,465).
- Estudio de eventos extremos: las U-Net se entrenaron con una perdida que penaliza la subestimacion de lluvia intensa, y FSS a 20 mm/dia sube de 0,410 (ERA5 interpolado) a 0,501-0,516, lo que permite hitos de deteccion de lluvia fuerte.
- Generacion de ensembles probabilisticos: la GAN genera miembros individuales con un *fair continuous ranked probability score* de 2,56 mm/dia y ratio spread-skill de 0,92, util para cuantificar incertidumbre en escenarios de monzon.
- Reconstruccion de campos de lluvia de alta resolucion históricos: a partir de ERA5 2000-2024, se pueden construir series consistentes a 0,1 grados para estudios de variabilidad interanual.
- Alimentacion de modelos hidrologicos o de impacto: la salida a 0,1 grados y en mm/dia es directamente consumible en modelos de escorrentia, inundaciones o agricultura.
- Docencia y prototipado: el modulo `downscale.py` y la inferencia en CPU (0,3 s/dia con U-Net, 1,2 s con 10 miembros GAN en 8 hilos) permiten experimentar sin GPU.
- Comparacion metodologica: sirve como referencia para benchmark de tecnicas de downscaling estadistico (U-Net, GAN residual y quantile mapping) sobre datos de reanalisis.

## Benchmarks y rendimiento

Resultados en los anos de test 2021-2024 (junio-octubre), sobre todos los pixel-dia del dominio frente a IMERG V07, en mm/dia:

| Modelo | RMSE | MAE | Bias | Correlacion | FSS a 20 mm/dia | CSI a 40 mm/dia |
|---|---|---|---|---|---|---|
| Precipitacion ERA5 (interpolada) | 10,71 | 4,17 | -0,38 | 0,465 | 0,410 | 0,125 |
| U-Net | 8,61 | 3,43 | -0,85 | 0,613 | 0,501 | 0,162 |
| U-Net + precipitacion ERA5 | 8,58 | 3,41 | -0,78 | 0,621 | 0,516 | 0,180 |
| U-Net + quantile mapping | 9,96 | 3,98 | +0,00 | 0,578 | 0,515 | 0,186 |
| GAN, un miembro | 11,71 | 4,66 | -0,15 | 0,421 | 0,427 | 0,115 |

El ensemble de 10 miembros de la GAN obtiene un *fair CRPS* de 2,56 mm/dia y un ratio spread-skill de 0,92. Segun el articulo, sus miembros reproducen aproximadamente el espectro de potencia observado, mientras que las U-Net carecen casi por completo de varianza observada por debajo de unos cientos de kilometros.

## Requisitos de hardware

- Inferencia en CPU: con 8 hilos en un equipo de escritorio, un dia tarda unos 0,3 s con una U-Net y unos 1,2 s con los 10 miembros de la GAN (apendice D del articulo).
- VRAM estimada para inferencia en GPU: no disponible en la informacion proporcionada; por tamano (29,0 M y 7,2 M de parametros) los pesos ocupan decenas de MB en precision estandar, por lo que caben en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para este tamano; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- Cabe en GPU consumer: si, dado el tamano reducido de los modelos (repositorio total de 0,4 GB).
- Opciones de despliegue: modulo Python `downscale.py` con PyTorch; no se documenta integracion con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- El repositorio ocupa 0,4 GB, lo que faculta el despliegue en entornos con poca memoria y en contenedores.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de salida | Contexto/dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERA5 precipitacion interpolada (linea base) | No aplica | 0,1 grados (interpolado de 0,25) | Global | Copernicus (no disponible aqui) | Publico |
| Este paquete (U-Net / U-Net+tp / GAN) | 29,0 M / 29,0 M / 7,2 M | 0,1 grados | Africa Occidental, 4-23 grados N, 18 grados W-16 grados E, junio-octubre | CC BY 4.0 (MIT para `downscale.py`) | Hugging Face y Zenodo |
| Modelos de downscaling climatico genericos (p. ej. basados en difusion o GAN) | No disponible | Variable | Variable | No disponible | No disponible |

Solo se dispone de la linea base ERA5 interpolada incluida en el propio articulo; no se han documentado comparaciones con otros modelos de downscaling en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado unicamente en el dominio de Africa Occidental (4-23 grados N, 18 grados W-16 grados E) y para junio-octubre; no se ha validado fuera de esa region ni estacion.
- El objetivo (IMERG V07 Final Run) es un producto satelital con sus propios errores sobre Africa Occidental.
- Las U-Net son demasiado secas y suaves; el *quantile mapping* corrige la distribucion, no la posicion de la lluvia.
- `unet_tp` y la GAN requieren precipitacion de ERA5, por lo que no son modelos de prognosis perfecta: aplicados a salida de modelos climaticos absorberian su precipitacion simulada y sus sesgos.
- Entrenados y evaluados con predictores de reanalisis; su uso con pronosticos meteorologicos o salida de modelos climaticos no ha sido evaluado.
- Riesgo de alucinacion: no aplica en sentido linguistico, pero la GAN puede generar estructuras de precipitacion no realistas si se usa fuera del dominio o fuera de la estacion de monzon.
- Restricciones de licencia: los pesos son CC BY 4.0 (permiten uso comercial con atribucion) y `downscale.py` es MIT; verificar atribucion en publicaciones.
- No dispone de documentacion sobre cuantizacion ni despliegue en servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/redouanelg/era5-imerg-westafrica-models
- Dataset: https://huggingface.co/datasets/redouanelg/era5-imerg-westafrica-daily
- Demo interactiva: https://huggingface.co/spaces/redouanelg/westafrica-rainfall-downscaling
- Articulo: https://arxiv.org/abs/2610.16816
- Zenodo (checkpoints, datos, codigo y salidas): https://doi.org/10.5281/zenodo.25054821
