# PerfectWin/rix-model

## Resumen

RiX (Raster Intelligence eXtraction), desarrollado por ArkheOx (anteriormente GeoRas2Vec) bajo el usuario PerfectWin, es un sistema de vision por computador especializado en vectorizar mapas geologicos escaneados o rasterizados y convertirlos en capas GIS listas para abrir en QGIS o ArcGIS. El pipeline combina redes de segmentacion de instancias (U-Net/ResNet-34 para separar capas de tinta y U-Net++/EfficientNet-B4 para segmentar unidades geologicas y fallas), un lector de codigos geologicos y varios clasificadores de scikit-learn para asignar nombres a las unidades a partir del texto impreso y la leyenda del mapa.

La version v0.8 es una "research preview" que introduce la separacion previa de capas impresas (plancha de color, tinta de colores, lineas topograficas) para manejar mapas detallados impresos sobre bases topograficas, donde la heuristica "linea negra fina = limite de unidad" no se cumple. El resultado es un GeoPackage con tres capas: poligonos de unidades geologicas (codigo, nombre, edad, litologia cuando son legibles), lineas de fallas y tabla de leyenda con estilos QGIS por defecto.

El modelo es relevante porque automatiza una tarea manual costosa en cartografia geologica (digitalizacion de mapas escaneados a vector), con resultados publicados sobre mapas reales del USGS GMNA y del BRGM frances. El repositorio ocupa 0,4 GB y el pipeline se distribuye como herramienta de linea de comandos en GitHub que descarga los pesos automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-red: separador de capas U-Net/ResNet-34 + red de segmentacion U-Net++/EfficientNet-B4 + lector de codigos + clasificadores scikit-learn (ranker, propagacion, comparador de swatches) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada por mosaicos de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye `best_fp16.pt` en fp16) |
| Idiomas soportados | no disponible (lee codigos geologicos y texto impreso; la salida de etiquetas por defecto usa "Unite non identifiee" en frances) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | PyTorch (`.pt`), scikit-learn (`.pkl`) |

## Arquitectura y entrenamiento

El sistema se compone de dos redes principales y un conjunto de modelos auxiliares. El separador de capas (U-Net con encoder ResNet-34) predice la plancha de color del mapa (sin tinta) y siete clases de tinta por pixel. La red de segmentacion (U-Net++ con encoder EfficientNet-B4) recibe RGB, espacio Lab y las capas separadas, y produce diez mapas de afinidad de pixel mas un mapa de fallas. Sobre esas salidas actuan `naming_model.pkl` (puntua pares texto-poligono), `legend_ranker.pkl` (ordena codigos candidatos), `prop_model.pkl` (decide cuando propagar un codigo a poligonos del mismo color), `swatch_enc.pt` (comparador aprendido de swatch de leyenda contra poligono) y `water_model.pkl` (detecta agua y zonas fuera del mapa).

El entrenamiento se realizo sobre el dataset `PerfectWin/georas2vec`, con mapas sinteticos de cuatro continentes (530 mosaicos) y mapas escaneados reales del USGS GMNA a 300 dpi (78 mosaicos) y hojas BRGM 1:50 000. La v0.8 parte de los pesos de la v0.7 y anade el separador de capas entrenado sobre ambos tipos de mapa. El modelo de nombres y el de propagacion se entrenaron sin la region de evaluacion (hoja sur del GMNA frente a la hoja norte). No se documenta RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Segmentacion de instancias de unidades geologicas en mapas escaneados o rasterizados, con umbral IoU >= 0,5.
- Deteccion y vectorizacion de fallas como capa de lineas.
- Separacion de capas impresas (plancha de color, tinta, base topografica) para mapas detallados con curvas de nivel y carreteras.
- Lectura de codigos geologicos con caracteres especiales: simbolos como Є o Ʀ, superindices, versalitas y asterisco offshore.
- Reconocimiento de regiones de agua y zonas fuera del mapa.
- Asignacion de nombres a poligonos a partir del texto impreso en el mapa y de la leyenda, con propagacion por color cuando procede.
- Exportacion directa a GeoPackage con tabla de leyenda y estilos QGIS por defecto.
- Generacion de CSV de leyenda y renderizado de ejemplo incluidos en el repositorio.

## Casos de uso

- Digitalizacion masiva de cartografia historica: convertir series de mapas geologicos escaneados (por ejemplo, hojas del USGS o del BRGM) en capas vectoriales para su carga en QGIS, reduciendo el trabajo manual de trazado de poligonos y fallas.
- Integracion en flujos GIS de exploracion minera: generar GeoPackage de unidades y fallas que se cruza con datos de sondeos y geoquimica dentro de QGIS o ArcGIS.
- Analisis de riesgo geologico: extraer automaticamente fallas y contactos litologicos de mapas regionales para estudios de sismicidad o deslizamientos.
- Actualizacion de bases cartograficas: procesar mapas nuevos con la misma leyenda CSV para mantener coherencia de codigos y estilos entre ediciones.
- Ensenanza e investigacion: obtener capas vectoriales de referencia a partir de mapas de dominio publico para entrenar o validar otros modelos de cartografia.
- Procesamiento por lotes en servidores: ejecutar `scripts/vectorize.py` sobre directorios de GeoTIFF con una leyenda CSV comun, generando un GeoPackage por hoja de forma desatendida.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos nunca vistos en entrenamiento (IoU >= 0,5; "pequenas" = < 1000 px; F1 de fallas a 2 px; escala de inferencia ampliada x1,25 para v0.7 y x1,5 para v0.8):

| Prueba (unidades grandes / unidades pequenas / area en el poligono correcto / F1 de fallas) | v0.7 | v0.8 |
|---|---|---|
| Escaneos reales USGS GMNA 300 dpi (78 mosaicos, split oficial de test) | 94,5 / 77,0 / 98,5 / 0,78 | 93,4 / 78,7 / 98,2 / 0,78 |
| Mismos escaneos con fondo topografico impreso encima | 85,5 / 73,0 / 73,7 / 0,44 | 90,6 / 75,6 / 96,8 / 0,79 |
| Hoja BRGM 1:50 000, Calvados (serie nunca vista) | 83,1 / 63,4 / 70,4 / 0,07 | 84,7 / 45,8 / 90,8 / 0,45 |
| Mapas sinteticos, 4 continentes (530 mosaicos) | 87,5 / 76,2 / 91,2 / 0,98 | 88,0 / 76,6 / 91,8 / 0,97 |

Resultados de nombres en una region retenida de 6144 x 6144 px de la hoja norte del GMNA (con leyenda idealizada):

| Configuracion | Area nombrada | Nombres correctos | Area correctamente nombrada |
|---|---|---|---|
| Solo texto | 65,9 % | 94,1 % | 62,0 % |
| Con propagacion por color | 74,7 % | 93,7 % | 69,9 % |

Resultados en entorno realista (v0.7, leyenda impresa leida automaticamente, 4 zonas retenidas de la hoja sur, modelos entrenados solo con la hoja norte):

| Configuracion | Texto + leyenda | Con propagacion por color | Nombres correctos |
|---|---|---|---|
| Leyenda real, solo firmas de color | 17,2 % | 23,6 % | 90,1 % |
| Leyenda real + comparador aprendido de swatches (v0.7) | 31,8 % | 37,5 % | 87,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los pesos ocupan 0,4 GB en el repositorio y la red principal usa `best_fp16.pt`, lo que sugiere que cabe en GPU de consumo, pero no se documenta el consumo de memoria por mosaico.
- GPU recomendadas: no especificadas por el autor; la arquitectura EfficientNet-B4 con inferencia ampliada x1,5 puede ejecutarse en GPU consumer o en CPU con mayor tiempo, aunque no hay datos concretos.
- Opciones de despliegue: la herramienta de linea de comandos `scripts/vectorize.py` del repositorio GitHub (descarga los pesos automaticamente). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RiX v0.8 | Segmentacion y vectorizacion de mapas geologicos | no disponible | no aplica | Area correcta 98,2 % en escaneos USGS; 96,8 % con fondo topografico | cc-by-sa-4.0 | Hugging Face y GitHub |
| Modelos genericos de segmentacion (SAM, Mask R-CNN) | Segmentacion de imagenes | no disponible | no aplica | no disponible para esta tarea | no disponible | no disponible |
| Herramientas GIS de vectorizacion manual | Software GIS | no aplica | no aplica | no aplica | no disponible | no disponible |

No se han identificado en la informacion disponible modelos comparables especificos para vectorizacion de mapas geologicos escaneados.

## Limitaciones y advertencias

- Es una "research preview" (v0.8): no se garantiza estabilidad de API ni de resultados en produccion.
- Una unidad cuyo codigo nunca esta impreso o no es legible permanece como "Unite non identifiee"; la model card se trunca en este punto y no detalla el resto de limitaciones.
- En entorno realista (leyenda leida automaticamente), el area correctamente nombrada cae al 31,8-37,5 % frente al 69,9 % con leyenda idealizada: la calidad de la leyenda de entrada condiciona fuertemente el resultado.
- El F1 de fallas en la hoja BRGM es bajo (0,45 en v0.8), lo que indica problemas en mapas con trazos debiles o fondo topografico.
- La v0.8 pierde 1,1 puntos en unidades grandes de escaneos limpios respecto a la v0.7; para esos casos el autor recomienda usar `revision="v0.7"`.
- `best_fp16.pt` se distribuye en fp16: no se documenta cuantizacion adicional ni soporte CPU en detalle.
- Los archivos `.pkl` son pickles de scikit-learn: solo deben cargarse desde este repositorio, ya que los pickle pueden ejecutar codigo arbitrario.
- Licencia cc-by-sa-4.0: permite uso comercial pero exige compartir derivados bajo la misma licencia y atribucion; revisar compatibilidad antes de integrar en productos propietarios.
- No se documenta soporte de idiomas en etiquetas: la salida por defecto esta en frances, lo que puede requerir postprocesado para cartografia en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PerfectWin/rix-model
- Repositorio GitHub: https://github.com/PerfectWin7777/rix
- Documentacion de experimentos: https://github.com/PerfectWin7777/rix/blob/dev/docs/EXPERIMENTS.md
- Dataset de entrenamiento: https://huggingface.co/datasets/PerfectWin/georas2vec
