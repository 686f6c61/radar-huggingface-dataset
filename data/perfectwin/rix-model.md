# PerfectWin/rix-model

## Resumen

RiX 2.3 (Raster Intelligence eXtraction) es un modelo de vision por computador desarrollado por ArkheOx (repositorio publicado bajo la cuenta PerfectWin) especializado en la vectorizacion de mapas geologicos escaneados. Su tarea es convertir una imagen raster de un mapa geologico en capas vectoriales listas para abrir en QGIS o ArcGIS: poligonos de unidades geologicas con codigo, nombre, edad y litologia, una capa de lineas de fallas y la tabla de leyenda con estilos ya aplicados.

El modelo combina un separador de capas que recupera la placa de color del mapa impreso (eliminando tinta de curvas de nivel, carreteras y toponimia), una red de segmentacion de instancias con una cabeza relacional que compara contrastes de color en CIE-Lab entre pixeles vecinos, y una cabeza dedicada a fallas que trabaja sobre franjas largas y estrechas para mantener la continuidad de las trazas. Los nombres de las unidades se extraen exclusivamente del texto impreso en el mapa y de su leyenda.

Es relevante porque automatiza un flujo de digitalizacion cartografica que tradicionalmente requiere digitalizacion manual en SIG, con resultados medidos sobre mapas reales no vistos en entrenamiento (USGS y BRGM). El repositorio ocupa 2,8 GB y contiene los pesos en formato PyTorch; la herramienta de linea de comandos descarga los archivos automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentacion de instancias con separador de capas, cabeza relacional (contraste de Weber en CIE-Lab) y cabeza dedicada de fallas (no se detalla la arquitectura base exacta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrenado con tiles de 512 x 512 px |
| Tipos de cuantizacion | no disponible (pesos en fp16: archivo `best_fp16.pt`) |
| Idiomas soportados | no disponibles (el modelo procesa texto impreso en mapas sin listado de idiomas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`v2.3d/best_fp16.pt`); tamano del repo 2,8 GB |

## Arquitectura y entrenamiento

RiX 2.3 procesa el mapa como fue impreso. Un separador de capas recupera primero la placa de color y clasifica el tipo de tinta de cada pixel; la red de segmentacion lee la imagen junto con esas capas para distinguir una carretera de un limite de unidad. Una cabeza relacional compara el color de cada pixel con el de sus vecinos mediante contraste de Weber en CIE-Lab y comprueba si hay una linea de tinta entre ambos. La cabeza de fallas opera sobre franjas largas y estrechas, la forma caracteristica de una falla, y se entrena para mantener las trazas continuas.

El entrenamiento uso `rix-dataset-v4` (no publico): 54 572 tiles de 512 x 512 px, de los cuales 17 450 proceden de mapas escaneados reales y 37 122 de un generador sintetico de mapas, con particion por area geografica. Los datos cubren seis continentes; el conjunto de test cubre cinco (no se reservo ninguna region sudamericana). No se informa de RLHF ni DPO, al no tratarse de un modelo de lenguaje generativo.

## Capacidades

- Segmentacion de instancias de unidades geologicas sobre mapas escaneados, con poligonos vectoriales por unidad.
- Deteccion y trazado de fallas como capa de lineas, con entrenamiento especifico para continuidad de trazas.
- Separacion de capas de tinta: aisla la placa de color del mapa respecto a curvas de nivel, carreteras, tramados y toponimia.
- Extraccion de texto impreso en el mapa y lectura de leyendas (cajas de muestra, codigos geologicos y colores).
- Propagacion de color (color propagation) para asignar nombres a poligonos no rotulados directamente.
- Comparador aprendido de muestras de leyenda (learned swatch comparator) para emparejar colores de poligono con la leyenda impresa.
- Salida en GeoPackage listo para QGIS y ArcGIS, con tabla de leyenda y estilos aplicados.
- Requiere que la imagen de entrada este georreferenciada.
- No soporta tool calling, agentes, vision generativa ni capacidades conversacionales.

## Casos de uso

- Digitalizacion de mapas geologicos historicos: convertir hojas escaneadas de organismos como USGS o BRGM en capas SIG vectoriales, reduciendo el trabajo manual de trazado de poligonos y fallas.
- Actualizacion de cartografia en QGIS: el GeoPackage generado se abre directamente con la tabla de leyenda y los estilos ya aplicados, lo que permite revisar y corregir unidades sin reconstruir simbologia.
- Inventario de fallas para estudios de riesgo sismico: la cabeza de fallas produce una capa de lineas continua sobre mapas escaneados, con F1 de 0,75 en USGS y 0,68 en BRGM sobre tiles no vistos.
- Analisis de cobertura y perubahan entre ediciones: al vectorizar dos hojas de la misma serie se pueden comparar areas por unidad geologica en un SIG.
- Enriquecimiento de bases de datos geologicas: la extraccion de codigo, nombre, edad y litologia desde leyenda y texto impreso alimenta tablas estructuradas que antes solo existian en papel.
- Preprocesado para modelos geoespaciales: generar capas de unidades y contactos como entrada limpia (sin ruido topografico) para modelos posteriores de clasificacion o simulacion.
- Flujos de validacion asistida: dado que el primer rango de sugerencias de nombres suele ser correcto, un geologo puede revisar y corregir rapidamente la asignacion de nombres en lugar de etiquetar desde cero.

## Benchmarks y rendimiento

Resultados medidos con la herramienta completa y ajustes por defecto sobre mapas no vistos en entrenamiento, de regiones excluidas de las de entrenamiento:

| Test | Unidades grandes encontradas | Unidades pequenas encontradas | Area correcta | F1 de fallas |
|---|---|---|---|---|
| Escaneos reales, USGS *Geologic Map of North America* (78 tiles) | 94,1 % | 77,7 % | 97,6 % | 0,75 |
| Escaneos reales, hojas BRGM 1:50 000, Francia (80 tiles) | 83,3 % | 37,7 % | 91,8 % | 0,68 |
| Escaneos sinteticos, 5 continentes (60 tiles) | 90,4 % | 76,6 % | 92,8 % | 0,95 |

Criterios: una unidad se considera encontrada si el poligono predicho tiene IoU >= 0,5; "pequena" = < 1000 px; area correcta = proporcion del mapa que cae en una unidad encontrada; F1 de fallas por pixel con tolerancia de 2 px (1 = perfecto).

Nombrado (experimento sobre una region retenida de 6144 x 6144 px del USGS *Geologic Map of North America*, medido con una red de segmentacion anterior, no remedido con la actual):

| Metodo | Area con nombre | Nombres correctos | Area correctamente nombrada |
|---|---|---|---|
| Solo texto | 65,9 % | 94,1 % | 62,0 % |
| Texto + propagacion de color (RiX) | 74,7 % | 93,7 % | 69,9 % |

Estos valores usan una leyenda idealizada (colores medidos sobre el propio escaneo). En entorno realista con leyenda impresa leida automaticamente (4 zonas retenidas de 2048 x 2048 px de la hoja sur, modelos entrenados solo con la hoja norte):

| Configuracion | Texto + leyenda | Con propagacion de color | Nombres correctos |
|---|---|---|---|
| Leyenda real, solo firmas de color | 17,2 % | 23,6 % | 90,1 % |
| Leyenda real + comparador aprendido de muestras | 31,8 % | 37,5 % | 87,6 % |

Media de 4 zonas; rango por zona de 11,6 % a 69,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 2,8 GB y los pesos se publican en fp16, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue previsto es la herramienta de linea de comandos de RiX (`scripts/vectorize.py`) con PyTorch.
- Latencia y throughput: no disponibles.
- Requisito de entrada: imagen georreferenciada (`.tif`) y leyenda en CSV o imagen de la leyenda impresa.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La categoria (vectorizacion automatica de mapas geologicos escaneados con separacion de capas y nombrado desde leyenda impresa) no aparece cubierta por alternativas documentadas en la informacion disponible.

| Modelo | Tipo | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiX 2.3 | Segmentacion de instancias + extraccion de texto | Tiles 512 x 512 px; imagen georreferenciada y leyenda | USGS area correcta 97,6 %, F1 fallas 0,75 | CC BY-SA 4.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La diferenciacion entre cientos de muestras de leyenda de color similar sigue siendo el limite principal: el area correctamente nombrada con leyenda real es del 37,5 % de media, con un rango por zona de 11,6 % a 69,0 %.
- Las metricas de nombrado se midieron con una red de segmentacion anterior y no se han recalculado con la red actual.
- El experimento de mejor resultado (69,9 % de area correctamente nombrada) usa una leyenda idealizada con colores medidos sobre el propio escaneo, no una leyenda leida automaticamente.
- En hojas reales BRGM la deteccion de unidades pequenas cae al 37,7 %, muy por debajo del 77,7 % en USGS y del 76,6 % en sinteticos.
- El conjunto de test sintetico cubre cinco continentes y ninguno de Sudamerica; no hay datos de evaluacion para esa region.
- Los nombres se derivan solo del texto impreso en el mapa y de la leyenda; si esa informacion es ilegible o ausente, el modelo no puede inventar ni inferir nombres por fuera de esas fuentes.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual: las obras derivadas (incluidos GeoPackage generados y redistribuidos) deben mantener la misma licencia. Conviene revisarlo antes de uso comercial o en productos propietarios.
- No se documentan sesgos, riesgos de alucinacion en sentido generativo ni limitaciones idiomaticas del lector de texto.
- El requisito de georreferenciacion excluye mapas no georreferenciados sin preprocesado adicional.
- El dataset de entrenamiento (`rix-dataset-v4`) no es publico, lo que dificulta la auditoria y la reproduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PerfectWin/rix-model
- Repositorio de codigo en GitHub: https://github.com/Arkheox/rix
- Guia de inicio rapido: https://github.com/Arkheox/rix#quick-start
- Generador sintetico de mapas: https://github.com/Arkheox/rix#synthetic-map-generator-near-real-scanned-maps
- Banner del modelo: https://huggingface.co/arkheox/rix-model/resolve/main/figures/rix_banner.png
- Figura de resultados en escaneos reales: https://huggingface.co/arkheox/rix-model/resolve/main/figures/results_real_scans.png
- Figura de separacion de capas (BRGM): https://huggingface.co/arkheox/rix-model/resolve/main/figures/layers_brgm.png
- Figura de resultados por continentes: https://huggingface.co/arkheox/rix-model/resolve/main/figures/results_continents.png
- Figura de region de nombrado: https://huggingface.co/arkheox/rix-model/resolve/main/figures/naming_region.png
- Figura del metodo (geometria): https://huggingface.co/arkheox/rix-model/resolve/main/figures/method_geometry.png
- Figura del metodo (nombrado): https://huggingface.co/arkheox/rix-model/resolve/main/figures/method_naming.png
- Figura de procedencia de tiles del dataset: https://huggingface.co/arkheox/rix-model/resolve/main/figures/dataset_world.png
