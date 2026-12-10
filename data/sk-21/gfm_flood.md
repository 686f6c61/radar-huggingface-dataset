# Sk-21/GFM_flood

## Resumen

GFM_flood no es un modelo de aprendizaje automatico en el sentido habitual, sino un conjunto de datos (dataset) publicado en Hugging Face bajo el identificador Sk-21/GFM_flood. Lo desarrolla el usuario Sk-21 y consiste en un subconjunto de "chips" (recortes geoespaciales) de imagenes Landsat 8/9 orientados a la deteccion de inundaciones, preparados para desarrollar y validar la base de codigo de un modelo que consuma entradas en formato Landsat.

El conjunto se construye a partir de la coleccion `landsat-c2-l2` (Collection-2 Level-2, reflectancia de superficie) disponible en Microsoft Planetary Computer, sin necesidad de autenticacion. Cada chip combina tres fechas (pre-evento, durante el evento y post-evento) y siete bandas de reflectancia del sensor OLI, con una resolucion nativa de 30 m. La seleccion de escenas aplica un criterio de "agua nueva" basado en el indice NDWI, conservando unicamente aquellos recortes en los que al menos el 5 % de los pixeles validos y libres de nube pasan de no ser agua a serlo.

El interes actual del recurso es acotado: se trata de un subconjunto pequeno (unas 255 chips, en torno a 0,1 GB) pensado para poner a punto la infraestructura de codigo de un modelo de segmentacion de inundaciones con datos Landsat, no como corpus principal de entrenamiento. La escasa densidad de chips se debe a la cadencia de revision de Landsat (unos 8 dias), que rara vez proporciona un par pre-evento y durante-evento ambos libres de nubes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es un dataset, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 (segun la model card: Copernicus/USGS Landsat + GroundSource events) |
| Formato de pesos | no disponible; datos en WebDataset (`.tar`) con ficheros `.tif` y `.json` por chip |

## Arquitectura y entrenamiento

No aplica: GFM_flood es un conjunto de datos, no un modelo entrenado. La model card no describe arquitectura de red, proceso de entrenamiento, numero de tokens ni tecnicas de ajuste como RLHF o DPO.

Lo que si detalla es la especificacion de los chips. Cada recorte tiene 21 bandas, resultado de combinar tres momentos temporales (pre, durante y post) por siete bandas de reflectancia de superficie del instrumento OLI: coastal, blue, green, red, nir, swir1 y swir2. Las dimensiones son de 85 x 85 pixeles a 30 m, con huella equiparable a las teselas Sentinel-2/Sentinel-1 de 2,56 km, en proyeccion UTM y con valores uint16 en numero digital (DN). La reflectancia de superficie se obtiene aplicando `DN * 0.0000275 - 0.2` antes de calcular el NDWI; los datos se almacenan como DN en bruto.

El criterio de seleccion define "agua nueva" como aquellos pixeles con NDWI > 0 durante el evento y NDWI <= 0 en la fecha previa, evaluados solo sobre pixeles validos y libres de nube segun `qa_pixel`. Se conserva el chip si la fraccion de agua nueva es mayor o igual a 0,05. Se descartan las bandas termica (B10), QA, pancromatica y cirrus. Cada chip incluye un JSON con `new_water_frac`, fechas y scene IDs de pre/durante/post, EPSG, bounds UTM, escala y offset de reflectancia, y la lista de bandas.

## Capacidades

- No aplica como modelo generativo: no genera texto, codigo, matematicas ni vision en sentido inferencial.
- Proporciona datos etiquetados implicitamente (fraccion de agua nueva) para tareas de segmentacion binaria de agua/inundacion.
- Entradas en formato Landsat nativo (30 m, 7 bandas OLI, uint16 DN) listas para pipelines de teledeteccion.
- Estructura WebDataset (`.tar` con pares `.tif` + `.json`) apta para cargadores de datos de entrenamiento.
- Metadatos por chip (fechas, scene IDs, EPSG, bounds, escala/offset) que permiten trazabilidad y reproyeccion.
- Cobertura geografica limitada a Asia en esta ejecucion (segun la model card, el proceso sigue en curso).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Puesta a punto de la base de codigo: usar los chips para validar que el pipeline de carga, preprocesado (aplicacion de escala/offset, calculo de NDWI) y batching funciona con entradas en formato Landsat antes de escalar a un corpus mayor.
- Pruebas de segmentacion de agua: entrenar o evaluar un modelo de segmentacion binaria (agua/no agua) con las etiquetas derivadas de `new_water_frac` y comparar predicciones con la mascara NDWI de referencia.
- Validacion de reproyeccion y geoespacialidad: comprobar que el manejo de EPSG, bounds UTM y dimensiones de pixel (30 m) es correcto en el codigo de produccion.
- Pruebas de integracion con Microsoft Planetary Computer: verificar que el codigo que consulta `landsat-c2-l2` y construye chips reproduce el formato esperado.
- Desarrollo de aumentacion de datos: al ser un subconjunto pequeno, sirve para probar tecnicas de aumentacion (rotaciones, recortes, cambios de banda) sin coste computacional elevado.
- Pruebas de regresion en CI: incluir los ~255 chips como conjunto de smoke test para detectar roturas en el pipeline ante cambios de codigo.
- Comparacion de sensores: emparejar estos chips Landsat de 30 m con las teselas Sentinel-2/Sentinel-1 de 2,56 km mencionadas en la model card para validar la coherencia de huellas entre sensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (dataset, no modelo).
- GPU recomendadas: no aplica para el propio dataset; el entrenamiento derivado dependera de la arquitectura que se implemente.
- Almacenamiento: aproximadamente 0,1 GB para el conjunto completo (~255 chips en un shard `.tar` mas el manifiesto CSV).
- Memoria RAM: suficiente con unos pocos cientos de MB para cargar el shard completo; el procesamiento por lotes reduce aun mas el consumo.
- Opciones de despliegue: cualquier framework que lea WebDataset (PyTorch con `webdataset`, TensorFlow con `tf.data`) y librerias de teledeteccion (rasterio, GDAL) para los `.tif`.
- Latencia y throughput: no disponibles; dependen enteramente del modelo que se entrene con estos datos.

## Comparativa con modelos similares

| Recurso | Tipo | Resolucion | Bandas | Tamano | Licencia |
|---|---|---|---|---|---|
| GFM_flood (Sk-21) | Dataset Landsat 8/9 | 30 m | 21 (3 x 7 OLI) | ~255 chips, 0,1 GB | CC-BY-4.0 |
| Conjunto Sentinel-2 de inundaciones (mencionado en la model card) | Dataset Sentinel-2 | 10 m (tipico) | no disponible | no disponible | no disponible |
| Conjunto Sentinel-1 de inundaciones (mencionado en la model card) | Dataset Sentinel-1 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros datasets de inundaciones publicos (por ejemplo, Sen1Floods11 o Copernicus EMS) mas alla de lo citado en la propia model card.

## Limitaciones y advertencias

- Es un dataset, no un modelo: no puede usarse para inferencia directa ni generacion; requiere entrenar o adaptar un modelo aparte.
- Tamano muy reducido (~255 chips) y cobertura geografica limitada a Asia; no es representativo de la variabilidad global de inundaciones.
- La model card advierte explicitamente que el subconjunto esta pensado para "codebase readiness", no como corpus principal de inundaciones.
- La escasa cadencia de revision de Landsat (~8 dias) rara vez ofrece pares pre y durante libres de nube, lo que limita el crecimiento del conjunto.
- Los valores se almacenan como DN en bruto; es imprescindible aplicar la escala/offset de reflectancia antes de calcular indices como NDWI, so pena de resultados incorrectos.
- El criterio de etiquetado es puramente espectral (NDWI) y puede confundir agua permanente, sombras o suelos humedos con inundacion real.
- La licencia CC-BY-4.0 exige atribucion; conviene verificar los terminos de las fuentes originales (USGS Landsat, Copernicus y GroundSource) antes de uso comercial.
- No hay informacion sobre sesgos, calidad de las mascaras de nube ni validacion independiente de las etiquetas.
- El repositorio muestra 0 descargas y 0 likes, y la fecha de creacion indicada (2026-12-09) resulta anomala; conviene verificar la integridad y vigencia del recurso antes de depender de el.

## Enlaces

- Hugging Face: https://huggingface.co/Sk-21/GFM_flood
- Microsoft Planetary Computer, coleccion `landsat-c2-l2`: https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2
- USGS Landsat Collection 2 Level-2: https://www.usgs.gov/landsat-missions/landsat-collection-2-level-2-science-products
- GroundSource (eventos de inundacion citados en la model card): no disponible como enlace concreto en la informacion proporcionada.
