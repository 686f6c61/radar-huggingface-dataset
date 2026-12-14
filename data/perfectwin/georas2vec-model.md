# PerfectWin/georas2vec-model

## Resumen

GeoRas2Vec es un sistema de visión por computador especializado en la vectorización automática de mapas geológicos escaneados o rasterizados a formato GIS (GeoPackage) listo para abrir en QGIS o ArcGIS. Lo desarrolla el usuario PerfectWin y se publica como una *research preview* (v0.8) bajo licencia CC-BY-SA-4.0. El modelo resuelve un problema muy concreto del sector geológico: convertir una imagen de mapa impreso en capas vectoriales de unidades geológicas, fallas y tabla de leyenda, algo que tradicionalmente requiere digitalización manual.

Técnicamente no es un modelo de lenguaje, sino un *pipeline* de segmentación de imágenes compuesto por varias redes neuronales: un separador de capas (U-Net con backbone ResNet-34), una red de segmentación (U-Net++ con EfficientNet-B4), un lector de códigos de unidades, y varios modelos scikit-learn para el ranking de nombres y la propagación de códigos por color. El repositorio pesa 0,2 GB y se distribuye en formato PyTorch (`.pt`) más *pickles* de scikit-learn.

La relevancia de la v0.8 está en su innovación principal: la separación explícita de capas impresas (placa de color y tipos de tinta) antes de la segmentación, lo que permite manejar mapas detallados impresos sobre bases topográficas (curvas de nivel, carreteras), un escenario donde la v0.7 fallaba gravemente (área en el polígono correcto del 73,7 % frente al 96,8 % de la v0.8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-red: separador de capas U-Net/ResNet-34 + segmentación U-Net++/EfficientNet-B4 + lector de códigos + modelos scikit-learn (ranking, propagación, comparador de swatches) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en fp16: `best_fp16.pt`) |
| Idiomas soportados | no disponible (procesa texto impreso en mapas; códigos geológicos con símbolos como Є, Ʀ, superíndices, versalitas y asterisco offshore) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | PyTorch (`.pt`) + scikit-learn pickles (`.pkl`) |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | image-segmentation |
| Version | v0.8 (research preview) |

## Arquitectura y entrenamiento

El sistema se organiza en dos etapas. En la primera, un separador de capas (U-Net con backbone ResNet-34) predice, píxel a píxel, la placa de color del mapa (la imagen sin tinta) y siete clases de tinta. En la segunda, una red de segmentación (U-Net++ con backbone EfficientNet-B4) recibe la imagen original junto con las capas separadas en espacio RGB + Lab y produce 10 mapas de afinidad de píxeles más un mapa de fallas. La v0.8 parte de los pesos de la v0.7 y añade este paso de separación para evitar el atajo aprendido "línea negra fina = límite de unidad", cierto en mapas a pequeña escala pero falso en mapas detallados con base topográfica.

El subsistema de nombres combina un lector de códigos de unidades (`code_reader.pt`), un comparador aprendido de swatches de leyenda y polígonos (`swatch_enc.pt`), un ranker de candidatos (`legend_ranker.pkl`), un modelo de propagación de códigos por color (`prop_model.pkl`) y un modelo de reconocimiento de agua/zonas fuera del mapa (`water_model.pkl`). Los nombres se extraen únicamente del texto impreso en el mapa y de su leyenda. El entrenamiento se realizó sobre el dataset `PerfectWin/georas2vec` y los detalles de cada ejecución (incluidas las fallidas) se documentan en `docs/EXPERIMENTS.md` del repositorio de GitHub.

## Capacidades

- Segmentación de instancias de unidades geológicas en mapas escaneados o rasterizados.
- Detección y vectorización de fallas como capa de líneas.
- Separación de capas impresas: placa de color y tipos de tinta (útil en mapas con base topográfica).
- Lectura de códigos de unidades geológicas con símbolos especiales (Є, Ʀ, superíndices, versalitas, asterisco offshore).
- Extracción de nombres de unidades a partir del texto impreso y de la leyenda del mapa.
- Propagación de códigos leídos a polígonos del mismo color.
- Reconocimiento de zonas de agua y regiones fuera del mapa.
- Generación de GeoPackage con capas de polígonos, líneas de fallas y tabla de leyenda con estilos QGIS por defecto.
- Integración con QGIS y ArcGIS mediante el formato GeoPackage de salida.
- No soporta *tool calling*, agentes ni razonamiento multi-paso: es un modelo de visión especializado.

## Casos de uso

- Digitalización de cartografía geológica histórica: convertir mapas escaneados en papel (por ejemplo, series USGS GMNA a 300 dpi) en capas vectoriales editables en QGIS, reduciendo el trabajo manual de digitalización de semanas a minutos por hoja.
- Actualización de bases de datos geológicas nacionales: procesar lotes de hojas 1:50 000 (como las del BRGM francés) para extraer polígonos de unidades y fallas que se integren en un SIG corporativo.
- Análisis de riesgo geológico: extraer la traza de fallas de mapas regionales para alimentar modelos de peligrosidad sísmica o estudios de planificación territorial.
- Cartografía de recursos mineros: vectorizar mapas de unidades litológicas para cruzar información con datos de exploración y localizar formaciones de interés.
- Investigación y docencia en geología: generar capas vectoriales de mapas de diferentes continentes (el modelo se evaluó con mapas sintéticos de 4 continentes) para prácticas, comparativas o estudios morfométricos.
- Integración en pipelines GIS automatizados: usar la CLI (`python scripts/vectorize.py my_map.tif my_legend.csv my_map.gpkg`) dentro de flujos de procesamiento por lotes que alimenten un GeoPackage o un servicio de mapas.
- Control de calidad cartográfico: comparar la vectorización automática con la digitalización manual existente para detectar discrepancias en límites de unidades o trazados de fallas.

## Benchmarks y rendimiento

Resultados sobre conjuntos no vistos durante el entrenamiento (IoU ≥ 0,5; unidades pequeñas = < 1000 px; F1 de fallas a 2 px; escala de inferencia ampliada ×1,25 en v0.7 y ×1,5 en v0.8):

| Test | v0.7 (unidades grandes / pequeñas / área correcta / F1 fallas) | v0.8 (unidades grandes / pequeñas / área correcta / F1 fallas) |
|---|---|---|
| Escaneos reales USGS GMNA 300 dpi (78 tiles) | 94,5 / 77,0 / 98,5 / 0,78 | 93,4 / 78,7 / 98,2 / 0,78 |
| Mismos escaneos con fondo topográfico impreso | 85,5 / 73,0 / 73,7 / 0,44 | 90,6 / 75,6 / 96,8 / 0,79 |
| Hoja BRGM 1:50 000, Calvados (serie no vista) | 83,1 / 63,4 / 70,4 / 0,07 | 84,7 / 45,8 / 90,8 / 0,45 |
| Mapas sintéticos, 4 continentes (530 tiles) | 87,5 / 76,2 / 91,2 / 0,98 | 88,0 / 76,6 / 91,8 / 0,97 |

Rendimiento del subsistema de nombres (región de 6144 × 6144 px de la hoja norte de GMNA, polígonos y nombres predichos):

| Configuración | Área nombrada | Nombres correctos | Área correctamente nombrada |
|---|---|---|---|
| Solo texto | 65,9 % | 94,1 % | 62,0 % |
| + propagación por color | 74,7 % | 93,7 % | 69,9 % |

Configuración realista con leyenda impresa leída automáticamente (v0.7, 4 zonas retenidas de la hoja sur):

| Configuración | Texto + leyenda | + propagación por color | Nombres correctos |
|---|---|---|---|
| Leyenda real, solo firmas de color | 17,2 % | 23,6 % | 90,1 % |
| Leyenda real + comparador de swatches aprendido (v0.7) | 31,8 % | 37,5 % | 87,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,2 GB y los pesos se distribuyen en fp16, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo, una RTX 3060 o superior debería ser suficiente, aunque no hay datos publicados de latencia.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del repositorio y los backbones (ResNet-34 y EfficientNet-B4).
- Opciones de despliegue: la CLI oficial (`scripts/vectorize.py`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- Una unidad cuyo código nunca aparece impreso (o no es legible) queda como *Unité non identifiée*, con 3 sugerencias.
- Unidades hermanas con colores casi idénticos (por ejemplo, `lK` / `K`) provocan la mayoría de los errores de propagación.
- En la hoja BRGM de Calvados, el rendimiento en unidades pequeñas cae al 45,8 % en v0.8 (frente al 63,4 % de v0.7), lo que indica una pérdida de sensibilidad en unidades de menos de 1000 px.
- La v0.8 sacrifica 1,1 puntos en unidades grandes de escaneos limpios respecto a la v0.7 a cambio de mejorar en mapas con base topográfica.
- Los resultados de nombres con leyenda idealizada (74,7 % de área nombrada) no reflejan el escenario realista, donde la cifra baja al 31,8-37,5 % con leyenda impresa real.
- Es una *research preview* (v0.8): no hay garantía de estabilidad ni de soporte a largo plazo.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Los archivos `.pkl` son pickles de scikit-learn: solo deben cargarse los del repositorio oficial, ya que la deserialización de pickles no confiables es un riesgo de seguridad.
- No se documentan sesgos demográficos ni de otro tipo, pero el rendimiento depende de la serie cartográfica y del estilo de impresión; series no vistas (como BRGM) muestran degradación notable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PerfectWin/georas2vec-model
- Repositorio GitHub: https://github.com/PerfectWin7777/georas2vec
- Guía de inicio rápido: https://github.com/PerfectWin7777/georas2vec#quick-start
- Experimentos y protocolos: https://github.com/PerfectWin7777/georas2vec/blob/main/docs/EXPERIMENTS.md
- Dataset: https://huggingface.co/datasets/PerfectWin/georas2vec
- Figura de resultados en escaneos reales: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/results_real_scans.png
- Figura de separación de capas en hoja BRGM: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/layers_brgm.png
- Figura de resultados en cuatro continentes: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/results_continents.png
- Figura del subsistema de nombres: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/naming_region.png
- Figura del método (geometría): https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/method_geometry.png
- Figura del método (nombres): https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/method_naming.png
