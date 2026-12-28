# PerfectWin/georas2vec-model

## Resumen

RiX 2.3 (*Raster Intelligence eXtraction*, desarrollado por ArkheOx) es un modelo de segmentacion de imagenes especializado en cartografia geologica. Convierte un mapa geologico escaneado y georreferenciado en un GeoPackage listo para abrir en QGIS o ArcGIS, con una capa de poligonos de unidades geologicas (codigo, nombre, edad y litologia), una capa de lineas de fallas y la tabla de leyenda con estilos aplicados.

El modelo aborda un cuello de botella clasico en geologia: la vectorizacion manual de mapas impresos, que consume horas de trabajo experto y es dificil de reproducir. RiX separa primero las capas de tinta del escaneo, segmenta las unidades geologicas y las fallas, y asigna nombres unicamente a partir del texto impreso en el mapa y en su leyenda, evitando nombres inventados.

El repositorio ocupa 2,8 GB e incluye los pesos de la red en formato PyTorch (`best_fp16.pt`). La arquitectura concreta, el numero de parametros y la longitud de contexto no se detallan en la informacion disponible, aunque la descripcion del autor indica un separador de capas, una red de segmentacion, una cabeza relacional basada en contraste de Weber en CIE-Lab y una cabeza dedicada a fallas. El modelo esta bajo licencia CC BY-SA 4.0 y tiene muy poca traccion publica (0 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentacion con separador de capas, cabeza relacional (contraste de Weber en CIE-Lab) y cabeza especifica de fallas; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision; trabaja sobre teselas de 512 x 512 px) |
| Tipos de cuantizacion | pesos en FP16; no se detallan otros esquemas de cuantizacion |
| Idiomas soportados | no disponibles (procesa texto impreso en mapas; no se especifican idiomas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`v2.3d/best_fp16.pt`) |
| Libreria | PyTorch |
| Tarea (pipeline) | image-segmentation |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El autor describe un sistema en cuatro piezas. Un *layer separator* recupera la placa de color del mapa como si no hubiera tinta impresa y clasifica el tipo de tinta de cada pixel, de forma que la red de segmentacion pueda distinguir una carretera o una curva de nivel de un contacto geologico. Una cabeza relacional compara el color de cada pixel con el de sus vecinos mediante contraste de Weber en CIE-Lab y comprueba si hay una linea de tinta entre ellos. Una cabeza de fallas dedicada examina franjas largas y estrechas, ajustandose a la forma esperada de una falla, y se entrena para mantener las trazas continuas. Finalmente, el modulo de nombres asigna codigos y nombres a partir del texto impreso y de la leyenda, con propagacion de color.

El entrenamiento usa `rix-dataset-v4` (todavia no publico): 54 572 teselas de 512 x 512 px, de las cuales 17 450 provienen de mapas escaneados reales y 37 122 son sinteticas generadas con un generador de mapas sinteticos que imita escaneos reales. El conjunto cubre seis continentes y se divide por area geografica. No se informa del numero de tokens, de la composicion exacta del dataset, ni de si hubo RLHF o DPO (en un modelo de vision no es lo habitual). El aviso de la model card advierte de que algunos resultados de nombres se midieron con una red de segmentacion anterior y no se han vuelto a medir con la actual.

## Capacidades

- Segmentacion de instancias de unidades geologicas sobre mapas escaneados, con poligonos exportables a GeoPackage.
- Deteccion y trazado de fallas como capa de lineas.
- Separacion de capas de tinta (color, lineas, texto, carreteras) para mejorar la lectura del mapa.
- Asignacion de codigo, nombre, edad y litologia a las unidades usando exclusivamente el texto impreso en el mapa y en su leyenda.
- Lectura automatizada de leyendas: cajas de muestra (swatch), codigos geologicos y colores, con un comparador de muestras aprendido.
- Propagacion de color para asignar nombres a poligonos a partir de la leyenda (Weber contrast en CIE-Lab).
- Generacion de tabla de leyenda con estilos de QGIS aplicados.
- Entrada: mapa georreferenciado en GeoTIFF y leyenda en CSV o como imagen de la leyenda impresa.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos (thinking, audio, vision general).

## Casos de uso

- Digitalizacion de cartografia historica: un servicio geologico con cientos de hojas impresas puede pasar de escaneo a capas vectoriales en QGIS, reduciendo el trabajo manual de trazado de contactos y fallas.
- Actualizacion de cartografia nacional: a partir de hojas 1:50 000 ya escaneadas se obtienen poligonos y fallas que sirven de base para revisiones y edicion en QGIS, con la capa de leyenda ya estilizada.
- Analisis de riesgo geologico: extraer trazas de fallas con tolerancia de 2 px y F1 de 0,75 en el mapa de Norteamerica del USGS permite alimentar estudios preliminares de peligrosidad sismica.
- Integracion en pipelines GIS: el GeoPackage generado se puede cargar directamente en QGIS o ArcGIS, y el flujo CLI (`scripts/vectorize.py`) se puede automatizar en procesos por lotes sobre un directorio de mapas georreferenciados.
- Investigacion y docencia: la separacion de capas de tinta (color, texto, lineas) permite estudiar la simbologia de un mapa impreso y comparar la interpretacion automatica con la oficial.
- Control de calidad cartografico: comparar la vectorizacion automatica con el mapa vectorial oficial para detectar discrepancias en unidades o fallas antes de publicar una hoja.
- Proyectos con presupuesto limitado: la licencia CC BY-SA 4.0 permite usar y adaptar el modelo en entornos academicos y administrativos, siempre que se respete la atribucion y la comparticion bajo la misma licencia.

## Benchmarks y rendimiento

Resultados del conjunto completo con la configuracion por defecto, sobre mapas no vistos en entrenamiento y regiones reservadas:

| Prueba | Unidades grandes encontradas | Unidades pequenas encontradas | Area correcta | F1 de fallas |
|---|---|---|---|---|
| Escaneos reales, USGS *Geologic Map of North America* (78 teselas) | 94,1 % | 77,7 % | 97,6 % | 0,75 |
| Escaneos reales, hojas BRGM 1:50 000, Francia (80 teselas) | 83,3 % | 37,7 % | 91,8 % | 0,68 |
| Escaneos sinteticos, 5 continentes (60 teselas) | 90,4 % | 76,6 % | 92,8 % | 0,95 |

Definiciones del autor: una unidad se considera encontrada si un poligono predicho coincide con IoU >= 0,5; "pequena" significa menos de 1000 px; el area correcta es la proporcion del mapa que cae en una unidad encontrada; el F1 de fallas es por pixel con tolerancia de 2 px.

Resultados de asignacion de nombres (medidos con una red de segmentacion anterior, segun el autor):

| Configuracion | Area nombrada | Nombres correctos | Area correctamente nombrada |
|---|---|---|---|
| Solo texto | 65,9 % | 94,1 % | 62,0 % |
| Texto + propagacion de color (RiX) | 74,7 % | 93,7 % | 69,9 % |

En el escenario realista con leyenda impresa leida automaticamente (4 zonas reservadas de la hoja sur del USGS, modelos entrenados solo en la hoja norte):

| Configuracion | Texto + leyenda | Con propagacion de color | Nombres correctos |
|---|---|---|---|
| Leyenda real, solo firmas de color | 17,2 % | 23,6 % | 90,1 % |
| Leyenda real + comparador de muestras aprendido | 31,8 % | 37,5 % | 87,6 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion del repositorio. El tamano del repositorio (2,8 GB) incluye varias versiones de pesos; el archivo principal es `v2.3d/best_fp16.pt`, lo que sugiere que la inferencia se realiza en GPU con al menos unos pocos GB de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dado el tamano de tesela de 512 x 512 px y el uso de pesos FP16, una GPU consumer como la RTX 4090 deberia poder ejecutar la red, aunque el autor no lo confirma.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el modelo se usa a traves de la CLI del proyecto (`python scripts/vectorize.py`) que descarga automaticamente los pesos del repositorio.
- Latencia y throughput: no disponibles. El procesamiento se hace por teselas de 512 x 512 px, lo que permite dividir mapas grandes en lotes, pero no se reportan tiempos.
- Requisitos adicionales: QGIS o ArcGIS para abrir el GeoPackage resultante; entrada georreferenciada en GeoTIFF y leyenda en CSV o imagen.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda web proporcionada. Como referencia general del dominio, los enfoques existentes son la vectorizacion manual en QGIS/ArcGIS, herramientas de segmentacion generica de imagenes (no especializadas en cartografia geologica) y servicios comerciales de digitalizacion cartografica, pero no se aportan datos de parametros, contexto, rendimiento ni licencia para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiX 2.3 (PerfectWin/georas2vec-model) | no disponible | no disponible (teselas 512 x 512 px) | 94,1 % unidades grandes y 97,6 % area correcta en USGS | CC BY-SA 4.0 | Hugging Face y GitHub de ArkheOx |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La asignacion de nombres sigue siendo el punto debil: con leyenda real leida automaticamente, el area correctamente nombrada se queda en 31,8 % (37,5 % con propagacion de color), con un rango de 11,6 % a 69,0 % segun la zona.
- Las unidades pequenas (menos de 1000 px) se detectan mal en escaneos reales: 37,7 % en hojas BRGM frente a 76,6 % en sinteticos.
- Los resultados de la seccion de nombres se midieron con una red de segmentacion anterior y no se han repetido con la red actual; el propio autor lo advierte.
- La leyenda debe proporcionarse como CSV o como imagen de la leyenda impresa; un CSV mal formado o una leyenda ilegible degradan el resultado.
- El mapa de entrada debe estar georreferenciado; sin georreferenciacion no se genera un GeoPackage utilizable.
- El conjunto de prueba no incluye regiones de Sudamerica, aunque el entrenamiento cubra seis continentes; el rendimiento en esa region no esta verificado.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de modelos de lenguaje, pero la asignacion de nombres a partir de texto impreso esta sujeta a OCR imperfecto y a confusion entre muestras de leyenda similares.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- El dataset `rix-dataset-v4` no es publico, lo que limita la reproducibilidad del entrenamiento.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en produccion ni soporte de la comunidad.
- La model card esta parcialmente truncada en el listado de archivos; conviene consultar el repositorio completo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/PerfectWin/georas2vec-model
- Modelo original referenciado en las imagenes: https://huggingface.co/arkheox/rix-model
- Codigo, instalacion y documentacion (GitHub): https://github.com/Arkheox/rix
- Quick start: https://github.com/Arkheox/rix#quick-start
- Generador de mapas sinteticos: https://github.com/Arkheox/rix#synthetic-map-generator-near-real-scanned-maps
